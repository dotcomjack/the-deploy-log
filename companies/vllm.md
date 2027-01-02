# vLLM in The Deploy Log

14 rows in The Deploy Log are filed under vLLM. 13 carry a publisher's date, from September 18, 2026 to January 1, 2027, and 1 is placed by its edition.

The same rows are on [the vLLM page of the record](https://deployedbyai.com/log/company/c69431b9c427/vllm/?k=repo).

## January 2027

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2027-01-01 | [vLLM Ascend v0.34.0](https://deployedbyai.com/log/c57300aaf779/vllm-ascend-v0-34-0/?k=repo) | Official stable release of vLLM Ascend v0.34.0 aligned with upstream vLLM v0.34.0, adding eight flagship models and making Model Runner V2 the sole runner. | [vLLM, vLLM Ascend v0.34.0](https://github.com/vllm-project/vllm-ascend/releases/tag/v0.34.0) |

## December 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-12-31 | [vLLM-Omni v0.36.0](https://deployedbyai.com/log/709dcff71278/vllm-omni-v0-36-0/?k=repo) | vLLM-Omni v0.36.0 adds experimental MiniCPM-o 5.5 duplex serving, Vidu S3 video pipelines, and Realtime API transcription, translation and music, with 1,055 merged changes. | [vLLM, vLLM-Omni v0.36.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.36.0) |
| 2026-12-25 | [vLLM v0.36.0](https://deployedbyai.com/log/b9759a6035a0/vllm-v0-36-0/?k=repo) | vLLM v0.36.0 lands 1,055 commits from 427 contributors, with Humming WNA16 linear at 1.1 to 3.4x end-to-end throughput and a Triton top-k/top-p sampler about 3x faster. | [vLLM, v0.36.0](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) |
| 2026-12-08 | [vLLM v0.35.0](https://deployedbyai.com/log/344007d6a980/vllm-v0-35-0/?k=repo) | vLLM v0.35.0 ships 1709 commits from 571 contributors, adding Kimi K3.1 Pro, Tencent HY4, Inkling 2, Nemotron and DeepSeek-V4.1 support, with Python 3.14, CUDA 13.2.1 and ROCm 10.1 defaults. | [vLLM, vLLM v0.35.0](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) |
| 2026-12-07 | [vLLM Ascend v0.30.0.post2](https://deployedbyai.com/log/81bab5892206/vllm-ascend-v0-30-0-post2/?k=repo) | First post release of vLLM Ascend v0.30.0 with KV Pool correctness fixes, A5 UBX and PCIe Dockerfiles, native packed MXFP4 checkpoints, and KV Pool dependencies moved to 1.3.1. | [vLLM, vLLM Ascend v0.30.0.post2](https://github.com/vllm-project/vllm-ascend/releases/tag/v0.30.0.post2) |

## November 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-11-22 | [vLLM-Omni v0.34.0](https://deployedbyai.com/log/b12e6146d6e3/vllm-omni-v0-34-0/?k=repo) | vLLM-Omni v0.34.0 rebases onto vLLM 0.34.0 with 776 merged pull requests, adding MiniMax-H3-Image, FLUX.3 (Klein), PAN2, Haru-4B and Ming-3.0 models plus distributed duplex serving. | [vLLM, vLLM-Omni v0.34.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.34.0) |
| 2026-11-16 | [vLLM v0.34.0](https://deployedbyai.com/log/7099293c90b6/vllm-v0-34-0/?k=repo) | vLLM v0.34.0 ships 10 new models, extensible KV cache on by default, and Model Runner V2 as the only GPU runner. | [vLLM, vLLM v0.34.0](https://github.com/vllm-project/vllm/releases/tag/v0.34.0) |
| 2026-11-11 | [vLLM v0.34.0rc1](https://deployedbyai.com/log/4f41cef93370/vllm-v0-34-0rc1/?k=repo) | vLLM v0.34.0rc1 is tagged, a release candidate with a bugfix for greedy\_argmax on XPU. Correction, 14 Nov 2026: this row first said it was released; its source is a GitHub tag with no published release, and none is published as of 14 Nov 2026. | [vLLM, vLLM v0.34.0rc1](https://github.com/vllm-project/vllm/releases/tag/v0.34.0rc1) |

## October 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-10-28 | [vLLM-Omni v0.32.0](https://deployedbyai.com/log/a0ae039c7fc1/vllm-omni-v0-32-0/?k=repo) | vLLM-Omni v0.32.0 adds Ray-based multi-node inference, session-aware replica placement, and multi-frontend full-duplex serving. | [vLLM, vLLM-Omni v0.32.0](https://github.com/vllm-project/vllm-omni/releases/tag/v0.32.0) |
| 2026-10-06 | [vLLM v0.31.1rc0](https://deployedbyai.com/log/6237d46a8c5c/vllm-v0-31-1rc0/?k=repo) | vLLM v0.31.1rc0 exposes cached prompt tokens by cache tier in metrics. | [vLLM, vLLM v0.31.1rc0](https://github.com/vllm-project/vllm/releases/tag/v0.31.1rc0) |

## September 2026

| Date | Row | What shipped | Source |
|---|---|---|---|
| 2026-09-23 | [vLLM v0.30.1rc0](https://deployedbyai.com/log/9d0dd820a735/vllm-v0-30-1rc0/?k=repo) | vLLM v0.30.1rc0 adds MI355 dense NVFP4 and MoRI kernel mirrors. | [vLLM, vLLM v0.30.1rc0](https://github.com/vllm-project/vllm/releases/tag/v0.30.1rc0) |
| 2026-09-22 | [vLLM v0.30.0](https://deployedbyai.com/log/75905aa7e59e/vllm-v0-30-0/?k=repo) | vLLM v0.30.0 fixes DeepGEMM CUDA 12.9 release builds. | [vLLM, vLLM v0.30.0](https://github.com/vllm-project/vllm/releases/tag/v0.30.0) |
| 2026-09-18 | [vLLM v0.30.0rc2](https://deployedbyai.com/log/3bc80132c344/vllm-v0-30-0rc2/?k=repo) | vLLM v0.30.0rc2 tagged a bugfix to avoid receive reports for notification-only requests in NIXL. | [vLLM, v0.30.0rc2](https://github.com/vllm-project/vllm/releases/tag/v0.30.0rc2) |

## Placed by their edition

1 row carries no publisher's date in the record and is listed by the date of the edition that carried it, which is not the day it shipped.

| Edition | Row | What shipped | Source |
|---|---|---|---|
| Edition 54, 2026-10-03 | [vLLM v0.31.0](https://deployedbyai.com/log/b130bd19141f/vllm-v0-31-0/?k=repo) | vLLM v0.31.0 adds a Transformers version upper bound in requirements. | [vLLM, v0.31.0: \[Misc\] Add Transformers version upper bound in requirements (#59614)](https://github.com/vllm-project/vllm/releases/tag/v0.31.0) |
