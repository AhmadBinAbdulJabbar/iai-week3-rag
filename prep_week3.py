#!/usr/bin/env python3
"""
Week 3 · Pre-pull gate — run at home, with internet, BEFORE the venue.
======================================================================
Industrial AI (IAI-26) · Retrieval-Augmented Generation

Nothing downloads on venue wifi. This script:

  1. verifies the environment (imports, versions)
  2. pulls both models into models/  (+ the multilingual model with --full)
  3. parses the corpus and enforces its invariants
  4. builds and caches the embedding index
  5. ASSERTS every claim the deck makes about the live demos —
     if a corpus edit ever breaks the story, this fails loudly TODAY,
     not on stage on Friday
  6. runs the full scoreboard and records the numbers
  7. records the Urdu-gap fixture (with --full)

  python prep_week3.py            # the standard gate
  python prep_week3.py --full     # + multilingual model + Urdu fixture
"""

import argparse
import datetime
import json
import os
import sys
import warnings
from pathlib import Path

os.environ.setdefault("HF_HUB_DISABLE_PROGRESS_BARS", "1")
warnings.filterwarnings("ignore")

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "code"))
GREEN, RED, END = "\033[32m", "\033[31m", "\033[0m"


def step(label):
    print(f"\n{GREEN}▸{END} {label}")


def ok(msg):
    print(f"  {GREEN}[OK]{END} {msg}")


def die(msg):
    print(f"  {RED}[FAIL]{END} {msg}")
    sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true",
                    help="also pull the multilingual model and record the Urdu fixture")
    args = ap.parse_args()

    step("1 · environment")
    try:
        import numpy as np
        import torch
        import sentence_transformers
        ok(f"numpy {np.__version__} · torch {torch.__version__} · "
           f"sentence-transformers {sentence_transformers.__version__}")
    except Exception as e:
        die(f"imports: {e} — pip install -r requirements.txt")

    step("2 · models → models/")
    assistant = __import__("02_build_the_assistant")
    three = __import__("03_three_ways")
    assistant.embedder()
    ok(f"embedder {assistant.EMBED_MODEL} (384-d)")
    three.reranker()
    ok(f"reranker {three.RERANK_MODEL}")
    if args.full:
        from sentence_transformers import SentenceTransformer
        SentenceTransformer("intfloat/multilingual-e5-small",
                            cache_folder=str(assistant.MODEL_DIR))
        ok("multilingual intfloat/multilingual-e5-small")

    step("3 · corpus invariants")
    chunks = assistant.parse_manual()
    all_text = " ".join(c.embed_text() for c in chunks).lower()
    if len(chunks) < 55:
        die(f"only {len(chunks)} sections parsed")
    if "dv-208" in all_text:
        die("DV-208 leaked into the corpus — the invented valve must NOT exist")
    if "coal mill" in all_text:
        die("'coal mill' leaked — it is Lane B's above-floor hunt question and must stay out-of-manual")
    if any(not c.date for c in chunks):
        die("section without an effective date")
    ok(f"{len(chunks)} sections · no DV-208 · no coal mill · all dated")

    step("4 · index")
    E, chunks = assistant.build_index()
    ok(f"{E.shape[0]} chunks × {E.shape[1]} dims, cached in out/")

    step("5 · the deck's demo claims, asserted")
    bm25 = three.BM25([c.embed_text() for c in chunks])

    def ranks(q):
        res = three.three_ways(q, E, chunks, bm25, do_rerank=True)
        return {m: [chunks[i].sid for i in r[:5]] for m, r in res.items()}

    r = ranks("Isolation procedure - kiln ID fan bearing inspection?")
    if r["dense"][0] != "SOP-KILN-012":
        die(f"THE question: dense top-1 is {r['dense'][0]}, must be SOP-KILN-012")
    ok("THE question → SOP-KILN-012 at dense rank 1")

    r = ranks("OIL-VG68-209 change interval")
    if r["bm25"][0] != "LUB-604" or r["dense"][0] != "LUB-605":
        die(f"keyword demo broke: bm25 {r['bm25'][0]} / dense {r['dense'][0]} "
            f"(slide 17 narrates dense landing on LUB-605, the wrong oil page)")
    if r["hybrid+rerank"][1] != "LUB-604" and r["hybrid+rerank"][0] != "LUB-604":
        die(f"rerank no longer near the top on the keyword demo: {r['hybrid+rerank'][:3]}")
    ok(f"keyword demo → bm25 finds LUB-604, dense drifts to LUB-605, rerank close behind")

    r = ranks("banging noises from the preheater tower while the kiln warms up")
    if r["dense"][0] != "PH-203" or r["bm25"][0] == "PH-203":
        die(f"semantic demo broke: dense {r['dense'][0]} / bm25 {r['bm25'][0]}")
    ok(f"semantic demo → dense finds PH-203, bm25 fetches {r['bm25'][0]}")

    r = ranks("sight glass level check fan stopped or running which is correct")
    if (r["dense"][0] == "LUB-604" or r["bm25"][0] == "LUB-604"
            or r["hybrid+rerank"][0] != "LUB-604"):
        die(f"rerank demo broke: dense {r['dense'][0]} / bm25 {r['bm25'][0]} "
            f"/ rerank {r['hybrid+rerank'][0]}")
    ok("rerank demo → both miss at rank 1, hybrid+rerank puts LUB-604 first")

    for q in ["How do I reset the packing plant robot?",
              "leave policy for maintenance technicians",
              "what is the wifi password for the control room"]:
        s, c = assistant.search(q, E, chunks, k=1)[0]
        if s >= assistant.FLOOR:
            die(f"refusal probe scored {s:.3f} ≥ floor: '{q}' pulled {c.sid}")
    ok(f"refusal probes stay below the {assistant.FLOOR:.2f} floor")

    step("6 · scoreboard — asserted against the DECK'S printed numbers")
    sb = __import__("04_scoreboard")
    positives, negatives = sb.load_questions(ROOT / "eval" / "questions.jsonl")
    table, refusals, per_q = sb.evaluate(positives, negatives, E, chunks, bm25)
    sb.print_scoreboard(table, refusals, len(positives))

    # Slide 19 prints these exact figures. Edit the corpus or questions and
    # this gate — not the room — is what catches the drift.
    DECK_RECALL1 = {"bm25": 74, "dense": 69, "hybrid": 74, "hybrid+rerank": 89}
    DECK_MRR_RERANK = 0.93
    for method, want in DECK_RECALL1.items():
        got = round(table[method]["recall@1"] * 100)
        if got != want:
            die(f"slide 19 says {method} recall@1 = {want}%, measured {got}% — "
                f"update the deck or revert the change")
    if round(table["hybrid+rerank"]["MRR"], 2) != DECK_MRR_RERANK:
        die(f"slide 19 says rerank MRR {DECK_MRR_RERANK}, measured "
            f"{table['hybrid+rerank']['MRR']:.2f}")
    if sum(1 for r in refusals if r["refused"]) != len(refusals):
        die("slides 15/19 claim 5/5 refusals — a probe now beats the floor")
    ok(f"slide 19 numbers pinned: recall@1 {list(DECK_RECALL1.values())}, "
       f"MRR {DECK_MRR_RERANK}, refusals {len(refusals)}/{len(refusals)}")

    # Slide 16's bill: 11,281 stuffed vs 1,370 grounded tokens, measured.
    whole = "\n\n".join(c.text for c in chunks)
    q16 = "What is the isolation procedure for the kiln ID fan?"
    stuffed = (assistant.n_tokens(assistant.GROUNDING_RULES)
               + assistant.n_tokens(whole) + assistant.n_tokens(q16))
    grounded = assistant.n_tokens(
        assistant.grounded_prompt(q16, assistant.search(q16, E, chunks, k=4)))
    if (stuffed, grounded) != (11281, 1370):
        die(f"slide 16 prints 11,281 vs 1,370 tokens; measured {stuffed} vs {grounded}")
    ok(f"slide 16 bill pinned: {stuffed:,} vs {grounded:,} tokens (÷{stuffed/grounded:.1f})")

    # Slide 12's chunk-size sweep: 91 / 91 / 100 recall@5 (dense).
    sweep_want = {80: 91, 160: 91, 0: 100}
    for words, want in sweep_want.items():
        E_s, ch_s = assistant.build_index(chunk_words=words, quiet=True)
        hits = 0
        for row in positives:
            ranking = list(__import__("numpy").argsort(
                -(E_s @ assistant.embedder().encode([row["q"]],
                                                    normalize_embeddings=True)[0])))
            if sb.rank_of(ranking, ch_s, row, depth=5):
                hits += 1
        got = round(hits / len(positives) * 100)
        if got != want:
            die(f"slide 12 sweep: chunk_words={words} should be {want}%, measured {got}%")
    ok("slide 12 sweep pinned: 91 / 91 / 100")
    sb.write_md(table, refusals, per_q, assistant.OUT_DIR / "scoreboard.md")

    if args.full:
        step("7 · Urdu-gap fixture")
        pg = __import__("01_embedding_playground")
        from sentence_transformers import SentenceTransformer
        mm = SentenceTransformer(pg.MULTI_MODEL, cache_folder=str(assistant.MODEL_DIR))

        def emb(ts):
            return mm.encode([pg.MULTI_PREFIX + t for t in ts],
                             normalize_embeddings=True)

        m_en, m_ur = emb([p[0] for p in pg.UR_PAIRS]), emb([p[1] for p in pg.UR_PAIRS])
        mp = emb(list(pg.EN_PARA))
        fixture = {"date": datetime.date.today().isoformat(),
                   "model": pg.MULTI_MODEL,
                   "multilingual_baseline": round(float(mp[0] @ mp[1]), 3),
                   "multilingual_scores": [round(float(a @ b), 3)
                                           for a, b in zip(m_en, m_ur)]}
        pg.FIXTURE.parent.mkdir(parents=True, exist_ok=True)
        pg.FIXTURE.write_text(json.dumps(fixture, indent=1), encoding="utf-8")
        ok(f"recorded {pg.FIXTURE.relative_to(ROOT)}: baseline "
           f"{fixture['multilingual_baseline']}, pairs {fixture['multilingual_scores']}")
        if min(fixture["multilingual_scores"]) < 0.75 * fixture["multilingual_baseline"]:
            die("multilingual model no longer closes the Urdu gap — slide 9 is wrong")

    step("8 · local writer — slide 5's zero-network claim")
    # Deterministic upstream, smoke-asserted here: the writer must cite the SOP
    # and name the pin. Temperature 0; exact prose is NOT asserted (stochastic
    # class → smoke assert, per the course doctrine).
    import urllib.request
    import urllib.error
    try:
        tags = json.loads(urllib.request.urlopen(
            "http://localhost:11434/api/tags", timeout=5).read())
        have = {m["name"].split(":latest")[0] for m in tags.get("models", [])}
    except OSError:
        die(f"Ollama not running/installed — the writer is slide 5's claim.\n"
            f"       one-time setup (~10 min, at home, before Friday):\n"
            f"         1. install Ollama: https://ollama.com/download (macOS app)\n"
            f"         2. ollama pull {assistant.LOCAL_MODEL}\n"
            f"       then re-run this gate.")
    if not any(assistant.LOCAL_MODEL.split(":")[0] in m for m in have):
        die(f"model {assistant.LOCAL_MODEL} not pulled — run: "
            f"ollama pull {assistant.LOCAL_MODEL}")
    q8 = "What is the isolation procedure for the kiln ID fan bearing inspection?"
    out8 = assistant.local_answer(
        assistant.grounded_prompt(q8, assistant.search(q8, E, chunks, k=4)))
    for needle in ("SOP-KILN-012", "GD-104"):
        if needle not in out8:
            die(f"local writer's answer lost '{needle}' — the citation "
                f"discipline broke; check the model tag ({assistant.LOCAL_MODEL})")
    ok(f"{assistant.LOCAL_MODEL} writes the cited answer on this laptop — "
       f"zero network all night")

    print(f"\n{GREEN}READY{END} — every demo claim verified. "
          f"Desktop fallback: out/scoreboard.md + screenshots per the runsheet.\n")


if __name__ == "__main__":
    main()
