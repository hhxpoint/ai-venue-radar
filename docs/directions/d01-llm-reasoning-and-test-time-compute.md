# LLM 推理与测试时计算 · LLM Reasoning & Test-time Compute

> 把「推理算力」当成新的 scaling 轴：用更长的思维链、搜索与验证器换取正确率。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **1,190** |
| 近 30 天 / 前 30 天 | 348 / 439 |
| 环比 | **-21%** |
| 占全部论文 | 5.0% |
| 月度分布 | 2026-09:256 · 2026-10:461 · 2026-11:333 · 2026-12:140 |

## 为什么现在热

DeepSeek-R1 证明了「纯强化学习 + 可验证奖励」可以在没有人工标注思维链的情况下催生长程推理；o1/o3 系列则把 test-time compute 变成产品形态。结果是研究重心从「预训练更大」转向「推理时如何分配算力」：搜索策略（best-of-N、树搜索）、过程奖励模型（PRM）、可验证奖励（RLVR/GRPO）、以及蒸馏到 7B 级小模型。这个方向的顶会论文增长极快，且工程门槛相对可控，是最容易做出可复现改进的方向之一。

**核心问题**：在固定推理预算下，如何最优地分配采样、搜索与验证？过程监督与结果监督各自在什么数据规模下占优？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 60 | 57.7% |
| EMNLP | 23 | 22.1% |
| AAAI | 7 | 6.7% |
| ICLR | 5 | 4.8% |
| ACL | 2 | 1.9% |
| ICML | 2 | 1.9% |
| TMLR | 2 | 1.9% |
| IJCAI | 1 | 1.0% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) | arXiv 2025 | RLVR 范式的标志性工作，开源了蒸馏系列 |
| [Let's Verify Step by Step](https://arxiv.org/abs/2305.20050) | ICLR 2024 | 过程监督 vs 结果监督的系统对比，PRM800K 数据集来源 |
| [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903) | NeurIPS 2022 | 所有后续工作的起点 |
| [Self-Consistency Improves Chain of Thought Reasoning](https://arxiv.org/abs/2203.11171) | ICLR 2023 | maj@k 的基础方法，必做的对照 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **DeepSeek-R1-Distill-Qwen-7B** | DeepSeek 2025 | [链接](https://github.com/deepseek-ai/DeepSeek-R1) | 最小可复现的长 CoT 底座，单卡 24GB 可跑，AIME/MATH 上性价比最高的起点 |
| **Qwen2.5-Math-7B / 72B** | Qwen 2024 | [链接](https://github.com/QwenLM/Qwen2.5-Math) | 数学推理的标准底座，配 vLLM 输出可复现；72B 常用于强基线 |
| **QwQ-32B** | Qwen 2025 | [链接](https://huggingface.co/Qwen/QwQ-32B) | 开源 medium 规模推理模型，适合做 test-time scaling 的对照 |
| **o1-mini / GPT-4o** | OpenAI | — | 闭源强基线，报告 pass@1 时必须注明 API 版本与日期 |
| **PRM800K-style PRM** | OpenAI Let's Verify Step by Step (2305.20050) | [链接](https://github.com/openai/prm800k) | 过程奖励模型的经典实现，用于 best-of-N 重排 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **MATH-500** | 竞赛数学 | 500 题 | pass@1 / maj@k | [链接](https://github.com/hendrycks/math) | 最常用的快速对照集，注意与 MATH 全集区分 |
| **AIME 2024 / 2025** | 奥赛数学 | 30 题/年 | pass@1（多次采样平均） | — | 方差极大，必须跑多次取均值并报告标准差 |
| **GPQA-Diamond** | 研究生级科学问答 | 198 题 | accuracy | [链接](https://arxiv.org/abs/2311.12022) | 4 选 1，随机猜测上限 25% |
| **LiveCodeBench** | 无污染的竞赛编程 | 滚动更新 | pass@1 | [链接](https://livecodebench.github.io/) | 按发布时间切分，可避免训练集污染 |
| **Humanity's Last Exam (HLE)** | 跨学科专家题 | 2500+ 题 | accuracy | [链接](https://lastexam.ai/) | 当前 SOTA 仍很低，适合展示上限 |
| **ARC-AGI-1 / ARC-AGI-2** | 抽象推理 | 400+400 题 | accuracy（按每题 2 次尝试） | [链接](https://arcprize.org/) | 对 test-time compute 极度敏感 |

## 复现路线

1. 环境：Python 3.10 + vLLM 或 transformers，7B 模型需单卡 ≥24GB（bf16），32B 需 2×40GB 或 4bit 量化
2. 先在 MATH-500 上跑通基线：temperature=0.6, top_p=0.95, max_new_tokens=8192，报告 pass@1
3. 加入 self-consistency：k=8~64，比较 maj@k 曲线，画出「准确率-采样数」图
4. 接入 PRM 做 best-of-N 重排，对比同预算下 maj@k 与 best-of-N 的差异
5. 若做 RL：用 GRPO + 规则可验证奖励（答案匹配），8×A100 训练 7B 约 1-3 天
6. 严格记录答案抽取正则、stop token 与截断策略，否则数字不可比

## 开放问题（选题候选）

- 过程奖励模型在分布外题目上的泛化与奖励黑客（reward hacking）
- 推理长度与准确率的边际收益拐点在哪里
- 如何在非可验证领域（写作、开放问答）构造可靠的测试时奖励
- 蒸馏长 CoT 是否会损失探索能力
- 推理效率：同等准确率下把 token 成本降低 3-10 倍

## 算力与常见坑

- **算力**：评测：1×A100/H100 或 1×4090(4bit)。RL 训练：8×A100 80G × 1-3 天。
- **坑**：AIME 只有 30 题，单次结果噪声极大；不同论文的 max_new_tokens、采样温度、答案抽取规则差异会让 5-10 个点的对比失去意义。务必统一评测脚本（推荐 lm-eval-harness 或自建可复现 runner）。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-10 | [On-Policy Self Distillation As Automatisation: When and Why Thinking Collapses in Reasoning Models](https://arxiv.org/abs/2612.17319) | — |
| 2026-12-10 | [Let the Weak Judge: Annotation-Free Process Rewards for Multimodal E-commerce Relevance](https://arxiv.org/abs/2612.16666) | — |
| 2026-12-10 | [SoundingBoxes: What, When, and Where Sounds Occur in Videos](https://arxiv.org/abs/2612.17343) | — |
| 2026-12-10 | [PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent](https://arxiv.org/abs/2612.17172) | — |
| 2026-12-10 | [Consensus-Gated Lateral Prompting for Mathematical Discovery](https://arxiv.org/abs/2612.17067) | — |
| 2026-12-09 | [NETSTOP: Network-Aware Test-Time Scaling for LLM Reasoning at the Edge](https://arxiv.org/abs/2612.14117) | — |
| 2026-12-09 | [Reasoning About the wrong Request: Chain-of-Thought and Harm Recognition in Low-Resource African Languages](https://arxiv.org/abs/2612.15628) | — |
| 2026-12-09 | [Vectaix C1: Compact Bilingual Chemistry Reasoning, Calibrated Verification, and Budget-Optimal Multi-Model Fusion](https://arxiv.org/abs/2612.14710) | — |
| 2026-12-09 | [Diffusion Test-Time Scaling via Memory-Induced Sampling and Detail-Sensitive Reward](https://arxiv.org/abs/2612.14244) | AAAI 2027 |
| 2026-12-09 | [Double Take: Verifiable Perception Data and Multi-Turn GRPO for Visual Self-Reflection](https://arxiv.org/abs/2612.14444) | — |
| 2026-12-09 | [UNTRACE: Visual Analytics of Uncertainty Dynamics in LLM Reasoning Traces](https://arxiv.org/abs/2612.14917) | — |
| 2026-12-09 | [$A^2$-R1: Aesthetics Censorship Circumvention via Reinforcement Learning](https://arxiv.org/abs/2612.14375) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
