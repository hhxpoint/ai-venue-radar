"""从 DBLP 抓取各会议逐年论文总量（带限流重试与永久缓存）。

DBLP 会返回 HTTP 202 表示排队，脚本按指数退避重试。
期刊页面按卷号组织、不对应年份，故此处只统计会议。
"""
from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CST, CONFIG, RAW, PROC, http_get, load_json, log, write_json  # noqa: E402


def fetch_year(base: str, year: int) -> dict:
    cache = RAW / "dblp" / f"{base.replace('/', '-')}-{year}.json"
    if cache.exists():
        d = load_json(cache)
        if d.get("count") is not None:
            return d
    url = f"https://dblp.org/db/{base}{year}.xml"
    try:
        r = http_get(url, min_interval=6.0, retries=6, timeout=120)
    except Exception as e:
        log(f"  跳过 {base}{year}: {e}")
        return {"count": None, "error": str(e)[:200]}
    try:
        root = ET.fromstring(r.content)
    except ET.ParseError as e:
        log(f"  解析失败 {base}{year}: {e}")
        return {"count": None, "error": "parse"}
    n = len(root.findall("inproceedings")) + len(root.findall("article"))
    d = {"count": n, "fetched": datetime.now(CST).isoformat(timespec="seconds"), "url": url}
    cache.parent.mkdir(parents=True, exist_ok=True)
    write_json(cache, d)
    return d


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--years", type=int, nargs="*", default=None)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    cfg = load_json(CONFIG / "venues.json")
    years = args.years or cfg["years"]
    venues = cfg["conferences"]
    if args.limit:
        venues = venues[: args.limit]

    out: dict[str, dict] = {}
    for v in venues:
        row = {}
        for y in years:
            d = fetch_year(v["dblp"], y)
            row[str(y)] = d.get("count")
            log(f"  {v['name']} {y}: {d.get('count')}")
        out[v["name"]] = row
    write_json(PROC / "dblp_counts.json", {
        "generated_at": datetime.now(CST).isoformat(timespec="seconds"),
        "counts": out,
    })
    log("DBLP 统计写入 data/processed/dblp_counts.json")


if __name__ == "__main__":
    main()
