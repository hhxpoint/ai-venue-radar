# 方法论

## 数据源

1. **arXiv API**（`export.arxiv.org/api/query`）：全量抓取 cs.LG, cs.CL, cs.CV, cs.AI, cs.RO, cs.IR, cs.MM, cs.GR, cs.SD, cs.NE, stat.ML 分类下的论文元数据（标题、摘要、分类、comment、journal_ref）。这是热度和趋势的主口径。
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

图表按 `requirements.txt` 锁定版本渲染，中文使用仓库内置的 Noto Sans SC 子集字体（`assets/fonts/`），仓库文本统一 LF 行尾；因此 Windows 本地与 Linux CI 两条链路生成的 SVG 字节一致，自动提交不会出现无意义的大 diff。

## 本次数据

- 窗口：2026-09-26 ~ 2026-12-24（90 天）
- 论文：52,912 篇，其中 3,910 篇带会议标注
- 生成时间：2026-12-26T10:14:32+08:00
