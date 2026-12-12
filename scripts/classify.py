"""把原始 arXiv 记录分类到 20 个研究方向，生成紧凑的 papers.csv 存储。"""
from __future__ import annotations

import csv
import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (CONFIG, PROC, RAW, load_json, log, parse_venue, write_json)  # noqa: E402

FIELDS = ["id", "date", "title", "primary_cat", "cats", "venue", "venue_year",
          "direction", "secondary", "score", "comment", "journal_ref", "link"]


def build_taxonomy():
    cfg = load_json(CONFIG / "taxonomy.json")
    dirs = []
    for d in cfg["directions"]:
        pats = [(re.compile(p["re"], re.I), float(p["w"])) for p in d["patterns"]]
        dirs.append({"id": d["id"], "name_cn": d["name_cn"], "name_en": d["name_en"],
                     "color": d["color"], "patterns": pats})
    return dirs, float(cfg["min_score"]), float(cfg["secondary_ratio"]), float(cfg["title_boost"])


class Classifier:
    def __init__(self):
        self.dirs, self.min_score, self.ratio, self.tb = build_taxonomy()
        self.meta = [{k: v for k, v in d.items() if k != "patterns"} for d in self.dirs]

    def score(self, title: str, abstract: str) -> dict[str, float]:
        t = title or ""
        a = (abstract or "")[:700]
        out = {}
        for d in self.dirs:
            s = 0.0
            for pat, w in d["patterns"]:
                if pat.search(t):
                    s += w * self.tb
                elif pat.search(a):
                    s += w
            if s > 0:
                out[d["id"]] = round(s, 2)
        return out

    def classify(self, title: str, abstract: str) -> tuple[str, list[str], float]:
        sc = self.score(title, abstract)
        if not sc:
            return "others", [], 0.0
        primary, best = max(sc.items(), key=lambda kv: kv[1])
        if best < self.min_score:
            return "others", [], best
        sec = sorted([k for k, v in sc.items()
                      if k != primary and v >= self.ratio * best and v >= self.min_score],
                     key=lambda k: -sc[k])
        return primary, sec[:2], best


def load_raw() -> dict[str, dict]:
    rows: dict[str, dict] = {}
    for path in sorted((RAW / "arxiv").glob("*.jsonl")):
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    r = json.loads(line)
                except json.JSONDecodeError:
                    continue
                rows[r["id"]] = r
    return rows


def load_existing() -> dict[str, dict]:
    """已入库的历史记录（CI 环境没有 raw 缓存，需要靠它保留全量）。"""
    path = PROC / "papers.csv"
    if not path.exists():
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def main() -> None:
    clf = Classifier()
    existing = load_existing()
    raw = load_raw()
    log(f"历史 {len(existing)} 条，本次原始 {len(raw)} 条，开始分类…")
    merged = dict(existing)
    for r in raw.values():
        v = parse_venue((r.get("comment") or "") + " || " + (r.get("journal_ref") or ""))
        venue, vyear = (v if v else ("", None))
        d, sec, score = clf.classify(r.get("title", ""), r.get("abs", ""))
        row = {
            "id": r["id"], "date": r["published"][:10], "title": r["title"],
            "primary_cat": r.get("primary", ""), "cats": ";".join(r.get("cats") or []),
            "venue": venue, "venue_year": vyear or "",
            "direction": d, "secondary": ";".join(sec), "score": score,
            "comment": r.get("comment", ""), "journal_ref": r.get("journal_ref", ""),
            "link": r.get("link", f"https://arxiv.org/abs/{r['id']}"),
        }
        merged[r["id"]] = row

    # 只保留最近 400 天，控制仓库体积
    dates = sorted(x["date"] for x in merged.values() if x.get("date"))
    if dates:
        cutoff = (datetime.strptime(dates[-1], "%Y-%m-%d") - timedelta(days=400)).strftime("%Y-%m-%d")
        merged = {k: v for k, v in merged.items() if v.get("date", "") >= cutoff}

    rows_out = sorted(merged.values(), key=lambda x: (x["date"], x["id"]), reverse=True)

    PROC.mkdir(parents=True, exist_ok=True)
    with open(PROC / "papers.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows_out)

    write_json(PROC / "dimensions.json", {
        "directions": clf.meta,
        "stats": {"papers": len(rows_out)},
    })
    from collections import Counter
    c = Counter(x["direction"] for x in rows_out)
    log("按方向统计（primary）：")
    for k, v in c.most_common():
        log(f"  {k}: {v}")
    log(f"写入 {PROC / 'papers.csv'} ({len(rows_out)} 行，本次新增 {len(raw)} )")


if __name__ == "__main__":
    main()
