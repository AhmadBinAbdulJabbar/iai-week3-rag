#!/usr/bin/env python3
"""Cost-sheet p.2 · section 4 — the latency budget, measured end-to-end.

The sheet asks for retrieve + rerank + generate, "measured end-to-end, not
guessed". This times each stage separately over several questions so the
number you write down has a median behind it, not one lucky run.

    python tools/measure_latency.py                 # retrieval + rerank only
    python tools/measure_latency.py --local         # + the Ollama writer
"""
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code"))
a = __import__("02_build_the_assistant")
three = __import__("03_three_ways")

CORPUS = ROOT / "mydocs"
QUESTIONS = [
    "I want to stop studying for one term because of illness - what happens to the fee I already paid?",
    "minimum CGPA required for the award of a gold medal",
    "the marks on one of my answers were never added up - can I get the paper looked at again?",
    "Annexure-G proforma change of research supervisor",
    "admission cancel kis surat mein hoti hai?",
]
LOCAL = "--local" in sys.argv

a.MANUAL_DIR = CORPUS
a.CORPUS_PROFILE = a.load_corpus_profile(CORPUS)
a.GROUNDING_RULES = a.build_grounding_rules(a.CORPUS_PROFILE)

t0 = time.perf_counter()
E, chunks = a.build_index(quiet=True)
build_s = time.perf_counter() - t0
bm25 = three.BM25([c.embed_text() for c in chunks])

a.embedder().encode(["warm up the model so the first timing is not the load"])
if not LOCAL:
    three.reranker().predict([("warm up", "the cross encoder too")])

stages = {"retrieve (embed + cosine)": [], "rerank (12 pairs)": [], "generate": []}
for q in QUESTIONS:
    t = time.perf_counter()
    hits = a.search(q, E, chunks, k=4)
    stages["retrieve (embed + cosine)"].append((time.perf_counter() - t) * 1000)

    t = time.perf_counter()
    three.three_ways(q, E, chunks, bm25, do_rerank=True)
    stages["rerank (12 pairs)"].append((time.perf_counter() - t) * 1000)

    if LOCAL:
        t = time.perf_counter()
        try:
            a.answer(q, E, chunks, k=4, local=True)
            stages["generate"].append((time.perf_counter() - t) * 1000)
        except Exception as e:
            print(f"  generation skipped: {e}")

print(f"\n  index build (156 chunks, cached after first run): {build_s * 1000:,.0f} ms")
print(f"\n  {'stage':<28}{'median':>10}{'min':>10}{'max':>10}   (ms, n={len(QUESTIONS)})")
print("  " + "-" * 60)
med = {}
for name, xs in stages.items():
    if not xs:
        print(f"  {name:<28}{'not measured':>30}")
        continue
    med[name] = statistics.median(xs)
    print(f"  {name:<28}{med[name]:>10,.0f}{min(xs):>10,.0f}{max(xs):>10,.0f}")
print("  " + "-" * 60)

# The rerank row RE-RUNS retrieval inside three_ways(), so these two rows do
# not add up — summing them would double-count. Report the two paths instead.
dense_p = med.get("retrieve (embed + cosine)", 0)
rerank_p = med.get("rerank (12 pairs)", 0)
gen_p = med.get("generate", 0)
print(f"  {'PATH A: dense only':<28}{dense_p + gen_p:>10,.0f}"
      f"{'  (retrieval' + (' + generation)' if gen_p else ' only; writer not measured)'):>32}")
print(f"  {'PATH B: hybrid + rerank':<28}{rerank_p + gen_p:>10,.0f}"
      f"{'  (rerank path already includes retrieval)':>32}")
if rerank_p and dense_p:
    print(f"\n  reranking adds ~{rerank_p - dense_p:,.0f} ms over dense-only retrieval.")
