# 扩散与流匹配生成 · Diffusion & Flow Matching

> 从噪声到数据的生成主干：扩散模型与流匹配在图像/多模态生成上的统一与提速。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **1,797** |
| 近 30 天 / 前 30 天 | 593 / 602 |
| 环比 | **-2%** |
| 占全部论文 | 7.7% |
| 月度分布 | 2026-10:591 · 2026-11:574 · 2026-12:632 |

## 为什么现在热

Flow matching 与 rectified flow 让训练更简单、采样更少步，SD3、FLUX 等开源模型验证了其规模化能力；一致性模型与蒸馏把采样从 50 步压到 1-4 步；可控生成（ControlNet 系）与个性化（LoRA/DreamBooth）成为应用主线。顶会（CVPR/ICCV/NeurIPS）中该类论文占比极高。

**核心问题**：如何在保持生成质量的前提下把采样步数压到 1-4 步？流匹配与扩散在什么条件下等价、何时更优？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 97 | 51.9% |
| AAAI | 32 | 17.1% |
| ICLR | 29 | 15.5% |
| TMLR | 7 | 3.7% |
| SIGGRAPH | 5 | 2.7% |
| ACM MM | 5 | 2.7% |
| WWW | 4 | 2.1% |
| ECCV | 3 | 1.6% |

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
| 2026-12-31 | [Forgedit-XL: Selective Cross-Attention Forgetting from Noised Latents for Text-Guided Image Editing](https://arxiv.org/abs/2612.50970) | — |
| 2026-12-31 | [More Steps Do Not Help: Overcoming Sampling Bias in Time-Series Diffusion Models](https://arxiv.org/abs/2612.50395) | — |
| 2026-12-31 | [Understanding Generalization and Memorization in Diffusion Models through Feature Learning](https://arxiv.org/abs/2612.49947) | — |
| 2026-12-31 | [TETHER: Robust Watermarking for Diffusion Models via Latent Synchronization and Content Binding](https://arxiv.org/abs/2612.49905) | — |
| 2026-12-31 | [Generative Energy-Based Models via Attractor Modeling](https://arxiv.org/abs/2612.50291) | — |
| 2026-12-31 | [GeoTempo: Causal Equivariant Autoregressive Flows for Geometric Dynamics](https://arxiv.org/abs/2612.50112) | — |
| 2026-12-31 | [Accurate imputations can yield biased statistical estimates](https://arxiv.org/abs/2612.50444) | — |
| 2026-12-31 | [Direct generation of stable catalyst surfaces from target reaction energetics](https://arxiv.org/abs/2612.50338) | — |
| 2026-12-31 | [TwinRecon: Unposed Generative Reconstruction via Coupled Shape-Pointmap Diffusion](https://arxiv.org/abs/2612.50274) | SIGGRAPH 2026 |
| 2026-12-31 | [Structure-Guided Generative Diffusion: A Dyson Brownian Motion Approach](https://arxiv.org/abs/2612.50269) | — |
| 2026-12-31 | [SparkVSR++: Interactive Video Super-Resolution via Adaptive Keyframe Propagation](https://arxiv.org/abs/2612.49794) | ECCV 2026 |
| 2026-12-31 | [CulturalScenes: Do Image Generators Respect Local Cultural Norms?](https://arxiv.org/abs/2612.50873) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
