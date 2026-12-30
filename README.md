# Codex Reproducible ML Audit

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)
[![Directory](https://img.shields.io/badge/Directory-freecodexskills.top-0f766e)](https://www.freecodexskills.top)

An **ML reproducibility & data-leakage audit kit** for OpenAI Codex CLI: zero-dependency Python leakage scanner (`scripts/ml_leakage_scanner.py`), experiment hygiene `AGENTS.md`, and three structured `.agents/skills/` playbooks covering ablations, reproducibility, and GPU memory safety.

> Curated alongside the [Free Codex Skills Directory](https://www.freecodexskills.top) — discover verified Codex CLI engineering, security, and ML workflow skills.

## Quick Usage

```bash
git clone https://github.com/c1a1o1/codex-reproducible-ml-audit.git
cd codex-reproducible-ml-audit
python3 scripts/validate.py

# Scan a training script for leakage & missing seeds:
python3 scripts/ml_leakage_scanner.py tests/leaky_train.py
```

> **More in this category:** Browse **105+ free Codex Security Audits & verification skills** (866+ total in the directory) on [Free Codex Skills](https://www.freecodexskills.top/category/security-audits).

## Live Setup Guide, Interactive Tools & More

- **Setup Guide & Overview**: [Free Codex Skills — codex-reproducible-ml-audit](https://www.freecodexskills.top/tool/codex-reproducible-ml-audit)
- **Browse Category**: [Security Audits on Free Codex Skills](https://www.freecodexskills.top/category/security-audits)
- **Free Interactive Tools**: [Token Calculator, Config Generator & Quota Reset Estimator](https://www.freecodexskills.top/tools)
- **Guides & Playbooks**: [Practical setup guides on Free Codex Skills](https://www.freecodexskills.top/guides)
- **Submit or Request Custom Work**: [Submit a skill](https://www.freecodexskills.top/submit) · [Custom engineering & integrations](https://www.freecodexskills.top/custom-dev)
