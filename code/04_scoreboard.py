#!/usr/bin/env python3
"""
Week 3 · Demo 4 (THE LAB) — The Scoreboard
===========================================
Industrial AI (IAI-26) · Retrieval-Augmented Generation

Retrieval quality as a NUMBER, not an opinion. Four methods, 40 labelled
questions, three metrics:

  recall@1   the right section is the FIRST thing retrieved
  recall@5   the right section is somewhere in the top five
  MRR        mean reciprocal rank — 1/rank of the right section, averaged

Plus the honesty metric: on 5 questions whose answers are NOT in the manual,
does the dense score stay below the refusal floor?

The answer key was written before any search ran (eval/questions.jsonl —
labels are code; if you think a label is wrong, that's a real finding).

Usage:
  python 04_scoreboard.py                      # full scoreboard on the plant manual
  python 04_scoreboard.py --no-rerank          # skip the cross-encoder column
  python 04_scoreboard.py --sweep              # chunk-size sweep (dense only)
  python 04_scoreboard.py --corpus mydocs/ --questions myq.jsonl
                                               # YOUR documents, YOUR questions
                                               # (mydocs/ must use the same
                                               #  '## [ID] Title · Manual p. N'
                                               #  section headers)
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

sys.path.insert(0, str(Path(__file__).resolve().parent))
assistant = __import__("02_build_the_assistant")
three = __import__("03_three_ways")

ROOT = Path(__file__).resolve().parent.parent
FLOOR = assistant.FLOOR


def load_questions(path: Path):
    rows = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    return ([r for r in rows if r["gold"]], [r for r in rows if not r["gold"]])


def rank_of(ranking, chunks, row, depth=10):
    """Rank of the first acceptable section (gold or also_ok) in the top `depth`."""
    ok = {row["gold"], *row.get("also_ok", [])}
    for pos, idx in enumerate(ranking[:depth], 1):
        if chunks[idx].sid in ok:
            return pos
    return None


def evaluate(positives, negatives, E, chunks, bm25, do_rerank=True):
    methods = ["bm25", "dense", "hybrid"] + (["hybrid+rerank"] if do_rerank else [])
    ranks = {m: [] for m in methods}
    per_q = []
    for row in positives:
        res = three.three_ways(row["q"], E, chunks, bm25, do_rerank)
        entry = {"q": row["q"], "type": row["type"]}
        for m in methods:
            r = rank_of(res[m], chunks, row)
            ranks[m].append(r)
            entry[m] = r
        per_q.append(entry)

    table = {}
    for m in methods:
        rs = ranks[m]
        table[m] = {
            "recall@1": sum(1 for r in rs if r == 1) / len(rs),
            "recall@5": sum(1 for r in rs if r and r <= 5) / len(rs),
            "MRR":      sum(1 / r for r in rs if r) / len(rs),
        }

    refusals = []
    for row in negatives:
        top = assistant.search(row["q"], E, chunks, k=1)[0]
        refusals.append({"q": row["q"], "top_score": round(top[0], 3),
                         "top_sid": top[1].sid, "refused": top[0] < FLOOR})
    return table, refusals, per_q


def print_scoreboard(table, refusals, n_pos):
    print(f"\n  THE SCOREBOARD — {n_pos} labelled questions, answers written first")
    print("  " + "─" * 62)
    print(f"  {'method':<16}{'recall@1':>10}{'recall@5':>10}{'MRR':>8}")
    print("  " + "─" * 62)
    for m, row in table.items():
        print(f"  {m:<16}{row['recall@1']:>9.0%} {row['recall@5']:>9.0%} {row['MRR']:>8.2f}")
    print("  " + "─" * 62)
    ref_ok = sum(1 for r in refusals if r["refused"])
    print(f"\n  honesty check — {len(refusals)} questions whose answer is NOT in the manual:")
    for r in refusals:
        verdict = "refused ✓" if r["refused"] else f"NOT refused (pulled {r['top_sid']})"
        print(f"    {r['top_score']:.3f}  {verdict:<34s} {r['q'][:44]}")
    print(f"  floor {FLOOR:.2f} → refused {ref_ok}/{len(refusals)} "
          f"(the citation rule in the prompt is the second layer)")


def write_md(table, refusals, per_q, path: Path):
    lines = ["# Week 3 scoreboard — retrieval quality, measured",
             "", "| method | recall@1 | recall@5 | MRR |", "|---|---|---|---|"]
    for m, row in table.items():
        lines.append(f"| {m} | {row['recall@1']:.0%} | {row['recall@5']:.0%} | {row['MRR']:.2f} |")
    lines += ["", f"Refusal floor {FLOOR:.2f}: refused "
              f"{sum(1 for r in refusals if r['refused'])}/{len(refusals)} out-of-manual questions.",
              "", "## Per-question ranks (None = not in top 10)", "",
              "| type | q | " + " | ".join(k for k in per_q[0] if k not in ("q", "type")) + " |",
              "|---|---|" + "---|" * (len(per_q[0]) - 2)]
    for e in per_q:
        cells = " | ".join(str(e[k]) for k in e if k not in ("q", "type"))
        lines.append(f"| {e['type']} | {e['q'][:58]} | {cells} |")
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\n  written → {path.relative_to(ROOT)}")


def sweep(positives, bm25_texts):
    """Chunk size is measured on YOUR corpus, not copied from a blog post."""
    print("\n  chunk-size sweep (dense retrieval, recall@5):")
    print(f"  {'chunking':<22}{'chunks':>7}{'recall@5':>10}")
    for words, label in [(80, "~80 words +overlap"), (160, "~160 words +overlap"),
                         (0, "whole sections")]:
        E, chunks = assistant.build_index(chunk_words=words, quiet=True)
        hits = 0
        for row in positives:
            ranking = list(np.argsort(-(E @ assistant.embedder().encode(
                [row["q"]], normalize_embeddings=True)[0])))
            if rank_of(ranking, chunks, row, depth=5):
                hits += 1
        print(f"  {label:<22}{len(chunks):>7}{hits / len(positives):>9.0%}")
    print("  (the manual's own sections win here — layout-aware beats fixed-size"
          "\n   on documents that HAVE a layout. Measure again on yours.)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", type=Path, help="a folder of YOUR .md documents")
    ap.add_argument("--questions", type=Path,
                    default=ROOT / "eval" / "questions.jsonl")
    ap.add_argument("--no-rerank", action="store_true")
    ap.add_argument("--sweep", action="store_true")
    args = ap.parse_args()

    if args.corpus:
        assistant.MANUAL_DIR = args.corpus          # same pipeline, your documents
    positives, negatives = load_questions(args.questions)
    E, chunks = assistant.build_index(quiet=True)
    print(f"corpus: {len(chunks)} chunks · questions: {len(positives)} answerable "
          f"+ {len(negatives)} out-of-corpus")

    if args.sweep:
        sweep(positives, None)
        return

    bm25 = three.BM25([c.embed_text() for c in chunks])
    table, refusals, per_q = evaluate(positives, negatives, E, chunks, bm25,
                                      do_rerank=not args.no_rerank)
    print_scoreboard(table, refusals, len(positives))
    assistant.OUT_DIR.mkdir(exist_ok=True)
    write_md(table, refusals, per_q, assistant.OUT_DIR / "scoreboard.md")


if __name__ == "__main__":
    main()
