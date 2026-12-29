---
name: ablation-experiment-design
description: Design clean one-factor-at-a-time ablation tables comparing baseline, single additions, and full configuration.
---

# Ablation Experiment Design

1. Freeze data splits, seeds, optimizer, and step budget across all variants.
2. Remove or toggle exactly one component per row; report mean ± std over >= 3 seeds.
3. Include parameter count or wall-clock time so accuracy gains are weighed against compute cost.

---
*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/codex-reproducible-ml-audit)*
