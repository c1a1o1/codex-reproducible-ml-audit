---
name: reproducibility-checklist
description: Verify an ML experiment pipeline pins random seeds, isolates test splits, and logs reproducible metadata.
---

# Reproducibility Checklist

1. Run `python3 scripts/ml_leakage_scanner.py <train.py>`.
2. Confirm preprocessing fits strictly inside the training fold or sklearn `Pipeline`.
3. Record dataset hash, Python/PyTorch versions, seed, and exact CLI command alongside metrics.
