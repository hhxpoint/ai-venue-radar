# 图学习与图基础模型 · Graph Learning & Graph Foundation Models

> 结构化关系数据的通用表示：从 GNN 到可迁移的图基础模型。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **596** |
| 近 30 天 / 前 30 天 | 183 / 191 |
| 环比 | **-4%** |
| 占全部论文 | 2.5% |
| 月度分布 | 2026-09:148 · 2026-10:206 · 2026-11:167 · 2026-12:75 |

## 为什么现在热

GNN 在分子、推荐、知识图谱上是标配，但泛化差；「图基础模型」（跨域预训练、文本属性图、图-LLM 融合）成为新热点。LLM 时代图的价值重估：知识图谱增强 RAG、图上的推理、分子/蛋白质图。KDD/WWW/NeurIPS 持续高产。

**核心问题**：图基础模型能否像 LLM 一样跨域迁移？文本属性图如何与语言模型对齐？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 34 | 56.7% |
| AAAI | 11 | 18.3% |
| CIKM | 4 | 6.7% |
| KDD | 3 | 5.0% |
| TPAMI | 2 | 3.3% |
| ICLR | 2 | 3.3% |
| TKDE | 1 | 1.7% |
| ICML | 1 | 1.7% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Open Graph Benchmark: Datasets for Machine Learning on Graphs](https://arxiv.org/abs/2005.00687) | NeurIPS 2020 | 图学习标准化评测 |
| [GraphGPS: Recipe for a General, Powerful, Scalable Graph Transformer](https://arxiv.org/abs/2205.12454) | NeurIPS 2022 | 图 Transformer 通用配方 |
| [Do Transformers Really Perform Bad for Graph Representation?](https://arxiv.org/abs/2106.05234) | NeurIPS 2021 | Graphormer |
| [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130) | 2024 | 图+LLM 的工程范式 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **GCN / GAT / GraphSAGE** | 2017-2018 | [链接](https://github.com/pyg-team/pytorch_geometric) | 必须复现的基础三件套 |
| **Graphormer / GraphGPS** | 2021-2022 | [链接](https://github.com/rampasek/GraphGPS) | Transformer 化图模型 |
| **OGB 官方基线** | NeurIPS 2020 (2005.00687) | [链接](https://ogb.stanford.edu/) | ogbn-arxiv 等标准 leaderboard |
| **UniGraph / OFA** | 2024-2025 | [链接](https://github.com/yushundong/UniGraph) | 图基础模型代表 |
| **GraphRAG (图+LLM)** | 2024 | [链接](https://github.com/microsoft/graphrag) | 知识图谱增强生成 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **OGB (ogbn-arxiv / ogbn-products / ogbl-ppa)** | 节点/链接预测 | 百万节点 | accuracy / Hits@100 | [链接](https://ogb.stanford.edu/) | 划分协议固定，可比性好 |
| **Long Range Graph Benchmark (LRGB)** | 长程依赖 | 5 数据集 | AP / MAE | [链接](https://arxiv.org/abs/2206.08164) | 揭示 MPNN 的表达局限 |
| **MoleculeNet / OGB-Mol** | 分子性质 | 多任务 | ROC-AUC / MAE | [链接](https://moleculenet.org/) | 与 AI4Science 交叉 |
| **WebQSP / CWQ** | 知识图谱问答 | — | Hits@1 / F1 | [链接](https://github.com/microsoft/KBQA) | KG+LLM 常用 |
| **TU Datasets** | 图分类 | 多数据集 | accuracy | [链接](https://chrsmrrs.github.io/datasets/) | 小图经典基准 |

## 复现路线

1. 用 PyG 装 OGB，跑 GCN on ogbn-arxiv（单卡 24GB 约 1 小时）
2. 复现 GraphGPS 或 Graphormer，注意位置编码与 batch 策略
3. 固定划分（OGB 官方 split），报告 10 次运行均值
4. 图基础模型：用 UniGraph 的预训练权重做少样本节点分类
5. KGQA：用 RoG 或 GraphRAG 在 WebQSP 上跑，报告 Hits@1
6. 分子任务注意 scaffold split 与 random split 的巨大差异

## 开放问题（选题候选）

- 跨域迁移与负迁移
- 文本属性图的统一表示
- 大规模图的采样与训练效率
- 图上的可解释推理
- 与 LLM 的深度融合（而非拼接）

## 算力与常见坑

- **算力**：ogbn-arxiv 单卡 24GB；ogbn-products 需 40GB+；图基础模型预训练需多卡。
- **坑**：划分协议是最大坑：random split 与 temporal/scaffold split 能差 10-20 个点；特征版本（OGB 有 v1/v2）也要确认。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-10 | [T-HetTransformer: Continuous-Time Dynamic Heterogeneous Graph Learning for Early Misinformation Identification](https://arxiv.org/abs/2612.17165) | — |
| 2026-12-10 | [The Role of Edge Geometry in Graph Neural Networks](https://arxiv.org/abs/2612.16705) | — |
| 2026-12-10 | [TGSA: Topology-Guided Semantic Adaptation for Zero-Shot Node Classification on Text-Attributed Graphs with LLMs](https://arxiv.org/abs/2612.16821) | — |
| 2026-12-10 | [Force-Field-Aligned Equivariant Path Complex Neural Networks for Learning Interatomic Potentials](https://arxiv.org/abs/2612.16752) | — |
| 2026-12-10 | [GraphECG: A Physically Grounded, Electrode-Based Representation for Electrocardiogram Learning](https://arxiv.org/abs/2612.16343) | — |
| 2026-12-09 | [Locating and Editing Factual Associations in Graph Transformers](https://arxiv.org/abs/2612.14774) | KDD 2027 |
| 2026-12-09 | [Message Passing GNN for Graph Based Wireless Communication Models](https://arxiv.org/abs/2612.14726) | — |
| 2026-12-09 | [Decomposition-Adaptive 2-FWL: Efficient Graph Representation Learning via Cut Vertices and Separation Pairs](https://arxiv.org/abs/2612.15180) | AAAI 2027 |
| 2026-12-09 | [A Systematic Evaluation of Fine-Tuning Strategies for Selected Graph Foundation Models in Molecular Property Prediction](https://arxiv.org/abs/2612.15846) | — |
| 2026-12-09 | [ChemWind-GNN: A Physics-Informed Graph Neural Network for Joint PM2.5 and O3 Forecasting](https://arxiv.org/abs/2612.15849) | — |
| 2026-12-09 | [Module Map-Assisted Double Metric Learning for Graph Construction in Graph Neural Network-Based Particle Tracking](https://arxiv.org/abs/2612.15804) | — |
| 2026-12-09 | [Graph Neural Networks versus Gated Recurrent Units Only for approximate bayesian MU-MIMO detectors](https://arxiv.org/abs/2612.14718) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
