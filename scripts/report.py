"""生成 README、方向详情页、会议页、方法论与每日简报。"""
from __future__ import annotations

import json
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ASSETS, CONFIG, CONTENT, DOCS, PROC, ROOT, load_json, log, write_text  # noqa: E402

REPO = "hhxpoint/ai-venue-radar"


def load_content() -> dict[str, dict]:
    out = {}
    for p in sorted(CONTENT.glob("directions_*.json")):
        for d in load_json(p):
            out[d["id"]] = d
    return out


def md(s: str) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ")


def pct(x) -> str:
    if x is None:
        return "—"
    return f"{x*100:+.0f}%"


def arxiv_search(title: str) -> str:
    q = urllib.parse.quote(title)
    return f"https://www.google.com/search?q={q}+arxiv"


def link_of(item) -> str:
    return item.get("link") or arxiv_search(item["title"])


# ------------------------------------------------------------------ 通用区块

def bars_table(rows, total=None, top=10):
    lines = ["| 排名 | 方向 | 近90天 | 占比 | 近30天 | 环比 |", "| --- | --- | ---: | ---: | ---: | ---: |"]
    for i, d in enumerate(rows[:top], 1):
        lines.append(f"| {i} | [{d['name_cn']}](docs/{slug(d)}.md) | {d['last90']:,} | "
                     f"{d['share']*100:.1f}% | {d['last30']:,} | {pct(d['growth'])} |")
    return "\n".join(lines)


def slug(d) -> str:
    import re
    base = d["name_en"].lower().replace("&", " and ").replace("/", " ")
    base = re.sub(r"[^a-z0-9]+", "-", base).strip("-")
    return f"{d['id']}-{base}"


def venue_table(venues, total=None):
    if not venues:
        return "_暂无足够样本_"
    lines = ["| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |", "| --- | ---: | ---: |"]
    s = sum(v for _, v in venues) or 1
    for name, c in venues[:8]:
        lines.append(f"| {name} | {c} | {c/s*100:.1f}% |")
    return "\n".join(lines)


# ------------------------------------------------------------------ README

def build_readme(agg, content):
    cfg_v = load_json(CONFIG / "venues.json")
    cfg_venues = len(cfg_v["conferences"]) + len(cfg_v["journals"])
    dirs = sorted(agg["directions"], key=lambda d: -d["last90"])
    w = agg["window"]
    period = "近90天" if w["days"] >= 85 else f"近{w['days']}天"
    fast = [d for d in agg["directions"] if d["growth"] is not None and d["prev30"] >= 30]
    fast.sort(key=lambda d: -d["growth"])
    top_v = agg["venue_totals"][:5]

    tldr = []
    tldr.append(f"**最热三方向**：{dirs[0]['name_cn']}（{dirs[0]['last90']:,} 篇）、"
                f"{dirs[1]['name_cn']}（{dirs[1]['last90']:,} 篇）、{dirs[2]['name_cn']}（{dirs[2]['last90']:,} 篇）。")
    if fast:
        f3 = fast[:3]
        tldr.append("**增速最快**：" + "、".join(f"{d['name_cn']}（{pct(d['growth'])}）" for d in f3) + "。")
    tldr.append("**顶会聚集**：" + "、".join(f"{v}（{c:,}）" for v, c in top_v) + "。")
    tldr.append(f"**样本规模**：{w['start']} ~ {w['end']}，共 {w['papers']:,} 篇 arXiv 论文，"
                f"其中 {w['with_venue']:,} 篇带录用信息。")

    overview = [f"| 方向 | {period} | 近30天 | 环比 | 主要会议 | 详情 |", "| --- | ---: | ---: | ---: | --- | --- |"]
    for d in dirs:
        v = content.get(d["id"], {})
        vs = "、".join(n for n, _ in d["venues"][:3]) or "—"
        overview.append(f"| **{d['name_cn']}**<br><sub>{d['name_en']}</sub> | {d['last90']:,} | "
                        f"{d['last30']:,} | {pct(d['growth'])} | {vs} | [打开](docs/{slug(d)}.md) |")

    daily_files = sorted((DOCS / "daily").glob("*.md"), reverse=True)
    daily_line = (f"最新简报：[{daily_files[0].stem}](docs/daily/{daily_files[0].name})" if daily_files else "—")

    md_text = f"""# AI 顶会顶刊方向雷达

<p align="center">
  <b>全量追踪 {len(content)} 个 AI 研究方向 · {cfg_venues} 个顶会顶刊 · 每日 10:00 自动更新</b><br>
  <sub>数据：arXiv 全量元数据 · 分类：可复现的规则化多标签 · 每篇论文可回溯到原文</sub><br>
  <sub>📊 <a href="https://hhxpoint.github.io/ai-venue-radar/">在线仪表盘</a>（可搜索 / 可筛选） · <a href="https://github.com/hhxpoint/ai-venue-radar/actions/workflows/daily.yml"><img src="https://github.com/hhxpoint/ai-venue-radar/actions/workflows/daily.yml/badge.svg" alt="daily update" valign="middle"></a></sub>
</p>

![各方向热度排行](assets/charts/01_direction_heat.svg)

## 本期结论

{chr(10).join('- ' + t for t in tldr)}

> 统计窗口 {w['start']} ~ {w['end']}（{w['days']} 天）。热度 = 被归入该方向为主标签的 arXiv 论文数。
> 完整方法与局限见 [docs/methodology.md](docs/methodology.md)。

## 方向总览

{chr(10).join(overview)}

## 趋势与结构

<table>
<tr>
<td width="50%"><img src="assets/charts/02_trend_top8.svg" alt="Top8 方向月度趋势"></td>
<td width="50%"><img src="assets/charts/03_month_heatmap.svg" alt="方向×月份分布"></td>
</tr>
<tr>
<td width="50%"><img src="assets/charts/04_growth.svg" alt="增速榜"></td>
<td width="50%"><img src="assets/charts/05_venue_matrix.svg" alt="会议×方向分布"></td>
</tr>
</table>

![每日提交量](assets/charts/06_daily.svg)

## 怎么用这个仓库

- **选题**：看 [方向详情页](docs/)，每个方向都有「为什么热 / 核心问题 / 顶会分布 / 开放问题」。
- **复现**：每个方向都有**基线表**（模型、出处、代码链接、复现要点）和**Benchmark 表**（任务、规模、指标、数据地址），足够直接开工。
- **避坑**：每个方向末尾的「算力与坑」写清了最常见的不可比来源。
- **跟进**：`docs/daily/` 每天生成一份新增论文简报，按方向聚合。

## 目录

| 路径 | 内容 |
| --- | --- |
| [`docs/directions/`](docs/directions/) | {len(content)} 个方向的深度档案（基线 / Bench / 复现路线 / 开放问题） |
| [`docs/venues.md`](docs/venues.md) | 顶会顶刊清单、覆盖年份与统计口径 |
| [`docs/methodology.md`](docs/methodology.md) | 数据源、分类规则、指标定义与已知偏差 |
| [`docs/daily/`](docs/daily/) | 每日新增论文简报 · {daily_line} |
| [`dashboard.html`](dashboard.html) | 交互式仪表盘（可搜索、可筛选） |
| [`data/processed/`](data/processed/) | 结构化聚合数据（agg.json / dimensions.json / daily_new.json），可直接二次分析 |

## 自动化

- **本地**：Qoder 每日 10:00 触发，抓取 arXiv 增量 → 分类 → 更新图表与报告 → 提交推送。
- **云端兜底**：GitHub Actions 每日 10:00（北京时间）独立运行同一流水线，即使电脑关机也会更新。
- 两条链路首次运行回填近 90 天，之后只做**增量抓取 + 幂等重算**；重复运行不会产生脏数据。

## 本地运行

```bash
pip install -r requirements.txt
python scripts/update.py --auto      # 增量更新（默认）
python scripts/update.py --backfill 90  # 回填最近 90 天
python scripts/charts.py             # 仅重绘图表
```

## 已知局限

- 分类基于关键词规则，标题信号强、摘要信号弱；跨方向论文会归到得分最高的一类。
- 「会议分布」来自 arXiv 的 comment/journal_ref 字段，只覆盖作者主动标注录用的论文（Workshop/Challenge 已剔除），是**下界估计**而非全量。
- arXiv 公告有 1–2 天延迟，最新一天的计数会偏低。

---

<sub>最后更新：{agg['generated_at']} · 由 [ai-venue-radar](https://github.com/{REPO}) 自动生成</sub>
"""
    write_text(ROOT / "README.md", md_text)
    log("  README.md")


# ------------------------------------------------------------------ 方向详情

def build_direction(agg, d, c):
    period = "近 90 天" if agg["window"]["days"] >= 85 else f"近 {agg['window']['days']} 天"
    venu = venue_table(d["venues"])
    months = [m for m in agg["months"] if agg["month_totals"].get(m, 0) > 0]
    trend = " · ".join(f"{m}:{d['monthly'].get(m,0)}" for m in months)

    bl = ["| 基线 | 出处 | 代码 | 复现要点 |", "| --- | --- | --- | --- |"]
    for b in c.get("baselines", []):
        code = f"[链接]({b['code']})" if b.get("code") else "—"
        bl.append(f"| **{md(b['name'])}** | {md(b['org'])} | {code} | {md(b['note'])} |")

    bm = ["| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |", "| --- | --- | --- | --- | --- | --- |"]
    for b in c.get("benchmarks", []):
        link = f"[链接]({b['link']})" if b.get("link") else "—"
        bm.append(f"| **{md(b['name'])}** | {md(b['task'])} | {md(b['scale'])} | {md(b['metric'])} | {link} | {md(b['note'])} |")

    rp = ["| 论文 | 会议 | 为什么重要 |", "| --- | --- | --- |"]
    for r in c.get("representatives", []):
        rp.append(f"| [{md(r['title'])}]({link_of(r)}) | {md(r['venue'])} | {md(r['why'])} |")

    repro = "\n".join(f"{i}. {s}" for i, s in enumerate(c.get("reproduction", []), 1))
    probs = "\n".join(f"- {s}" for s in c.get("open_problems", []))

    recent = ["| 日期 | 论文 | 会议 |", "| --- | --- | --- |"]
    for p in d["recent"][:12]:
        v = f"{p['venue']} {p['venue_year']}".strip() or "—"
        recent.append(f"| {p['date']} | [{md(p['title'])}]({p['link']}) | {md(v)} |")

    text = f"""# {c.get('name_cn', d['name_cn'])} · {c.get('name_en', d['name_en'])}

> {c.get('tagline','')}

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| {period}论文数 | **{d['last90']:,}** |
| 近 30 天 / 前 30 天 | {d['last30']:,} / {d['prev30']:,} |
| 环比 | **{pct(d['growth'])}** |
| 占全部论文 | {d['share']*100:.1f}% |
| 月度分布 | {trend} |

## 为什么现在热

{c.get('why_hot','')}

**核心问题**：{c.get('core_question','')}

## 顶会/顶刊分布（自动）

{venu}

> 统计口径：{period}、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

{chr(10).join(rp)}

## 可直接复现的基线

{chr(10).join(bl)}

## Benchmark 清单

{chr(10).join(bm)}

## 复现路线

{repro}

## 开放问题（选题候选）

{probs}

## 算力与常见坑

- **算力**：{c.get('compute','')}
- **坑**：{c.get('pitfalls','')}

## 最新论文（自动）

{chr(10).join(recent)}

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
"""
    write_text(DOCS / "directions" / f"{slug(d)}.md", text)


# ------------------------------------------------------------------ 会议页

def build_venues(agg, cfg):
    rows = ["| 缩写 | 全称 | 领域 | 等级 | DBLP 键 | 覆盖年份 |", "| --- | --- | --- | --- | --- | --- |"]
    years = cfg["years"]
    for v in cfg["conferences"]:
        rows.append(f"| **{v['name']}** | {v['full']} | {v['area']} | {v['rank']} | `{v['dblp']}` | {years[0]}–{years[-1]} |")
    jrows = ["| 缩写 | 全称 | 领域 | 等级 | DBLP 键 |", "| --- | --- | --- | --- | --- |"]
    for v in cfg["journals"]:
        jrows.append(f"| **{v['name']}** | {v['full']} | {v['area']} | {v['rank']} | `{v['dblp']}` |")

    vt = ["| 会议/期刊 | 近90天 arXiv 标注论文数 |", "| --- | ---: |"]
    for name, c in agg["venue_totals"]:
        vt.append(f"| {name} | {c:,} |")

    dblp_sec = ""
    dblp_path = PROC / "dblp_counts.json"
    if dblp_path.exists():
        dc = load_json(dblp_path)["counts"]
        cols = years
        d_rows = ["| 会议 | " + " | ".join(str(y) for y in cols) + " |",
                  "| --- | " + " | ".join("---:" for _ in cols) + " |"]
        for v in cfg["conferences"]:
            if v["name"] not in dc:
                continue
            cells = [f'{dc[v["name"]][str(y)]:,}' if dc[v["name"]].get(str(y)) is not None else "—" for y in cols]
            d_rows.append(f"| **{v['name']}** | " + " | ".join(cells) + " |")
        dblp_sec = ("## 各会议逐年论文规模（DBLP）\n\n" + "\n".join(d_rows) +
                    "\n\n> 主会 + 期刊卷合计数（DBLP `inproceedings`/`article` 条目数），含已排期但未召开的年份，\n"
                    "> 用于判断各会议的规模量级与投稿热度。由 `scripts/fetch_dblp.py` 拉取并缓存，按需刷新。\n")

    text = f"""# 顶会顶刊覆盖清单

收录 {len(cfg['conferences'])} 个会议 + {len(cfg['journals'])} 个期刊，均为 AI 各子领域公认的顶会顶刊（CCF-A 为主，含少量 CCF-B 与新兴 TMLR）。

## 会议

{chr(10).join(rows)}

## 期刊

{chr(10).join(jrows)}

## 当前统计到的会议论文量（arXiv 标注口径）

{chr(10).join(vt)}

> 说明：arXiv 的 `comment` / `journal_ref` 字段由作者填写，覆盖不全；Workshop / Challenge 论文已剔除。
> 会议规模（DBLP 口径）是可选补充：运行 `python scripts/fetch_dblp.py` 可刷新；DBLP 长期返回 202（排队）时
> 该表会缺失，属已知限制，不影响论文级分类（始终以 arXiv 全量为准）。

{dblp_sec}"""
    write_text(DOCS / "venues.md", text)


# ------------------------------------------------------------------ 方法论

def build_methodology(agg):
    w = agg["window"]
    text = f"""# 方法论

## 数据源

1. **arXiv API**（`export.arxiv.org/api/query`）：全量抓取 {', '.join(load_json(CONFIG/'venues.json')['arxiv_categories'])} 分类下的论文元数据（标题、摘要、分类、comment、journal_ref）。这是热度和趋势的主口径。
2. **DBLP**（可选，`dblp.org/db/conf/...`）：按会议-年份抓取完整论文列表，用于校验「会议论文总量」。DBLP 对高频请求长期返回 HTTP 202（排队页），`scripts/fetch_dblp.py` 虽带退避重试与缓存，某些网络环境下仍会全部失败；因此会议规模表是**可选补充**，失败不影响主流程，热度与分类始终以 arXiv 口径为准。

## 分类

- 20 个方向，每个方向有一组加权正则（`config/taxonomy.json`），标题命中权重 ×2。
- 论文取**得分最高**的方向为主标签；得分 ≥ 0.75×最高分且 ≥ 阈值的方向记为副标签。
- 未达到最低分（1.0）的论文归入 `others`，不参与方向统计。

**已知偏差**：规则分类偏向标题含术语的论文；跨领域论文会被强行归到单一主标签；新兴方向如果还没有稳定术语，会被低估。因此这里的热度是**相对比较**，不是绝对普查。

## 指标

| 指标 | 定义 |
| --- | --- |
| 近90天 | 以数据中最新日期为锚点回溯 90 天的论文数 |
| 环比 | (近30天 − 前30天) / 前30天；前30天样本 < 10 时不出值 |
| 会议分布 | 近 90 天论文中 comment/journal_ref 可解析出会议名的部分；Workshop / Challenge 论文不计入 |
| 每日提交 | 按 arXiv `published` 日期聚合 |

## 为什么用「最新数据日期」而不是系统当天

arXiv 公告有 1–2 天延迟，节假日与周末也会积压。以数据内最大日期为锚点可以避免窗口被空日期污染，保证不同时间运行的结果可比。

## 复现本仓库

```bash
pip install -r requirements.txt
python scripts/update.py --backfill 120   # 首次回填
python scripts/update.py --auto           # 日常增量
```

所有中间数据在 `data/processed/`；`papers.csv`（论文级明细，约 10MB）由流水线本地生成、不入库，可直接用 pandas 打开做二次分析。

## 本次数据

- 窗口：{w['start']} ~ {w['end']}（{w['days']} 天）
- 论文：{w['papers']:,} 篇，其中 {w['with_venue']:,} 篇带会议标注
- 生成时间：{agg['generated_at']}
"""
    write_text(DOCS / "methodology.md", text)


# ------------------------------------------------------------------ 每日简报

def build_daily(agg, content, date_str):
    dn = load_json(PROC / "daily_new.json")
    by = dn["by_direction"]
    total = dn["count"]
    parts = [f"""# 每日简报 · {date_str}

> 最新一批 arXiv 公告共 **{total}** 篇（日期 {dn['date']}）。按主标签方向聚合，每方向最多列 15 篇。

[← 返回总览](../../README.md)
"""]
    ranked = sorted(((k, v) for k, v in by.items() if k != "others"), key=lambda kv: -len(kv[1]))
    for did, papers in ranked:
        c = content.get(did)
        name = c["name_cn"] if c else did
        parts.append(f"## {name}（{len(papers)} 篇）\n")
        for p in papers:
            v = f" · {p['venue']} {p['venue_year']}" if p.get("venue") else ""
            parts.append(f"- [{md(p['title'])}]({p['link']}){v}")
        parts.append("")
    off = "others"
    if off in by:
        parts.append(f"## 其他（{len(by[off])} 篇）\n")
        for p in by[off]:
            parts.append(f"- [{md(p['title'])}]({p['link']})")
        parts.append("")
    write_text(DOCS / "daily" / f"{date_str}.md", "\n".join(parts))
    log(f"  每日简报 docs/daily/{date_str}.md")


def build_daily_index(content):
    files = sorted((DOCS / "daily").glob("*.md"), reverse=True)
    rows = ["| 日期 | 条目 |", "| --- | --- |"]
    for f in files:
        rows.append(f"| {f.stem} | [打开]({f.name}) |")
    write_text(DOCS / "daily" / "README.md", "# 每日简报索引\n\n" + "\n".join(rows) + "\n")


def main():
    agg = load_json(PROC / "agg.json")
    content = load_content()
    for old in (DOCS / "directions").glob("*.md"):
        old.unlink()
    build_readme(agg, content)
    for d in sorted(agg["directions"], key=lambda x: x["id"]):
        build_direction(agg, d, content.get(d["id"], {}))
    log(f"  {len(agg['directions'])} 个方向详情页")
    build_venues(agg, load_json(CONFIG / "venues.json"))
    build_methodology(agg)
    build_daily(agg, content, agg["window"]["end"])
    build_daily_index(content)
    log("报告生成完成")


if __name__ == "__main__":
    main()
