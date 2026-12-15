# 代码大模型与 SWE 智能体 · Code LLM & Software Engineering Agents

> 从函数级补全到仓库级修复：代码是验证最便宜、反馈最明确的 LLM 应用场。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **278** |
| 近 30 天 / 前 30 天 | 85 / 84 |
| 环比 | **+1%** |
| 占全部论文 | 1.2% |
| 月度分布 | 2026-09:45 · 2026-10:107 · 2026-11:88 · 2026-12:38 |

## 为什么现在热

SWE-bench 把「修真实 issue」变成可量化任务，两年内从 2% 提到 70%+；代码任务有天然可验证性，成为 RL 与 test-time scaling 的最佳试验田；工业侧（Cursor/Copilot/Claude Code）验证了商业价值。研究热点：仓库级上下文、多文件编辑、测试时扩展、执行反馈闭环。

**核心问题**：如何在仓库级上下文中定位并修改正确文件？执行反馈如何高效转化为搜索信号？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 6 | 35.3% |
| EMNLP | 6 | 35.3% |
| AAAI | 4 | 23.5% |
| ICML | 1 | 5.9% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Evaluating Large Language Models Trained on Code (HumanEval)](https://arxiv.org/abs/2107.03374) | 2021 | 代码评测起点 |
| [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770) | ICLR 2024 | 仓库级任务定义 |
| [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793) | NeurIPS 2024 | 接口设计比模型更关键 |
| [CodeAct: Executable Code Actions Elicit Better LLM Agents](https://arxiv.org/abs/2402.01030) | ICML 2024 | 代码作为统一动作空间 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **DeepSeek-Coder-V2** | 2024 | [链接](https://github.com/deepseek-ai/DeepSeek-Coder-V2) | 开源强基线 |
| **Qwen2.5-Coder-32B** | 2024 (2409.12186) | [链接](https://github.com/QwenLM/Qwen2.5-Coder) | 当前开源代码模型首选 |
| **StarCoder2** | 2024 | [链接](https://github.com/bigcode-project/starcoder2) | 完全开源数据管线 |
| **SWE-agent** | NeurIPS 2024 (2405.15793) | [链接](https://github.com/SWE-agent/SWE-agent) | agent 侧基线 |
| **OpenHands + CodeAct** | ICLR 2025 | [链接](https://github.com/All-Hands-AI/OpenHands) | 代码即动作 |
| **Claude 3.7 Sonnet / GPT-5** | Anthropic / OpenAI | — | 闭源上限，注意版本 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **HumanEval / HumanEval+** | 函数级生成 | 164 | pass@1 | [链接](https://github.com/openai/human-eval) | 已接近饱和，仅作 sanity check |
| **MBPP / MBPP+** | 入门编程 | 378 / 378+ | pass@1 | [链接](https://github.com/google-research/google-research/tree/master/mbpp) | 同上 |
| **LiveCodeBench** | 无污染竞赛题 | 滚动 | pass@1 | [链接](https://livecodebench.github.io/) | 按日期切分，抗污染 |
| **BigCodeBench** | 真实库调用 | 1140 | pass@1 / calibrated | [链接](https://bigcode-bench.github.io/) | 考 API 组合 |
| **SWE-bench Verified / Multimodal** | 真实仓库修复 | 500 | % resolved | [链接](https://www.swebench.com/) | 最重要的 agent 基准 |
| **RepoBench / CrossCodeEval** | 仓库级补全 | — | exact match / ES | [链接](https://github.com/Leolty/repobench) | 跨文件上下文 |
| **Aider Polyglot** | 多语言编辑 | 225 | pass rate | [链接](https://aider.chat/docs/leaderboards/) | 实际编辑能力 |

## 复现路线

1. 装 SWE-bench 官方 harness + Docker，先跑 50 个实例的小子集
2. 基线：OpenHands 或 SWE-agent + Qwen2.5-Coder-32B（vLLM 服务）
3. 固定最大步数、上下文窗口与重试次数
4. 消融：检索模块（BM25 vs 语义）、测试反馈、多候选 patch
5. 必须报告「patch 未能应用」的比例，它常占失败的一半
6. 用官方 evaluation 容器，不要在本地跑测试（环境不一致）

## 开放问题（选题候选）

- 仓库级上下文选择与长文件编辑
- 测试时扩展在代码上的性价比
- 多语言与遗留代码库
- 训练数据污染与 benchmark 泄漏
- 从「修 bug」到「实现需求」的跨越

## 算力与常见坑

- **算力**：SWE-bench 全量评测 $50-300 API 成本或 1×A100 数天；模型微调需 8×H100。
- **坑**：SWE-bench 结果与 Docker 镜像、依赖版本强相关；不同论文的「resolved」判定脚本版本不同，务必用官方 harness 并注明 commit。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-14 | [From Tasks to Projects: Long-Horizon Software Engineering Agents](https://arxiv.org/abs/2612.21569) | — |
| 2026-12-14 | [From Retrieval to Prompt Construction: Diagnosing Information Loss in Single-Pass Bug Fixing](https://arxiv.org/abs/2612.21797) | — |
| 2026-12-14 | [LLM Code Judging Declines Less Than Code Writing in Low-Resource Programming Languages](https://arxiv.org/abs/2612.22722) | — |
| 2026-12-14 | [Rescuing Zero-Gradient Groups in Agent Reinforcement Learning through Execution-Certified Hindsight Relabeling](https://arxiv.org/abs/2612.22000) | AAAI 2027 |
| 2026-12-14 | [SWE-Quant: Benchmarking Coding Agents on Real-World Quantitative Finance Tasks](https://arxiv.org/abs/2612.21946) | — |
| 2026-12-13 | [Curriculum-Aligned Formal Program Specification Using a Locally Fine-Tuned Small Language Model: Benchmark Evaluation and Student Perceptions](https://arxiv.org/abs/2612.20965) | — |
| 2026-12-13 | [SILICONBENCH-V1.0: Benchmarking Agents on Full-Stack Front-to-Back Silicon Engineering](https://arxiv.org/abs/2612.20526) | — |
| 2026-12-13 | [InfraMaint: Can Coding Agents Maintain Low-Resource AI Infrastructure?](https://arxiv.org/abs/2612.20437) | — |
| 2026-12-12 | [HAB: Benchmarking Hardware-Grounded Arduino Code Generation from Natural Language](https://arxiv.org/abs/2612.20014) | — |
| 2026-12-12 | [Beyond Correctness: Benchmarking and Improving API-Level Efficiency in LLM-Generated Code](https://arxiv.org/abs/2612.19722) | AAAI 2027 |
| 2026-12-11 | [OpenAssembler: Customized Machine Learning Compilation and Whole-Model Execution](https://arxiv.org/abs/2612.18701) | — |
| 2026-12-10 | [STextGrad: Stable TextGrad for Open-Ended Generation via Textual Gradient Magnitudes and Batch Gradient Accumulation](https://arxiv.org/abs/2612.16044) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
