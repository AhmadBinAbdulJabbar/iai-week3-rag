# Week 3 — Module 1 submission
**Industrial AI (IAI-26) · Ahmad · corpus: Virtual University of Pakistan student regulations**

---

## Part A — the scoreboard, reproduced
`python prep_week3.py` → `python code/04_scoreboard.py` on the plant corpus.
Submitted as `out/scoreboard_plant_partA.md` — reproduces the deck exactly:
74 / 69 / 74 / 89 recall@1, refusals 5/5.

---

## Part B — my own corpus

**Corpus.** 8 markdown volumes, 156 sections, 46,738 tokens — the published
student regulations of the Virtual University of Pakistan (Academic Rules 2021,
Examination Regulations 2021, Admission Policy 2021, Discipline & Conduct,
Disability Policy, course-exemption and co-curricular rules), retrieved from
handbook.vu.edu.pk on 2026-08-25 and reformatted into the course's section
headers. Clause text unchanged. Build is reproducible: `tools/extract_vu_html.py`
→ `tools/build_vu_corpus.py`.

**Questions.** `eval/vu_questions.jsonl` — 10 answerable + 3 out-of-corpus
probes, gold labels written before the first run, spread across direct (2),
paraphrase (4), exact-keyword (2) and Roman Urdu (2).

**Command.** `python code/04_scoreboard.py --corpus mydocs/ --questions eval/vu_questions.jsonl`

| method | recall@1 | recall@5 | MRR |
|---|---|---|---|
| bm25 | 50% | 70% | 0.58 |
| dense | **70%** | **90%** | **0.80** |
| hybrid | 60% | 70% | 0.66 |
| hybrid+rerank | 70% | 80% | 0.75 |

Refusal floor 0.35: refused **1/3** out-of-corpus probes.

### The three sentences

Dense retrieval won on my corpus (70% recall@1, 90% recall@5, MRR 0.80), and it
won because university regulations are written in formal legalese — "Semester
Freeze", "Rescheduling of Unplanned/Missed Paper(s)" — while students ask in
plain language, so BM25 had no shared tokens to match and scored `None` on
exactly the three questions with zero vocabulary overlap (the bereavement
paraphrase and both Roman Urdu questions), against far fewer part-number-style
queries than the plant manual offers it.

The more surprising result is that fusion made things *worse*, not better:
hybrid scored 60% against dense's 70% because with one signal only 50% accurate
the fusion injects noise rather than information — on the bereavement question
dense ranked the gold section 1 and BM25 ranked it `None`, and fusing them
produced rank 9.

Reranking then could not repair the damage, and its recall@5 (80%) actually sits
below plain dense (90%), because a cross-encoder can only reorder the candidates
fusion hands it: on "admission cancel kis surat mein hoti hai?" dense retrieved
the gold at rank 1, hybrid dropped it out of the top 10 entirely, and so the
reranker never saw it — so on this corpus the honest recommendation is dense
alone, the opposite of the plant corpus's answer.

*Caveat stated deliberately: with 10 questions each is worth 10 percentage
points, so dense-vs-hybrid is a one-question difference and I would not defend
that ordering; the BM25-vs-dense gap (50 vs 70, MRR 0.58 vs 0.80) is large
enough to act on.*

---

## Part C — one failure, diagnosed

I found one of each kind, so I am giving the required answer plus its mirror —
the contrast is what makes the diagnosis provable rather than asserted.

### The required answer — a RETRIEVAL failure

**The failure.** `jurmana jama karane ki muddat kitne din hai?` ("how many days
do I have to pay a fine?"). Gold section `DISC-609` states ten (10) days.
The system refused: best score 0.244 < floor 0.35.

This is a **retrieval** failure, not a generation failure: the per-question row
in `out/scoreboard.md` shows rank `None` for all four methods, meaning
`DISC-609` never entered the top 10 under any method and the writer was
therefore never shown the clause it needed — the live `--ask` run confirms it,
retrieving `ADM-518`, `ADM-519`, `DOCS-417` and `PROG-218`, none of which is the
gold section. The cause is the English-trained `all-MiniLM-L6-v2` embedder
having no useful representation for "jurmana", which the contrast with
"admission cancel kis surat mein hoti hai?" proves — that question is half
English and dense retrieved its gold section at rank 1, so the failure is the
embedder's language coverage and not the pipeline.

**The fix this points at:** swap the embedder for `multilingual-e5-small`
(licence register row 2d) and re-measure. No amount of prompt work or a larger
writer would have changed this outcome.

### The mirror — a GENERATION failure at rank 1

**The failure.** `Annexure-G proforma change of research supervisor`. The local
writer replied *"Not in the regulations. Raise it with the Registrar's Office."*

This is a **generation** failure, and rank proves it beyond argument: the
per-question row shows rank **1** for every one of the four methods, the live
run scored `PROG-212` at **0.631** — the highest score of any question I ran —
and the retrieved extract contains the literal string "Annexure-G", so the
answer was sitting in the prompt and the model refused anyway. The cause is
writer capacity, not search: at 1.5B parameters qwen2.5 could not connect
"Annexure-G proforma" in the question to "shall apply on a prescribed proforma
(Annexure-G)" in the extract, so it fell through to the refusal string that the
grounding rules gave it as an escape hatch.

**The fix this points at:** a larger writer, or grounding rules the 1.5B model
can follow. Changing the retriever would be wasted work — it already did its job
perfectly.

### Why the pair matters

Same corpus, same embedder, same prompt, same run. One question failed with the
gold section unreachable; the other failed with the gold section first. If I had
only measured end-to-end correctness, both would look identical — "the assistant
got it wrong" — and I could have spent a week tuning the retriever for a problem
it had already solved. The per-question rank column is the entire difference
between the two diagnoses.

**The wider finding this exposed.** Across five `--local` runs, retrieval put a
correct section in the prompt 4 times out of 5, and the writer converted only 2
of those into correct answers: two refusals with the text present (`PROG-212`
rank 1, `DOCS-405` rank 2), one answer drawn from `ADM-516` (rank 4) instead of
`ACAD-112` (rank 2), and one verbatim clause dump with no citation tags at all,
in violation of the grounding rules. So my system has **two** quality floors —
recall@1 70% bounds what retrieval offers, and the writer then loses about half
of what it is given. Reporting only the 70% would overstate the system by
roughly 2×, which is precisely the mistake the scoreboard exists to prevent.

## Part D — the standing artifacts

- Cost-to-run sheet page two: `handouts/cost_to_run_sheet_p2.md`
- Licence & data-residency register page two: `handouts/license_register_p2.md`

---

## Findings worth reporting to the TAs

Three real defects found while running Part B, all now fixed in this repo:

1. **`--corpus` was silently ignored** in `04_scoreboard.py`. `parse_manual(manual_dir: Path = MANUAL_DIR, ...)` binds that default at *function definition* time, so the harness's `assistant.MANUAL_DIR = args.corpus` rebound a global that nothing read again. Every Part B run scored the student's own questions against the cement manual and reported a flat **0% across all four methods** — which looks like a catastrophic retrieval result and is actually a plumbing bug. Fixed by reading `MANUAL_DIR` at call time in `build_index()`, plus a per-corpus cache tag so the two indexes do not overwrite each other.
2. **`02_build_the_assistant.py` had no `--corpus` flag at all**, so Part C evidence could only be gathered against the plant manual. Added.
3. **The grounding prompt was hardcoded to the plant.** The corpus is swappable by design but the prompt describing it was not — a VU question was answered by "the maintenance assistant for Indus Cement DG Khan Line 2", with the refusal line "Raise it with the shift engineer". Made corpus-aware via an optional `_corpus.json` that travels with the documents; the plant defaults are byte-identical, so `--price` and `prep_week3.py`'s assertions are unaffected.
