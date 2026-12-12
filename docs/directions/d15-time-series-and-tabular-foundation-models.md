# 时序与表格基础模型 · Time Series & Tabular Foundation Models

> 把「表格/序列预测」也变成零样本任务：预训练一个模型，直接推理新数据集。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **680** |
| 近 30 天 / 前 30 天 | 219 / 211 |
| 环比 | **+4%** |
| 占全部论文 | 2.9% |
| 月度分布 | 2026-09:140 · 2026-10:248 · 2026-11:202 · 2026-12:90 |

## 为什么现在热

Chronos、TimesFM、Moirai 证明时序可以走 LLM 式预训练路线；TabPFNv2 在中小表格上击败调参后的 GBDT，引发「表格基础模型」热潮。真实业务（金融、能源、零售、医疗）中表格/时序数据量远超图像文本，落地价值直接。ICML/NeurIPS/KDD 相关投稿激增。

**核心问题**：跨数据集的零样本迁移在什么规模下成立？表格的「语言」该如何 tokenize？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 28 | 51.9% |
| AAAI | 13 | 24.1% |
| KDD | 3 | 5.6% |
| EMNLP | 3 | 5.6% |
| TMLR | 2 | 3.7% |
| ICML | 1 | 1.9% |
| ACM MM | 1 | 1.9% |
| TPAMI | 1 | 1.9% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [A Time Series is Worth 64 Words: Long-term Forecasting with Transformers (PatchTST)](https://arxiv.org/abs/2211.14730) | ICLR 2023 | patch 化长期预测 |
| [TimesNet: Temporal 2D-Variation Modeling for General Time Series Analysis](https://arxiv.org/abs/2210.02186) | ICLR 2023 | 统一任务框架 + 强基线库 |
| [Chronos: Learning the Language of Time Series](https://arxiv.org/abs/2403.07815) | TMLR 2024 | 时序 LLM 化 |
| [Accurate predictions on small data with a tabular foundation model (TabPFNv2)](https://www.nature.com/articles/s41586-024-08328-6) | Nature 2025 | 表格基础模型里程碑 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **TimesNet** | ICLR 2023 (2210.02186) | [链接](https://github.com/thuml/Time-Series-Library) | 深度时序强基线，含统一实验框架 |
| **PatchTST** | ICLR 2023 (2211.14730) | [链接](https://github.com/yuqinie98/PatchTST) | patch 化，长期预测强基线 |
| **iTransformer** | ICLR 2024 (2310.06625) | [链接](https://github.com/thuml/iTransformer) | 变量维度注意力 |
| **Chronos-Bolt / TimesFM 2.0** | 2024-2025 | [链接](https://github.com/amazon-science/chronos-forecasting) | 零样本时序基础模型 |
| **Moirai** | ICML 2024 | [链接](https://github.com/SalesforceAIResearch/uni2ts) | 任意变量数统一模型 |
| **TabPFNv2** | Nature 2025 (2207.01848) | [链接](https://github.com/PriorLabs/TabPFN) | 表格基础模型，小数据上极强 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **ETTh1/h2/m1/m2** | 长期预测 | 电力变压器 | MSE/MAE | [链接](https://github.com/zhouhaoyi/ETDataset) | 被大量论文使用，注意是否泄漏 |
| **Weather / Electricity / Traffic** | 多变量预测 | — | MSE/MAE | [链接](https://github.com/thuml/Time-Series-Library) | 标准四件套 |
| **M4 / GIFT-Eval** | 多频率统一评测 | 100K 序列 | MASE / CRPS | [链接](https://github.com/SalesforceAIResearch/gift-eval) | GIFT-Eval 是新的零样本标准 |
| **UCR / UEA** | 时序分类 | 128 数据集 | accuracy | [链接](https://www.timeseriesclassification.com/) | 分类侧经典 |
| **TabArena / OpenML-CC18** | 表格分类 | 多数据集 | accuracy / AUC | [链接](https://tabarena.ai/) | 表格基础模型的统一擂台 |

## 复现路线

1. 装 Time-Series-Library，跑 PatchTST/iTransformer 在 ETTh1 的 96/192/336/720 预测长度
2. 关键：确认是否使用「drop-last」与标准化方式，不同实现差 5-15%
3. 零样本：用 Chronos-Bolt 在 GIFT-Eval 子集上直接推理，不训练
4. 表格：TabPFNv2 在 OpenML 小数据集（<10K 行）上与 XGBoost 调参后对比
5. 统计显著性：至少 3 seed，报告均值与标准差
6. 报告推理时间：基础模型推理可能远慢于 GBDT

## 开放问题（选题候选）

- 长期预测的误差累积
- 非平稳与分布漂移
- 高维表格的特征交互
- 基础模型在超大表格上的扩展性
- 评测协议不统一导致结论矛盾

## 算力与常见坑

- **算力**：全部可在单卡 24GB 完成；TabPFNv2 推理在 CPU 也可跑小数据。
- **坑**：ETT 系列被质疑存在「look-back 泄漏」，不同实现的预处理差异巨大；表格任务的划分方式（随机 vs 时间）决定结论。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-10 | [SAFE: Enhancing Time Series Anomaly Detection with Spectral-Anchor Guided Flow Matching](https://arxiv.org/abs/2612.16613) | — |
| 2026-12-10 | [Budgeted Memory Updates and Selective High-Resolution Refinement for Few-Shot Industrial Anomaly Detection](https://arxiv.org/abs/2612.16943) | — |
| 2026-12-10 | [SAFE-GAD: Camouflage-Aware Graph Anomaly Detection with Spatial-Spectral Representation Learning and Frequency-Gated Scoring](https://arxiv.org/abs/2612.16459) | — |
| 2026-12-10 | [GRAND: Reframing and Mitigating Domain Shift from a Role-and-Normality Perspective for Generalist Graph Anomaly Detection](https://arxiv.org/abs/2612.16458) | — |
| 2026-12-10 | [When Can Pseudo Anomalies Replace Real Ones? The AnomSwap Benchmark for Visual Anomaly Detection and Localization](https://arxiv.org/abs/2612.16332) | — |
| 2026-12-10 | [Reference Contamination in Time-Series Anomaly Detection: Lessons from a 28,700-Meter Water Utility Deployment](https://arxiv.org/abs/2612.16283) | AAAI |
| 2026-12-09 | [ManiDF: A Manifold Distortion Field for Irregular Multivariate Time Series Forecasting](https://arxiv.org/abs/2612.15218) | AAAI 2027 |
| 2026-12-09 | [HeteroMix: Dominance-Aware Time-Frequency Fusion for Heterogeneous Multivariate Time Series Forecasting](https://arxiv.org/abs/2612.14203) | — |
| 2026-12-09 | [Non-Stationary Multi-Armed Bandit Algorithms with Time Series Foundation Models](https://arxiv.org/abs/2612.14283) | — |
| 2026-12-09 | [Does machine learning on Raman spectra still need preprocessing? A benchmark from chemometrics to tabular foundation models](https://arxiv.org/abs/2612.15816) | — |
| 2026-12-09 | [DNOF: Diverse Neural Oblique Forest for High Dimensional, Low Sample Size Tabular Learning](https://arxiv.org/abs/2612.14618) | AAAI 2027 |
| 2026-12-09 | [TIPBO: TabPFN-Informed Priors for High-Dimensional Bayesian Optimization](https://arxiv.org/abs/2612.14220) | AAAI 2027 |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
