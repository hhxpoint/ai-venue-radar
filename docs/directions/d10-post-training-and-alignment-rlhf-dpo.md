# 后训练与对齐 · Post-training & Alignment

> 用偏好数据把预训练模型调成「好用、听话、少胡说」的助手。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **1,732** |
| 近 30 天 / 前 30 天 | 548 / 482 |
| 环比 | **+14%** |
| 占全部论文 | 7.1% |
| 月度分布 | 2026-09:274 · 2026-10:619 · 2026-11:486 · 2026-12:353 |

## 为什么现在热

DPO 及其变体（IPO/KTO/ORPO/SimPO）以极低成本取代部分 RLHF 流程，成为开源社区标配；GRPO 又把 RL 拉回舞台（推理任务）。研究焦点转向偏好数据质量、长度偏置、多目标对齐（有用性/无害性/诚实性）与可验证奖励。ACL/NeurIPS/ICLR 中该类论文持续高产。

**核心问题**：偏好信号如何转化为稳定的策略改进？在有限标注预算下，数据选择与算法哪个更关键？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 102 | 55.4% |
| AAAI | 38 | 20.7% |
| EMNLP | 17 | 9.2% |
| ICLR | 10 | 5.4% |
| WWW | 4 | 2.2% |
| ACM MM | 4 | 2.2% |
| CVPR | 3 | 1.6% |
| ACL | 2 | 1.1% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Training language models to follow instructions with human feedback (InstructGPT)](https://arxiv.org/abs/2203.02155) | NeurIPS 2022 | RLHF 工业范式 |
| [Direct Preference Optimization: Your Language Model is Secretly a Reward Model](https://arxiv.org/abs/2305.18290) | NeurIPS 2023 | DPO 奠基 |
| [SimPO: Simple Preference Optimization with a Reference-Free Reward](https://arxiv.org/abs/2405.14734) | NeurIPS 2024 | 免参考模型，工程友好 |
| [Tulu 3: Pushing Frontiers in Open Language Model Post-Training](https://arxiv.org/abs/2411.15124) | 2024 | 完整开源后训练配方 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **PPO (RLHF)** | NeurIPS 2017 / InstructGPT 2022 | [链接](https://github.com/huggingface/trl) | 经典但昂贵，作为上限对照 |
| **DPO** | NeurIPS 2023 (2305.18290) | [链接](https://github.com/eric-mitchell/direct-preference-optimization) | 当前最常用基线 |
| **SimPO / ORPO / KTO** | 2024 | [链接](https://github.com/princeton-nlp/SimPO) | 免参考模型/单阶段变体 |
| **GRPO (DeepSeekMath)** | 2024 (2402.03300) | [链接](https://github.com/deepseek-ai/DeepSeek-R1) | 可验证任务上的 RL 首选 |
| **Tulu 3 recipe** | 2024 (2411.15124) | [链接](https://github.com/allenai/open-instruct) | 完全开源的 SFT+DPO+RLVR 配方 |
| **Zephyr-7B** | 2023 | [链接](https://github.com/huggingface/alignment-handbook) | 小模型对齐的工程范例 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **AlpacaEval 2.0 (LC win rate)** | 指令跟随偏好 | 805 prompts | length-controlled win rate | [链接](https://tatsu-lab.github.io/alpaca_eval/) | LC 版本缓解长度偏置 |
| **Arena-Hard** | 困难指令 | 500 | win rate vs GPT-4 | [链接](https://github.com/lmarena/arena-hard-auto) | 与人类偏好相关性高 |
| **MT-Bench** | 多轮对话 | 80×2 轮 | 1-10 分 | [链接](https://arxiv.org/abs/2306.05685) | LLM judge，需固定 judge 模型 |
| **RewardBench** | 奖励模型评测 | — | accuracy | [链接](https://arxiv.org/abs/2403.13787) | 评测 RM 而非策略 |
| **IFEval** | 可验证指令遵循 | 541 | prompt/inst accuracy | [链接](https://arxiv.org/abs/2311.07911) | 规则判定，无 judge 偏置 |
| **TruthfulQA** | 真实性 | 817 | % truthful | [链接](https://arxiv.org/abs/2109.07958) | 防止对齐税导致过度回避 |

## 复现路线

1. 数据：用 UltraFeedback 或 HH-RLHF，统一 prompt 模板
2. 底座：Qwen2.5-7B 或 Llama-3.1-8B，LoRA 或全参（8×A100）
3. 跑 SFT → DPO 两阶段，固定 β、学习率、epoch，报告 AlpacaEval LC 与 IFEval
4. 对照 SimPO/ORPO，注意它们不需要 reference model
5. 检查长度偏置：统计输出 token 均值与 LC 前后差异
6. 用同一 judge 模型（如 GPT-4o-2024-11-20）评分，记录版本

## 开放问题（选题候选）

- 偏好数据的噪声与标注者一致性
- 长度偏置与「越长越好」的奖励黑客
- 多目标冲突（有用 vs 无害）
- 在线 vs 离线偏好优化的理论差距
- 小模型的「对齐税」与能力回退

## 算力与常见坑

- **算力**：7B LoRA DPO 需 1-2×40GB，数小时；全参需 8×A100。评测 API 成本可控。
- **坑**：AlpacaEval 的 LC win rate 与 judge 模型强相关；DPO 的 β 与学习率对结果影响巨大，务必报告完整超参。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-18 | [Conformal Preference Weighting for Label-Noise-Robust Direct Preference Optimization](https://arxiv.org/abs/2612.30959) | — |
| 2026-12-18 | [LCPO: Towards Addressing Reward Degeneration in Direct Preference Optimization](https://arxiv.org/abs/2612.30352) | — |
| 2026-12-18 | [KKT-DPO: Direct Preference Optimization with Optimality-Derived Per-Prompt $β$](https://arxiv.org/abs/2612.30260) | ICLR 2027 |
| 2026-12-18 | [A Unified Random-Utility View of Heterogeneity in Direct Preference Optimization](https://arxiv.org/abs/2612.30134) | — |
| 2026-12-18 | [Can Misalignment Spiral out of Control in AI Agent Teams?](https://arxiv.org/abs/2612.31309) | — |
| 2026-12-18 | [Multiple frozen encoders with language nuisance projection and supervised contrastive alignment for cross-lingual face-voice association](https://arxiv.org/abs/2612.31077) | — |
| 2026-12-18 | [OSFAL: Orthogonal Cross-Spectral Feature Alignment and Layer-Localized Cross-View Learning for Any-Scenario Person Re-Identification](https://arxiv.org/abs/2612.30227) | — |
| 2026-12-18 | [WEAVE: Warp Every Angle via 3D Geometry for Reference-Guided Image Completion](https://arxiv.org/abs/2612.31360) | ICLR 2027 |
| 2026-12-18 | [From Vague to Precise: Natural Language Policy Disambiguation via Schema-Grounded Exploration](https://arxiv.org/abs/2612.31243) | — |
| 2026-12-18 | [Testing the Platonic Representation Hypothesis with Life-Event Models](https://arxiv.org/abs/2612.30490) | ICLR 2027 |
| 2026-12-18 | [One Lesion, Many Views: Disentangled Vision-Language Pretraining for Multi-Dimensional Lesion Understanding](https://arxiv.org/abs/2612.30409) | — |
| 2026-12-18 | [The Evaluator Within: Uncovering Emergent Self-Evaluation in Embodied Models](https://arxiv.org/abs/2612.30320) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
