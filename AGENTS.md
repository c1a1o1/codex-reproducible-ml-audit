# AGENTS.md — Reproducible ML Rules

- Fit scalers, vectorizers, and imputers strictly on `X_train`, never before `train_test_split`.
- Pin explicit seeds (`random.seed`, `np.random.seed`, `torch.manual_seed`) for every run.
- Log exact hyperparameters, git SHA, dataset checksum, and validation metrics—never select models on the test set.
- Keep physical batch size safe for available VRAM; prefer gradient accumulation + `torch.cuda.empty_cache()` between phases.

---
*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/codex-reproducible-ml-audit)*
