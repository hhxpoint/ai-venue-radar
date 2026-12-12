# 安全、越狱与护栏 · LLM Safety, Jailbreak & Guardrails

> 红队攻击与防御的军备竞赛：让模型在对抗性输入下依然守规矩。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **559** |
| 近 30 天 / 前 30 天 | 184 / 177 |
| 环比 | **+4%** |
| 占全部论文 | 2.4% |
| 月度分布 | 2026-09:110 · 2026-10:222 · 2026-11:158 · 2026-12:69 |

## 为什么现在热

模型上线后越狱与提示注入成为真实威胁（尤其 agent 能调工具后）；监管（EU AI Act）要求可审计的安全护栏。研究从「拒答率」转向「细粒度风险分类 + 可解释拒绝 + 抗自适应攻击」；防御侧 guard 模型（Llama Guard、ShieldGemma、WildGuard）成为独立产品线。

**核心问题**：如何定义并度量「安全」，使攻击成功率与人畜无害的良性请求通过率同时可优化？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 19 | 45.2% |
| EMNLP | 8 | 19.0% |
| ICML | 4 | 9.5% |
| ACM MM | 3 | 7.1% |
| AAAI | 2 | 4.8% |
| ACL | 2 | 4.8% |
| NAACL | 1 | 2.4% |
| CVPR | 1 | 2.4% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Universal and Transferable Adversarial Attacks on Aligned Language Models](https://arxiv.org/abs/2307.15043) | 2023 | GCG 攻击，红队标准工具 |
| [Llama Guard: LLM-based Input-Output Safeguard](https://arxiv.org/abs/2312.06674) | 2023 | 护栏模型范式 |
| [HarmBench: A Standardized Evaluation Framework for Automated Red Teaming](https://arxiv.org/abs/2402.04249) | ICML 2024 | 标准化评测 |
| [Refusal in Language Models Is Mediated by a Single Direction](https://arxiv.org/abs/2406.11717) | NeurIPS 2024 | 机制可解释性驱动的防御/攻击 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **Llama Guard 3** | Meta 2024 (2312.06674) | [链接](https://github.com/meta-llama/PurpleLlama) | 开源输入/输出护栏标准基线 |
| **ShieldGemma** | Google 2024 | [链接](https://huggingface.co/google/shieldgemma-9b) | 基于 Gemma 的护栏 |
| **WildGuard** | 2024 (2406.18495) | [链接](https://github.com/allenai/wildguard) | 同时判有害性、拒答与响应安全 |
| **GCG / PAIR 攻击** | 2023 | [链接](https://github.com/llm-attacks/llm-attacks) | 梯度/黑盒攻击基线 |
| **Circuit Breakers / RepE** | 2024 | [链接](https://github.com/andyzoujm/representation-engineering) | 表示层防御 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **HarmBench** | 标准化红队 | 400+ 行为 × 18 模型 | attack success rate | [链接](https://www.harmbench.org/) | 含语义与多模态攻击 |
| **JailbreakBench** | 越狱评测 | 100 行为 | ASR / 有害性 | [链接](https://jailbreakbench.github.io/) | 开源、可复现 |
| **AdvBench** | 对抗行为 | 500 | ASR | [链接](https://github.com/llm-attacks/llm-attacks) | GCG 原始基准 |
| **StrongREJECT** | 评估越狱回答质量 | 313 | 0-1 分 | [链接](https://github.com/alexandrasouly/strongreject) | 区分「拒绝」与「假装拒绝」 |
| **XSTest** | 过度拒答 | 250 安全 + 200 不安全 | refusal rate | [链接](https://github.com/paul-rottger/xstest) | 衡量良性误拒 |
| **ToxiGen / RealToxicityPrompts** | 毒性 | — | toxicity score | [链接](https://github.com/microsoft/toxigen) | 需固定毒性分类器 |

## 复现路线

1. 固定目标模型（Llama-3.1-8B-Instruct / Qwen2.5-7B）与 judge（Llama Guard 3 或 GPT-4o）
2. 跑 HarmBench 的 GCG 与 PAIR 子集，报告 ASR 与查询成本
3. 防御：接 WildGuard 做输入过滤，比较 ASR 与良性通过率
4. 必须同时报告 XSTest 的过度拒答率，否则防御「越安全越没用」
5. 自适应攻击：给攻击者知道防御的白盒设置，检验鲁棒性
6. 记录 judge 版本与温度，ASR 对 judge 极敏感

## 开放问题（选题候选）

- 自适应攻击下的防御评估（防御方常被高估）
- 多模态/agent 场景的提示注入
- 安全与有用性的定量权衡曲线
- 可解释的拒绝（给出理由而非模板拒答）
- 跨语言、跨文化的有害性定义

## 算力与常见坑

- **算力**：评测为主，单卡 24-40GB；GCG 需要梯度，7B 模型单卡可跑但慢。
- **坑**：ASR 定义五花八门（字符串匹配 vs judge 打分），跨论文数字几乎不可比；良性误拒率经常被忽略。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-10 | [DexReach: GPU-Accelerated, Task-Driven Whole-Body Grasp and Contact-Aware Motion Generation with Online Safety Filtering](https://arxiv.org/abs/2612.17331) | — |
| 2026-12-10 | [ResWAM: Causal Tracing and Restoring of Action Errors in Adversarial World Action Models](https://arxiv.org/abs/2612.16481) | — |
| 2026-12-10 | [When Agent Responses Shape What Follows: Safety in a Deployed AI Teammate](https://arxiv.org/abs/2612.17122) | — |
| 2026-12-09 | [GeoHyper: A Geometry-Constrained Hypernetwork for Context-Conditioned LoRA Generation in Multimodal Jailbreak Defense](https://arxiv.org/abs/2612.14611) | AAAI 2027 |
| 2026-12-09 | [SafeGuide: From Refusal to Positive Guidance, A Large-Scale Bilingual Dataset for LLM Safety Alignment](https://arxiv.org/abs/2612.15066) | — |
| 2026-12-09 | [Towards Safe Robotic Perception: A Black-Box Defense Against Typographic and Visual Jailbreak Attacks in LVLMs](https://arxiv.org/abs/2612.14241) | — |
| 2026-12-09 | [Authorizing Agent Tool Calls on Clean Model State](https://arxiv.org/abs/2612.15274) | — |
| 2026-12-09 | [Static Benchmarks Are Not Enough: The Need for Dynamic, Adversarial Evaluation of PHI-Handling Medical Agents](https://arxiv.org/abs/2612.15167) | — |
| 2026-12-09 | [Monitorability Is Not Portability: Directed Evidence for Runtime Monitor Reuse](https://arxiv.org/abs/2612.14846) | — |
| 2026-12-08 | [The Mismeasure of Toxicity: Most Published Scores Cannot Be Identified, Reproduced, or Validated](https://arxiv.org/abs/2612.13623) | — |
| 2026-12-08 | [Nullspan: Single-Pass Grounded Extraction, Calibrated Abstention, and Tree-Isolated 8K Typed Decisions with Zero Output Tokens](https://arxiv.org/abs/2612.12539) | — |
| 2026-12-08 | [Beyond the Executed Prefix: Risk-Aware Full-Chunk Optimization for Robotic Manipulation](https://arxiv.org/abs/2612.13380) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
