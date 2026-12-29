# 视频生成与理解 · Video Generation & Understanding

> 从「生成像样的几帧」到「物理合理的长视频」：时空建模与评测是核心瓶颈。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **990** |
| 近 30 天 / 前 30 天 | 387 / 303 |
| 环比 | **+28%** |
| 占全部论文 | 4.2% |
| 月度分布 | 2026-09:30 · 2026-10:287 · 2026-11:325 · 2026-12:348 |

## 为什么现在热

Sora 之后开源迅速跟进：CogVideoX、HunyuanVideo、Wan2.1 让 720p/5s 生成进入消费级显卡可达范围；同时视频理解侧 Video-MME、LongVideoBench 推动长视频时序推理。研究热点是物理合理性、长时序一致性、可控生成（轨迹/相机）与高效推理（蒸馏、稀疏注意力）。

**核心问题**：如何让生成视频在长时间跨度上保持物体恒常性与物理规律？如何客观评测视频质量与语义对齐？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 44 | 46.3% |
| AAAI | 21 | 22.1% |
| ICLR | 12 | 12.6% |
| WWW | 7 | 7.4% |
| ACM MM | 6 | 6.3% |
| ECCV | 2 | 2.1% |
| IJCV | 1 | 1.1% |
| SIGGRAPH | 1 | 1.1% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Sora 技术报告 / Video generation models as world simulators](https://openai.com/index/video-generation-models-as-world-simulators/) | OpenAI 2024 | 时空 patch + DiT 的规模化示范 |
| [CogVideoX: Text-to-Video Diffusion Models with An Expert Transformer](https://arxiv.org/abs/2408.06072) | ICLR 2025 | 开源 3D VAE + 专家 Transformer |
| [Latte: Latent Diffusion Transformer for Video Generation](https://arxiv.org/abs/2401.03048) | 2024 | 开源 DiT 视频生成基线 |
| [VideoMAE V2: Scaling Video Masked Autoencoders](https://arxiv.org/abs/2303.16727) | CVPR 2023 | 双掩码 + 渐进训练，理解侧强基线 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **CogVideoX-5B** | 智谱 2024 | [链接](https://github.com/THUDM/CogVideo) | 开源可商用，单卡 24GB 可推理 |
| **HunyuanVideo** | 腾讯 2024 | [链接](https://github.com/Tencent/HunyuanVideo) | 13B DiT，质量接近闭源，需 60GB+ |
| **Wan2.1 / 2.2** | 阿里 2025 | [链接](https://github.com/Wan-Video/Wan2.1) | 消费级显卡友好（1.3B 版本） |
| **Open-Sora 2.0** | HPC-AI Tech 2025 | [链接](https://github.com/hpcaitech/Open-Sora) | 完整开源训练配方与数据管线 |
| **VideoMAEv2 / InternVideo2** | 2023-2024 | [链接](https://github.com/OpenGVLab/InternVideo) | 视频理解侧强基线 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **VBench / VBench-2.0** | 视频生成多维评测 | 16+ 维度 | 加权总分 | [链接](https://vchitect.github.io/VBench-project/) | 目前最常用的生成评测套件 |
| **GenEval (video 版)** | 组合式生成对齐 | — | per-prompt acc | [链接](https://github.com/djghosh13/geneval) | 原为图像，视频版关注对象/数量/关系 |
| **Video-MME** | 长视频理解 | 900 视频 / 2.7K 题 | accuracy | [链接](https://video-mme.github.io/) | 短/中/长三档，含字幕与无字幕 |
| **MVBench** | 时序理解 | 4K | accuracy | [链接](https://github.com/OpenGVLab/Ask-Anything) | 20 类时序任务 |
| **LongVideoBench / EgoSchema** | 长视频/第一视角 | — | accuracy | [链接](https://arxiv.org/abs/2408.07820) | 考长程检索与因果 |
| **Something-Something V2** | 细粒度动作 | 220K | top-1 | [链接](https://developer.qualcomm.com/software/ai-datasets/something-something) | 理解侧传统强基准 |

## 复现路线

1. 推理侧：用 diffusers 跑 CogVideoX-2B/5B，固定 seed、分辨率、帧数、guidance scale
2. 评测：用 VBench 官方脚本，至少报告 4 个核心维度（subject consistency、motion smoothness、aesthetic、semantic）
3. 理解侧：用 Qwen2.5-VL 或 InternVL2.5 跑 Video-MME，固定抽帧数（如 32/64）
4. 消融：抽帧策略、分辨率、是否加字幕，对理解任务影响最大
5. 生成改进：先试稀疏注意力或蒸馏步数（50→8 步），比较 VBench 掉点
6. 全流程记录 GPU 型号与推理时长

## 开放问题（选题候选）

- 物理规律与长程一致性（物体消失、形变）
- 视频评测的可信度：VBench 与人类判断的相关性
- 可控生成：相机轨迹、角色身份保持
- 实时生成与长视频外推
- 理解侧的长视频 token 压缩

## 算力与常见坑

- **算力**：生成 5B 模型 480p 5s ≈ 1-2 分钟/条（A100）；13B 需 60GB+。理解侧 7B 视频模型单卡 24-40GB。
- **坑**：生成评测的主观性与随机性都很高，单条视频不能说明问题，至少 100 条 prompt；VBench 各维度权重不同，跨论文比较要看分项。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-28 | [Does Representation Alignment Make Video Diffusion Models Understand Intuitive Physics Better?](https://arxiv.org/abs/2612.44044) | — |
| 2026-12-28 | [CodeWorld-Bench: Evaluating Code-to-Video Pipelines from Scene Construction to Video Synthesis](https://arxiv.org/abs/2612.45348) | — |
| 2026-12-28 | [WanDrive: Factorized Conditioning for Multi-View Driving Video Generation](https://arxiv.org/abs/2612.44723) | — |
| 2026-12-28 | [PaceKV: Progressive Coding of Shared Activations for Autoregressive Video Diffusion](https://arxiv.org/abs/2612.44317) | — |
| 2026-12-28 | [Beyond Simplified Scenarios: Diagnosing Commonsense Violations in Production-Oriented Video Generation](https://arxiv.org/abs/2612.44258) | — |
| 2026-12-28 | [Grounding is Not Evidence: Measuring Evidence Support in Grounded Video Question Answering](https://arxiv.org/abs/2612.44986) | — |
| 2026-12-28 | [Video LLMs Can Read a Wall Clock but Cannot Run a Stopwatch: How Duration Priors Override Timestamp Grounding](https://arxiv.org/abs/2612.44445) | — |
| 2026-12-28 | [SurgMotion-V2: A Video-Native Paradigm for Hour-Scale Multimodal Surgical Video Understanding](https://arxiv.org/abs/2612.44131) | — |
| 2026-12-28 | [CodeVFX: Programmable Proxies for Controllable and Editable Visual Effects](https://arxiv.org/abs/2612.44984) | — |
| 2026-12-28 | [Hearing Where It Is Seen: Training-free Joint Generation of 360-degree Video and Object-level Spatial Audio for Virtual Reality](https://arxiv.org/abs/2612.44450) | — |
| 2026-12-28 | [Demystifying Spatiotemporal Scaling Laws of Multimodal Video Embeddings](https://arxiv.org/abs/2612.44878) | — |
| 2026-12-27 | [ReCollage: Self-Supervised Token Collages as Memory for Controllable Video Generation](https://arxiv.org/abs/2612.43692) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
