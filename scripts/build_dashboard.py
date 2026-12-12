"""生成自包含的交互式仪表盘 dashboard.html（数据内嵌，可离线打开）。"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROC, ROOT, load_json, log, write_text  # noqa: E402

TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI 顶会顶刊方向雷达 · 仪表盘</title>
<style>
  :root{
    --ink:#0f172a; --muted:#64748b; --line:#e2e8f0; --bg:#f8fafc;
    --card:#ffffff; --accent:#4f46e5; --green:#059669; --red:#dc2626;
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--ink);
    font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Microsoft YaHei","Noto Sans SC",sans-serif;
    -webkit-font-smoothing:antialiased}
  .wrap{max-width:1240px;margin:0 auto;padding:40px 24px 80px}
  header{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:28px}
  h1{margin:0 0 8px;font-size:30px;letter-spacing:-.02em}
  .sub{color:var(--muted);font-size:14px}
  .pill{display:inline-block;padding:4px 10px;border-radius:999px;background:#eef2ff;color:#4338ca;
    font-size:12px;font-weight:600;margin-right:8px}
  .kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:28px}
  .kpi{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 20px}
  .kpi .v{font-size:26px;font-weight:700;letter-spacing:-.02em}
  .kpi .l{color:var(--muted);font-size:12px;margin-top:4px}
  section{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 24px;margin-bottom:22px}
  h2{margin:0 0 16px;font-size:17px}
  .charts{display:grid;grid-template-columns:1fr 1fr;gap:20px}
  .charts img{width:100%;border:1px solid var(--line);border-radius:12px;background:#fff}
  .full{grid-column:1 / -1}
  .toolbar{display:flex;gap:12px;align-items:center;margin-bottom:14px;flex-wrap:wrap}
  input[type=search]{flex:1;min-width:220px;padding:10px 14px;border:1px solid var(--line);
    border-radius:10px;font-size:14px;outline:none}
  input[type=search]:focus{border-color:var(--accent);box-shadow:0 0 0 3px rgba(79,70,229,.12)}
  table{width:100%;border-collapse:collapse;font-size:14px}
  th{text-align:left;color:var(--muted);font-weight:600;font-size:12px;padding:8px 10px;
    border-bottom:1px solid var(--line);white-space:nowrap}
  td{padding:10px;border-bottom:1px solid #f1f5f9;vertical-align:top}
  tr.dir{cursor:pointer}
  tr.dir:hover{background:#f8fafc}
  .dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:8px}
  .num{font-variant-numeric:tabular-nums;text-align:right;white-space:nowrap}
  .up{color:var(--green);font-weight:600}
  .down{color:var(--red);font-weight:600}
  .neu{color:var(--muted)}
  .papers{display:none;background:#fcfcfd}
  .papers td{padding:6px 10px 6px 40px;font-size:13px;color:#334155}
  .papers a{color:#3730a3;text-decoration:none}
  .papers a:hover{text-decoration:underline}
  .tag{display:inline-block;padding:1px 8px;border-radius:6px;background:#eef2ff;color:#4338ca;
    font-size:11px;margin-left:8px;white-space:nowrap}
  .empty{color:var(--muted);padding:24px;text-align:center}
  footer{color:var(--muted);font-size:12px;text-align:center;margin-top:40px}
  @media(max-width:900px){.kpis{grid-template-columns:repeat(2,1fr)}.charts{grid-template-columns:1fr}}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>AI 顶会顶刊方向雷达</h1>
      <div class="sub">__WINDOW__ · 覆盖 __NDIR__ 个方向 · 每日 10:00 自动更新</div>
    </div>
    <div class="sub">生成于 __GENERATED__</div>
  </header>

  <div class="kpis">
    <div class="kpi"><div class="v">__PAPERS__</div><div class="l">arXiv 论文总数</div></div>
    <div class="kpi"><div class="v">__WITHVENUE__</div><div class="l">带会议录用标注</div></div>
    <div class="kpi"><div class="v">__NDIR__</div><div class="l">追踪方向</div></div>
    <div class="kpi"><div class="v">__LATEST__</div><div class="l">最新批次论文数</div></div>
  </div>

  <section>
    <h2>趋势与结构</h2>
    <div class="charts">
      <img class="full" src="assets/charts/01_direction_heat.svg" alt="方向热度">
      <img src="assets/charts/02_trend_top8.svg" alt="月度趋势">
      <img src="assets/charts/03_month_heatmap.svg" alt="方向×月份">
      <img src="assets/charts/04_growth.svg" alt="增速">
      <img src="assets/charts/05_venue_matrix.svg" alt="会议×方向">
      <img class="full" src="assets/charts/06_daily.svg" alt="每日提交">
    </div>
  </section>

  <section>
    <h2>方向明细 <span class="sub" style="font-weight:400">（点击行展开该方向最新论文）</span></h2>
    <div class="toolbar">
      <input id="q" type="search" placeholder="搜索方向 / 英文名 …">
      <span class="sub" id="count"></span>
    </div>
    <table>
      <thead><tr>
        <th>方向</th><th class="num">近90天</th><th class="num">占比</th>
        <th class="num">近30天</th><th class="num">环比</th><th>主要会议</th>
      </tr></thead>
      <tbody id="tbody"></tbody>
    </table>
  </section>

  <footer>
    数据：arXiv 全量元数据 + DBLP · 分类：规则化多标签 ·
    <a href="docs/methodology.md">方法论</a> ·
    <a href="README.md">README</a>
  </footer>
</div>

<script>
const DATA = __DATA__;
const fmt = n => n.toLocaleString('en-US');
const pct = g => g === null ? '—' : (g>0?'+':'') + Math.round(g*100) + '%';
const tbody = document.getElementById('tbody');
const q = document.getElementById('q');
const countEl = document.getElementById('count');

function dirRow(d){
  const g = d.growth === null ? '<span class="neu">—</span>'
    : d.growth >= 0 ? `<span class="up">${pct(d.growth)}</span>` : `<span class="down">${pct(d.growth)}</span>`;
  const venues = (d.venues||[]).slice(0,3).map(v=>v[0]).join(' · ') || '—';
  const main = document.createElement('tr');
  main.className = 'dir';
  main.innerHTML = `<td><span class="dot" style="background:${d.color}"></span><b>${d.name_cn}</b>
      <span class="sub" style="display:block;margin-left:17px">${d.name_en}</span></td>
    <td class="num"><b>${fmt(d.last90)}</b></td>
    <td class="num">${(d.share*100).toFixed(1)}%</td>
    <td class="num">${fmt(d.last30)}</td>
    <td class="num">${g}</td>
    <td class="sub">${venues}</td>`;
  const papers = document.createElement('tr');
  papers.className = 'papers';
  papers.innerHTML = `<td colspan="6"><table style="margin:4px 0">${(d.recent||[]).slice(0,8).map(p=>{
      const v = p.venue ? `<span class="tag">${p.venue} ${p.venue_year||''}</span>` : '';
      return `<tr><td style="border:0;padding:5px 0"><span class="sub">${p.date}</span>
        <a href="${p.link}" target="_blank" rel="noopener">${p.title}</a>${v}</td></tr>`;
    }).join('') || '<tr><td class="empty">暂无</td></tr>'}</table></td>`;
  main.addEventListener('click', ()=>{
    papers.style.display = papers.style.display === 'table-row' ? 'none' : 'table-row';
  });
  return [main, papers];
}

function render(filter=''){
  tbody.innerHTML = '';
  const f = filter.trim().toLowerCase();
  let n = 0;
  DATA.directions.forEach(d=>{
    if(f && !(d.name_cn+" "+d.name_en).toLowerCase().includes(f)) return;
    dirRow(d).forEach(el=>tbody.appendChild(el)); n++;
  });
  if(!n){ tbody.innerHTML = '<tr><td colspan="6" class="empty">没有匹配的方向</td></tr>'; }
  countEl.textContent = `显示 ${n} / ${DATA.directions.length} 个方向`;
}
q.addEventListener('input', e=>render(e.target.value));
render();
</script>
</body>
</html>
"""


def main():
    agg = load_json(PROC / "agg.json")
    dn = load_json(PROC / "daily_new.json")
    w = agg["window"]
    html = (TEMPLATE
            .replace("__DATA__", json.dumps({"directions": agg["directions"]}, ensure_ascii=False))
            .replace("__WINDOW__", f'{w["start"]} ~ {w["end"]}')
            .replace("__NDIR__", str(len(agg["directions"])))
            .replace("__GENERATED__", agg["generated_at"].replace("T", " "))
            .replace("__PAPERS__", f'{w["papers"]:,}')
            .replace("__WITHVENUE__", f'{w["with_venue"]:,}')
            .replace("__LATEST__", str(dn["count"])))
    write_text(ROOT / "dashboard.html", html)
    # GitHub Pages 从根目录托管时以 index.html 为入口
    write_text(ROOT / "index.html", html)
    log("  dashboard.html + index.html")


if __name__ == "__main__":
    main()
