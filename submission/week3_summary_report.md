# Week 3 — Session Report
**Industrial AI (IAI-26) · Retrieval-Augmented Generation · 2026-08-25**
*What was built, what was measured, what was found, what is left.*

---

## 1 · Starting point and end state

The session began with Part A complete (the plant-corpus scoreboard reproduced,
74 / 69 / 74 / 89 recall@1, refusals 5/5) and nothing else started. It ends with
**Module 1 Parts A–D complete**, three previously-unknown defects in the course
harness found and fixed, and Module 2 (the Friday take-home) still untouched.

| deliverable | state |
|---|---|
| Part A — plant scoreboard | complete · `out/scoreboard_plant_partA.md` |
| Part B — own corpus, ten questions, table, three sentences | complete · `submission/week3_module1.md` |
| Part C — one failure diagnosed | complete, with a retrieval failure **and** its generation mirror |
| Part D — cost sheet p.2 | complete · zero TODOs |
| Part D — licence register p.2 | complete · zero TODOs |
| Stretch — Gradio `--share` | **declined deliberately** (see §6) |
| Module 2 — take-home | **not started** |

---

## 2 · The corpus we built

The assignment asked for 5+ documents "from your world". We scraped the
published student regulations of the **Virtual University of Pakistan** from
`handbook.vu.edu.pk` — the only pages on the site with substantive policy text
(the main `vu.edu.pk` pages are nav-only and JS-driven).

| | |
|---|---|
| volumes | 8 markdown files |
| sections | **156**, all IDs unique, zero malformed headers |
| words / tokens | ~35,900 words · **46,738 tokens** |
| median section | 144 words (the plant corpus: 90–340) |
| provenance | clause text unchanged; source line on every section; retrieved 2026-08-25 |

**Source documents:** Academic Rules & Regulations 2021 · Programme & Research
Regulations · Examination Regulations (Conduct) 2021 · Results, Transcripts &
Degrees · Admission Policy & Regulations 2021 · Student Discipline & Conduct ·
Policy for Students with Disabilities · Course Exemption & Co-Curricular Rules.

The build is **reproducible, not hand-typed**: `tools/extract_vu_html.py`
converts the Word-exported HTML to paragraphs, `tools/build_vu_corpus.py` splits
at headings and emits the course's `## [ID] Title · Manual p. N` format.

**Two judgement calls worth recording.** (a) These are Word exports where
*everything* is numbered, so `13. The student will have to pay fee...` looked
exactly like a section heading; since the title is embedded with the body, a
sentence-fragment title poisons retrieval. Headings were therefore required to
be Title Case or CAPS and under 80 characters. (b) Four different programmes
each have a clause named "Final Year Project/Internship Report" with *different*
rules — indistinguishable to an embedder — so each was prefixed with its
programme.

---

## 3 · The question set

`eval/vu_questions.jsonl` — **10 answerable + 3 out-of-corpus probes**, gold
labels written and verified against the clause text **before the first run**.
Every gold ID was checked to exist; where the same fact appears in two sections,
`also_ok` records that honestly rather than hiding it.

Designed so the four methods would *disagree*: 2 direct, 4 paraphrase (student's
words, never the document's), 2 exact-keyword (rare tokens like `Annexure-G`),
2 Roman Urdu (to measure the embedder's language gap), 3 probes including one
deliberate near-miss ("semester fee in rupees" — fees are discussed constantly,
amounts never appear).

---

## 4 · What was measured

### Retrieval quality (`out/scoreboard.md`)

| method | recall@1 | recall@5 | MRR |
|---|---|---|---|
| bm25 | 50% | 70% | 0.58 |
| dense | **70%** | **90%** | **0.80** |
| hybrid | 60% | 70% | 0.66 |
| hybrid+rerank | 70% | 80% | 0.75 |

Refusals: **1 of 3** probes refused at floor 0.35.

### Cost (`tools/price_breakdown.py`)

| | plant manual | VU regulations |
|---|---|---|
| corpus tokens | 11,178 | 46,738 |
| grounded prompt | 1,419 tok | **1,217 tok** |
| stuffed | ₨615,888/mo | ₨2,557,792/mo |
| retrieval | ₨77,477/mo | **₨66,448/mo** |
| factor | 7.9× | **38.5×** |

### Latency (`tools/measure_latency.py --local`)

retrieve **14 ms** · hybrid+rerank path **86 ms** · generate **819 ms** ·
end-to-end **833 ms**. Retrieval is 1.7% of the budget.

### Error budget (`tools/error_budget.py`)

severity ₨9,500 × P(acted on) 10% = **₨950 expected per wrong answer** →
**₨741,000/day** end-to-end, against a compute bill of ₨2,215/day.

---

## 5 · The five findings

**1 · Dense beat everything, and fusion made it worse.** University regulations
are formal legalese ("Semester Freeze") while students ask in plain language, so
BM25 had nothing to match and scored `None` on all three zero-overlap questions.
Fusing a 50%-accurate signal into a 70%-accurate one *lost* information: on the
bereavement question dense ranked the gold 1, BM25 `None`, hybrid **9**.
Reranking could not repair it — recall@5 80% against dense's 90% — because a
cross-encoder only reorders what fusion hands it. **Recommendation: dense alone**
— the opposite of the plant corpus's answer.

**2 · The refusal floor is a per-corpus parameter, not a constant.** Only 1 of 3
probes was refused; the misses scored 0.395 and 0.508. A corpus of homogeneous
administrative prose puts the whole similarity distribution higher than the
plant manual's, so a floor calibrated on one corpus does not transfer. **This is
not shippable until the floor is re-calibrated.**

**3 · Retrieval costs don't scale with corpus size; stuffing costs do.** The VU
corpus is 4.2× larger than the plant manual and its grounded prompt is *smaller*
(1,217 vs 1,419 tokens), because retrieval sends four chunks either way.

**4 · Caching cuts against the retrieval argument on small corpora.** Apply the
same ~90% cached-read discount to the *stuffed* architecture and the whole manual
becomes a stable prefix: plant stuffed+cache ≈ ₨62,129/mo, **cheaper than
retrieval without caching** (₨77,477). On the 156-section VU corpus it is not
(₨256,811 vs ₨66,448). So "retrieval is 8× cheaper" is not the honest claim —
the money argument is weak on small corpora and decisive on large ones.

**5 · The writer, not the retriever, is now both bottlenecks.** Across five
`--local` runs retrieval put a correct section in the prompt **4 times out of
5**; the 1.5B writer converted **2** of those into correct answers. It refused
twice with the text present (`PROG-212` at rank 1, score 0.631, the string
"Annexure-G" literally in the extract; `DOCS-405` at rank 2), answered once from
`ADM-516` (rank 4) instead of `ACAD-112` (rank 2), and once dumped a clause
verbatim with no citation tags at all. **The system has two quality floors** —
recall@1 70% bounds what retrieval offers, the writer loses about half of it.
Reporting only the 70% would overstate the system by roughly 2×.

---

## 6 · Decisions taken deliberately

- **No API key was ever set.** Every run printed the prompt or used the local
  writer, so **no VU text left the machine** — register row 2f records the
  decision, not just the absence.
- **No `--share`.** The stretch task is scoped to the course-created plant
  corpus; tunnelling someone else's copyrighted regulations to a public URL is
  the exact failure mode the register exists to prevent (row 2g).
- **The reranker was measured and rejected**, not silently dropped — it still
  gets a register row, because running it means it read every chunk.

---

## 7 · Three defects found in the course harness

All three were found by running Part B and are fixed in this repo.

**1 · `--corpus` was silently ignored** (`04_scoreboard.py`).
`parse_manual(manual_dir: Path = MANUAL_DIR, ...)` binds that default at
*function definition* time, so the harness's `assistant.MANUAL_DIR = args.corpus`
rebound a global nothing read again. Every Part B run scored the student's own
questions against the **cement manual** and printed a flat **0% across all four
methods** — which looks like catastrophic retrieval and is actually plumbing.
Fixed by reading `MANUAL_DIR` at call time in `build_index()`, plus a per-corpus
cache tag so the two indexes don't overwrite each other.

**2 · `02_build_the_assistant.py` had no `--corpus` flag at all**, so Part C
evidence could only be gathered against the plant manual. Added.

**3 · The grounding prompt was hardcoded to the plant.** The corpus is swappable
by design; the prompt describing it was not — VU questions were answered by *"the
maintenance assistant for Indus Cement DG Khan Line 2"* refusing with *"Raise it
with the shift engineer."* Made corpus-aware via an optional `_corpus.json` that
travels with the documents. **The plant defaults are byte-identical**, verified,
so `--price` and `prep_week3.py`'s assertions are unaffected and Part A remains
bit-for-bit reproducible.

---

## 8 · Files

**Created**

| path | what |
|---|---|
| `mydocs/*.md` (8) | the VU corpus, 156 sections |
| `mydocs/_corpus.json` | persona, citation example and refusal line for this corpus |
| `eval/vu_questions.jsonl` | 10 labelled + 3 probes |
| `tools/extract_vu_html.py` | handbook HTML → paragraphs |
| `tools/build_vu_corpus.py` | paragraphs → sectioned markdown |
| `tools/price_breakdown.py` | cost sheet §1–2 numbers, both corpora |
| `tools/measure_latency.py` | cost sheet §4 latency, staged, medians |
| `tools/error_budget.py` | cost sheet §4 error budget, assumptions editable |
| `submission/week3_module1.md` | Parts A–C for submission |
| `submission/week3_summary_report.md` | this report |

**Modified**

| path | what |
|---|---|
| `code/02_build_the_assistant.py` | the three fixes in §7 |
| `handouts/cost_to_run_sheet_p2.md` | sections 1–5 filled |
| `handouts/license_register_p2.md` | rows 2a–2g filled |

---

## 9 · What is left

**Before submitting Module 1 (Thursday):**

1. Replace two assumptions in `tools/error_budget.py` — the semester-fee line
   (currently ₨0, look it up at vu.edu.pk) and `P_ACTED_ON` (currently 10%,
   a guess about human behaviour that moves the total linearly). Re-run and
   paste the new totals into the cost sheet.
2. Pin the Ollama digest (`ollama list`) in register row 2e.
3. **Read Parts B and C aloud and rewrite anything you would not say.** The TA
   will ask, and Part C is the interview question the handout says to own.

**Module 2 (Friday, graded separately, not started):**

1. `clean_spreadsheet.py` — `po_register_messy.xlsx` → one tidy CSV. Merged
   title, header drift at row 40 (columns reorder mid-year), three date formats,
   comma-text numbers, stray TOTAL row with a live formula. Pandas/openpyxl, no
   AI — that is the point.
2. Extend `sql_tool_starter.py` — NL → read-only SELECT over `po.db`, guard kept
   airtight (the model is not the trust boundary), plus five test questions with
   verified expected answers.

**The unfinished measurement:** the identified fix for the one total retrieval
failure is to swap `all-MiniLM-L6-v2` for `multilingual-e5-small`
(register row 2d) and re-measure the Roman Urdu questions. The model is already
cached; the register records that the fix is known and untested.
