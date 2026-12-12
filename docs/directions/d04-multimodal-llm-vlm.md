# 多模态大模型 · Multimodal LLM / VLM

> 把视觉、文档、图表接进语言模型：统一表示、指令微调与高分辨率理解。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **2,502** |
| 近 30 天 / 前 30 天 | 1,025 / 709 |
| 环比 | **+45%** |
| 占全部论文 | 10.5% |
| 月度分布 | 2026-09:509 · 2026-10:747 · 2026-11:848 · 2026-12:398 |

## 为什么现在热

开源 VLM 在 2025 年追平闭源：Qwen2.5-VL、InternVL3、LLaVA-OneVision 在 MMMU/DocVQA 上接近 GPT-4o；应用侧（GUI agent、文档解析、医疗影像）需求爆发。研究热点从「能不能看图」转向「细粒度定位、长视频、多图推理、视觉链式思考」。

**核心问题**：如何在不损失语言能力的前提下，让模型对高分辨率图像、文档与长视频做精确的视觉推理与定位？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 114 | 49.6% |
| EMNLP | 39 | 17.0% |
| AAAI | 36 | 15.7% |
| ACM MM | 15 | 6.5% |
| ECCV | 12 | 5.2% |
| ICLR | 5 | 2.2% |
| ICML | 3 | 1.3% |
| KDD | 2 | 0.9% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Visual Instruction Tuning (LLaVA)](https://arxiv.org/abs/2304.08485) | NeurIPS 2023 | 开源 VLM 的起点，视觉指令微调范式 |
| [InternVL: Scaling up Vision Foundation Models and Aligning for Generic Visual-Linguistic Tasks](https://arxiv.org/abs/2312.14238) | CVPR 2024 | 大规模视觉编码器对齐 |
| [Flamingo: a Visual Language Model for Few-Shot Learning](https://arxiv.org/abs/2204.14198) | NeurIPS 2022 | 交错图文与门控交叉注意力 |
| [Qwen2-VL: Enhancing Vision-Language Model's Perception of the World at Any Resolution](https://arxiv.org/abs/2409.12191) | arXiv 2024 | 动态分辨率与 M-RoPE |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **LLaVA-1.5 / LLaVA-OneVision** | 2023-2024 (2304.08485) | [链接](https://github.com/haotian-liu/LLaVA) | 最易复现的开源 VLM 基线，7B 单卡可训 |
| **InternVL 2.5 / 3** | 上海 AI Lab (2312.14238) | [链接](https://github.com/OpenGVLab/InternVL) | 动态高分辨率切块，文档场景强 |
| **Qwen2.5-VL** | Qwen 2025 | [链接](https://github.com/QwenLM/Qwen2.5-VL) | 开源最强通用 VLM 之一，支持视频与 grounding |
| **Idefics3** | HuggingFace 2024 | [链接](https://huggingface.co/HuggingFaceM4/Idefics3-8B-Llama3) | 完全开源数据与训练配方 |
| **GPT-4o / Gemini 2.5** | OpenAI / Google | — | 闭源上限参考 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **MMMU / MMMU-Pro** | 大学级多学科多模态 | 11.5K / 1.7K | accuracy | [链接](https://mmmu-benchmark.github.io/) | VLM 综合能力的首选 |
| **MMBench / MMStar** | 综合视觉理解 | 3K / 1.5K | accuracy | [链接](https://arxiv.org/abs/2307.06281) | MMStar 去除了语言捷径 |
| **MathVista** | 视觉数学推理 | 6.1K | accuracy | [链接](https://arxiv.org/abs/2310.02255) | 细粒度视觉推理 |
| **DocVQA / ChartQA** | 文档/图表问答 | 50K / 9.5K | ANLS / relaxed acc | [链接](https://arxiv.org/abs/2007.00398) | 分辨率与 OCR 能力的关键测试 |
| **OCRBench** | OCR 综合 | 1K | accuracy | [链接](https://github.com/Yuliang-Liu/MultimodalOCR) | 专测文字识别与理解 |
| **Video-MME / MVBench** | 视频理解 | 900 / 4K | accuracy | [链接](https://arxiv.org/abs/2405.21075) | 长视频与细粒度时序 |
| **RealWorldQA / MM-Vet** | 真实场景/综合能力 | 765 / 200+ | accuracy / GPT-4 打分 | [链接](https://mmvetbenchmark.github.io/) | MM-Vet 用 LLM judge，注意评分模型版本 |

## 复现路线

1. 底座选 LLaVA-1.5-7B 或 Qwen2.5-VL-7B，单卡 40GB（或用 4bit 训练 LoRA）
2. 用 VLMEvalKit 统一评测，固定 prompt 与解码参数（greedy）
3. 先复现 MMMU-val 与 DocVQA 基线，确认与论文差距 <2 点
4. 做消融：图像分辨率（336 vs 448 vs 动态切块）、视觉 token 数、是否加 OCR 辅助
5. 若做微调：用 LLaVA-OneVision 数据配方的一个子集，LoRA r=16 训练 1 epoch
6. 报告时必须注明评测框架版本与 prompt 模板

## 开放问题（选题候选）

- 高分辨率与长视频的 token 爆炸问题
- 视觉 grounding 与幻觉（物体不存在却描述）
- 多图/交错图文的长程推理
- 视觉链式思考是否真正带来增益
- 统一理解与生成（omni 模型）

## 算力与常见坑

- **算力**：推理 7B 需 24GB；全参微调 7B 需 8×A100；LoRA 需 1-2×40GB。
- **坑**：VLM 结果对 prompt 模板极其敏感，同一模型换模板可差 3-8 点；MMMU 的选项顺序、图像预处理（padding/切块）都会影响结果。务必用统一 harness。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-10 | [WordPin: Putting Words Back on the Page for VLM-Based Document OCR](https://arxiv.org/abs/2612.16237) | AAAI 2027 |
| 2026-12-10 | [OmniSG: Omni-modal Scene Graph Parser](https://arxiv.org/abs/2612.16466) | — |
| 2026-12-10 | [Natural Emergence of Cross-Modal Features in VLM Residual Streams](https://arxiv.org/abs/2612.17128) | — |
| 2026-12-10 | [Ensembles of Vision-Language Models for Information Extraction from Historical Archival Records](https://arxiv.org/abs/2612.16771) | — |
| 2026-12-10 | [MEDA: Medical-Oriented Activation Editing for Hallucination Mitigation in Medical Large Vision-Language Model](https://arxiv.org/abs/2612.16740) | — |
| 2026-12-10 | [Do VLMs See Space Beyond Their Own Viewpoint?](https://arxiv.org/abs/2612.16701) | — |
| 2026-12-10 | [RoCA: Recover-or-Calibrate Ambiguity-Aware Decoding for Hallucination Mitigation in Large Vision-Language Models](https://arxiv.org/abs/2612.16296) | — |
| 2026-12-10 | [Linguistic and Orientation Anchoring: Diagnosing VLM Failures in Fine-Grained Visual Matching](https://arxiv.org/abs/2612.16273) | — |
| 2026-12-10 | [STAVL-MR: Statement Verification Pretraining for Brain MRI Vision-Language Models](https://arxiv.org/abs/2612.15988) | — |
| 2026-12-10 | [Mitigating Numerical Hallucinations in LVLMs via Counting-Sensitive Visual Enhancement](https://arxiv.org/abs/2612.16722) | — |
| 2026-12-10 | [GeoFocus: Reallocating Visual Tokens to Where MLLMs Look for Training-Free Ultra-High-Resolution Remote Sensing VQA](https://arxiv.org/abs/2612.16608) | — |
| 2026-12-10 | [OmniPathBench: A Comprehensive Benchmark for Pathology MLLMs Across Visual Modalities and Clinical Tasks](https://arxiv.org/abs/2612.16976) | AAAI 2027 |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
