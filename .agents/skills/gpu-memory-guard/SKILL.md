---
name: gpu-memory-guard
description: Prevent CUDA OOM and shared-GPU desktop freezes using bounded batch sizes, gradient accumulation, and cleanup hooks.
---

# GPU Memory Guard

- Check free VRAM before launching jobs and reserve >= 512 MiB–1 GiB headroom on shared hosts.
- Prefer small physical batch size with gradient accumulation and mixed precision (`bf16`/`fp16`).
- Free intermediate tensors and call `torch.cuda.empty_cache()` between training and evaluation stages.

---
*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/codex-reproducible-ml-audit)*
