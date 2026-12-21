# 语音与音频大模型 · Speech & Audio LLMs

> 把语音当成另一种 token：识别、合成与全双工对话的统一建模。

[← 返回总览](../../README.md) · [方法论](../../docs/methodology.md)

## 热度快照（自动）

| 指标 | 值 |
| --- | --- |
| 近 90 天论文数 | **767** |
| 近 30 天 / 前 30 天 | 208 / 182 |
| 环比 | **+14%** |
| 占全部论文 | 3.2% |
| 月度分布 | 2026-09:186 · 2026-10:274 · 2026-11:173 · 2026-12:134 |

## 为什么现在热

Whisper 之后开源 ASR 进入「够用」阶段，研究重心转向语音 LLM（Qwen2-Audio、GPT-4o audio）与全双工对话（Moshi、StreamingTalk）；TTS 侧 CosyVoice/VALL-E 让零样本音色克隆可用；音频理解（环境声、音乐）成为多模态的新增长点。ICASSP/Interspeech 与 ACL/NeurIPS 交叉。

**核心问题**：如何在低延迟流式设置下同时保证识别准确率与对话自然度？语音 token 与文本如何对齐才不丢信息？

## 顶会/顶刊分布（自动）

| 会议/期刊 | 论文数 | 占该方向有会议标记论文 |
| --- | ---: | ---: |
| NeurIPS | 11 | 27.5% |
| AAAI | 10 | 25.0% |
| EMNLP | 8 | 20.0% |
| ACL | 3 | 7.5% |
| TMLR | 2 | 5.0% |
| ICLR | 2 | 5.0% |
| TPAMI | 1 | 2.5% |
| NAACL | 1 | 2.5% |

> 统计口径：近 90 天、arXiv comment/journal_ref 中明确标注录用的论文。

## 代表工作

| 论文 | 会议 | 为什么重要 |
| --- | --- | --- |
| [Robust Speech Recognition via Large-Scale Weak Supervision (Whisper)](https://arxiv.org/abs/2212.04356) | ICML 2023 | 弱监督 ASR 规模化 |
| [wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations](https://arxiv.org/abs/2006.11477) | NeurIPS 2020 | 自监督语音表示奠基 |
| [Neural Codec Language Models are Zero-Shot Text to Speech Synthesizers (VALL-E)](https://arxiv.org/abs/2301.02111) | 2023 | TTS 的 LLM 化 |
| [Moshi: a speech-text foundation model for real-time dialogue](https://arxiv.org/abs/2410.00037) | 2024 | 全双工对话的开源实现 |

## 可直接复现的基线

| 基线 | 出处 | 代码 | 复现要点 |
| --- | --- | --- | --- |
| **Whisper large-v3** | OpenAI 2022 (2212.04356) | [链接](https://github.com/openai/whisper) | ASR 事实基线，多语言强 |
| **wav2vec 2.0** | 2020 (2006.11477) | [链接](https://github.com/facebookresearch/fairseq) | 自监督语音表示 |
| **CosyVoice 2** | 2024-2025 | [链接](https://github.com/FunAudioLLM/CosyVoice) | 开源 TTS/零样本克隆 |
| **VALL-E 2** | Microsoft 2024 | — | 神经编解码 TTS 代表 |
| **Qwen2-Audio** | 2024 | [链接](https://github.com/QwenLM/Qwen2-Audio) | 开源音频理解 LLM |
| **Moshi** | Kyutai 2024 | [链接](https://github.com/kyutai-labs/moshi) | 全双工语音对话 |

## Benchmark 清单

| Benchmark | 任务 | 规模 | 指标 | 获取 | 说明 |
| --- | --- | --- | --- | --- | --- |
| **LibriSpeech (test-clean/other)** | 英文 ASR | 2.6K/2.9K | WER | [链接](https://www.openslr.org/12) | 速度与精度基线 |
| **Common Voice / MLS / GigaSpeech** | 多语言 ASR | 大规模 | WER | [链接](https://commonvoice.mozilla.org/) | 多语种泛化 |
| **UTMOS / SECS** | TTS 质量 | — | MOS 预测 / 音色相似度 | [链接](https://github.com/sarulab-speech/UTMOS22) | 主观指标代理 |
| **VoiceBench / AIR-Bench** | 语音助手能力 | 多任务 | accuracy | [链接](https://github.com/MatthewCYM/VoiceBench) | 语音 LLM 综合评测 |
| **FLEURS** | 多语言 | 102 语言 | WER | [链接](https://huggingface.co/datasets/google/fleurs) | 低资源语言 |

## 复现路线

1. ASR：用 faster-whisper 在 LibriSpeech test-clean 上跑，报告 WER（统一文本归一化）
2. 多语言：FLEURS 抽 10 种语言，注意语言标签设置
3. TTS：CosyVoice 零样本克隆 10 条参考音频，用 UTMOS + SECS 评估
4. 语音 LLM：Qwen2-Audio 跑 VoiceBench 子集，固定采样率与提示模板
5. 流式：测首包延迟（TTFT）与 RTF，真实对话体验的关键
6. 音频前处理（重采样、VAD）必须固定

## 开放问题（选题候选）

- 全双工与低延迟（<300ms）
- 语音 token 的信息损失与语义-声学解耦
- 多说话人、噪声与远场
- 副语言信息（情感、语气）建模
- 版权与声音克隆滥用

## 算力与常见坑

- **算力**：Whisper large-v3 推理 1×24GB；TTS 训练需 8×A100；语音 LLM 微调 1-4×80GB。
- **坑**：WER 对文本归一化（大小写、标点、数字）极敏感，跨论文比较前必须统一；TTS 的 MOS 预测模型本身有偏。

## 最新论文（自动）

| 日期 | 论文 | 会议 |
| --- | --- | --- |
| 2026-12-18 | [PromptDub: Multimodal Director Prompts for Expressive Dubbing Resynthesis](https://arxiv.org/abs/2612.29967) | — |
| 2026-12-17 | [Chao Phraya ASR: Open Thai and Isan Speech Recognition from Public Data](https://arxiv.org/abs/2612.28904) | — |
| 2026-12-17 | [How Often Should ASR Systems Refresh Their Vocabulary? Evidence from Emerging Names and Repeated Rare Words](https://arxiv.org/abs/2612.29323) | — |
| 2026-12-17 | [Pushing the Limits of Compression: Sub-1-Bit Conformer via Variable-Rank Binary Decomposition](https://arxiv.org/abs/2612.28813) | — |
| 2026-12-17 | [Duplex-Qwen3-4B: A Full-Duplex Language Model That Listens While It Speaks](https://arxiv.org/abs/2612.28729) | — |
| 2026-12-17 | [WalawAya: A Resource-Constrained End-to-End ASR Framework for On-Device Detection of Quranic Recitation and Tajweed Errors](https://arxiv.org/abs/2612.29162) | — |
| 2026-12-17 | [Fit for Purpose? Multi-Stakeholder Perspectives on Evaluations of Language-Based AI in Policing](https://arxiv.org/abs/2612.29100) | — |
| 2026-12-17 | [DECIDE Benchmark: Decision Evaluation in Calls](https://arxiv.org/abs/2612.28106) | — |
| 2026-12-17 | [Improving Model Expressivity and Speaker Matching in Low-Latency Voice Conversion](https://arxiv.org/abs/2612.28111) | — |
| 2026-12-17 | [DIALOG DeID: Role and Privacy Aware Transcription for Clinical Interviews Beyond WER](https://arxiv.org/abs/2612.28286) | — |
| 2026-12-17 | [MMAX-ja: A Japanese Audio Benchmark that Localizes, Extends, and Audits Its Source Benchmarks](https://arxiv.org/abs/2612.28201) | — |
| 2026-12-16 | [A Controlled Dialect-Aware Benchmark for Sri Lankan Tamil Low-Resource ASR](https://arxiv.org/abs/2612.26525) | — |

---
<sub>本页「自动」区块随每日更新重算；人工区块（基线/bench/路线）来自 `content/`，欢迎提 PR 修正。</sub>
