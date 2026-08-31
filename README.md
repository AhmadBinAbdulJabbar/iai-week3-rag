# Week 3 — Retrieval-Augmented Generation
**Industrial AI (IAI-26) · Outline v8, Week 3 · Seed Programming × ITU**

The promise night. Week 2 ended with an invented valve and two promises —
*answers with page numbers* and *a machine that can say "I don't know."*
Tonight both are paid, live, on the plant's own manual, and the
context-stuffing bill is re-priced ~8× on the way (measured: ₨6.2 lakh →
₨0.75 lakh/month at full volume). Then the room stops trusting the demo and
measures it: recall@1 as the number you give a CFO.

**The night in five acts** *(mirrors the deck and the runsheet)*
| act | what happens | clock |
|---|---|---|
| I · The promise | the DV-208 replay · the contract: cited / honest / priced · env ritual | 7:00 |
| II · Meaning, measured | embedding playground live — the room's phrases, the Urdu gap, cosine | 7:16 |
| III · The build | the assistant from one readable file — THE question answers with `[SOP-KILN-012 p.57]`, the robot question gets refused, the bill drops 8× | 7:28 |
| IV · Don't trust it — measure it | three queries, three winners · hybrid + rerank · the scoreboard: 89% recall@1 | 7:52 |
| V · Your documents | TA lab: their corpus, their ten questions, their number | 8:12 |

## Start here
**Students (pre-work):** `python code/00_env_check.py` in the `iai-week3` env + bring ten questions about documents from your own work.

## Quick start -- Create environment (conda / miniconda)
```bash
conda create -n iai-week3 python=3.12
conda activate iai-week3
pip install -r requirements.txt
python prep_week3.py          # pre-pull gate: models, corpus checks, demo-claim assertions
python prep_week3.py --full   # + multilingual model for the Urdu-gap demo
```

## What's inside this folder?
| path | what each file contains? |
|------| -----------------------  |
| `code/01_embedding_playground.py` | Demo 1 (must work): six sentences → cosine matrix · `--live` room mode · `--urdu` meaning-tax |
| `code/02_build_the_assistant.py` | Demo 2 (must work) + the file walked on screen: parse → embed → 6-line search → cite or refuse · `--price` |
| `code/03_three_ways.py` | Demo 3 (must work): from-scratch BM25 vs dense vs hybrid+rerank — three queries chosen so each breaks a different method |
| `code/04_scoreboard.py` | Demo 4 + lab harness: recall@1/@5, MRR, refusals · `--corpus` for their own docs · `--sweep` |
| `code/05_gradio_app.py` | Lab stretch: the assistant behind a URL (read the `--share` residency warning) |
| `prep_week3.py` | The gate: pulls models offline-ready and **asserts every demo claim the deck makes** |
| `data/manual/` | The Indus Cement document pack: 8 volumes, 58 dated sections, pages 5–70 (course-written, synthetic) |
| `eval/questions.jsonl` | 40 labelled questions (35 answerable + 5 out-of-manual probes), written before any search ran |
| `animations/` | One Manim CE scene (embedding space / nearest neighbour) + rendered mp4 |
| `slides/` | The deck (26 slides, speaker notes = cue cards) + generator `build_deck.js` |

## Rebuilding things
- **Animation:** `conda activate iai-week2-anim && cd animations && manim -qm scenes.py EmbeddingSpaceScene`.
- **Index/scoreboard:** run `prep_week3.py` — every number the deck quotes regenerates (and is asserted).

## Provenance & credits
- Retrieval pipeline written from scratch for teaching (numpy + sentence-transformers); Okapi BM25 (Robertson et al., 1994; idf after Robertson & Spärck Jones, 1976) re-implemented inside `03_three_ways.py`.
- Animation adapted from the visual motifs in **3Blue1Brown**'s transformers-series scene code (github.com/3b1b/videos, MIT — `_2024/transformers/embedding.py`), re-implemented for Manim CE; see `animations/scenes.py` docstring.
- Models: `all-MiniLM-L6-v2` + `ms-marco-MiniLM-L-6-v2` (Apache-2.0), `multilingual-e5-small` (MIT) — licence register p.2 rows 2a–2d, on purpose.
- Corpus: course-created synthetic plant manual — register row 2c, also on purpose.