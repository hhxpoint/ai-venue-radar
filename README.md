# AI 顶会顶刊方向雷达

<p align="center">
  <b>全量追踪 20 个 AI 研究方向 · 24 个顶会顶刊 · 每日 10:00 自动更新</b><br>
  <sub>数据：arXiv 全量元数据 · 分类：可复现的规则化多标签 · 每篇论文可回溯到原文</sub><br>
  <sub>📊 <a href="https://hhxpoint.github.io/ai-venue-radar/">在线仪表盘</a>（可搜索 / 可筛选） · <a href="https://github.com/hhxpoint/ai-venue-radar/actions/workflows/daily.yml"><img src="https://github.com/hhxpoint/ai-venue-radar/actions/workflows/daily.yml/badge.svg" alt="daily update" valign="middle"></a></sub>
</p>

![各方向热度排行](assets/charts/01_direction_heat.svg)

## 本期结论

- **最热三方向**：LLM 智能体与工具调用（3,786 篇）、世界模型与具身智能（3,053 篇）、多模态大模型（2,502 篇）。
- **增速最快**：视频生成与理解（+73%）、世界模型与具身智能（+51%）、多模态大模型（+45%）。
- **顶会聚集**：NeurIPS（914）、AAAI（236）、EMNLP（205）、ICLR（61）、ACM MM（50）。
- **样本规模**：2026-09-12 ~ 2026-12-10，共 51,153 篇 arXiv 论文，其中 3,360 篇带录用信息。

> 统计窗口 2026-09-12 ~ 2026-12-10（90 天）。热度 = 被归入该方向为主标签的 arXiv 论文数。
> 完整方法与局限见 [docs/methodology.md](docs/methodology.md)。

## 方向总览

| 方向 | 近90天 | 近30天 | 环比 | 主要会议 | 详情 |
| --- | ---: | ---: | ---: | --- | --- |
| **LLM 智能体与工具调用**<br><sub>LLM Agents & Tool Use</sub> | 3,786 | 1,155 | -12% | NeurIPS、EMNLP、AAAI | [打开](docs/d02-llm-agents-and-tool-use.md) |
| **世界模型与具身智能**<br><sub>World Models, Embodied AI & VLA</sub> | 3,053 | 1,216 | +51% | NeurIPS、AAAI、WWW | [打开](docs/d08-world-models-embodied-ai-and-vla.md) |
| **多模态大模型**<br><sub>Multimodal LLM / VLM</sub> | 2,502 | 1,025 | +45% | NeurIPS、EMNLP、AAAI | [打开](docs/d04-multimodal-llm-vlm.md) |
| **扩散与流匹配生成**<br><sub>Diffusion & Flow Matching</sub> | 1,821 | 653 | +19% | NeurIPS、AAAI、ICLR | [打开](docs/d06-diffusion-and-flow-matching.md) |
| **后训练与对齐**<br><sub>Post-training & Alignment (RLHF/DPO)</sub> | 1,701 | 512 | -7% | NeurIPS、AAAI、EMNLP | [打开](docs/d10-post-training-and-alignment-rlhf-dpo.md) |
| **高效推理与系统**<br><sub>Efficient LLM Inference & Systems</sub> | 1,425 | 456 | -2% | NeurIPS、EMNLP、AAAI | [打开](docs/d09-efficient-llm-inference-and-systems.md) |
| **LLM 推理与测试时计算**<br><sub>LLM Reasoning & Test-time Compute</sub> | 1,190 | 348 | -21% | NeurIPS、EMNLP、AAAI | [打开](docs/d01-llm-reasoning-and-test-time-compute.md) |
| **3D 视觉与 3DGS/NeRF**<br><sub>3D Vision, NeRF & Gaussian Splatting</sub> | 1,005 | 399 | +42% | NeurIPS、AAAI、SIGGRAPH | [打开](docs/d07-3d-vision-nerf-and-gaussian-splatting.md) |
| **视频生成与理解**<br><sub>Video Generation & Understanding</sub> | 936 | 420 | +73% | NeurIPS、AAAI、ACM MM | [打开](docs/d05-video-generation-and-understanding.md) |
| **检索增强与长上下文**<br><sub>RAG & Long-Context Memory</sub> | 888 | 261 | -12% | NeurIPS、EMNLP、AAAI | [打开](docs/d03-rag-and-long-context-memory.md) |
| **AI for Science**<br><sub>AI for Science</sub> | 844 | 245 | -15% | NeurIPS、AAAI、ICML | [打开](docs/d14-ai-for-science.md) |
| **语音与音频大模型**<br><sub>Speech & Audio LLMs</sub> | 785 | 198 | -17% | NeurIPS、EMNLP、AAAI | [打开](docs/d16-speech-and-audio-llms.md) |
| **隐私、遗忘与联邦学习**<br><sub>Privacy, Unlearning & Federated Learning</sub> | 732 | 218 | -16% | NeurIPS、AAAI、ICML | [打开](docs/d19-privacy-unlearning-and-federated-learning.md) |
| **时序与表格基础模型**<br><sub>Time Series & Tabular Foundation Models</sub> | 680 | 219 | +4% | NeurIPS、AAAI、KDD | [打开](docs/d15-time-series-and-tabular-foundation-models.md) |
| **图学习与图基础模型**<br><sub>Graph Learning & Graph Foundation Models</sub> | 596 | 183 | -4% | NeurIPS、AAAI、CIKM | [打开](docs/d13-graph-learning-and-graph-foundation-models.md) |
| **安全、越狱与护栏**<br><sub>LLM Safety, Jailbreak & Guardrails</sub> | 559 | 184 | +4% | NeurIPS、EMNLP、ICML | [打开](docs/d11-llm-safety-jailbreak-and-guardrails.md) |
| **推荐与信息检索**<br><sub>Recommendation & Retrieval</sub> | 401 | 122 | -17% | CIKM、RecSys、NeurIPS | [打开](docs/d17-recommendation-and-retrieval.md) |
| **可解释性与机制分析**<br><sub>Interpretability & Mechanistic Analysis</sub> | 380 | 117 | -14% | NeurIPS、AAAI、EMNLP | [打开](docs/d18-interpretability-and-mechanistic-analysis.md) |
| **代码大模型与 SWE 智能体**<br><sub>Code LLM & Software Engineering Agents</sub> | 275 | 78 | -18% | NeurIPS、EMNLP、AAAI | [打开](docs/d12-code-llm-and-software-engineering-agents.md) |
| **AI for Math 与形式化证明**<br><sub>AI for Mathematics & Formal Proof</sub> | 219 | 83 | -1% | NeurIPS、AAAI、EMNLP | [打开](docs/d20-ai-for-mathematics-and-formal-proof.md) |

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
| [`docs/directions/`](docs/directions/) | 20 个方向的深度档案（基线 / Bench / 复现路线 / 开放问题） |
| [`docs/venues.md`](docs/venues.md) | 顶会顶刊清单、覆盖年份与统计口径 |
| [`docs/methodology.md`](docs/methodology.md) | 数据源、分类规则、指标定义与已知偏差 |
| [`docs/daily/`](docs/daily/) | 每日新增论文简报 · 最新简报：[README](docs/daily/README.md) |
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

<sub>最后更新：2026-12-13T02:51:22+08:00 · 由 [ai-venue-radar](https://github.com/hhxpoint/ai-venue-radar) 自动生成</sub>
