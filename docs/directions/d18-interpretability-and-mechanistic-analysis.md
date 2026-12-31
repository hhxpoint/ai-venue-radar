# 可解释性与机制分析 · Interpretability & Mechanistic Analysis

> 打开黑箱：用电路、稀疏自编码器与干预实验解释模型内部在做什么。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **358** |
| 近 30 天 / 前 30 天 | 98 / 125 |
| 环比 | **-22%** |
| 占全部论文 | 1.6% |
| 月度分布 | 2026-10:135 · 2026-11:125 · 2026-12:98 |

## 为什么现在热

稀疏自编码器（SAE）让「特征」变得可枚举与可操控，Anthropic/OpenAI 均投入；可解释性从「注意力可视化」走向「因果干预 + 电路级解释」。同时它是安全（欺骗检测、拒绝方向）与对齐的工具，NeurIPS/ICLR 相关 workshop 与主会论文增长迅速。

**核心问题**：模型内部特征是否可被分解为稀疏、可解释、可因果验证的单元？如何规模化地验证解释的正确性？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 22 | 55.0% |
| AAAI | 7 | 17.5% |
| ICLR | 6 | 15.0% |
| EMNLP | 3 | 7.5% |
| SIGIR | 1 | 2.5% |
| WWW | 1 | 2.5% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Toy Models of Superposition](https://arxiv.org/abs/2209.10652) | 2022 | 叠加现象的理论基础 |
| [Towards Monosemanticity: Decomposing Language Models With Dictionary Learning](https://transformer-circuits.pub/2023/monosemantic-features) | Transformer Circuits 2023 | SAE 分解特征的开创 |
| [Sparse Autoencoders Find Highly Interpretable Features in Language Models](https://arxiv.org/abs/2309.08600) | ICLR 2024 | 可复现的 SAE 配方 |
| [Interpretability at Scale: Identifying Causal Mechanisms in Alpaca](https://arxiv.org/abs/2305.08809) | NeurIPS 2023 | 规模化因果分析 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **Logit Lens / Tuned Lens** | 2020 / 2023 | [链接](https://github.com/AlignmentResearch/tuned-lens) | 逐层解码，最轻量基线 |
| **Activation Patching** | 2020-2022 | [链接](https://github.com/neelnanda-io/TransformerLens) | 因果干预标准工具 |
| **Sparse Autoencoder (Cunningham)** | 2023 (2309.08600) | [链接](https://github.com/saprmarks/dictionary_learning) | SAE 开源实现 |
| **TransformerLens** | Neel Nanda | [链接](https://github.com/neelnanda-io/TransformerLens) | 机制可解释性的实验框架 |
| **Gemma Scope** | DeepMind 2024 | [链接](https://huggingface.co/google/gemma-scope) | 预训练好的 SAE 套件 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **Indirect Object Identification (IOI)** | 电路分析 | — | logit diff / 电路完整度 | [链接](https://arxiv.org/abs/2211.00593) | 机制可解释性经典任务 |
| **SAEBench** | SAE 质量评测 | 8 指标 | 多指标 | [链接](https://www.neuronpedia.org/sae-bench/info) | SAE 的标准擂台 |
| **RAVEL** | 属性 disentanglement | — | disentanglement / causality | [链接](https://github.com/explanare/ravel) | 特征分离度 |
| **MMLU / 事实探针** | 知识定位 | — | probe accuracy | — | 表征可解码性 |
| **TruthfulQA + 探针** | 真实性内部信号 | — | AUROC | [链接](https://arxiv.org/abs/2109.07958) | 用于欺骗检测 |

## 复现路线

1. TransformerLens 加载 GPT-2 small / Pythia-160M，复现 induction head
2. IOI 任务：跑 activation patching，画出各层各头的重要性热力图
3. SAE：在 Pythia-160M 的残差流上训 SAE（字典宽度 8-32x），用 SAEBench 子集评估
4. 特征操控：找到「拒绝方向」或「情感方向」，做 steering 并测行为变化
5. 因果验证：必须做干预实验，而不是只看相关性
6. 报告随机种子与 SAE 超参（L1 系数、学习率）

## 开放问题（选题候选）

- SAE 特征的真实性与完备性
- 跨模型、跨层的特征可比性
- 从特征到行为的因果链路
- 规模化到 70B+ 模型的成本
- 解释的可用性：能否指导安全与调试

## 算力与常见坑

- **算力**：GPT-2/Pythia 单卡 24GB 足够；70B 的 SAE 训练需多卡数周。
- **坑**：SAE 结果对 L1 系数与字典宽度极敏感；很多「可解释」结论缺乏因果验证，复现时应强制做干预实验。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-30 | [Query Expansion with Knowledge Graphs via Activation Steering in Dense Retrievers](https://arxiv.org/abs/2612.47634) | SIGIR 2027 |
| 2026-12-29 | [Does Difficulty Survive Rewording? Formulation Sensitivity of LLM Difficulty Representations](https://arxiv.org/abs/2612.46852) | — |
| 2026-12-29 | [From Training to Formulas: Rethinking Linear Probing](https://arxiv.org/abs/2612.46473) | — |
| 2026-12-28 | [Early Data Order Shifts Induction Attention Between Layers in Small Transformers](https://arxiv.org/abs/2612.45995) | — |
| 2026-12-26 | [Beyond Known-Class Prompts: Sparse Factor Objectness for Open-World Object Detection](https://arxiv.org/abs/2612.42671) | — |
| 2026-12-26 | [Do RWKV Models Pivot Through English? A Calibrated and Causal Study](https://arxiv.org/abs/2612.43057) | — |
| 2026-12-25 | [Sparse Autoencoders Reveal Temporally Stable Medical Semantics During Diffusion Recovery](https://arxiv.org/abs/2612.42127) | — |
| 2026-12-24 | [Dual-Contrastive Sparse Autoencoders Reveal Features of Musical Interpretation](https://arxiv.org/abs/2612.41246) | NeurIPS 2026 |
| 2026-12-24 | [Does Sparse Attention Fail the Heads That Copy?](https://arxiv.org/abs/2612.40731) | — |
| 2026-12-24 | [Beyond Full Rank: Jacobian Volume Inversion in Gaussianized JEPAs](https://arxiv.org/abs/2612.41268) | — |
| 2026-12-24 | [Mixture of Earths: A Layer-Selection Framework for Fusing Geospatial Foundation Models](https://arxiv.org/abs/2612.41252) | — |
| 2026-12-23 | [Recovering identifiable principal eigenvectors: sparsity, regularized autoencoders, and independent principal component analysis (part I: linear perspective)](https://arxiv.org/abs/2612.39595) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
