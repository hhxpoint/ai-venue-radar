# LLM 智能体与工具调用 · LLM Agents & Tool Use

> 让模型在真实环境里「动手」：调用工具、操作浏览器与桌面、多轮规划并自我纠错。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **3,786** |
| 近 30 天 / 前 30 天 | 1,155 / 1,306 |
| 环比 | **-12%** |
| 占全部论文 | 15.9% |
| 月度分布 | 2026-09:821 · 2026-10:1445 · 2026-11:1088 · 2026-12:432 |

## 为什么现在热

2025-2026 年 agent 从 demo 走向工程化：SWE-bench、OSWorld、WebArena 等环境让「能力」可量化；Claude/GPT 的 computer-use 与 MCP 协议让工具生态标准化；企业侧对「能完成长任务的 agent」需求明确。研究热点集中在长程规划、记忆、错误恢复、多智能体协作与环境规模化合成。

**核心问题**：如何让 agent 在几十步的长程任务中保持不偏离目标，并从失败中可靠恢复？环境与评测如何避免过拟合？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 78 | 43.3% |
| EMNLP | 40 | 22.2% |
| AAAI | 28 | 15.6% |
| ICLR | 9 | 5.0% |
| ACL | 7 | 3.9% |
| KDD | 5 | 2.8% |
| ACM MM | 4 | 2.2% |
| ICML | 3 | 1.7% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) | ICLR 2023 | 范式起点 |
| [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761) | NeurIPS 2023 | 自监督学习工具调用 |
| [Voyager: An Open-Ended Embodied Agent with LLMs](https://arxiv.org/abs/2305.16291) | TMLR 2024 | 技能库 + 终身学习的代表 |
| [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | UIST 2023 | 记忆-反思-规划架构，多智能体社会模拟 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **ReAct** | ICLR 2023 (2210.03629) | [链接](https://github.com/ysymyth/ReAct) | 推理-行动交替的奠基范式，几乎所有 agent 的对照 |
| **Reflexion** | NeurIPS 2023 (2303.11366) | [链接](https://github.com/noahshinn/reflexion) | 语言化自我反思 + 情景记忆 |
| **SWE-agent** | NeurIPS 2024 (2405.15793) | [链接](https://github.com/SWE-agent/SWE-agent) | 给 agent 设计「计算机接口」的经典工程实践 |
| **OpenHands (原 OpenDevin)** | ICLR 2025 (2407.16741) | [链接](https://github.com/All-Hands-AI/OpenHands) | 开源通用 agent 平台，支持 SWE-bench/WebArena |
| **GPT-4o / Claude 3.7 Sonnet** | OpenAI / Anthropic | — | 闭源 agent 强基线，注意 API 快照日期 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **SWE-bench Verified** | 真实 GitHub issue 修复 | 500 个实例 | % resolved | [链接](https://www.swebench.com/) | 工业界最关注的 agent 基准，需 Docker 环境 |
| **WebArena** | 网站任务自动化 | 812 任务 / 5 站点 | success rate | [链接](https://webarena.dev/) | 自托管站点，需固定镜像版本 |
| **OSWorld** | 桌面操作系统操作 | 369 任务 | task success | [链接](https://os-world.github.io/) | VM 快照敏感，评测成本高 |
| **τ-bench (tau-bench)** | 带规则的客服/工具对话 | 零售+航空 | pass^k | [链接](https://arxiv.org/abs/2406.12045) | 强调多轮一致性与规则遵循 |
| **GAIA** | 需要联网+工具的助手任务 | 466 题 | accuracy | [链接](https://arxiv.org/abs/2311.12983) | 三级难度，Human 92% vs GPT-4 15%（初版） |
| **BFCL v3 (Berkeley Function Calling)** | 函数调用 | 多轮/并行 | AST accuracy | [链接](https://gorilla.cs.berkeley.edu/leaderboard.html) | 考工具选择、参数正确性与多轮状态 |
| **Mind2Web 2 / AgentBench** | 网页/多环境 | — | success | [链接](https://arxiv.org/abs/2308.03688) | AgentBench 覆盖 8 类环境 |

## 复现路线

1. 先选一个封闭环境（推荐 WebArena 或 SWE-bench Verified 子集），固定 Docker 镜像与站点快照
2. 实现最小 ReAct 循环：observation → thought → action，限制最大步数（如 30）
3. 用 GPT-4o 或 Claude 作为 controller，记录每步 token 成本与耗时
4. 加记忆模块（情景记忆 + 摘要），消融其贡献
5. 用官方 harness 评测，报告 success rate 与平均步数，避免只报最好 run
6. SWE-bench 需要处理 patch 应用失败，务必统计「格式错误」占比

## 开放问题（选题候选）

- 长程任务中的目标漂移与错误累积
- 环境过拟合：benchmark 题目进入训练语料
- 成本可控的探索：如何用更少 token 完成同等任务
- 多智能体协作的通信协议与信用分配
- 从仿真到真实网页/软件的泛化

## 算力与常见坑

- **算力**：评测为主：CPU + API 调用；本地环境每个任务 1-10 分钟。训练 agent 模型需 8×H100 级。
- **坑**：WebArena/OSWorld 的结果与镜像版本强相关，跨论文对比前必须确认环境 commit；SWE-bench 的 pass 判定依赖测试是否通过，容器差异会导致 ±3 个点波动。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-10 | [Collusion Is a Game: LLM Agent Cartels on Day One, Without Being Asked](https://arxiv.org/abs/2612.16607) | — |
| 2026-12-10 | [Screenshot or Text Memory for GUI Agents? Public Benchmarks Almost Never Test When Pixels Matter](https://arxiv.org/abs/2612.16433) | — |
| 2026-12-10 | [MI-MMSearch: Multi-Image Vision Centric Benchmark for Multimodal Agentic Search](https://arxiv.org/abs/2612.17347) | — |
| 2026-12-10 | [MAGE: Metric Agentic Geometry Estimation using Accidental Rulers](https://arxiv.org/abs/2612.17342) | — |
| 2026-12-10 | [Agentic Video Motion Editing with Point Tracks](https://arxiv.org/abs/2612.17336) | — |
| 2026-12-10 | [AgentOpt v0.2 Technical Report: Cost-Efficient Multi-Objective Client-Side Optimization for LLM Agent Systems](https://arxiv.org/abs/2612.17228) | — |
| 2026-12-10 | [CAFE: Cost-efficient Agentic Explanation of SAE Features via Stagnation-aware Early Stopping](https://arxiv.org/abs/2612.17119) | — |
| 2026-12-10 | [DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation](https://arxiv.org/abs/2612.17071) | — |
| 2026-12-10 | [WindSage: An Agentic Sequential Expert Fusion Framework for Wind Power Forecasting under Extreme Weather](https://arxiv.org/abs/2612.16954) | — |
| 2026-12-10 | [Reliability Must Be A Protocol-Level Requirement of the Agentic Web](https://arxiv.org/abs/2612.16953) | — |
| 2026-12-10 | [REVEAL: Agentic In-Hand Manipulation for Visual Exploration](https://arxiv.org/abs/2612.16866) | — |
| 2026-12-10 | [CogScheduler: Agentic LLM-in-the-Loop Multi-UAV Scheduling for Critical Infrastructure Protection in Wildfires](https://arxiv.org/abs/2612.16773) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
