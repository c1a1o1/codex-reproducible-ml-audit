#!/usr/bin/env python3
"""Zero-dependency heuristic scanner for ML data leakage & reproducibility issues."""
import argparse
import json
import re
import sys

SCALER_FIT_RE = re.compile(r"\.(?:fit_transform|fit)\s*\(\s*X\b")
SPLIT_RE = re.compile(r"\btrain_test_split\s*\(")
SEED_RE = re.compile(r"(?:random_state\s*=|manual_seed\s*\(|np\.random\.seed\s*\(|random\.seed\s*\()")
HARDCODED_PATH_RE = re.compile(r"[\"'](?:/tmp/|/home/\w+/|C:\\\\Users\\\\)")


def scan_script(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()
    text = "".join(lines)
    findings = []

    fit_line = None
    split_line = None
    for idx, ln in enumerate(lines, 1):
        if fit_line is None and SCALER_FIT_RE.search(ln):
            fit_line = idx
        if split_line is None and SPLIT_RE.search(ln):
            split_line = idx
        if HARDCODED_PATH_RE.search(ln):
            findings.append({"rule": "hardcoded_local_path", "severity": "MEDIUM", "line": idx})

    if fit_line is not None and split_line is not None and fit_line < split_line:
        findings.append({
            "rule": "scaler_fit_before_split",
            "severity": "HIGH",
            "line": fit_line,
            "detail": f"fit/fit_transform on full X (L{fit_line}) before train_test_split (L{split_line})",
        })
    if not SEED_RE.search(text):
        findings.append({"rule": "missing_random_seed", "severity": "MEDIUM", "line": 0})

    high = any(f["severity"] == "HIGH" for f in findings)
    return {"file": path, "passed": not findings, "has_high": high, "findings": findings}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    args = ap.parse_args()
    res = scan_script(args.script)
    print(json.dumps(res, indent=2))
    return 0 if res["passed"] else 2


if __name__ == "__main__":
    sys.exit(main())
