"""生成 SVG 图表（浅色主题、直接标注、低视觉噪音）。"""
from __future__ import annotations

import sys
from calendar import monthrange
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import MaxNLocator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ASSETS, PROC, load_json, log  # noqa: E402

INK = "#111827"
MUTED = "#6B7280"
GRID = "#E5E7EB"
GREEN = "#059669"
RED = "#DC2626"

FONT_CANDIDATES = [
    "C:/Windows/Fonts/msyh.ttc",
    "C:/Windows/Fonts/simhei.ttf",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJKsc-Regular.otf",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
]


def setup():
    fam = None
    for p in FONT_CANDIDATES:
        if Path(p).exists():
            try:
                font_manager.fontManager.addfont(p)
                fam = font_manager.FontProperties(fname=p).get_name()
                break
            except Exception:
                continue
    plt.rcParams.update({
        "font.sans-serif": [fam, "DejaVu Sans"] if fam else ["DejaVu Sans"],
        "font.family": "sans-serif",
        "axes.unicode_minus": False,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.edgecolor": GRID,
        "axes.labelcolor": MUTED,
        "text.color": INK,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "svg.fonttype": "path",
        "svg.hashsalt": "ai-venue-radar",
        "figure.dpi": 160,
    })


def _clean(ax, *, xgrid=False, ygrid=True):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(GRID)
    ax.spines["bottom"].set_color(GRID)
    ax.grid(axis="x" if xgrid else "y", color=GRID, linewidth=0.8, alpha=1.0)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=9)


def _title(fig, title, subtitle, y=0.975):
    fig.text(0.012, y, title, fontsize=15, fontweight="bold", color=INK, va="top")
    fig.text(0.012, y - 0.048, subtitle, fontsize=9.5, color=MUTED, va="top")


def save(fig, name):
    ASSETS.mkdir(parents=True, exist_ok=True)
    p = ASSETS / f"{name}.svg"
    fig.savefig(p, format="svg", bbox_inches="tight", pad_inches=0.28,
                metadata={"Date": None})
    plt.close(fig)
    log(f"  图表 {p.name}")


# ------------------------------------------------------------------ 01 热度排行

def chart_heat(agg):
    dirs = sorted(agg["directions"], key=lambda d: -d["last90"])
    n = len(dirs)
    fig, ax = plt.subplots(figsize=(11, 0.42 * n + 1.9))
    ys = np.arange(n)[::-1]
    vals = [d["last90"] for d in dirs]
    colors = [d["color"] for d in dirs]
    bars = ax.barh(ys, vals, color=colors, height=0.66, linewidth=0)
    for y, d in zip(ys, dirs):
        ax.text(d["last90"] + max(vals) * 0.012, y, f'{d["last90"]}',
                va="center", ha="left", fontsize=9.5, color=INK, fontweight="bold")
        ax.text(d["last90"] + max(vals) * 0.075, y, f'{d["share"]*100:.1f}%',
                va="center", ha="left", fontsize=8.5, color=MUTED)
    ax.set_yticks(ys)
    ax.set_yticklabels([f'{d["name_cn"]}' for d in dirs], fontsize=9.5)
    per = "近 90 天" if agg["window"]["days"] >= 85 else f"近 {agg['window']['days']} 天"
    ax.set_xlabel(f"{per} arXiv 论文数（按方向预测为主标签）", fontsize=9.5)
    ax.set_xlim(0, max(vals) * 1.16)
    ax.xaxis.set_major_locator(MaxNLocator(5))
    _clean(ax)
    w = agg["window"]
    _title(fig, "各方向热度排行", f'{w["start"]} ~ {w["end"]} · 共 {w["papers"]:,} 篇 · 数据源 arXiv 全量元数据')
    fig.subplots_adjust(top=0.90, left=0.26)
    save(fig, "01_direction_heat")


# ------------------------------------------------------------------ 02 月度趋势

def _months_with_data(agg):
    return [m for m in agg["months"] if agg["month_totals"].get(m, 0) > 0]


def _month_coverage(agg, months):
    """每个自然月在统计窗口内被覆盖的天数，用于把不完整月份折算成日均。"""
    from datetime import date
    s = date.fromisoformat(agg["window"]["start"])
    e = date.fromisoformat(agg["window"]["end"])
    cov = {}
    for m in months:
        y, mo = map(int, m.split("-"))
        a = max(date(y, mo, 1), s)
        b = min(date(y, mo, monthrange(y, mo)[1]), e)
        cov[m] = max(0, (b - a).days + 1)
    return cov


def chart_trend(agg):
    months = _months_with_data(agg)
    cov = _month_coverage(agg, months)
    top = sorted(agg["directions"], key=lambda d: -d["last90"])[:8]
    fig, ax = plt.subplots(figsize=(10.8, 5.4))
    x = np.arange(len(months))
    series = []
    for d in top:
        y = [d["monthly"].get(m, 0) / max(1, cov[m]) for m in months]
        ax.plot(x, y, color=d["color"], linewidth=2.2, marker="o", markersize=4, clip_on=False)
        series.append((y[-1], d["name_cn"], d["color"]))
    ax.set_xticks(x)
    ax.set_xticklabels([m[2:] for m in months], fontsize=9)
    ax.set_ylabel("日均论文数", fontsize=9.5)
    ax.set_xlim(-0.2, len(months) - 1 + 1.15)
    _clean(ax)

    # 末端标签防重叠：按数值排序后强制最小间距，画引线
    ax.autoscale_view()
    lo, hi = ax.get_ylim()
    gap = (hi - lo) * 0.052
    placed: list[float] = []
    for v, name, color in sorted(series, key=lambda t: t[0]):
        yv = float(v)
        while any(abs(yv - p) < gap for p in placed):
            yv += gap
        placed.append(yv)
        ax.plot([x[-1], x[-1] + 0.16], [v, yv], color=color, linewidth=0.8, alpha=0.55, clip_on=False)
        ax.text(x[-1] + 0.22, yv, name, va="center", fontsize=9, color=color,
                fontweight="bold", clip_on=False)

    _title(fig, "Top 8 方向的月度走势", "按当月覆盖天数折算为日均论文数，避免首末月不完整造成的假拐点")
    fig.subplots_adjust(top=0.88, right=0.72)
    save(fig, "02_trend_top8")


# ------------------------------------------------------------------ 03 方向×月份 热力

def chart_month_heat(agg):
    months = _months_with_data(agg)
    dirs = sorted(agg["directions"], key=lambda d: -d["last90"])[:14]
    m = np.array([[d["monthly"].get(mo, 0) for mo in months] for d in dirs], dtype=float)
    fig, ax = plt.subplots(figsize=(7.6, 0.40 * len(dirs) + 1.9))
    cmap = LinearSegmentedColormap.from_list("soft", ["#F8FAFC", "#BFDBFE", "#3B82F6", "#1E3A8A"])
    im = ax.imshow(m, aspect="auto", cmap=cmap)
    ax.set_xticks(np.arange(len(months)))
    ax.set_xticklabels([x[2:] for x in months], fontsize=9)
    ax.set_yticks(np.arange(len(dirs)))
    ax.set_yticklabels([d["name_cn"] for d in dirs], fontsize=9)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    vmax = m.max() if m.size else 1
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            v = int(m[i, j])
            ax.text(j, i, str(v), ha="center", va="center", fontsize=8,
                    color="white" if v > vmax * 0.62 else "#334155")
    cov = _month_coverage(agg, months)
    tip = "颜色越深表示论文越多"
    partial = [m for m in months if cov[m] < monthrange(int(m[:4]), int(m[5:]))[1]]
    if partial:
        tip += "；" + "、".join(f"{m} 仅含 {cov[m]} 天" for m in partial) + "，不可直接比较"
    _title(fig, "方向 × 月份 论文分布", tip, y=0.985)
    fig.subplots_adjust(top=0.91, left=0.30)
    save(fig, "03_month_heatmap")


# ------------------------------------------------------------------ 04 增速

def chart_growth(agg):
    dirs = [d for d in agg["directions"] if d["growth"] is not None and d["prev30"] >= 10]
    dirs.sort(key=lambda d: -d["growth"])
    if len(dirs) <= 12:
        pick = dirs
    else:
        pick = dirs[:6] + dirs[-6:]
    pick = sorted(pick, key=lambda d: d["growth"])
    fig, ax = plt.subplots(figsize=(10, 0.45 * len(pick) + 1.9))
    ys = np.arange(len(pick))
    vals = [d["growth"] * 100 for d in pick]
    cols = [GREEN if v >= 0 else RED for v in vals]
    ax.barh(ys, vals, color=cols, height=0.62, linewidth=0)
    ax.axvline(0, color="#9CA3AF", linewidth=1)
    for y, v, d in zip(ys, vals, pick):
        off = 1.2 if v >= 0 else -1.2
        ax.text(v + off, y, f'{v:+.0f}%', va="center",
                ha="left" if v >= 0 else "right", fontsize=9, fontweight="bold",
                color=GREEN if v >= 0 else RED)
    ax.set_yticks(ys)
    ax.set_yticklabels([d["name_cn"] for d in pick], fontsize=9.5)
    ax.set_xlabel("近 30 天 vs 前 30 天 论文数变化率", fontsize=9.5)
    lim = max(abs(v) for v in vals) * 1.35 if vals else 10
    ax.set_xlim(-lim, lim)
    _clean(ax, xgrid=True, ygrid=False)
    _title(fig, "月度增速榜（增长最快 / 回落最多）", "仅统计前 30 天样本 ≥ 10 篇的方向，避免小样本噪声")
    fig.subplots_adjust(top=0.89, left=0.26)
    save(fig, "04_growth")


# ------------------------------------------------------------------ 05 会议×方向

def chart_venue_matrix(agg):
    vm = agg["venue_matrix"]
    venues, dids, values = vm["venues"], vm["dirs"], vm["values"]
    if not venues or not dids:
        return
    # 过滤样本过少的会议，避免整行是 0/1
    venues = [v for v in venues if sum(values[v].get(d, 0) for d in dids) >= 3][:12]
    if not venues:
        return
    meta = {d["id"]: d for d in agg["directions"]}
    m = np.array([[values[v].get(d, 0) for d in dids] for v in venues], dtype=float)
    fig, ax = plt.subplots(figsize=(max(8, 0.72 * len(dids) + 3.2), 0.46 * len(venues) + 2.1))
    cmap = LinearSegmentedColormap.from_list("warm", ["#FFFBF5", "#FED7AA", "#F97316", "#9A3412"])
    from matplotlib.colors import LogNorm
    im = ax.imshow(np.where(m > 0, m, np.nan), aspect="auto", cmap=cmap,
                   norm=LogNorm(vmin=1, vmax=max(2, m.max())))
    ax.set_xticks(np.arange(len(dids)))
    ax.set_xticklabels([meta[d]["name_cn"] for d in dids], fontsize=8.5, rotation=38, ha="right")
    ax.set_yticks(np.arange(len(venues)))
    ax.set_yticklabels(venues, fontsize=9.5)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            v = int(m[i, j])
            if v:
                ax.text(j, i, str(v), ha="center", va="center", fontsize=8,
                        color="white" if v >= 8 else "#7C2D12")
    _title(fig, "顶会 × 方向 论文分布", "来自 arXiv 元数据中的录用信息（comment/journal_ref）；颜色为对数刻度")
    fig.subplots_adjust(top=0.88, left=0.13, bottom=0.28)
    save(fig, "05_venue_matrix")


# ------------------------------------------------------------------ 06 每日提交

def chart_daily(agg):
    items = list(agg["daily"].items())[-60:]
    xs = [i for i, _ in enumerate(items)]
    ys = [v for _, v in items]
    ma = []
    for i in range(len(ys)):
        lo = max(0, i - 6)
        ma.append(sum(ys[lo:i + 1]) / (i + 1 - lo))
    fig, ax = plt.subplots(figsize=(10.5, 4.2))
    ax.fill_between(xs, ys, color="#DBEAFE", alpha=0.9, linewidth=0)
    ax.plot(xs, ys, color="#3B82F6", linewidth=1.4, alpha=0.85)
    ax.plot(xs, ma, color="#1D4ED8", linewidth=2.6)
    ax.set_xticks([i for i in range(0, len(items), max(1, len(items) // 8))])
    ax.set_xticklabels([items[i][0][5:] for i in range(0, len(items), max(1, len(items) // 8))], fontsize=8.5)
    ax.set_ylabel("当日 arXiv 论文数", fontsize=9.5)
    _clean(ax)
    _title(fig, "每日提交量（近 60 天）", "细线为逐日，粗线为 7 日移动平均；周末与公告节奏会造成波动")
    fig.subplots_adjust(top=0.86)
    save(fig, "06_daily")


def main():
    setup()
    agg = load_json(PROC / "agg.json")
    chart_heat(agg)
    chart_trend(agg)
    chart_month_heat(agg)
    chart_growth(agg)
    chart_venue_matrix(agg)
    chart_daily(agg)


if __name__ == "__main__":
    main()
