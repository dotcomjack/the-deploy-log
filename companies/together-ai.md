# Together AI in The Deploy Log

22 rows in The Deploy Log are filed under Together AI. Every one carries a publisher's date, from September 29, 2026 to December 15, 2026.

The same rows are on [the Together AI page of the record](https://deployedbyai.com/log/company/e4dcca255aac/together-ai/?k=repo).

## December 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-12-15 | [DeepSeek-V4.1-Flash on Together](https://deployedbyai.com/log/efb624856591/deepseek-v4-1-flash-on-together/?k=repo) | deepseek-ai/DeepSeek-V4.1-Flash-1214 is now available on serverless with 1,000,000 context, FP4 quantization, function calling, structured outputs, at <span>$</span>0.24 input / <span>$</span>0.96 output / <span>$</span>0.0048 cached input per 1M tokens. | [Together AI, DeepSeek-V4.1-Flash on Together](https://docs.together.ai/docs/changelog#december-15-2026) |
| 2026-12-10 | [DeepSeek-V4.1-Flash on serverless](https://deployedbyai.com/log/0b66651ea191/deepseek-v4-1-flash-on-serverless/?k=repo) | deepseek-ai/DeepSeek-V4.1-Flash-1017-spot is now available on serverless with 1,000,000 context length, NVFP4 quantization, function calling, structured outputs, at <span>$</span>0.20 input / <span>$</span>0.80 output / <span>$</span>0.004 cached input per 1M tokens. | [Together AI, DeepSeek-V4.1-Flash on serverless](https://docs.together.ai/docs/changelog#december-10-2026) |
| 2026-12-07 | [Together post-training LoRA rank 64](https://deployedbyai.com/log/56b132c2189c/together-post-training-lora-rank-64/?k=repo) | Post-training for DeepSeek V4.1 Flash now allows LoRA rank up to 64, up from 32, and each generator replica uses 4 GPUs instead of 8, billed at the lower count. | [Together AI, Together post-training LoRA rank 64](https://docs.together.ai/docs/changelog#december-7-2026) |
| 2026-12-05 | [StepFun Step 5 on Together](https://deployedbyai.com/log/0c960b96fcac/stepfun-step-5-on-together/?k=repo) | Step 5 is available on Together Serverless Inference as stepfun-ai/Step-5 with a 1M-token context at <span>$</span>1.00 per 1M input, <span>$</span>0.10 cached input and <span>$</span>2.70 per 1M output tokens. | [Together AI, StepFun Step 5 on Together](https://www.together.ai/blog/step-5-api) |
| 2026-12-04 | [Kimi K3.1 Pro on Together](https://deployedbyai.com/log/22afb209a7a2/kimi-k3-1-pro-on-together/?k=repo) | moonshotai/Kimi-K3.1-Pro is now supported on serverless inference through the Messages API and Responses API. | [Together AI, Kimi K3.1 Pro on Together](https://docs.together.ai/docs/changelog#december-4-2026) |
| 2026-12-02 | [Nemotron 3.5 Super VL fine-tuning](https://deployedbyai.com/log/890115fea9b6/nemotron-3-5-super-vl-fine-tuning/?k=repo) | Together AI now supports fine-tuning nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B on image and text data. | [Together AI, Nemotron 3.5 Super VL fine-tuning](https://docs.together.ai/docs/changelog#december-2-2026) |
| 2026-12-01 | [Together Python SDK and CLI](https://deployedbyai.com/log/d9f6cd03c0ee/together-python-sdk-and-cli/?k=repo) | Together Python SDK and CLI 3.6.0 adds tg endpoints update --detach to remove a deployment from an A/B test or shadow experiment without starting a rollout. | [Together AI, Together Python SDK and CLI](https://docs.together.ai/docs/changelog#december-1-2026) |

## November 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-11-25 | [Together Python SDK and CLI 3.5.0](https://deployedbyai.com/log/1d7ac22ef782/together-python-sdk-and-cli-3-5-0/?k=repo) | Together Python SDK and CLI 3.5.0 lets tg endpoints ab and tg endpoints shadow take the same placement flags as deploy, via --placement or inline --placement.regions and --placement.constraint. | [Together AI, Together Python SDK and CLI 3.5.0](https://docs.together.ai/docs/changelog#november-25-2026) |
| 2026-11-24 | [Together AI preemptible compute](https://deployedbyai.com/log/e5c4f1b697d1/together-ai-preemptible-compute/?k=repo) | Preemptible compute is generally available for Kubernetes and Slurm GPU clusters, usable alongside standard nodes or as a preemptible-only cluster that keeps its shared volumes when Together reclaims every node. | [Together AI, Together AI preemptible compute](https://docs.together.ai/docs/changelog#november-24-2026) |
| 2026-11-20 | [Hosted Grafana for dedicated endpoints](https://deployedbyai.com/log/fd93e3812139/hosted-grafana-for-dedicated-endpoints/?k=repo) | Every project with an active dedicated endpoint deployment gets a Together AI-hosted Grafana dashboard showing request rates, error ratios, latency by layer, token throughput and KV cache utilization. | [Together AI, Hosted Grafana for dedicated endpoints](https://docs.together.ai/docs/changelog#november-4-2026) |
| 2026-11-20 | [Nemotron ASR dedicated endpoints](https://deployedbyai.com/log/20dd66ad0b1b/nemotron-asr-dedicated-endpoints/?k=repo) | nvidia/nemotron-3-asr-streaming-0.6b and nvidia/nemotron-3.5-asr-streaming-0.6b speech-to-text models are now available for deployment on dedicated endpoints. | [Together AI, Nemotron ASR dedicated endpoints](https://docs.together.ai/docs/changelog#november-11-2026) |
| 2026-11-20 | [Ripple-65B-Preview dedicated](https://deployedbyai.com/log/9eb0e081d9c8/ripple-65b-preview-dedicated/?k=repo) | ricursive-ai/Ripple-65B-Preview is now available for deployment on dedicated endpoints. | [Together AI, Ripple-65B-Preview dedicated](https://docs.together.ai/docs/changelog#november-7-2026) |
| 2026-11-20 | [Together Python SDK and CLI 3.3.0](https://deployedbyai.com/log/54f9f7b0599f/together-python-sdk-and-cli-3-3-0/?k=repo) | Together Python SDK and CLI 3.3.0 adds Tinker 0.39.0 compatibility, per-datum log-probabilities from forward\_backward, and Jig deployment placement\_group and regions settings. | [Together AI, Together Python SDK and CLI 3.3.0](https://docs.together.ai/docs/changelog#november-18-2026) |
| 2026-11-20 | [Whisper Large v3, Qwen3-TTS serverless](https://deployedbyai.com/log/447a3a9f2840/whisper-large-v3-qwen3-tts-serverless/?k=repo) | openai/whisper-large-v3 speech-to-text at $0.0015 per audio minute and Qwen3-TTS-12Hz-1.7B-CustomVoice text-to-speech are now available on serverless. | [Together AI, Whisper Large v3, Qwen3-TTS serverless](https://docs.together.ai/docs/changelog#october-30-2026) |
| 2026-11-19 | [Tencent Hy4 on Together AI](https://deployedbyai.com/log/322596788f19/tencent-hy4-on-together-ai/?k=repo) | Tencent Hy4 is now available on serverless with 1,048,576 context length and pricing of <span>$</span>0.834 input / <span>$</span>2.501 output per 1M tokens. | [Together AI, Tencent Hy4 on Together AI](https://docs.together.ai/docs/changelog#november-19-2026) |
| 2026-11-18 | [Together Python SDK and CLI 3.2.0](https://deployedbyai.com/log/5d55e65b8153/together-python-sdk-and-cli-3-2-0/?k=repo) | Version 3.2.0 adds rollout capacity budgets, config revision lookup, shared volumes in scripted cluster creates, and attached model resources that keep running. | [Together AI, Together Python SDK and CLI 3.2.0](https://docs.together.ai/docs/changelog#november-16-2026) |
| 2026-11-17 | [Nemotron 3.5 fine-tuning](https://deployedbyai.com/log/e3cfb49abada/nemotron-3-5-fine-tuning/?k=repo) | NVIDIA Nemotron 3.5 Lightning 30B and Super VL 120B are now available for fine-tuning. | [Together AI, Nemotron 3.5 fine-tuning](https://docs.together.ai/docs/changelog#november-17-2026) |
| 2026-11-16 | [Inkling-2-Small on serverless](https://deployedbyai.com/log/c040a32a1991/inkling-2-small-on-serverless/?k=repo) | thinkingmachines/Inkling-2-Small is now available on serverless with 1,048,576 context length and pricing from $0.30 input per 1M tokens. | [Together AI, Inkling-2-Small on serverless](https://docs.together.ai/docs/changelog#november-12-2026) |

## October 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-10-15 | [Meta Muse Spark Open on Together AI](https://deployedbyai.com/log/601676f0dc85/meta-muse-spark-open-on-together-ai/?k=repo) | Meta Muse Spark Open is now live on Together AI. | [Together AI, Meta Muse Spark Open on Together AI](https://www.together.ai/blog/meta-muse-spark-open) |

## September 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-09-30 | [Together AI LoRA rank limit](https://deployedbyai.com/log/1d67a35d5fb7/together-ai-lora-rank-limit/?k=repo) | Together AI now allows LoRA adapters with rank up to 128, up from 64. | [Together AI, Together AI LoRA rank limit](https://docs.together.ai/docs/changelog#september-29-2026) |
| 2026-09-30 | [Together Link beta](https://deployedbyai.com/log/965892076399/together-link-beta/?k=repo) | Together Link beta runs six coding agents on Together AI models on macOS and Linux, installable with one command. | [Together AI, Together Link beta](https://docs.together.ai/docs/changelog#october-1-2026) |
| 2026-09-29 | [TogetherLink beta](https://deployedbyai.com/log/4609b8f64835/togetherlink-beta/?k=repo) | TogetherLink beta runs Claude Code, Codex, and desktop apps on Together AI models with automatic routing, cost tracking, and headless mode. | [Together AI, TogetherLink beta](https://docs.together.ai/docs/changelog#september-24-2026) |
