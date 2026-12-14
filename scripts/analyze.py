"""聚合 papers.csv，产出图表/报告/仪表盘共用的 agg.json 与 daily_new.json。"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CONFIG, PROC, CST, load_json, log, write_json  # noqa: E402


def load_papers() -> list[dict]:
    path = PROC / "papers.csv"
    if not path.exists():
        log("papers.csv 不存在，请先运行 classify.py")
        sys.exit(1)
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def d2dt(s: str) -> date:
    return datetime.strptime(s[:10], "%Y-%m-%d").date()


def last_n_months(end: date, n: int = 6) -> list[str]:
    out = []
    y, m = end.year, end.month
    for _ in range(n):
        out.append(f"{y:04d}-{m:02d}")
        m -= 1
        if m == 0:
            y, m = y - 1, 12
    return list(reversed(out))


def main() -> None:
    papers = load_papers()
    dims = load_json(PROC / "dimensions.json")["directions"]
    by_id = {d["id"]: d for d in dims}
    order = [d["id"] for d in dims]

    dates = [d2dt(p["date"]) for p in papers if p.get("date")]
    end = max(dates)
    # 固定 90 天窗口：以数据最新日期为锚点，避免缓存累积导致窗口漂移
    start = end - timedelta(days=89)
    papers = [p for p in papers if d2dt(p["date"]) >= start]
    months = last_n_months(end, 6)

    # 月度口径：以数据中的「最新日期」为锚点，避免用系统时间导致窗口错位
    w30 = (end - timedelta(days=29), end)
    w60 = (end - timedelta(days=59), end - timedelta(days=30))
    w90 = (end - timedelta(days=89), end)

    dir_stats: dict[str, dict] = {i: {
        "id": i, "name_cn": by_id[i]["name_cn"], "name_en": by_id[i]["name_en"],
        "color": by_id[i]["color"], "count": 0, "last30": 0, "prev30": 0,
        "last90": 0, "monthly": Counter(), "venues": Counter(),
        "cats": Counter(), "recent": [],
    } for i in order}

    daily = Counter()
    venue_totals = Counter()
    venue_matrix: dict[str, Counter] = defaultdict(Counter)
    month_totals = Counter()

    for p in papers:
        dt = d2dt(p["date"])
        did = p["direction"]
        daily[dt.isoformat()] += 1
        month_totals[p["date"][:7]] += 1
        if did not in dir_stats:
            continue
        s = dir_stats[did]
        s["count"] += 1
        if w90[0] <= dt <= w90[1]:
            s["last90"] += 1
            s["monthly"][p["date"][:7]] += 1
            if p.get("venue"):
                s["venues"][p["venue"]] += 1
                venue_totals[p["venue"]] += 1
                venue_matrix[p["venue"]][did] += 1
        if w30[0] <= dt <= w30[1]:
            s["last30"] += 1
        if w60[0] <= dt <= w60[1]:
            s["prev30"] += 1
        s["cats"][p.get("primary_cat") or "?"] += 1
        s["recent"].append(p)

    total90 = sum(s["last90"] for s in dir_stats.values())

    out_dirs = []
    for i in order:
        s = dir_stats[i]
        growth = None
        if s["prev30"] >= 10:
            growth = round((s["last30"] - s["prev30"]) / s["prev30"], 3)
        s["recent"].sort(key=lambda x: (x["date"], x["score"]), reverse=True)
        recent = [{
            "id": p["id"], "title": p["title"], "date": p["date"],
            "venue": p.get("venue") or "", "venue_year": p.get("venue_year") or "",
            "link": p["link"], "cats": p.get("cats", ""),
        } for p in s["recent"][:12]]
        out_dirs.append({
            "id": i, "name_cn": s["name_cn"], "name_en": s["name_en"], "color": s["color"],
            "count": s["count"], "last30": s["last30"], "prev30": s["prev30"],
            "last90": s["last90"], "share": round(s["last90"] / total90, 4) if total90 else 0,
            "growth": growth,
            "monthly": {m: s["monthly"].get(m, 0) for m in months},
            "venues": s["venues"].most_common(10),
            "cats": s["cats"].most_common(5),
            "recent": recent,
        })

    # 会议 × 方向矩阵（按会议论文总量取前 12）
    top_venues = [v for v, _ in venue_totals.most_common(12)]
    top_dirs = sorted(order, key=lambda i: -dir_stats[i]["last90"])[:10]
    matrix = {v: {d: venue_matrix[v].get(d, 0) for d in top_dirs} for v in top_venues}

    agg = {
        "generated_at": datetime.now(CST).isoformat(timespec="seconds"),
        "window": {"start": start.isoformat(), "end": end.isoformat(),
                   "days": (end - start).days + 1, "papers": len(papers),
                   "with_venue": sum(1 for p in papers if p.get("venue"))},
        "months": months,
        "directions": out_dirs,
        "daily": dict(sorted(daily.items())),
        "month_totals": dict(sorted(month_totals.items())),
        "venue_totals": venue_totals.most_common(20),
        "venue_matrix": {"venues": top_venues, "dirs": top_dirs, "values": matrix},
    }
    write_json(PROC / "agg.json", agg)

    # 最新一批评论文（用于每日简报）
    latest = end.isoformat()
    new = [p for p in papers if p["date"] == latest]
    grouped = defaultdict(list)
    for p in new:
        grouped[p["direction"]].append(p)
    write_json(PROC / "daily_new.json", {
        "date": latest,
        "count": len(new),
        "by_direction": {k: sorted(v, key=lambda x: -float(x["score"]))[:15]
                         for k, v in grouped.items()},
        "dates_present": sorted({p["date"] for p in papers})[-7:],
    })
    log(f"聚合完成：{len(papers)} 篇 / {len(out_dirs)} 方向 / 最新批次 {latest} 共 {len(new)} 篇")


if __name__ == "__main__":
    main()
