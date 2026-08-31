# Cost-to-Run Sheet — Page Two: the Retrieval Feature (opened Week 3)
**A standing artifact of IAI-26.** Page one (Week 2) priced a plain LLM feature. Page two prices the same feature rebuilt with retrieval — and makes you show the saving you're claiming. Same rule: every number **measured** (say where) or **estimated** (say how). No third category.

---

## 1 · The corpus, once
*Filled for both corpora: the plant manual (sections 1–3, as the sheet asks) and my own VU corpus alongside it, because the comparison is the finding.*

| line | plant manual | VU regulations | measured how |
|---|---|---|---|
| Documents / sections / chunks | 8 files · 58 sections · 58 chunks | 8 files · 156 sections · 156 chunks | **measured** — `tools/price_breakdown.py` |
| Total corpus tokens | 11,178 | 46,738 | **measured** — same script, cl100k_base via tiktoken |
| Mean tokens / chunk | 192 | 299 | **measured** |
| One-time embedding cost | ₨0 | ₨0 | **measured** — `all-MiniLM-L6-v2` runs locally; cost is electricity only. An API embedder would be tokens × price *and* a residency decision (register p.2 row 2a) |
| Index build time (uncached) | — | seconds, once | **measured** — `tools/measure_latency.py` |
| Re-embed trigger | manual Rev per volume | **on notification of a regulation revision** · owner = me · detection = quarterly diff of handbook.vu.edu.pk against `mydocs/` · cost per re-embed ₨0 + seconds | *estimated* — observed revision rate ~once per 4–5 years (all volumes stamped 2021) |

> **Re-embed trigger — how to fill this.** Two halves, both answerable from
> evidence rather than guesswork. (a) *How often does the source change?* My
> volumes carry their own version stamps — Academic Rules **2021**, Examination
> Regulations **2021**, Admission Policy **2021** — so the observed revision
> rate is roughly **once every 4–5 years**, and VU announces changes by
> notification rather than silently. Cross-check by diffing the live pages
> against `mydocs/` on a schedule. (b) *Who re-runs it, and what triggers them?*
> The honest answer for a course project is "nobody, manually" — so the entry
> should read: **re-embed on notification of a regulation revision; owner =
> me; detection = quarterly diff of handbook.vu.edu.pk against the indexed
> copy; cost per re-embed = ₨0 + ~seconds of laptop time.** The point the sheet
> is making is that an index has an owner and a staleness clock, and a system
> that silently answers from 2021 rules after a 2026 revision is worse than no
> system.

## 2 · Per query (the line that replaces stuffing)

| line | plant manual | VU regulations | measured how |
|---|---|---|---|
| Grounding rules | 91 tok | 87 tok | **measured** — `tools/price_breakdown.py` |
| Retrieved k=4 chunks | 1,317 tok | 1,109 tok | **measured** |
| Question | 11 tok | 21 tok | **measured** |
| **Grounded prompt, total** | **1,419 tok** | **1,217 tok** | **measured** |
| Answer tokens | — | **13 – 445 tok** (refusal ≈13, focused answer ≈62, worst-case clause dump ≈445) | *estimated* — word count × 1.35 on three real `--local` answers. The spread is the finding: an unconstrained writer pastes whole clauses, so budget the **worst case**, not the median |
| Answer cost with the `--local` writer | ₨0/query | **₨0/query — exercised, not assumed** | **measured** — qwen2.5:1.5b-instruct via Ollama, `tools/measure_latency.py --local`. Electricity and the laptop only. With this row real, the pipeline is a complete no-egress column (register row 2e) |
| Query-embedding cost | ₨0 (11 tok, local) | ₨0 (21 tok, local) | **measured** — never leaves the machine |
| Rerank latency added | see §4 | **+68 ms** (4 ms → 72 ms) | **measured** — `tools/measure_latency.py`, median of 5 questions |
| **Cost / query (grounded)** | **₨2,583/day** | **₨2,215/day** | **measured** — 1,300 q/day |
| **Cost / query (stuffed — page one)** | **₨20,530/day** | **₨85,260/day** | **measured** |

> **The architectural finding.** The VU corpus is 4.2× larger than the plant
> manual, and its grounded prompt is *smaller* (1,217 vs 1,419 tokens) — because
> retrieval always sends four chunks regardless of corpus size. **Stuffing costs
> scale with your documents; retrieval costs do not.** Adding the next 200 VU
> documents moves the stuffed column and leaves the retrieval column alone.

## 3 · The bill, three ways (fill all three)
> price sheet used: **course teaching rates — $5.00/Mtok input, ₨280/$, 1,300 queries/day** (the constants hardcoded in `02_build_the_assistant.py:price()`) · date checked: **2026-08-25** · *estimated, not a live vendor quote — re-check against the provider's price page before quoting this to anyone* *(teaching numbers from the demo: $5/Mtok input, ₨280/$, 1,300 queries/day → stuffed ₨6.16 lakh/mo vs retrieved ₨0.75 lakh/mo on the course corpus)*

**Plant manual** (the sheet's required rows):

| | stuffed (p.1) | retrieval (tonight) | retrieval + cached prefix |
|---|---|---|---|
| tokens / query | 11,280 | 1,419 | 1,337 |
| cost / day | ₨20,530 | ₨2,583 | ₨2,434 |
| cost / month | ₨615,888 | ₨77,477 | ₨73,006 |

**VU regulations** (my corpus):

| | stuffed | retrieval | retrieval + cached prefix |
|---|---|---|---|
| tokens / query | 46,846 | 1,217 | 1,139 |
| cost / day | ₨85,260 | ₨2,215 | ₨2,072 |
| cost / month | ₨2,557,792 | ₨66,448 | ₨62,173 |

Factor: **7.9×** on the plant manual, **38.5×** on the VU corpus.

> **Caching cuts the other way, and the sheet should say so.** Cached-prefix
> rows above are **estimated**, assuming a ~90% discount on cached reads and
> 1,300 q/day keeping the cache warm. But apply the same discount to the
> *stuffed* architecture and the whole manual becomes a stable prefix:
> plant stuffed+cache ≈ **₨62,129/month**, which is *cheaper than retrieval
> without caching* (₨77,477). On a 58-section manual, caching alone beats
> retrieval on price. On my 156-section corpus it does not — VU stuffed+cache ≈
> **₨256,811/month**, still ~4× the retrieval column. So the case for retrieval
> is not "8× cheaper, full stop": on small corpora the money argument is weak
> and the real wins are lost-in-the-middle, latency and the ability to refuse;
> the money argument only becomes decisive as the corpus grows.

## 4 · What the money buys that the sheet must say
| line | value | note |
|---|---|---|
| recall@1 / recall@5 on MY question set | **70% / 90%** (dense); 70% / 80% (hybrid+rerank) | **measured** — `out/scoreboard.md`, 10 labelled VU questions. With n=10 each question is worth 10 points; the dense-vs-hybrid ordering is a one-question difference and I would not defend it |
| Refusal behaviour on out-of-corpus questions | **1 / 3 refused** at floor 0.35 | **measured** — and the misses are the finding: 0.395 and 0.508 on probes whose answers are genuinely absent. My corpus is homogeneous administrative prose, so the whole similarity distribution sits higher than the plant manual's. **The refusal floor is a per-corpus parameter, not a constant** — 0.35 was calibrated elsewhere and does not transfer |
| Cost of a WRONG answer × (1 − grounded-answer rate) | severity **₨9,500** × P(acted on) **10%** = **₨950 expected per wrong answer** → error budget **₨285/query (₨370,500/day)** on the retrieval floor, **₨570/query (₨741,000/day)** end-to-end with the local writer | *estimated* — `tools/error_budget.py`, every assumption named in the file. Severity is **incomplete**: the one-semester-delay line is still ₨0 pending the real figure from vu.edu.pk/FeeStructure.aspx, so these are **lower bounds** |
| Latency budget: retrieve + rerank + generate | **retrieve 14 ms** (12–35) · **hybrid+rerank path 86 ms** (80–9,036) · **generate 819 ms** (181–3,821) · **end-to-end 833 ms** dense+local writer | **measured** — `tools/measure_latency.py --local`, medians over 5 questions, models warmed first. Index build from cache: 6 ms. The two retrieval rows do **not** add: the rerank path re-runs retrieval inside it. The 9,036 ms rerank max is a first-call outlier, not a steady-state number |
| **Grounded-answer rate (the writer's own failure rate)** | **2 of 5 questions answered correctly** with the gold text present in the prompt | **measured** — see the note below. This is *not* the same number as recall@1 and the sheet needs both |

> **The bottleneck moved, and the sheet must say where it is now.** Retrieval is
> **14 ms** — 1.7% of the 833 ms end-to-end budget. Reranking adds **72 ms**,
> still invisible, so latency is not the reason to drop it (quality is: recall@5
> 80% vs dense's 90%). **98% of the wait is the writer.** Any optimisation aimed
> at retrieval on this corpus is effort spent in the wrong place.
>
> **And the writer is now the *quality* bottleneck too, which changes the
> conclusion of this whole sheet.** On the five `--local` runs, retrieval put a
> correct section into the prompt four times out of five, and the 1.5B writer
> still produced: a **refusal on "Annexure-G proforma change of research
> supervisor" with `PROG-212` sitting at rank 1, score 0.631, and the string
> "Annexure-G" literally inside the extract**; a second refusal on the
> re-checking question with `DOCS-405` at rank 2 in the prompt; an answer to the
> semester-freeze question drawn from `ADM-516` (rank 4, about admission fee
> refunds) instead of `ACAD-112` (rank 2, the actual gold); and a verbatim
> clause dump on the Roman Urdu question **with no citation tags at all**, in
> direct violation of the grounding rules. Only the gold-medal question produced
> a correct, correctly-cited answer.
>
> So the cost/quality story has two floors, not one: **recall@1 = 70%** bounds
> what retrieval can offer the writer, and the writer then loses roughly half of
> what it is given. Quoting 70% to management without the second number would
> overstate the system by about 2×. The fix is not a better retriever — it is a
> larger writer (or a prompt the 1.5B model can actually follow), and that is a
> different line in a different budget.

## 5 · The sentence for management
> *"Rebuilt with retrieval, this feature costs **₨66,448/month** against
> **₨2,557,792/month** stuffed — a **38.5×** reduction — while recall@1 on our
> own question set is **70%** and out-of-corpus questions are refused **1/3**
> times. A wrong answer costs us ₨**950** in expectation (₨9,500 of consequence
> × a 10% chance the student acts on it unverified), so the error budget is
> ₨**741,000**/day against a compute bill of ₨2,215/day."*

> **The ratio is the whole argument.** The error budget is **335× the compute
> bill**. Every rupee of the ₨66,448/month token saving is rounding error next
> to what being wrong costs — so a proposal that optimises the token bill while
> leaving recall@1 at 70% and the writer converting half of what it is given is
> optimising the wrong number. Spend the ₨2,215/day; buy back the error rate.
> And note the sheet's own rule applies to me: severity is **estimated and
> incomplete** (the semester-delay line is still ₨0), and P(acted on) = 10% is
> the least defensible number on this page — it is a guess about human
> behaviour, it moves the total linearly, and it is where I would spend the
> first hour of a real review.

**Two sentences I would add before signing it,** because the sheet's own rule is
that quality sits next to cost: the 38.5× saving grows with the corpus and the
retrieval column stays flat, so the argument strengthens as VU adds documents;
but **1/3 refusals is not shippable** — the floor must be re-calibrated on this
corpus before anyone relies on the "I don't know", and until then the honest
claim is a cheaper system that is not yet honest enough.

---
*Week 3 check: sections 1–3 with the plant corpus numbers (the demo prints them); section 4 attempted with your scoreboard. Graded item 3 of the Week 3 assignment.*
