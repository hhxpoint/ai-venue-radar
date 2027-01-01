# 3D 视觉与 3DGS/NeRF · 3D Vision, NeRF & Gaussian Splatting

> 从多视角重建到单图/文生 3D：显式高斯表示正在取代隐式场成为主流。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **1,031** |
| 近 30 天 / 前 30 天 | 418 / 330 |
| 环比 | **+27%** |
| 占全部论文 | 4.5% |
| 月度分布 | 2026-10:272 · 2026-11:315 · 2026-12:444 |

## 为什么现在热

3D Gaussian Splatting（3DGS）以实时渲染和快速训练迅速取代 NeRF 成为重建主流，衍生出 2DGS、4DGS、动态场景与压缩方向；生成侧 LRM/TRELLIS 把「单图→3D」做成大模型范式；同时前馈重建（VGGT、DUSt3R）开始替代 COLMAP。CVPR/ICCV/SIGGRAPH 中该类论文密度极高。

**核心问题**：如何在无位姿或少视角条件下重建高质量 3D？显式高斯与隐式场的质量-效率边界在哪里？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 48 | 41.0% |
| AAAI | 31 | 26.5% |
| ICLR | 18 | 15.4% |
| SIGGRAPH | 8 | 6.8% |
| CVPR | 3 | 2.6% |
| ACM MM | 3 | 2.6% |
| TPAMI | 2 | 1.7% |
| WWW | 2 | 1.7% |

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
| 2026-12-31 | [Online-Instant2DGS: Persistent, Oriented, and Transactional 2D Gaussian Splatting for High-Speed Online Surface Mapping](https://arxiv.org/abs/2612.49609) | — |
| 2026-12-30 | [What Honest Evaluation Changes in Few-View Gaussian Splatting: Poses, Protocols and Geometry](https://arxiv.org/abs/2612.47553) | — |
| 2026-12-30 | [Lightning-GS: Geometry-Guided LiDAR-Camera 3D Gaussian Splatting for Novel View Synthesis](https://arxiv.org/abs/2612.48734) | — |
| 2026-12-30 | [Hiding in Plain Sight: Test-Time Invisible Watermark Attack in Feed-Forward 3D Gaussian Splatting](https://arxiv.org/abs/2612.48688) | — |
| 2026-12-30 | [Evaluating Compression Techniques for 3D Gaussian Splatting-based Immersive Scene Streaming over 5G/B5G Networks](https://arxiv.org/abs/2612.49141) | — |
| 2026-12-30 | [ChartSplat: Local Geometry from Correspondences for Feedforward Gaussian Splatting](https://arxiv.org/abs/2612.48076) | AAAI 2027 |
| 2026-12-30 | [Multi-Light Relightable Gaussian Splatting with Phong Reflectance from in-the-wild images](https://arxiv.org/abs/2612.47945) | — |
| 2026-12-30 | [HighVisc-GS: Physics-Aware Simulation of Highly Viscous Materials with 3D Gaussian Splatting](https://arxiv.org/abs/2612.47900) | — |
| 2026-12-30 | [MoSt-GS: Physics-Based Monocular Reconstruction of Motion and Internal Stress with Gaussian Splatting](https://arxiv.org/abs/2612.47768) | — |
| 2026-12-30 | [Patronus: Lighting as Geometric Supervision for 3D Gaussian Splatting](https://arxiv.org/abs/2612.47729) | — |
| 2026-12-30 | [Monotone Camera Response Calibration for HDR 3D Reconstruction](https://arxiv.org/abs/2612.49401) | — |
| 2026-12-30 | [A Unified 3D Generation Model for the Agent Era](https://arxiv.org/abs/2612.49085) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
