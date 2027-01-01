# AI for Science · AI for Science

> 把深度学习变成科学仪器：蛋白、材料、天气、PDE 的通用近似器。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **805** |
| 近 30 天 / 前 30 天 | 259 / 260 |
| 环比 | **-0%** |
| 占全部论文 | 3.5% |
| 月度分布 | 2026-10:281 · 2026-11:253 · 2026-12:271 |

## 为什么现在热

AlphaFold3 把结构预测扩展到复合物；ESM-3 做生成式蛋白设计；GraphCast/Pangu 在中期天气预报上超越传统数值模式；材料生成（GNoME、MatterGen）进入真实发现流程。交叉学科论文在 Nature/Science 与顶会同时爆发，算力与数据壁垒高但影响力大。

**核心问题**：如何在数据稀缺、物理约束强的科学问题上，构建可信且可泛化的模型？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 38 | 52.1% |
| AAAI | 15 | 20.5% |
| ICLR | 9 | 12.3% |
| ICML | 4 | 5.5% |
| KDD | 3 | 4.1% |
| CIKM | 1 | 1.4% |
| TMLR | 1 | 1.4% |
| IJCAI | 1 | 1.4% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Highly accurate protein structure prediction with AlphaFold](https://www.nature.com/articles/s41586-021-03819-2) | Nature 2021 | 领域转折点 |
| [Accurate structure prediction of biomolecular interactions with AlphaFold 3](https://www.nature.com/articles/s41586-024-07487-w) | Nature 2024 | 复合物与配体 |
| [Learning skillful medium-range global weather forecasting (GraphCast)](https://arxiv.org/abs/2212.12794) | Science 2023 | AI 天气里程碑 |
| [Simulating 500 million years of evolution with a language model (ESM-3)](https://www.science.org/doi/10.1126/science.ads0018) | Science 2025 | 生成式蛋白设计 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **AlphaFold3** | DeepMind 2024 | [链接](https://github.com/google-deepmind/alphafold3) | 结构预测上限（需申请权重） |
| **ESMFold / ESM-2** | Meta 2023 (2206.13517) | [链接](https://github.com/facebookresearch/esm) | 开源蛋白语言模型基线 |
| **GraphCast** | Science 2023 (2212.12794) | [链接](https://github.com/google-deepmind/graphcast) | 中期天气预报基线 |
| **Pangu-Weather** | Nature 2023 | — | 3D Earth-specific transformer |
| **MatterGen / GNoME** | 2023-2025 | [链接](https://github.com/microsoft/mattergen) | 材料生成 |
| **Neural Operator (FNO/DeepONet)** | 2020-2021 | [链接](https://github.com/neuraloperator/neuraloperator) | PDE 求解基线 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **CASP15 / CASP16** | 蛋白结构预测 | 盲测 | GDT_TS / lDDT | [链接](https://predictioncenter.org/) | 两年一次，金标准 |
| **ProteinGym** | 突变效应预测 | 2M+ 突变 | Spearman | [链接](https://proteingym.org/) | 零样本与监督分设 |
| **CAMEO** | 持续盲测 | 滚动 | lDDT | [链接](https://www.cameo3d.org/) | 每周更新 |
| **WeatherBench 2** | 天气预报 | 全球格点 | RMSE / ACC | [链接](https://sites.research.google/weatherbench/) | 与 IFS 对比 |
| **QM9 / MD17 / OC20** | 分子能量/力场 | 130K / — / 1M+ | MAE | [链接](https://figshare.com/articles/dataset/QM9_data_set/1057646) | 等变性方法的标配 |
| **PDEBench** | PDE 代理模型 | 多方程 | relative L2 | [链接](https://github.com/pdebench/PDEBench) | 统一评估 |

## 复现路线

1. 蛋白侧：用 ESMFold 跑 10 条序列，与 PDB 真值比 lDDT（单卡 24GB）
2. 突变效应：用 ESM-2 零样本打分跑 ProteinGym 子集，算 Spearman
3. 天气：GraphCast 推理需 40GB；用 WeatherBench2 的 ERA5 子集评估
4. 分子：用 SchNet/NequIP 跑 QM9，注意 train/val/test 划分与等变性设置
5. PDE：用 FNO 跑 Darcy Flow，报告 relative L2 与训练时间
6. 严格按时间切分数据，避免未来信息泄漏

## 开放问题（选题候选）

- 数据稀缺下的物理约束建模
- 分布外泛化（新蛋白家族、极端天气）
- 可解释性与科学发现的可验证性
- 实验闭环（主动学习 + 自动化实验）
- 算力与数据的学科壁垒

## 算力与常见坑

- **算力**：ESMFold 推理单卡 24GB；GraphCast 40GB；从头训练天气模型需 64+ TPU/GPU 数周。
- **坑**：蛋白质领域的时间切分（PDB 发布日期）是最大陷阱，随机切分会虚高 20+ 点；不同论文的 lDDT 计算工具版本也需统一。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-31 | [Pareto Optimization with Agents: A Comparison of Reward Representations in Two Materials Design Tasks](https://arxiv.org/abs/2612.50677) | — |
| 2026-12-31 | [HiQ-CEEN: High-order causality-enforced evolutional networks with quasi-Newton optimization for long-time integration of PDEs](https://arxiv.org/abs/2612.49831) | — |
| 2026-12-31 | [Operator Thermomechanical Dissipation: A Continuous-Time Thermodynamically Closed Constitutive Neural Operator with Tetrahedral Directional Memory](https://arxiv.org/abs/2612.49561) | — |
| 2026-12-31 | [CellExam: Evaluating Large Language Models Across Five Single-Cell Tasks](https://arxiv.org/abs/2612.49864) | — |
| 2026-12-31 | [Toward knowledge-informed dynamics inference: Incorporating lineage knowledge into single-cell dynamics modeling via coupled optimal transport](https://arxiv.org/abs/2612.49772) | — |
| 2026-12-30 | [Toxic Relationships: Probing Toxicity-Associated Representations in Protein Language Models](https://arxiv.org/abs/2612.48044) | — |
| 2026-12-30 | [General-purpose LLMs outperform protein foundation models in designing protein circular permutation](https://arxiv.org/abs/2612.48402) | — |
| 2026-12-30 | [Loocas: a skillful small looped neural network for global weather forecasting](https://arxiv.org/abs/2612.49145) | — |
| 2026-12-30 | [An AI Emulator of State-of-the-Art Climate Models with Increased Agilities](https://arxiv.org/abs/2612.48496) | — |
| 2026-12-30 | [FrontierScholar: Mapping Scientific Progress to Navigate Research Frontiers](https://arxiv.org/abs/2612.48820) | — |
| 2026-12-30 | [Self-evolving AI agents acquire and transfer experimental know-how](https://arxiv.org/abs/2612.48797) | — |
| 2026-12-30 | [A generative language-model route from compositions to DFT-tested magnetic candidates in the Ce-Co-Fe-Cu system](https://arxiv.org/abs/2612.48995) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
