# 隐私、遗忘与联邦学习 · Privacy, Unlearning & Federated Learning

> 数据不出域、模型可遗忘：合规驱动下的隐私计算与机器遗忘。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **748** |
| 近 30 天 / 前 30 天 | 228 / 218 |
| 环比 | **+5%** |
| 占全部论文 | 3.0% |
| 月度分布 | 2026-09:98 · 2026-10:270 · 2026-11:213 · 2026-12:167 |

## 为什么现在热

GDPR/EU AI Act 赋予「被遗忘权」，机器遗忘从学术走向合规需求；LLM 训练数据版权争议推动「去学习」研究；联邦学习在医疗/金融跨机构场景落地。NeurIPS/ICML/S&P 相关论文增长明显，且与安全、对齐交叉。

**核心问题**：如何在不重训的前提下可靠地移除知识，同时保持模型能力？隐私预算如何与实际风险对应？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 38 | 52.1% |
| AAAI | 19 | 26.0% |
| ICLR | 5 | 6.8% |
| ICML | 4 | 5.5% |
| KDD | 2 | 2.7% |
| WWW | 1 | 1.4% |
| CIKM | 1 | 1.4% |
| EMNLP | 1 | 1.4% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Deep Learning with Differential Privacy](https://arxiv.org/abs/1607.00133) | CCS 2016 | DP-SGD 奠基 |
| [Communication-Efficient Learning of Deep Networks from Decentralized Data (FedAvg)](https://arxiv.org/abs/1602.05629) | AISTATS 2017 | 联邦学习奠基 |
| [The WMDP Benchmark: Measuring and Reducing Malicious Use](https://arxiv.org/abs/2404.09723) | ICML 2024 | 危险知识遗忘评测 |
| [TOFU: A Task of Fictitious Unlearning for LLMs](https://arxiv.org/abs/2401.06121) | 2024 | 可控遗忘基准 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **DP-SGD (Opacus)** | 2016 / Opacus | [链接](https://github.com/pytorch/opacus) | 差分隐私训练标准实现 |
| **FedAvg / FedProx** | 2016-2018 | [链接](https://github.com/adap/flower) | 联邦学习基线（Flower 框架） |
| **RMU / NPO / GA** | 2024 | [链接](https://github.com/centerforaisafety/wmdp) | LLM 遗忘代表方法 |
| **SISA** | 2021 | — | 分片-隔离-切片-聚合的精确遗忘 |
| **Kirchenbauer 水印** | ICML 2023 | [链接](https://github.com/jwkirchenbauer/lm-watermarking) | LLM 文本水印基线 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **MUSE (News/Wiki/Books)** | LLM 遗忘 | — | forget quality / retain utility | [链接](https://muse-bench.github.io/) | 遗忘双指标 |
| **TOFU** | 虚构作者遗忘 | 200 作者 | forget acc / model utility | [链接](https://github.com/locuslab/tofu) | 细粒度遗忘 |
| **WMDP** | 危险知识移除 | 3.7K | accuracy 下降 + MMLU 保持 | [链接](https://www.wmdp.ai/) | 生物/网络/化学 |
| **LEAF / FEMNIST** | 联邦学习 | — | accuracy vs 通信轮次 | [链接](https://github.com/TalwalkarLab/leaf) | Non-IID 标准 |
| **MIA (membership inference)** | 隐私攻击 | — | AUC / TPR@FPR | — | 评估隐私泄漏 |

## 复现路线

1. DP：用 Opacus 在 MNIST/CIFAR-10 上跑 DP-SGD，扫描 ε∈{1,3,8}，画隐私-精度曲线
2. 联邦：Flower + FEMNIST，模拟 100 客户端 10% 采样，记录收敛轮次
3. 遗忘：TOFU 上用 NPO/RMU 遗忘 1% 作者，报告 forget 与 retain 两组指标
4. MIA：训练 shadow model，报告 TPR@FPR=1%
5. 水印：Kirchenbauer 方案，测检出率与文本质量（PPL）
6. 隐私预算核算必须用标准 accountant，并注明 δ

## 开放问题（选题候选）

- 遗忘的「真正删除」难以验证
- 隐私-效用-公平三角
- 联邦学习的通信与异构性
- LLM 训练数据的版权与溯源
- 水印的鲁棒性（改写、翻译后仍可检）

## 算力与常见坑

- **算力**：DP/联邦实验 CPU 或单卡即可；LLM 遗忘需 1-8×A100。
- **坑**：ε 的报告口径（RDP vs zCDP）不同会导致数字不可比；遗忘评测若只用 loss 上升，容易「假遗忘」。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-21 | [Understanding Differential Privacy Guarantees in Split Vertical Federated Learning](https://arxiv.org/abs/2612.34091) | — |
| 2026-12-21 | [The Shape of Forgetting: Modeling Retrained Outputs for Machine Unlearning](https://arxiv.org/abs/2612.34452) | ICLR 2027 |
| 2026-12-21 | [Federated Multi-Relational Data Synthesis with Differential Privacy](https://arxiv.org/abs/2612.35274) | — |
| 2026-12-21 | [Interpretable Client Contribution Evaluation in Federated Learning via Partial Information Decomposition](https://arxiv.org/abs/2612.34685) | ICLR 2027 |
| 2026-12-21 | [Best-of-Both-Worlds Bandits under Global Differential Privacy](https://arxiv.org/abs/2612.34531) | ICLR 2027 |
| 2026-12-21 | [FedDAP+: Reliability-Aware Domain-Specific Prototype Learning for Federated Learning](https://arxiv.org/abs/2612.34186) | — |
| 2026-12-21 | [ADAPT: Change-Point-Aware Client Selection for Byzantine Federated Learning under Non-Stationary Adversaries](https://arxiv.org/abs/2612.34076) | — |
| 2026-12-21 | [BullsEye: Webcam Eye-Tracking in the Browser with a Hybrid Geometric-Neural Design](https://arxiv.org/abs/2612.35215) | — |
| 2026-12-21 | [Modern Optimizers as Noise-Shaping Mechanisms: A Stochastic Differential Equation Perspective](https://arxiv.org/abs/2612.35045) | — |
| 2026-12-21 | [Auditing Causal Teleconnections: An Identification-First Framework for Regional SST and Extreme Precipitation in ERA5](https://arxiv.org/abs/2612.33790) | — |
| 2026-12-20 | [Proactive Machine Unlearning](https://arxiv.org/abs/2612.33032) | — |
| 2026-12-20 | [TrustRTL: Trustworthy RTL Code Generation Through Domain-Specific LLM Unlearning](https://arxiv.org/abs/2612.32734) | AAAI |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
