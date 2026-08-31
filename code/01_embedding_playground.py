#!/usr/bin/env python3
"""
Week 3 · Demo 1 (MUST WORK) — The Embedding Playground
=======================================================
Industrial AI (IAI-26) · Retrieval-Augmented Generation

Week 2: the model receives integers — token IDs, no meaning attached.
Tonight's new instrument: an EMBEDDING model — a learned map from text to a
point in 384-dimensional space, trained so that texts that mean similar
things land near each other. Distance becomes a measurement of meaning.

Three parts:
  A. Six sentences → six vectors → the full cosine similarity matrix,
     painted in the terminal. Paraphrases score high; the invoice and the
     Python code sit far from the bearing complaint. So does Urdu — see C.
  B. --live : type anything (shout suggestions!), watch it measured against
     the six anchors in real time. This is the whole retrieval trick,
     minus the manual.
  C. --urdu : the honest measurement. An English-trained embedding model
     scores an Urdu sentence FAR from its own English translation —
     Week 2's token tax was the vocabulary; this is the meaning tax.
     A multilingual model closes most of the gap (measured if pulled,
     otherwise the numbers recorded at prep are shown, marked as such).

Usage:
  python 01_embedding_playground.py            # part A
  python 01_embedding_playground.py --live     # part B, interactive
  python 01_embedding_playground.py --urdu     # part C
Everything runs offline once prep_week3.py has pulled the models.
"""

import argparse
import json
import os
import sys
import warnings
from pathlib import Path

import numpy as np

os.environ.setdefault("HF_HUB_DISABLE_PROGRESS_BARS", "1")
warnings.filterwarnings("ignore")

ROOT = Path(__file__).resolve().parent.parent
MODEL_DIR = ROOT / "models"
FIXTURE = ROOT / "data" / "fixtures" / "urdu_gap.json"
EN_MODEL = "all-MiniLM-L6-v2"                      # English-trained, 384-d
MULTI_MODEL = "intfloat/multilingual-e5-small"     # ~100 languages, MIT licence
MULTI_PREFIX = "query: "                           # e5 models expect this prefix

ANCHORS = [
    "The fan bearing is running hot",
    "Bearing temperature is far above normal",
    "کلن فین کا بیئرنگ گرم ہو رہا ہے",
    "Grease the girth gear every 500 hours",
    "The supplier invoice is overdue for payment",
    "def softmax(x): return exp(x) / exp(x).sum()",
]
LABELS = ["bearing hot (EN)", "bearing hot (EN, reworded)", "bearing hot (URDU)",
          "girth gear greasing", "invoice overdue", "python code"]

GREEN, DIM, RED, END = "\033[32m", "\033[2m", "\033[31m", "\033[0m"


def load(name):
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(name, cache_folder=str(MODEL_DIR))


def bar(x: float, width: int = 24) -> str:
    n = max(0, int(x * width))
    color = GREEN if x >= .6 else ("" if x >= .35 else DIM)
    return f"{color}{'█' * n}{'·' * (width - n)}{END}"


def part_a(model):
    print("\nSix sentences → the embedding model → six points in 384-dim space.")
    E = model.encode(ANCHORS, normalize_embeddings=True)
    v = E[0]
    print(f'\n  "{ANCHORS[0]}"')
    print(f"  becomes  [{', '.join(f'{x:+.3f}' for x in v[:6])}, … ×384]")
    print("  (no single number means anything — the DIRECTION is the meaning)\n")

    print("  cosine similarity, every pair:                    1.0 = same direction\n")
    head = " " * 30 + "".join(f"{i+1:>6}" for i in range(len(ANCHORS)))
    print(head)
    for i, lab in enumerate(LABELS):
        cells = ""
        for j in range(len(ANCHORS)):
            s = float(E[i] @ E[j])
            mark = f"{s:5.2f} "
            if i == j:
                mark = f"{DIM}{mark}{END}"
            elif s >= .6:
                mark = f"{GREEN}{mark}{END}"
            elif s < .25:
                mark = f"{DIM}{mark}{END}"
            cells += mark
        print(f"  {i+1}. {lab:<25} {cells}")
    print(f"""
  Read row 1: the reworded complaint scores ~{float(E[0]@E[1]):.2f} — different words,
  same direction. The invoice and the code sit far away. And row 3: the SAME
  complaint in Urdu scores only {float(E[0]@E[2]):.2f} against its own translation —
  hold that thought for part C (--urdu).""")


def part_b(model):
    E = model.encode(ANCHORS, normalize_embeddings=True)
    print("\nType anything — a complaint, a question, poetry. Ctrl-D / empty to stop.")
    while True:
        try:
            text = input("\n> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not text:
            break
        q = model.encode([text], normalize_embeddings=True)[0]
        sims = E @ q
        order = np.argsort(-sims)
        for i in order:
            print(f"   {sims[i]:5.2f} {bar(sims[i])} {LABELS[i]}")
        best = order[0]
        print(f'   nearest meaning: "{ANCHORS[best]}"')


UR_PAIRS = [
    ("The fan bearing is running hot", "کلن فین کا بیئرنگ گرم ہو رہا ہے"),
    ("What is the lubrication interval for the girth gear?",
     "گرتھ گیئر کی چکنائی کا وقفہ کیا ہے؟"),
    ("The kiln refractory needs inspection", "بھٹی کی استرکاری کو معائنے کی ضرورت ہے"),
]


EN_PARA = ("The fan bearing is running hot", "Bearing temperature is far above normal")


def part_c(model):
    print("\nThe meaning tax — a sentence and its own Urdu translation SHOULD "
          "score like a paraphrase.\n")
    en = model.encode([p[0] for p in UR_PAIRS], normalize_embeddings=True)
    ur = model.encode([p[1] for p in UR_PAIRS], normalize_embeddings=True)
    en_scores = [float(a @ b) for a, b in zip(en, ur)]
    pp = model.encode(list(EN_PARA), normalize_embeddings=True)
    en_base = float(pp[0] @ pp[1])

    multi_scores = multi_base = provenance = None
    if any("multilingual-e5-small" in p.name for p in MODEL_DIR.glob("*")):
        mm = load(MULTI_MODEL)
        def emb(ts): return mm.encode([MULTI_PREFIX + t for t in ts],
                                      normalize_embeddings=True)
        m_en, m_ur = emb([p[0] for p in UR_PAIRS]), emb([p[1] for p in UR_PAIRS])
        multi_scores = [float(a @ b) for a, b in zip(m_en, m_ur)]
        mp = emb(list(EN_PARA))
        multi_base = float(mp[0] @ mp[1])
        provenance = "measured live"
    elif FIXTURE.exists():
        fx = json.loads(FIXTURE.read_text())
        multi_scores, multi_base = fx["multilingual_scores"], fx["multilingual_baseline"]
        provenance = f"recorded at prep ({fx['date']})"

    print(f"  {'':<52}{'EN-only model':>14}"
          + (f"{'multilingual e5':>16}" if multi_scores else ""))
    print(f"  {'(baseline) an English paraphrase pair':<52}{en_base:>11.2f}   "
          + (f"{multi_base:>13.2f}" if multi_scores else ""))
    print("  " + "─" * (66 if not multi_scores else 82))
    for i, (a, _) in enumerate(UR_PAIRS):
        row = f"  {a[:50]:<52}{en_scores[i]:>11.2f} {RED}✗{END}"
        if multi_scores:
            ok = multi_scores[i] >= 0.9 * multi_base
            row += f"{multi_scores[i]:>13.2f} {(GREEN + '✓' + END) if ok else ''}"
        print(row)
    if multi_scores:
        print(f"\n  multilingual column: {provenance} — {MULTI_MODEL} (MIT licence);"
              f"\n  compare each model against ITS OWN baseline — raw scores don't"
              f"\n  transfer between models. e5 scores its Urdu pairs like paraphrases.")
    print("""
  Week 2: Urdu pays ~2.7× in TOKENS. Week 3: under an English-trained
  embedder, Urdu also loses its MEANING — retrieval over Urdu queries
  silently degrades, no error raised. The fix is a model choice, not an
  apology — and this table, run on YOUR technicians' real phrasing,
  is how you justify it before you ship.""")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true", help="part B — interactive")
    ap.add_argument("--urdu", action="store_true", help="part C — the meaning tax")
    args = ap.parse_args()
    model = load(EN_MODEL)
    if args.live:
        part_b(model)
    elif args.urdu:
        part_c(model)
    else:
        part_a(model)


if __name__ == "__main__":
    main()
