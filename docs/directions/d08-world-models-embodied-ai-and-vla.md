# 世界模型与具身智能 · World Models, Embodied AI & VLA

> 让模型预测「动作之后世界会怎样」，并直接输出机器人动作。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **3,053** |
| 近 30 天 / 前 30 天 | 1,216 / 805 |
| 环比 | **+51%** |
| 占全部论文 | 12.8% |
| 月度分布 | 2026-09:657 · 2026-10:955 · 2026-11:967 · 2026-12:474 |

## 为什么现在热

VLA（Vision-Language-Action）模型把 VLM 直接改造成策略：RT-2、OpenVLA、π0 展示了跨任务泛化；世界模型（Genie、DreamerV3）提供了低成本想象式训练；仿真基准（LIBERO、SimplerEnv、ManiSkill）让结果可比较。这是「LLM 能力外溢到物理世界」最直接的赛道。

**核心问题**：如何把互联网规模的视觉语言知识迁移到低数据、高精度的机器人控制？世界模型的预测误差如何不累积？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 68 | 60.7% |
| AAAI | 21 | 18.8% |
| WWW | 9 | 8.0% |
| ECCV | 4 | 3.6% |
| ICLR | 4 | 3.6% |
| CVPR | 2 | 1.8% |
| TPAMI | 1 | 0.9% |
| TMLR | 1 | 0.9% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://arxiv.org/abs/2307.15818) | CoRL 2023 | VLA 概念确立 |
| [OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246) | CoRL 2024 | 开源可复现的 VLA 基线 |
| [π0: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164) | arXiv 2024 | 流匹配动作头 + 大规模跨本体数据 |
| [Mastering Diverse Domains through World Models (DreamerV3)](https://arxiv.org/abs/2301.04104) | Nature 2025 | 世界模型的通用性证明 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **RT-1 / RT-2** | Google 2022-2023 (2307.15818) | — | VLA 概念起点，RT-2 权重未开源 |
| **OpenVLA-7B** | 2024 (2406.09246) | [链接](https://github.com/openvla/openvla) | 开源 VLA 基线，LoRA 微调成本低 |
| **π0 (pi-zero)** | Physical Intelligence 2024 (2410.24164) | [链接](https://github.com/Physical-Intelligence/openpi) | 流匹配动作头，开源 openpi |
| **Octo** | RSS 2024 | [链接](https://github.com/octo-models/octo) | Transformer 策略，多本体 |
| **Diffusion Policy** | RSS 2023 (2303.04137) | [链接](https://github.com/real-stanford/diffusion_policy) | 扩散动作头，强基线 |
| **DreamerV3** | Nature 2025 | [链接](https://github.com/danijar/dreamerv3) | 世界模型 + RL 的代表 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **LIBERO** | 终身机器人操作 | 130 任务 × 4 套件 | success rate | [链接](https://libero-project.github.io/) | 最常用的 VLA 微调基准 |
| **SimplerEnv** | 真机对齐的仿真 | — | success rate | [链接](https://simpler-env.github.io/) | 与真实 RT-1/RT-2 结果对齐 |
| **CALVIN** | 长程语言指令 | 34 任务 | avg. length / success | [链接](http://calvin.cs.uni-freiburg.de/) | 考长程组合 |
| **RLBench** | 多任务操作 | 100 任务 | success | [链接](https://github.com/stepjam/RLBench) | 视觉多样性高 |
| **ManiSkill3** | GPU 并行操作 | — | success | [链接](https://maniskill.ai/) | 训练吞吐高，适合 RL |
| **BEHAVIOR-1K / Habitat 3.0** | 家庭长程任务 | 1K 任务 | task success | [链接](https://behavior.stanford.edu/) | 长程与人类协作 |

## 复现路线

1. 仿真优先：装 LIBERO + robosuite，固定 mujoco 版本，跑 OpenVLA 的 LIBERO 微调脚本
2. 报告 success rate 时用 50 次 rollout × 3 seed，给出均值与方差
3. 消融：动作头（离散 token vs 扩散 vs 流匹配）、视觉编码器冻结与否
4. 世界模型：在 DreamerV3 上跑 DMControl 的 walker_run，单卡数小时
5. Sim2Real 需谨慎：先确认仿真与真机的观测/动作空间对齐
6. 记录推理频率（Hz），VLA 的实时性常是落地瓶颈

## 开放问题（选题候选）

- 跨本体泛化与动作空间统一
- 长程任务中的误差累积
- 数据效率：如何用极少示教达到可用精度
- 世界模型的长期一致性与物理正确性
- 安全与失败恢复

## 算力与常见坑

- **算力**：LIBERO 微调 OpenVLA 需 1-8×A100；π0 级训练需 32+ GPU。仿真评测 CPU/单卡即可。
- **坑**：success 判定与仿真器版本强相关；不同论文的 rollout 次数差异大，1 次 vs 50 次的成功率方差可达 ±10 点。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-10 | [Real-Time VLAs with World Model Foresight](https://arxiv.org/abs/2612.17132) | — |
| 2026-12-10 | [Warp Your View, Rethink Your Action: Geometry-Predictive VLA for Fine-Grained UAV Navigation](https://arxiv.org/abs/2612.17206) | — |
| 2026-12-10 | [DoS-VLA: Distilling Optimized Safety Policies into Vision-Language-Action Models](https://arxiv.org/abs/2612.17024) | — |
| 2026-12-10 | [MiDiVLA: Pretraining Vision-Language-Action Models with Multi-Scale Decoupled Latent Actions from Internet Videos](https://arxiv.org/abs/2612.16918) | — |
| 2026-12-10 | [FocalRoute: Where to Focus, What to Preserve for Visual Token Compression in Vision-Language-Action Models](https://arxiv.org/abs/2612.16444) | — |
| 2026-12-10 | [GeoRefiner: Geometry-Conditioned Plug-and-Play Action Refinement for Vision-Language-Action Models](https://arxiv.org/abs/2612.16438) | — |
| 2026-12-10 | [SAVER: Leveraging Successful Demonstrations for Anomaly Diagnosis and Factor-Guided VLA Execution Recovery](https://arxiv.org/abs/2612.16278) | — |
| 2026-12-10 | [Visual State-Attention Stagnation for Detecting and Escaping VLA Failures](https://arxiv.org/abs/2612.16143) | — |
| 2026-12-10 | [How Far Next: Interaction-Guided Adaptive Action Chunking for Vision-Language-Action Policies](https://arxiv.org/abs/2612.16123) | — |
| 2026-12-10 | [Edge-Expert VLA: Efficient Multi-View Integration for Vision-Language-Action Models](https://arxiv.org/abs/2612.15996) | — |
| 2026-12-10 | [Video and World Models Should Understand the Arrow of Time, but Can Secretly Cheat with Compression Artifacts Instead](https://arxiv.org/abs/2612.17284) | — |
| 2026-12-10 | [DONK: Multiplayer World Models with Generative World State](https://arxiv.org/abs/2612.17162) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
