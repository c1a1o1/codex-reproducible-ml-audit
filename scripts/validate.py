#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    for s in [
        ".agents/skills/reproducibility-checklist/SKILL.md",
        ".agents/skills/ablation-experiment-design/SKILL.md",
        ".agents/skills/gpu-memory-guard/SKILL.md",
    ]:
        assert re.match(r"^---\n.*?name:.*?description:.*?\n---\n", open(os.path.join(ROOT, s), encoding="utf-8").read(), re.S)

    sc = os.path.join(ROOT, "scripts/ml_leakage_scanner.py")
    bad = subprocess.run([sys.executable, sc, os.path.join(ROOT, "tests/leaky_train.py")], text=True, capture_output=True)
    assert bad.returncode == 2, bad.stdout
    bdata = json.loads(bad.stdout)
    rules = {f["rule"] for f in bdata["findings"]}
    assert {"scaler_fit_before_split", "missing_random_seed", "hardcoded_local_path"}.issubset(rules), rules

    good = subprocess.run([sys.executable, sc, os.path.join(ROOT, "tests/clean_train.py")], text=True, capture_output=True)
    assert good.returncode == 0 and json.loads(good.stdout)["passed"] is True, good.stdout
    print("codex-reproducible-ml-audit: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
