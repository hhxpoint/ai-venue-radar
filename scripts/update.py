"""一键流水线：抓取 → 分类 → 聚合 → 图表 → 报告 → 仪表盘。

用法:
  python scripts/update.py --backfill 120   # 首次/重建
  python scripts/update.py --auto           # 日常增量（默认）
  python scripts/update.py --auto --dblp    # 顺带更新会议总量
"""
from __future__ import annotations

import argparse
import csv
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import CST, PROC, log  # noqa: E402

SCRIPTS = Path(__file__).resolve().parent


def run(script: str, *args: str) -> None:
    cmd = [sys.executable, str(SCRIPTS / script), *args]
    log(f"$ {' '.join(cmd[1:])}")
    r = subprocess.run(cmd)
    if r.returncode != 0:
        raise SystemExit(f"{script} 失败，退出码 {r.returncode}")


def latest_date() -> datetime | None:
    p = PROC / "papers.csv"
    if not p.exists():
        return None
    last = None
    with open(p, "r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            d = row.get("date")
            if d and (last is None or d > last):
                last = d
    return datetime.strptime(last, "%Y-%m-%d") if last else None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--auto", action="store_true")
    ap.add_argument("--backfill", type=int, default=None)
    ap.add_argument("--dblp", action="store_true")
    ap.add_argument("--skip-fetch", action="store_true")
    args = ap.parse_args()

    if not args.skip_fetch:
        if args.backfill:
            run("fetch_arxiv.py", "--days", str(args.backfill))
        else:
            last = latest_date()
            if last is None:
                log("无历史数据，执行 95 天回填（90 天窗口 + 缓冲）")
                run("fetch_arxiv.py", "--days", "95")
            else:
                start = (last - timedelta(days=7)).strftime("%Y-%m-%d")
                log(f"增量抓取，自 {start} 起（留 7 天缓冲覆盖公告延迟）")
                run("fetch_arxiv.py", "--since", start)

    run("classify.py")
    run("analyze.py")
    if args.dblp:
        run("fetch_dblp.py")
    run("charts.py")
    run("report.py")
    run("build_dashboard.py")
    log("流水线完成")


if __name__ == "__main__":
    main()
