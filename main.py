#!/usr/bin/env python3
"""Entry for make.fun bounty: One Bold Line: Crypto and AI Predictions for 2027"""
import os

TEXT = "By December 2027, an AI agent will be sued for insider trading — and the SEC's first AI-enforcement action will name a model, not a person."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
