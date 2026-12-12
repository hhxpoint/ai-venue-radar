"""从 arXiv API 抓取论文元数据。

用法:
  python scripts/fetch_arxiv.py --days 90            # 回填最近 90 天
  python scripts/fetch_arxiv.py --since 2026-12-10   # 指定起点
  python scripts/fetch_arxiv.py --auto               # 由 update.py 调用，自动决定窗口

原始数据写入 data/raw/arxiv/YYYY-MM.jsonl（本地缓存，不入库），
抓取范围按「月」切分以规避 arXiv 单查询 10000 条上限。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (CST, RAW, load_json, CONFIG, http_get, log, arxiv_id, parse_dt)  # noqa: E402

ATOM = "{http://www.w3.org/2005/Atom}"
OS = "{http://a9.com/-/spec/opensearch/1.1/}"
ARX = "{http://arxiv.org/schemas/atom}"
API = "https://export.arxiv.org/api/query"
PAGE = 500


def _txt(el, tag: str) -> str:
    if el is None:
        return ""
    x = el.find(tag)
    if x is None or x.text is None:
        return ""
    return re.sub(r"\s+", " ", x.text).strip()


def _chunks(start: datetime, end: datetime, days: int = 3) -> list[tuple[datetime, datetime]]:
    """按固定天数切片，避免 arXiv 深分页（start>2000 时极慢/超时）。"""
    out = []
    cur = start
    while cur < end:
        nxt = min(cur + timedelta(days=days), end)
        out.append((cur, nxt))
        cur = nxt
    return out


def parse_feed(xml_text: str) -> tuple[int, list[dict]]:
    root = ET.fromstring(xml_text)
    total = 0
    t = root.find(f"{OS}totalResults")
    if t is not None and t.text:
        total = int(t.text)
    rows = []
    for e in root.findall(f"{ATOM}entry"):
        pub = parse_dt(_txt(e, f"{ATOM}published"))
        rows.append({
            "id": arxiv_id(_txt(e, f"{ATOM}id")),
            "published": pub.astimezone(timezone.utc).isoformat(),
            "updated": _txt(e, f"{ATOM}updated"),
            "title": _txt(e, f"{ATOM}title"),
            "abs": _txt(e, f"{ATOM}summary")[:1200],
            "authors": [a.text.strip() for a in e.findall(f"{ATOM}author/{ATOM}name") if a.text][:6],
            "primary": (e.find(f"{ARX}primary_category").get("term")
                        if e.find(f"{ARX}primary_category") is not None else ""),
            "cats": [c.get("term") for c in e.findall(f"{ATOM}category") if c.get("term")],
            "comment": _txt(e, f"{ARX}comment"),
            "journal_ref": _txt(e, f"{ARX}journal_ref"),
            "doi": _txt(e, f"{ARX}doi"),
            "link": f"https://arxiv.org/abs/{arxiv_id(_txt(e, f'{ATOM}id'))}",
        })
    return total, rows


def fetch_window(start: datetime, end: datetime, cats: list[str]) -> list[dict]:
    cat_q = " OR ".join(f"cat:{c}" for c in cats)
    dq = f"submittedDate:[{start.strftime('%Y%m%d%H%M')} TO {end.strftime('%Y%m%d%H%M')}]"
    query = f"({cat_q}) AND {dq}"
    got: dict[str, dict] = {}
    offset = 0
    total = None
    while True:
        r = http_get(API, params={
            "search_query": query, "start": offset, "max_results": PAGE,
            "sortBy": "submittedDate", "sortOrder": "descending",
        }, min_interval=3.2, timeout=60)
        total, rows = parse_feed(r.text)
        if not rows:
            break
        for row in rows:
            got[row["id"]] = row
        offset += len(rows)
        log(f"  {start:%Y-%m-%d}..{end:%Y-%m-%d}  {len(got)}/{total}")
        if total is not None and offset >= total:
            break
        if len(rows) < PAGE:
            break
    return list(got.values())


def store(rows: list[dict]) -> int:
    by_month: dict[str, list[dict]] = {}
    for r in rows:
        month = r["published"][:7]
        by_month.setdefault(month, []).append(r)
    n = 0
    for month, rs in by_month.items():
        path = RAW / "arxiv" / f"{month}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        seen = set()
        if path.exists():
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line:
                        seen.add(json.loads(line)["id"])
        new = [r for r in rs if r["id"] not in seen]
        if new:
            with open(path, "a", encoding="utf-8") as f:
                for r in new:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
        n += len(new)
        log(f"  {path.name}: +{len(new)} (已有 {len(seen)})")
    return n


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=None)
    ap.add_argument("--since", type=str, default=None)
    ap.add_argument("--until", type=str, default=None, help="截止日期（不含），默认当前小时")
    ap.add_argument("--auto", action="store_true", help="存在 processed 数据则只增量抓取")
    ap.add_argument("--max-window-days", type=int, default=120)
    ap.add_argument("--chunk-days", type=int, default=3)
    args = ap.parse_args()

    cfg = load_json(CONFIG / "venues.json")
    cats = cfg["arxiv_categories"]
    now = datetime.now(CST).replace(minute=0, second=0, microsecond=0)
    end = datetime.fromisoformat(args.until).replace(tzinfo=CST) if args.until else now
    if end > now:
        end = now

    if args.auto:
        start = now - timedelta(days=args.max_window_days)
        if args.since:
            start = datetime.fromisoformat(args.since).replace(tzinfo=CST)
    elif args.since:
        start = datetime.fromisoformat(args.since).replace(tzinfo=CST)
    else:
        days = args.days if args.days is not None else 7
        start = end - timedelta(days=days)

    if start >= end:
        log("窗口为空，跳过抓取。")
        return

    total = 0
    chunk_days = args.chunk_days
    windows = _chunks(start, end, chunk_days)
    log(f"共 {len(windows)} 个窗口（每窗 {chunk_days} 天）")
    for idx, (s, e) in enumerate(windows, 1):
        log(f"[{idx}/{len(windows)}] {s:%Y-%m-%d} → {e:%Y-%m-%d}")
        rows = fetch_window(s, e, cats)
        total += store(rows)
    log(f"完成，新增 {total} 条。")


if __name__ == "__main__":
    main()
