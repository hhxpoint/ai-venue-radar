# 高效推理与系统 · Efficient LLM Inference & Systems

> 把大模型跑得又快又省：KV cache、量化、投机解码与 MoE 的工程博弈。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **1,455** |
| 近 30 天 / 前 30 天 | 497 / 406 |
| 环比 | **+22%** |
| 占全部论文 | 6.0% |
| 月度分布 | 2026-09:238 · 2026-10:506 · 2026-11:435 · 2026-12:276 |

## 为什么现在热

推理成本成为 LLM 落地的第一约束；长上下文让 KV cache 成为显存瓶颈；MoE 以更低激活成本换取容量，DeepSeek-V3 验证了其工程可行性。系统侧（vLLM/SGLang）与算法侧（投机解码、稀疏注意力）交叉，MLSys/NeurIPS/OSDI 均有大量工作。

**核心问题**：在给定显存与延迟 SLA 下，如何最大化吞吐？量化/稀疏/投机带来的质量损失如何界定？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 41 | 47.7% |
| AAAI | 16 | 18.6% |
| EMNLP | 12 | 14.0% |
| ICLR | 7 | 8.1% |
| KDD | 2 | 2.3% |
| ICML | 2 | 2.3% |
| ACL | 2 | 2.3% |
| WWW | 2 | 2.3% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Efficient Memory Management for Large Language Model Serving with PagedAttention (vLLM)](https://arxiv.org/abs/2309.06180) | SOSP 2023 | 分页 KV cache，服务范式 |
| [FlashAttention-2: Faster Attention with Better Parallelism](https://arxiv.org/abs/2307.08691) | ICLR 2024 | IO 感知注意力内核 |
| [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192) | ICML 2023 | 投机解码理论 |
| [AWQ: Activation-aware Weight Quantization](https://arxiv.org/abs/2306.00978) | MLSys 2024 | 4bit 量化工业标准之一 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **vLLM (PagedAttention)** | SOSP 2023 (2309.06180) | [链接](https://github.com/vllm-project/vllm) | 事实标准服务引擎，吞吐基线 |
| **SGLang (RadixAttention)** | NeurIPS 2024 (2312.07104) | [链接](https://github.com/sgl-project/sglang) | 前缀复用，结构化输出快 |
| **GPTQ / AWQ** | ICLR 2023 / MLSys 2024 | [链接](https://github.com/casper-hansen/AutoAWQ) | 4bit 权重量化，主流压缩基线 |
| **FlashAttention-2/3** | 2023-2024 (2307.08691) | [链接](https://github.com/Dao-AILab/flash-attention) | 注意力内核基线 |
| **Medusa / EAGLE-2** | 2024 | [链接](https://github.com/SafeAILab/EAGLE) | 投机解码主流实现 |
| **DeepSeek-V3 (MoE)** | 2024 (2412.19437) | [链接](https://github.com/deepseek-ai/DeepSeek-V3) | 671B 总参/37B 激活，MoE 工程范例 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **lm-evaluation-harness (MMLU/GSM8K/HellaSwag)** | 质量保持 | 标准子集 | accuracy | [链接](https://github.com/EleutherAI/lm-evaluation-harness) | 量化后必须回归质量 |
| **吞吐/延迟基准 (tokens/s, TTFT, TPOT)** | 系统性能 | 自定义 | tokens/s, ms | — | 必须固定 batch、输入/输出长度分布 |
| **LongBench / RULER** | 长上下文 | — | accuracy | [链接](https://arxiv.org/abs/2404.06654) | 长上下文效率的关键回归 |
| **MT-Bench** | 对话质量 | 80 题 | GPT-4 打分 | [链接](https://arxiv.org/abs/2306.05685) | 量化对小模型伤害更大 |

## 复现路线

1. 固定硬件（如单张 A100 80G）与模型（Llama-3.1-8B / Qwen2.5-7B）
2. 用 vLLM 压测：并发 1/8/32，输入 512/2K/8K，输出 256，记录 TTFT、TPOT、tokens/s
3. 量化对照：bf16 vs AWQ-4bit vs GPTQ-4bit，跑 lm-eval 回归 MMLU/GSM8K
4. 投机解码：EAGLE-2 草稿模型，报告接受率与端到端加速比
5. 长上下文：RULER 4K/32K/128K，观察 KV cache 显存与准确率
6. 报告必须含 batch size、序列长度分布与 GPU 型号

## 开放问题（选题候选）

- 长上下文 KV cache 压缩（丢弃 vs 量化 vs 检索）
- MoE 的通信开销与负载均衡
- 投机解码在长输出/高并发下的收益衰减
- 精度-吞吐的帕累托前沿刻画
- 异构硬件（消费级多卡）上的并行策略

## 算力与常见坑

- **算力**：全部实验单卡 A100/4090 即可完成；训练 MoE 需大规模集群。
- **坑**：吞吐数字最容易被「调参」美化：batch size、输入长度、是否启用量化内核都会让结果差 2-5 倍。跨论文比较必须看相同 SLA 下的曲线。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-16 | [Ocyroe: Learning and Verifying Draft Trees for Long-Horizon Speculative Decoding](https://arxiv.org/abs/2612.26162) | — |
| 2026-12-16 | [ReTree: Reusing Target-Scored Branches for Training-Free Speculative Decoding to Accelerate LLM Inference](https://arxiv.org/abs/2612.26034) | — |
| 2026-12-16 | [DSpruce: Shortlist-Restricted Serial Correction for Parallel Block Speculative Decoding](https://arxiv.org/abs/2612.25909) | — |
| 2026-12-16 | [The Calibration Forward Is Part of the Artifact: Build Nondeterminism and Calibration-Execution Sensitivity in Weight-Only LLM Quantization](https://arxiv.org/abs/2612.26652) | — |
| 2026-12-16 | [Multi-Head Signed-Palette Attention: O(T * K) Decayed Linear Sequence Mixing That Outperforms RoPE + FlashAttention with Zero-Shot 8x Length Extrapolation](https://arxiv.org/abs/2612.26243) | — |
| 2026-12-16 | [Adaptive Knot Quantization with Usage-Weighted Error for Efficient Look-Up Table Compression in Image Super-Resolution](https://arxiv.org/abs/2612.26217) | AAAI 2027 |
| 2026-12-16 | [DJSCC-DiVeQ: Differentiable Hard Quantization for Constellation-Constrained Semantic Image Transmission](https://arxiv.org/abs/2612.26169) | — |
| 2026-12-16 | [Which vLLM? Baseline Identity and Version Sensitivity in Multi-LoRA Serving Evaluations](https://arxiv.org/abs/2612.25800) | — |
| 2026-12-16 | [ExpertFetch: An Autonomous Engine for Predictive Prefetching and Deterministic Caching in LLMs](https://arxiv.org/abs/2612.27039) | — |
| 2026-12-16 | [Rethinking Latent Reasoning Methods: Latent Reasoning LLMs Have Not Taken Advantage of Token Continuity](https://arxiv.org/abs/2612.26220) | — |
| 2026-12-15 | [DraftBridge: Bridging Neural Drafts and Context Reuse for Speculative Decoding](https://arxiv.org/abs/2612.23924) | — |
| 2026-12-15 | [MoMA: Query-Anchored Moment Merging for Reusable Video KV Caches](https://arxiv.org/abs/2612.24377) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
