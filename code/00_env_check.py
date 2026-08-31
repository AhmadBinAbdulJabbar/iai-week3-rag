#!/usr/bin/env python3
"""
Week 3 · Environment check — run this BEFORE class. Green means ready.
======================================================================
Industrial AI (IAI-26) · Retrieval-Augmented Generation

    conda activate iai-week3
    python code/00_env_check.py

One env per project. Base stays clean. Verify before you trust — same
ritual as Week 2, new environment. If anything is red, run
`python prep_week3.py` (with internet) and check again.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GREEN, RED, END = "\033[32m", "\033[31m", "\033[0m"
failures = 0


def check(label, fn):
    global failures
    try:
        detail = fn() or ""
        print(f"  {GREEN}[OK]{END}   {label:<38} {detail}")
    except Exception as e:
        failures += 1
        print(f"  {RED}[FAIL]{END} {label:<38} {e}")


def python_version():
    v = sys.version_info
    assert (v.major, v.minor) >= (3, 10), f"need 3.10+, found {v.major}.{v.minor}"
    return f"{v.major}.{v.minor}.{v.micro}"


def numpy_ok():
    import numpy as np
    return np.__version__


def torch_ok():
    import torch
    dev = "mps" if torch.backends.mps.is_available() else "cpu"
    return f"{torch.__version__} ({dev})"


def st_ok():
    import sentence_transformers
    return sentence_transformers.__version__


def models_ok():
    hits = [p.name for p in (ROOT / "models").glob("models--*")]
    assert any("all-MiniLM-L6-v2" in h for h in hits), "embedder not pulled — run prep_week3.py"
    assert any("ms-marco" in h for h in hits), "reranker not pulled — run prep_week3.py"
    return f"{len(hits)} model(s) cached locally"


def corpus_ok():
    sys.path.insert(0, str(ROOT / "code"))
    m = __import__("02_build_the_assistant")
    chunks = m.parse_manual()
    assert len(chunks) >= 55, f"only {len(chunks)} sections parsed"
    return f"{len(chunks)} manual sections"


def questions_ok():
    import json
    rows = [json.loads(l) for l in
            (ROOT / "eval" / "questions.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert len(rows) == 40, f"expected 40 questions, found {len(rows)}"
    return "40 labelled questions"


def out_ok():
    (ROOT / "out").mkdir(exist_ok=True)
    probe = ROOT / "out" / ".write_probe"
    probe.write_text("ok")
    probe.unlink()
    return "writable"


print(f"\nWeek 3 environment check — {ROOT.name}/\n")
check("Python 3.10+", python_version)
check("numpy", numpy_ok)
check("torch", torch_ok)
check("sentence-transformers", st_ok)
check("models pulled to models/", models_ok)
check("plant manual parses", corpus_ok)
check("eval questions", questions_ok)
check("out/ writable", out_ok)

print(f"\n{'  all green — see you Friday.' if not failures else f'  {failures} check(s) red — run prep_week3.py, then ask in Discord #week3.'}\n")
sys.exit(1 if failures else 0)
