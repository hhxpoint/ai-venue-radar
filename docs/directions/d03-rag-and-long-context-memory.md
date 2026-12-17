# 检索增强与长上下文 · RAG & Long-Context Memory

> 把外部知识可靠地送进模型：检索、重排、上下文组织与忠实生成。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **866** |
| 近 30 天 / 前 30 天 | 268 / 264 |
| 环比 | **+2%** |
| 占全部论文 | 3.6% |
| 月度分布 | 2026-09:148 · 2026-10:329 · 2026-11:242 · 2026-12:147 |

## 为什么现在热

长上下文窗口（128K-1M）并没有消灭 RAG，反而让「检索什么、如何组织」更关键：RULER 等基准显示有效上下文远小于标称窗口；GraphRAG、agentic RAG、多跳检索成为热点；企业落地需求明确（知识库问答、法律/医疗文档）。同时「上下文工程」取代 prompt engineering 成为新说法。

**核心问题**：在有限的有效上下文预算内，如何选择、排序与压缩证据，使生成既正确又忠实？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 25 | 35.7% |
| EMNLP | 19 | 27.1% |
| AAAI | 15 | 21.4% |
| ACL | 3 | 4.3% |
| ICML | 2 | 2.9% |
| SIGIR | 2 | 2.9% |
| KDD | 1 | 1.4% |
| WWW | 1 | 1.4% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172) | TACL 2024 | 位置偏置的经典发现，长上下文研究必读 |
| [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) | NeurIPS 2020 | RAG 命名之作 |
| [Self-RAG: Learning to Retrieve, Generate, and Critique](https://arxiv.org/abs/2310.11511) | ICLR 2024 | 自适应检索代表 |
| [Corrective RAG (CRAG)](https://arxiv.org/abs/2401.15884) | 2024 | 检索质量评估 + 纠错 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **BM25** | 经典稀疏检索 | [链接](https://github.com/castorini/pyserini) | 永远要报的强基线，很多神经检索在域外打不过它 |
| **DPR** | EMNLP 2020 (2004.04906) | [链接](https://github.com/facebookresearch/DPR) | 双塔稠密检索起点 |
| **ColBERTv2** | NAACL 2022 (2112.01488) | [链接](https://github.com/stanford-futuredata/ColBERT) | 延迟交互，质量/成本折中好 |
| **Self-RAG** | ICLR 2024 (2310.11511) | [链接](https://github.com/AkariAsai/self-rag) | 让模型自己决定是否检索、是否引用 |
| **GraphRAG** | Microsoft 2024 (2404.16130) | [链接](https://github.com/microsoft/graphrag) | 图结构索引 + 社区摘要，适合全局性问题 |
| **LongChat / YaRN-Llama** | 2023 | [链接](https://github.com/lm-sys/longchat) | 长上下文底座，用于对照「直接塞」策略 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **Natural Questions (NQ)** | 开放域问答 | 79K 训练 / 3.6K 测试 | EM / F1 | [链接](https://arxiv.org/abs/1901.08634) | RAG 的基础盘 |
| **HotpotQA** | 多跳问答 | 113K | EM / F1 / 支撑句 | [链接](https://arxiv.org/abs/1809.09600) | 必做多跳基线 |
| **MuSiQue** | 组合多跳 | 25K | F1 | [链接](https://arxiv.org/abs/2108.00573) | 比 HotpotQA 更难，抗捷径 |
| **BEIR** | 零样本检索 | 18 数据集 | nDCG@10 | [链接](https://arxiv.org/abs/2104.08663) | 检索器泛化的标准 |
| **LongBench** | 长文本理解 | 21 数据集 | 任务相关 | [链接](https://arxiv.org/abs/2308.14508) | 中英双语长上下文 |
| **RULER** | 有效上下文长度 | 13 任务 × 多长度 | accuracy vs 长度 | [链接](https://arxiv.org/abs/2404.06654) | 揭示标称窗口与实际能力差距 |
| **Needle-in-a-Haystack / ∞Bench** | 大海捞针 | 可配置 | recall | [链接](https://github.com/gkamradt/LLMTest_NeedleInAHaystack) | 简单但直观，不能作为唯一证据 |

## 复现路线

1. 先搭最小可用栈：BM25 + bge-m3/e5 稠密检索 + cross-encoder 重排（bge-reranker-v2）
2. 在 NQ + HotpotQA 上固定 corpus 版本（如 Wikipedia dump 日期），报告 recall@k 与最终 EM/F1
3. 控制变量：只改检索器 / 只改重排 / 只改上下文顺序，逐个消融
4. 长上下文对照：同一批问题直接塞全文 vs 检索，比较成本与准确率
5. 多跳：实现 2 轮检索（query rewriting），对比单轮
6. 忠实性：用 RAGAS 或人工抽检 100 条，统计 unsupported claim 比例

## 开放问题（选题候选）

- 检索评测与生成评测脱节：recall 高不代表答案对
- 多跳与全局性问题（需要聚合整篇文档）
- 上下文压缩：如何在不丢信息的前提下减少 token
- 知识冲突：检索内容与模型参数知识矛盾时如何取舍
- 动态知识更新与时效性

## 算力与常见坑

- **算力**：单卡 24GB 可完成全部实验（embedding + 7B generator）。大规模索引需 CPU 内存 32GB+。
- **坑**：corpus 版本是最大变量：不同 Wikipedia dump 会让结果差 5-15 个点；embedding 模型与 reranker 必须固定 revision。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-16 | [Optimizing RAG Performance through Regime-Dependent Causal Modeling](https://arxiv.org/abs/2612.26285) | — |
| 2026-12-16 | [SinkLoop: Aligned Shallow-Prefill KV Reuse for Long-Context Recurrent-Depth Language ModelsZuowei Zhang, Xiaotian Li, Siyuan Li, Te Sun, Shipeng Luo, Chenghao Sun, Hanbo Song](https://arxiv.org/abs/2612.26528) | — |
| 2026-12-16 | [Alambic: Open Medical Rerankers](https://arxiv.org/abs/2612.26959) | — |
| 2026-12-16 | [Integrating Large Language Models with Decentralized Robotic Control for Complex Manipulation in Healthcare Environments](https://arxiv.org/abs/2612.26796) | — |
| 2026-12-16 | [Hierarchical Encoders Outperform Large Language Models on Speaker and Role Attribution in Court Judgments](https://arxiv.org/abs/2612.26491) | — |
| 2026-12-16 | [Fast Weight External Memory](https://arxiv.org/abs/2612.27029) | — |
| 2026-12-16 | [LifeArcBench: Benchmarking Personal Agents on Long-Horizon Everyday Life Delegation](https://arxiv.org/abs/2612.26010) | — |
| 2026-12-16 | [From general benchmarks to domain-specific retrieval: evaluating Bilge-embedding-1B and competing models on Turkish financial legislation](https://arxiv.org/abs/2612.25729) | — |
| 2026-12-15 | [Sentence Filtering for Adaptive Retrieval-Augmented Generation in Multi-Hop Question Answering](https://arxiv.org/abs/2612.25581) | — |
| 2026-12-15 | [Form Bias in Information Retrieval and RAG: Preferences, Mechanisms, Mitigations, and Challenges](https://arxiv.org/abs/2612.24877) | — |
| 2026-12-15 | [Facet: Query-Anchored Tangent Summaries of Skipped Chunks for Long-Context Attention](https://arxiv.org/abs/2612.23927) | — |
| 2026-12-15 | [Rebase, Don't Re-Anchor: Exact Route Reuse for Long-Context Decoding without Full Rescoring](https://arxiv.org/abs/2612.23896) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
