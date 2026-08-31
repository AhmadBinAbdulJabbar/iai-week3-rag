#!/usr/bin/env python3
"""
Week 3 · Demo 3 (MUST WORK) — Three Ways to Search the Same Manual
===================================================================
Industrial AI (IAI-26) · Retrieval-Augmented Generation

Three technician questions, three search methods, one uncomfortable lesson:

  Q1  "OIL-VG68-209 change interval"
      exact part number → BM25 (1970s, counts words) wins;
      the embedding model drifts to the WRONG oil page.
  Q2  "banging noises from the preheater tower while the kiln warms up"
      no shared words with the answer → embeddings win;
      BM25 fetches the generic tower page.
  Q3  "sight glass level check fan stopped or running which is correct"
      BOTH rank the right section fifth. Hybrid fusion + a cross-encoder
      reranker puts it first.

Every ranking on screen is computed live, offline, on the plant manual.
The BM25 here is written from scratch below (~30 lines) — Okapi BM25
(Robertson et al., TREC-3, 1994; the idf idea goes back to Robertson &
Spärck Jones, 1976) — the same formula that still runs inside
Elasticsearch/OpenSearch.

Usage:
  python 03_three_ways.py                 # the three story queries
  python 03_three_ways.py --query "..."   # any question, all three ways
  python 03_three_ways.py --no-rerank     # skip the cross-encoder (faster)
"""

import argparse
import collections
import math
import os
import re
import sys
import warnings
from pathlib import Path

import numpy as np

os.environ.setdefault("HF_HUB_DISABLE_PROGRESS_BARS", "1")
warnings.filterwarnings("ignore")

sys.path.insert(0, str(Path(__file__).resolve().parent))
assistant = __import__("02_build_the_assistant")

RERANK_MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"   # 22M params, Apache-2.0

STORY = [
    ("OIL-VG68-209 change interval", "LUB-604",
     "an exact part number — count-the-words search at its best"),
    ("banging noises from the preheater tower while the kiln warms up", "PH-203",
     "not one content word shared with the answer — meaning-space at its best"),
    ("sight glass level check fan stopped or running which is correct", "LUB-604",
     "both methods rank the answer FIFTH — fusion + reranking puts it first"),
]


# ---------------------------------------------------------------------------
# Method 1 · BM25 — lexical search from scratch. Counts words; knows nothing.
# ---------------------------------------------------------------------------
def tokenize(text: str) -> list[str]:
    """Lowercase word/tag tokens; keeps 'OIL-VG68-209' as one token."""
    return re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", text.lower())


class BM25:
    """Okapi BM25 (k1=1.5, b=0.75). Score = sum over query terms of
    idf(term) × saturated term frequency, normalised by document length.
    Rare words count for more (idf); repeating a word helps less and less (k1);
    long documents don't win just by being long (b)."""

    def __init__(self, texts: list[str], k1: float = 1.5, b: float = 0.75):
        self.docs = [tokenize(t) for t in texts]
        self.N = len(self.docs)
        self.avgdl = sum(map(len, self.docs)) / self.N
        self.df = collections.Counter()
        for d in self.docs:
            self.df.update(set(d))
        self.k1, self.b = k1, b

    def idf(self, term: str) -> float:
        return math.log((self.N - self.df[term] + 0.5) / (self.df[term] + 0.5) + 1)

    def scores(self, query: str) -> np.ndarray:
        out = np.zeros(self.N)
        for i, doc in enumerate(self.docs):
            tf = collections.Counter(doc)
            for t in tokenize(query):
                if t in tf:
                    norm = tf[t] * (self.k1 + 1) / (
                        tf[t] + self.k1 * (1 - self.b + self.b * len(doc) / self.avgdl))
                    out[i] += self.idf(t) * norm
        return out


# ---------------------------------------------------------------------------
# Method 2 · dense — Demo 2's cosine search, unchanged (imported).
# Method 3 · hybrid + rerank — fuse both rankings, then READ the finalists.
# ---------------------------------------------------------------------------
def rrf_fuse(rankings: list[list[int]], k: int = 60) -> list[int]:
    """Reciprocal Rank Fusion: a document's score is Σ 1/(60 + its rank in
    each list). No score calibration needed — only ranks. One line of math."""
    score = collections.defaultdict(float)
    for ranking in rankings:
        for rank, idx in enumerate(ranking):
            score[idx] += 1.0 / (k + rank + 1)
    return sorted(score, key=lambda i: -score[i])


_ce = None

def reranker():
    global _ce
    if _ce is None:
        from sentence_transformers import CrossEncoder
        _ce = CrossEncoder(RERANK_MODEL, cache_folder=str(assistant.MODEL_DIR))
    return _ce


def three_ways(query: str, E, chunks, bm25: BM25, do_rerank: bool = True):
    """Return {method: ranked chunk indices}. The bi-encoder embedded every
    chunk WITHOUT seeing the question; the cross-encoder reads question and
    chunk TOGETHER — far better judgement, far too slow to run on everything.
    So: cheap methods nominate ~12 candidates, the expensive model judges them."""
    d_rank = list(np.argsort(-(E @ assistant.embedder().encode(
        [query], normalize_embeddings=True)[0])))
    b_rank = list(np.argsort(-bm25.scores(query)))
    fused = rrf_fuse([d_rank[:20], b_rank[:20]])[:12]
    out = {"bm25": b_rank, "dense": d_rank, "hybrid": fused}
    if do_rerank:
        pairs = [(query, chunks[i].embed_text()) for i in fused]
        ce_scores = reranker().predict(pairs)
        out["hybrid+rerank"] = [fused[i] for i in np.argsort(-ce_scores)]
    return out


def show(query: str, gold: str | None, note: str, E, chunks, bm25, do_rerank):
    print("\n" + "═" * 74)
    print(f'Q: "{query}"')
    if note:
        print(f"   ({note})")
    results = three_ways(query, E, chunks, bm25, do_rerank)
    for method, ranking in results.items():
        marks = []
        for pos, idx in enumerate(ranking[:3], 1):
            c = chunks[idx]
            hit = " ✓" if gold and c.sid == gold else ""
            marks.append(f"{pos}. {c.sid}{hit}")
        gold_rank = next((p for p, i in enumerate(ranking[:10], 1)
                          if chunks[i].sid == gold), None) if gold else None
        tail = (f"   → right answer at rank {gold_rank}" if gold_rank
                else ("   → right answer NOT in top 10" if gold else ""))
        print(f"  {method:<14s} {'  '.join(marks):<52s}{tail}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", help="run one free query instead of the three story queries")
    ap.add_argument("--gold", help="section id to mark as correct (with --query)")
    ap.add_argument("--no-rerank", action="store_true")
    args = ap.parse_args()

    E, chunks = assistant.build_index(quiet=True)
    bm25 = BM25([c.embed_text() for c in chunks])
    print(f"manual indexed twice: {len(chunks)} chunks — "
          f"once as word counts (BM25), once as vectors (MiniLM)")

    if args.query:
        show(args.query, args.gold, "", E, chunks, bm25, not args.no_rerank)
    else:
        for q, gold, note in STORY:
            show(q, gold, note, E, chunks, bm25, not args.no_rerank)
        print("\n" + "═" * 74)
        print("One method is an opinion. The scoreboard (Demo 4) is the fact:")
        print("run  python 04_scoreboard.py  for all 40 labelled questions.")


if __name__ == "__main__":
    main()
