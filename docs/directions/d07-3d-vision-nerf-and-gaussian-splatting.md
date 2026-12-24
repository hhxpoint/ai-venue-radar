# 3D 视觉与 3DGS/NeRF · 3D Vision, NeRF & Gaussian Splatting

> 从多视角重建到单图/文生 3D：显式高斯表示正在取代隐式场成为主流。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **1,052** |
| 近 30 天 / 前 30 天 | 461 / 272 |
| 环比 | **+70%** |
| 占全部论文 | 4.2% |
| 月度分布 | 2026-09:80 · 2026-10:302 · 2026-11:315 · 2026-12:355 |

## 为什么现在热

3D Gaussian Splatting（3DGS）以实时渲染和快速训练迅速取代 NeRF 成为重建主流，衍生出 2DGS、4DGS、动态场景与压缩方向；生成侧 LRM/TRELLIS 把「单图→3D」做成大模型范式；同时前馈重建（VGGT、DUSt3R）开始替代 COLMAP。CVPR/ICCV/SIGGRAPH 中该类论文密度极高。

**核心问题**：如何在无位姿或少视角条件下重建高质量 3D？显式高斯与隐式场的质量-效率边界在哪里？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 53 | 47.7% |
| AAAI | 25 | 22.5% |
| ICLR | 13 | 11.7% |
| SIGGRAPH | 9 | 8.1% |
| ACM MM | 3 | 2.7% |
| WWW | 3 | 2.7% |
| CVPR | 2 | 1.8% |
| IJCAI | 1 | 0.9% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [NeRF: Representing Scenes as Neural Radiance Fields for View Synthesis](https://arxiv.org/abs/2003.08934) | ECCV 2020 | 隐式表示的奠基 |
| [3D Gaussian Splatting for Real-Time Radiance Field Rendering](https://arxiv.org/abs/2308.04079) | SIGGRAPH 2023 | 显式高斯的范式转变 |
| [LRM: Large Reconstruction Model for Single Image to 3D](https://arxiv.org/abs/2311.04400) | ICLR 2024 | 前馈单图 3D 大模型 |
| [DUSt3R: Geometric 3D Vision Made Easy](https://arxiv.org/abs/2312.14132) | CVPR 2024 | 无位姿稠密重建 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **NeRF** | ECCV 2020 (2003.08934) | [链接](https://github.com/yenchenlin/nerf-pytorch) | 隐式场理论基线，训练慢但必对照 |
| **Instant-NGP** | SIGGRAPH 2022 (2201.05989) | [链接](https://github.com/NVlabs/instant-ngp) | 哈希编码，分钟级训练 |
| **3D Gaussian Splatting** | SIGGRAPH 2023 (2308.04079) | [链接](https://github.com/graphdeco-inria/gaussian-splatting) | 当前重建主流基线 |
| **2DGS** | SIGGRAPH 2024 (2403.17888) | [链接](https://github.com/hbb1/2d-gaussian-splatting) | 面元表示，几何更准 |
| **TRELLIS / LRM** | 2024 (2412.01506 / 2311.04400) | [链接](https://github.com/microsoft/TRELLIS) | 前馈 3D 生成，单图/文生 3D |
| **VGGT** | CVPR 2025 | [链接](https://github.com/facebookresearch/vggt) | 前馈多视角重建，替代 COLMAP 的方向 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **NeRF Synthetic (Blender)** | 合成物体重建 | 8 场景 | PSNR/SSIM/LPIPS | — | 最快出结果的对照集 |
| **Mip-NeRF 360** | 无界真实场景 | 9 场景 | PSNR/SSIM/LPIPS | [链接](https://arxiv.org/abs/2111.12077) | 重建主基准 |
| **Tanks & Temples / DTU** | 真实场景/多视角 | — | PSNR / Chamfer | — | 几何质量用 Chamfer distance |
| **DL3DV-10K** | 大规模前馈重建 | 10K 场景 | PSNR/位姿误差 | [链接](https://dl3dv-10k.github.io/DL3DV-10K/) | 泛化测试 |
| **Objaverse / GSO** | 3D 生成 | 800K / 1K | CLIP score / 用户研究 | [链接](https://objaverse.allenai.org/) | 生成质量缺乏统一客观指标 |
| **ScanNet++** | 室内重建 | — | PSNR/深度误差 | [链接](https://kaldir.vc.in.tum.de/scannetpp/) | 大场景挑战 |

## 复现路线

1. 用官方 3DGS 仓库在 NeRF Synthetic 的 lego 场景跑通，单卡 24GB 约 10-30 分钟
2. 固定 COLMAP 版本与位姿，比较 3DGS vs 2DGS 的 PSNR 与网格质量
3. 真实场景用 Mip-NeRF 360 的 garden 场景，注意场景尺度归一化
4. 生成侧：跑 TRELLIS 的 image-to-3D demo，用 GSO 做定量与定性对比
5. 消融：高斯数量上限、densification 策略、SH 阶数
6. 渲染速度用同一张卡测 FPS（含排序开销）

## 开放问题（选题候选）

- 少视角/无位姿重建
- 动态场景与 4D 表示
- 高斯压缩与流式传输（体积大是落地障碍）
- 生成 3D 的拓扑质量与可编辑性
- 大场景尺度下的内存与效率

## 算力与常见坑

- **算力**：3DGS 单场景 1×24GB；前馈大模型推理需 24-48GB；训练 LRM 类需 32×A100 级。
- **坑**：PSNR 对场景归一化与背景处理敏感；COLMAP 位姿质量直接决定上限，跨论文比较前要确认位姿来源一致。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-23 | [EViL: Tomographic Error-Volume-in-the-Loop Densification for 3DGS](https://arxiv.org/abs/2612.39566) | — |
| 2026-12-23 | [S$^3$C-GS: Shadow-Coded Solar Self-Calibration for Relightable Gaussian Splatting of Multi-Time UAV Scenes](https://arxiv.org/abs/2612.39461) | AAAI 2027 |
| 2026-12-23 | [VCSplat: Learning Geometry through View-Consistent Color Estimation for Feed-Forward 3D Gaussian Splatting](https://arxiv.org/abs/2612.38456) | — |
| 2026-12-23 | [SelfFence: Training-Free, Self-Calibrated Filtering for Mesh Extraction from Gaussian Splatting](https://arxiv.org/abs/2612.38340) | — |
| 2026-12-23 | [SPAR-GS: Semantic Prior-Guided Representation Allocation for Satellite Gaussian Splatting](https://arxiv.org/abs/2612.38330) | — |
| 2026-12-23 | [GoForward: Geometry- and Observation-Grounded Feed-Forward 4D Gaussian Reconstruction for Autonomous Driving](https://arxiv.org/abs/2612.38685) | — |
| 2026-12-23 | [ZPressor++: Adaptive Bottleneck-Aware Compression for Scalable Feed-Forward NVS](https://arxiv.org/abs/2612.38455) | — |
| 2026-12-23 | [GRACE: Generalizable Camera-Agnostic Ray Encoding for 3D Reconstruction](https://arxiv.org/abs/2612.38240) | — |
| 2026-12-23 | [4DCVS: Feed-Forward 4D Reconstruction of High-Speed Scenes via Complementary Vision Sensors](https://arxiv.org/abs/2612.38305) | — |
| 2026-12-23 | [Spatial Supervision from Reference Masks for 3D Hippocampal Segmentation under Limited Training Budgets](https://arxiv.org/abs/2612.39278) | — |
| 2026-12-23 | [Seeing through the instrument: Online reconstruction of occluded 3D surgical scenes via tracking-guided multimodal inpainting](https://arxiv.org/abs/2612.38309) | — |
| 2026-12-22 | [3D-Forensics: Spectral Detection of NeRF and 3D Gaussian Splatting Synthesis](https://arxiv.org/abs/2612.37198) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
