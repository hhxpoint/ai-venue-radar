# 推荐与信息检索 · Recommendation & Retrieval

> 从协同过滤到生成式推荐：LLM 语义与用户行为的融合。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **401** |
| 近 30 天 / 前 30 天 | 122 / 147 |
| 环比 | **-17%** |
| 占全部论文 | 1.7% |
| 月度分布 | 2026-09:86 · 2026-10:139 · 2026-11:136 · 2026-12:40 |

## 为什么现在热

生成式推荐（TIGER、HSTU、LLM2Rec）把推荐重构成序列生成任务，工业界（Meta HSTU、快手 OneRec）已验证可替代传统召回-排序链路；LLM 作为特征增强与冷启动方案广泛落地。SIGIR/KDD/WWW/RecSys 中「LLM+推荐」占比快速上升。

**核心问题**：语义 ID 与行为序列如何统一？生成式推荐如何满足工业级延迟与多样性约束？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| CIKM | 14 | 31.8% |
| RecSys | 9 | 20.5% |
| NeurIPS | 7 | 15.9% |
| AAAI | 4 | 9.1% |
| EMNLP | 3 | 6.8% |
| KDD | 2 | 4.5% |
| SIGIR | 2 | 4.5% |
| TMLR | 1 | 2.3% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Self-Attentive Sequential Recommendation (SASRec)](https://arxiv.org/abs/1808.09781) | ICDM 2018 | 序列推荐奠基 |
| [LightGCN: Simplifying and Powering Graph Convolution Network for Recommendation](https://arxiv.org/abs/2002.02126) | SIGIR 2020 | 图推荐极简强基线 |
| [Recommender Systems with Generative Retrieval (TIGER)](https://arxiv.org/abs/2305.05065) | NeurIPS 2023 | 语义 ID 生成式检索 |
| [Actions Speak Louder than Words: Trillion-Parameter Sequential Transducers (HSTU)](https://arxiv.org/abs/2402.17152) | ICML 2024 | 工业级生成式推荐 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **SASRec / BERT4Rec** | 2018-2019 | [链接](https://github.com/pmixer/SASRec.pytorch) | 序列推荐基础基线 |
| **LightGCN** | SIGIR 2020 (2002.02126) | [链接](https://github.com/gusye1234/LightGCN-PyTorch) | 图协同过滤基线 |
| **DIN / DLRM** | 2018 / 2019 | [链接](https://github.com/facebookresearch/dlrm) | CTR 工业基线 |
| **TIGER** | NeurIPS 2023 (2305.05065) | [链接](https://github.com/EdoardoBotta/RQ-VAE-Recommender) | 生成式检索推荐起点 |
| **HSTU** | ICML 2024 (2402.17152) | — | Meta 的生成式推荐主干 |
| **LLM2Rec** | KDD 2024 | — | LLM 嵌入增强序列推荐 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **Amazon Reviews 2023 (Beauty/Toys/Sports)** | 序列推荐 | 百万级 | HR@10 / NDCG@10 | [链接](https://amazon-reviews-2023.github.io/) | 当前主流，注意 5-core 过滤 |
| **MovieLens-1M / 32M** | 协同过滤 | 1M/32M | HR / NDCG | [链接](https://grouplens.org/datasets/movielens/) | 经典对照 |
| **KuaiRec / Taobao** | 工业推荐 | — | Recall / NDCG | [链接](https://kuairand.com/) | 密集反馈 |
| **Criteo / Avazu** | CTR 预估 | 亿级 | AUC / LogLoss | [链接](https://www.kaggle.com/c/criteo-display-ad-challenge) | 传统 CTR 标准 |
| **MIND** | 新闻推荐 | — | AUC / MRR | [链接](https://msnews.github.io/) | 冷启动与时效性 |
| **BEIR (检索)** | 零样本检索 | 18 数据集 | nDCG@10 | [链接](https://arxiv.org/abs/2104.08663) | 检索侧标准 |

## 复现路线

1. 用 RecBole 或 SASRec 官方实现，跑 Amazon Beauty 的 leave-one-out 划分
2. 固定负采样策略（1:1 vs 全排序），两者结果差 10+ 点
3. 复现 SASRec → 加 LLM 语义向量 → 对比 HR@10/NDCG@10
4. 生成式：用 TIGER 的 RQ-VAE 语义 ID，在小数据集上跑通
5. CTR：DLRM on Criteo，报告 AUC 与训练吞吐
6. 必须报告参数量与推理延迟，工业约束下才可比

## 开放问题（选题候选）

- 语义 ID 的构造与冲突
- 长序列建模的效率
- 生成式推荐的多样性与可控性
- 冷启动与跨域迁移
- 评测与线上指标（CTR/时长）的脱节

## 算力与常见坑

- **算力**：SASRec/LightGCN 单卡即可；HSTU 级别需多卡；LLM 微调推荐需 8×A100。
- **坑**：负采样与划分协议不统一是最常见的「虚假提升」来源；Amazon 2023 数据集的 5-core 过滤版本很多，必须写明。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-10 | [Open-Ended Autonomous Model Research for Recommendation Systems](https://arxiv.org/abs/2612.16576) | — |
| 2026-12-10 | [AgeSafer: Aligning Interests and Age-appropriate Regulation in Child-oriented Trustworthy Recommendation Systems](https://arxiv.org/abs/2612.16555) | — |
| 2026-12-10 | [How to Train Your Recommender: Ensuring Long-term Fairness](https://arxiv.org/abs/2612.16045) | — |
| 2026-12-10 | [From Stable Semantics to Fine-grained Signals: Hierarchical Semantic Residual Learning for Scalable, Robust and Predictable Recommendation](https://arxiv.org/abs/2612.15929) | — |
| 2026-12-09 | [Geometric Signatures of Compounding Error in Sequential Recommendation](https://arxiv.org/abs/2612.14596) | — |
| 2026-12-09 | [Knack: Sample-Efficient On-the-Job Learning for Fixed-Option and Ranking Tasks](https://arxiv.org/abs/2612.14239) | — |
| 2026-12-08 | [When the Best Items Disappear First: Availability Bias in Recommender Systems](https://arxiv.org/abs/2612.13427) | — |
| 2026-12-08 | [EvoUSR: Self-Evolving Expert Teachers for Low-Resource User Simulation in Recommender Systems](https://arxiv.org/abs/2612.13269) | — |
| 2026-12-07 | [A Benchmark Suite for Online Learning of Non-Stationary User Preferences in Recommender Systems](https://arxiv.org/abs/2612.10421) | — |
| 2026-12-07 | [RecScale: Stack Less, Loop More for Parameter-Efficient Scaling in Sequential Recommendation](https://arxiv.org/abs/2612.12107) | — |
| 2026-12-07 | [DRAFT: Recursive Self-Improvement in Sequential Recommendation via Distribution-Aware Score Adjustment and Rademacher-Sampled Fidelity Testing](https://arxiv.org/abs/2612.11029) | — |
| 2026-12-07 | [Detection Is Not Protection: What Public Audits Certify After LLM Reranking](https://arxiv.org/abs/2612.11532) | AAAI |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
