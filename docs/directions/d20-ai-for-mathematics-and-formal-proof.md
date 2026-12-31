# AI for Math 与形式化证明 · AI for Mathematics & Formal Proof

> 让模型写可机器验证的证明：数学是推理能力的终极试金石。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **236** |
| 近 30 天 / 前 30 天 | 80 / 78 |
| 环比 | **+3%** |
| 占全部论文 | 1.0% |
| 月度分布 | 2026-10:78 · 2026-11:78 · 2026-12:80 |

## 为什么现在热

DeepSeek-Prover、Goedel-Prover 在 miniF2F 上把通过率推到 60%+；Lean 生态（Mathlib）提供可验证反馈，天然适合 RL；IMO 级题目成为新靶点。该方向同时是「可验证奖励」的最佳试验场，与推理方向强耦合。NeurIPS/ICLR 与数学期刊交叉。

**核心问题**：如何在高维、稀疏奖励的证明搜索中高效探索？自然语言数学与形式化数学如何互相增强？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 4 | 30.8% |
| AAAI | 3 | 23.1% |
| WWW | 1 | 7.7% |
| TMLR | 1 | 7.7% |
| ICLR | 1 | 7.7% |
| KDD | 1 | 7.7% |
| CIKM | 1 | 7.7% |
| EMNLP | 1 | 7.7% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [LeanDojo: Theorem Proving with Retrieval-Augmented Language Models](https://arxiv.org/abs/2306.15626) | NeurIPS 2023 | 开源可复现的形式化证明框架 |
| [DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via RL](https://arxiv.org/abs/2504.21801) | 2025 | 子目标分解 + RL |
| [MiniF2F: a Cross-System Benchmark for Formal Olympiad-Level Mathematics](https://arxiv.org/abs/2109.00187) | ICLR 2022 | 标准基准 |
| [Solving olympiad geometry without human demonstrations (AlphaGeometry)](https://www.nature.com/articles/s41586-023-06747-5) | Nature 2024 | 神经符号结合 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **LeanDojo ReProver** | NeurIPS 2023 (2306.15626) | [链接](https://github.com/lean-dojo/LeanDojo) | 检索增强的 tactic 预测基线 |
| **DeepSeek-Prover-V2** | 2025 | [链接](https://github.com/deepseek-ai/DeepSeek-Prover-V2) | 开源强基线 |
| **Goedel-Prover** | 2025 | [链接](https://github.com/Goedel-LM/Goedel-Prover) | 开源 SOTA 之一 |
| **GPT-f / COPRA** | 2020-2024 | — | 早期与交互式证明代表 |
| **AlphaProof** | DeepMind 2024 | — | IMO 银牌级，闭源 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **miniF2F** | 奥赛级形式化证明 | 488 | pass@k | [链接](https://arxiv.org/abs/2109.00187) | 最常用，注意 valid/test 划分 |
| **ProofNet** | 本科教材定理 | 371 | pass@1 | [链接](https://github.com/zhangir-azerbayev/ProofNet) | 更贴近教学 |
| **PutnamBench** | Putnam 竞赛 | 600+ | pass@k | [链接](https://github.com/trishullab/PutnamBench) | 极难 |
| **LeanWorkbook** | 大规模自动形式化 | 57K | pass rate | [链接](https://github.com/lean-dojo/LeanWorkbook) | 训练数据来源 |
| **Mathlib** | 库级证明 | 150K+ 定理 | 编译通过 | [链接](https://leanprover-community.github.io/) | 真实工程规模 |

## 复现路线

1. 装 Lean 4 + Mathlib（首次编译需 30-60 分钟，版本必须锁定）
2. 用 LeanDojo 跑 ReProver 在 miniF2F-test 的 244 题上，报告 pass@1 与搜索预算
3. 固定 tactic 搜索策略（best-first，节点预算 2K-8K）
4. 微调：用 LeanWorkbook 子集做 SFT，再上 RL（可验证奖励天然存在）
5. 对比：检索增强 vs 纯模型，量化检索的贡献
6. 记录 Lean/Mathlib 的 commit，跨论文不可比的头号原因

## 开放问题（选题候选）

- 稀疏奖励下的搜索效率
- 自然语言到形式化的自动翻译质量
- 长证明的规划与引理复用
- Mathlib 版本漂移导致复现困难
- 从竞赛题到研究级数学

## 算力与常见坑

- **算力**：Lean 编译 CPU 为主（内存 16-32GB）；7B 模型推理 1×24GB；RL 训练 8×A100。
- **坑**：Lean/Mathlib 版本是第一大坑，不同 commit 下同一证明可能不通过；miniF2F 的 pass@k 与搜索预算必须同时报告。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-29 | [SeamForge: Closing the Formal-to-Physical Seam via Automated Dimensional-Nullspace Obstruction Synthesis, Symmetry-Breaking Retraction, and Anti-Gaming Verification](https://arxiv.org/abs/2612.47360) | — |
| 2026-12-29 | [BanglaGram: A Large-Scale Machine-Checked Resource for Bengali Grammar in Lean 4](https://arxiv.org/abs/2612.46343) | — |
| 2026-12-29 | [Neural networks in contact geometry](https://arxiv.org/abs/2612.47119) | — |
| 2026-12-29 | [Russian and Brazilian draughts are solved](https://arxiv.org/abs/2612.47009) | — |
| 2026-12-28 | [An $H$-space structure on $S^7$ in homotopy type theory](https://arxiv.org/abs/2612.45268) | — |
| 2026-12-28 | [Directing an AI Agent to Verify Deployed C: A Case Study on GNU Gzip in Isabelle/HOL](https://arxiv.org/abs/2612.44904) | — |
| 2026-12-28 | [PsyLib: A Formalized Library of Verifiable Psychological Findings for Large Language Models](https://arxiv.org/abs/2612.44179) | WWW |
| 2026-12-27 | [Recursive Structure Discovery as an Inductive Bias for Symbolic Regression](https://arxiv.org/abs/2612.43955) | TMLR |
| 2026-12-25 | [Understanding the NP-Completeness of ReLU Neural Network Verification: Unified Reductions and Lean 4 Formalization](https://arxiv.org/abs/2612.42414) | — |
| 2026-12-25 | [The Speed--Accuracy--Diversity Trilemma in Diffusion Language Models](https://arxiv.org/abs/2612.41707) | — |
| 2026-12-24 | [An Exact Positivstellensatz Certificate, Equality Characterization, and Lean 4 Formal Proof of a Cyclic Inequality: A Case Study of Capability-Driven Upgrades to the DMVK Verification Kernel](https://arxiv.org/abs/2612.41536) | — |
| 2026-12-24 | [PC-LeanQR: Partially Collapsed Lean Gibbs Sampling for High-Dimensional Quantile Regression](https://arxiv.org/abs/2612.40790) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
