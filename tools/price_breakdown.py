#!/usr/bin/env python3
"""Cost-sheet p.2 · sections 1-2 — the numbers behind `--price`.

`02_build_the_assistant.py --price` prints the two totals. The sheet asks for
the parts they are made of, per corpus. Run:

    python tools/price_breakdown.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code"))
a = __import__("02_build_the_assistant")

IN_PRICE, QUERIES, PKR = 5.00 / 1e6, 1300, 280      # same constants as --price

CORPORA = [
    ("data/manual (plant)", "data/manual",
     "Isolation procedure - kiln ID fan bearing inspection?"),
    ("mydocs (VU regulations)", "mydocs",
     "I want to stop studying for one term because of illness - what happens to the fee I already paid?"),
]

for label, folder, query in CORPORA:
    d = ROOT / folder
    if not d.exists():
        continue
    a.MANUAL_DIR = d
    a.CORPUS_PROFILE = a.load_corpus_profile(d)
    a.GROUNDING_RULES = a.build_grounding_rules(a.CORPUS_PROFILE)

    E, chunks = a.build_index(quiet=True)
    whole = "\n\n".join(c.text for c in chunks)
    rules_t, corpus_t, query_t = (a.n_tokens(a.GROUNDING_RULES),
                                  a.n_tokens(whole), a.n_tokens(query))
    hits = a.search(query, E, chunks, k=4)
    grounded_t = a.n_tokens(a.grounded_prompt(query, hits))
    chunks_t = grounded_t - rules_t - query_t
    stuffed_t = rules_t + corpus_t + query_t
    month = lambda t: t * IN_PRICE * QUERIES * 30 * PKR

    print(f"\n{'=' * 68}\n{label}\n{'=' * 68}")
    print(f"  §1  files                       {len(set(c.source for c in chunks)):>10,}")
    print(f"  §1  sections / chunks           {len(chunks):>10,}")
    print(f"  §1  total corpus tokens         {corpus_t:>10,}")
    print(f"  §1  mean tokens per chunk       {corpus_t // len(chunks):>10,}")
    print(f"  §1  one-time embedding cost     {'PKR 0':>10}   (local model, electricity only)")
    print(f"  §2  grounding rules             {rules_t:>10,}")
    print(f"  §2  4 retrieved chunks          {chunks_t:>10,}")
    print(f"  §2  question                    {query_t:>10,}")
    print(f"  §2  ---- grounded prompt        {grounded_t:>10,}  -> PKR {month(grounded_t):>12,.0f}/month")
    print(f"  §3  stuffed (page one)          {stuffed_t:>10,}  -> PKR {month(stuffed_t):>12,.0f}/month")
    print(f"  §3  factor                      {stuffed_t / grounded_t:>10.1f}x")
    print(f"  §2  query-embedding cost        {'PKR 0':>10}   (local: ~{query_t} tokens, never leaves)")
