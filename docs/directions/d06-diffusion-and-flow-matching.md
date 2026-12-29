# 扩散与流匹配生成 · Diffusion & Flow Matching

> 从噪声到数据的生成主干：扩散模型与流匹配在图像/多模态生成上的统一与提速。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **1,836** |
| 近 30 天 / 前 30 天 | 614 / 560 |
| 环比 | **+10%** |
| 占全部论文 | 7.8% |
| 月度分布 | 2026-09:34 · 2026-10:661 · 2026-11:574 · 2026-12:567 |

## 为什么现在热

Flow matching 与 rectified flow 让训练更简单、采样更少步，SD3、FLUX 等开源模型验证了其规模化能力；一致性模型与蒸馏把采样从 50 步压到 1-4 步；可控生成（ControlNet 系）与个性化（LoRA/DreamBooth）成为应用主线。顶会（CVPR/ICCV/NeurIPS）中该类论文占比极高。

**核心问题**：如何在保持生成质量的前提下把采样步数压到 1-4 步？流匹配与扩散在什么条件下等价、何时更优？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 105 | 54.4% |
| AAAI | 32 | 16.6% |
| ICLR | 28 | 14.5% |
| TMLR | 7 | 3.6% |
| ACM MM | 5 | 2.6% |
| SIGGRAPH | 5 | 2.6% |
| WWW | 4 | 2.1% |
| TPAMI | 3 | 1.6% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239) | NeurIPS 2020 | 扩散模型奠基 |
| [Scalable Diffusion Models with Transformers (DiT)](https://arxiv.org/abs/2212.09748) | ICML 2023 | Transformer 主干 |
| [Flow Matching for Generative Modeling](https://arxiv.org/abs/2210.02747) | ICLR 2023 | 流匹配理论核心 |
| [Scaling Rectified Flow Transformers for High-Resolution Image Synthesis (SD3)](https://arxiv.org/abs/2403.03206) | ICML 2024 | rectified flow + MMDiT 的规模化 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **DDPM / DDIM** | NeurIPS 2020 / ICLR 2021 | [链接](https://github.com/ermongroup/ddim) | 理论基线，必须复现 50/250 步对照 |
| **DiT (Diffusion Transformer)** | ICML 2023 (2212.09748) | [链接](https://github.com/facebookresearch/DiT) | Transformer 主干的范式起点 |
| **Stable Diffusion 3 / FLUX.1-dev** | Stability / Black Forest Labs | [链接](https://github.com/black-forest-labs/flux) | MMDiT + rectified flow，开源质量上限 |
| **PixArt-Σ** | 2024 (2403.04692) | [链接](https://github.com/PixArt-alpha/PixArt-alpha) | 高效训练配方，适合小算力复现 |
| **SiT / MeanFlow** | 2024-2025 | [链接](https://github.com/willisma/SiT) | 插值流与一步生成的研究基线 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **ImageNet 256×256 无条件/类条件** | 生成质量 | 50K 样本 | FID | — | FID 对预处理敏感，必须写明用的是 ADM 还是 torch-fidelity |
| **COCO 30K (text-to-image)** | 文生图 | 30K | FID / CLIPScore | — | 零样本评测标准设置 |
| **GenEval** | 组合式对齐 | 553 prompts | overall acc | [链接](https://github.com/djghosh13/geneval) | 考对象/数量/颜色/位置，SD3 论文主用 |
| **DPG-Bench** | 密集 prompt 对齐 | 1K | 总分 | [链接](https://github.com/Tencent/DPG-Bench) | 长 prompt 的可控性 |
| **T2I-CompBench** | 组合能力 | 6K | BLIP-VQA 等 | [链接](https://github.com/Karine-Huang/T2I-CompBench) | 属性绑定、空间关系 |
| **HPSv2 / HPSv3** | 人类偏好 | — | 偏好胜率 | [链接](https://github.com/tgxs002/HPSv2) | 人类偏好代理模型，注意与训练分布耦合 |

## 复现路线

1. 最小复现：在 CIFAR-10/ImageNet-64 上训 DDPM，单卡 24GB 数小时可出 FID
2. 升级到 DiT-S/2 on ImageNet-256：8×A100 约 2-4 天，报告 FID@250K 样本
3. 换 flow matching 目标，对比同步数下的 FID 与训练稳定性
4. 蒸馏：用 consistency distillation 把 50 步压到 4 步，报告质量-步数曲线
5. 文生图：微调 SD3/FLUX 的 LoRA，用 GenEval 评估组合能力
6. 统一 seed 与采样器（Euler/DPM++），否则 FID 不可比

## 开放问题（选题候选）

- 少步生成的质量上限与理论保证
- 文本-图像对齐的细粒度控制（计数、空间关系）
- 数据版权与训练数据透明度
- 高效架构：线性注意力、稀疏注意力的质量损失
- 统一多模态生成（图/视频/3D 共用一个主干）

## 算力与常见坑

- **算力**：CIFAR-10 复现 1×24GB；ImageNet-256 DiT 8×A100 × 2-4 天；SD3/FLUX 微调 LoRA 1-4×80GB。
- **坑**：FID 的实现差异很大（ADM vs torch-fidelity vs clean-fid），跨论文数字常不可比；CFG scale 与采样步数必须写清楚。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-28 | [Eliminating Classifier-Free Guidance in Diffusion Transformers with One Linear Layer](https://arxiv.org/abs/2612.44509) | — |
| 2026-12-28 | [The Spectral Shortcut Trap: Why End-to-End Latent Diffusion Lowers Loss but Hurts Generation](https://arxiv.org/abs/2612.44225) | — |
| 2026-12-28 | [Tailrace: Severity-Conditioned Heavy-Tailed Flow Matching for Probabilistic Forecasting of Extreme Troughs in Sleep EEG](https://arxiv.org/abs/2612.45194) | — |
| 2026-12-28 | [Generalization through Bayesian Prediction in Diffusion Models](https://arxiv.org/abs/2612.45077) | — |
| 2026-12-28 | [PACES: Probabilistic Amortized Completion via Energy-Score Guidance for Time Series with Frozen Diffusion Models](https://arxiv.org/abs/2612.44881) | AAAI 2027 |
| 2026-12-28 | [Impact of zero terminal SNR and $v$-prediction on conditional 3D diffusion models trained with limited data for dose prediction in intensity-modulated radiotherapy](https://arxiv.org/abs/2612.44102) | — |
| 2026-12-28 | [T3ssera: Generative Low-Poly Semantic Scene Reconstruction from Images](https://arxiv.org/abs/2612.45052) | — |
| 2026-12-28 | [Anchor-TDF: Coupling Temporal-Difference Flows through Discrete Occupancy](https://arxiv.org/abs/2612.45045) | — |
| 2026-12-28 | [JEPGeR: Joint-Embedding Prediction for 3D Fetal Brain MRI Generation from Radiology Reports](https://arxiv.org/abs/2612.44194) | — |
| 2026-12-28 | [Generative Multi-Objective Inverse Design of Thin-Walled Structures](https://arxiv.org/abs/2612.44093) | — |
| 2026-12-28 | [CryoEmu: From Raw Cryo-EM Particles to All-Atom Biomolecular Ensembles via Pair-Representation Mixtures](https://arxiv.org/abs/2612.44996) | — |
| 2026-12-28 | [Pre-training, Learning Rate and Annotation Budget in Amodal Instance Segmentation: A Controlled Study on Apples and Broccoli](https://arxiv.org/abs/2612.45179) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
