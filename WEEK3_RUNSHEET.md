# Class Notes: Week 3 Run Sheet — Retrieval-Augmented Generation
**Course:** Industrial AI (Seed Programming × ITU) · IAI-26 · Outline v8, Week 3
**Slot:** 7:00 PM · Zoom + Arfa Tower · 2 hours
**Split:** you lecture + live-build **0:00–1:12**, PhD TAs run the lab **1:12–2:00**
**The frame:** Week 2 ended on two promises — *answers with page numbers* and *the machine finally able to say "I don't know."* Tonight both are paid, live, and the context-stuffing bill is re-priced ~8× on the way. This is the only prep document; the cue cards ARE the deck's speaker notes. File map: [README.md](README.md).

---

## −3 days (not lecture day — do these TODAY)
- **Post the bring-your-documents ask in Discord now** (TAs own the post, `ta_lab_guide.md` prep item 2 — confirm it went out): *5+ documents as .md/.txt — pasting text out of PDFs is allowed and expected; scans wait for Week 6. Plus your ten questions.* Lane A of the lab dies if this goes out on Friday afternoon.
- Zoom link pinned in the group description (Week 2 feedback item — verify it's still there).
- **One-time (~10 min): install the local writer** — Ollama from [ollama.com/download](https://ollama.com/download), then `ollama pull qwen2.5:1.5b-instruct`. It's what makes slide 5's "zero network all night" true; `prep_week3.py` stays red until this is done.

## 0. The 40-minute prep plan (afternoon of the lecture)

| Min | Do this |
|---|---|
| 0–5 | `conda activate iai-week3` → `python prep_week3.py`. It **asserts every number the deck prints** — demo winners, the exact recall row, refusals 5/5, the price tokens, the sweep. **If anything is red, stop and fix — nothing else matters until it's green.** |
| 5–9 | Run Demo 1 once: `python code/01_embedding_playground.py` then `--urdu`. Screenshot the matrix (0.60 / 0.02 rows) as fallback. |
| 9–14 | Run Demo 2's four commands (crib below) — including the `--local` encore; confirm the local answer cites `[SOP-KILN-012 p.57]` and the pin. Screenshot all outputs. |
| 14–17 | Run Demo 3 (`code/03_three_ways.py`). The prep gate already pinned the scoreboard to slide 19 — no manual cross-check needed; `out/scoreboard.md` is the receipt. |
| 17–23 | Rehearse OUT LOUD, three beats only: the cold open (slide 1 notes, verbatim), the citation landing + prompt-pointing (slide 14 notes), the refusal (slide 15). Decide NOW which slide-14 variant you run: `--show-prompt` only, or + a second live run with the podium key (see §2a). |
| 23–27 | Play the animation mp4 from Finder (`animations/media/videos/scenes/720p30/`). Do NOT hand-embed it into the pptx — rebuilds erase embeds; Finder next to PowerPoint is the play path. |
| 27–33 | **Export the deck to PDF** (PowerPoint → File → Save As → PDF, into the desktop fallback folder). This is the human-at-keyboard step — the AppleScript route hangs headless on this Mac. Projector check: terminal 22pt, dark theme, `cd week3-rag`, env active. Wifi OFF once → re-run Demo 1 part A to prove offline → wifi back on for Zoom. |
| 33–40 | Desktop fallback folder: 4 screenshots + `out/scoreboard.md` + the mp4 + **the deck PDF**. Confirm TAs have posted `00_env_check.py` + pinned `ta_lab_guide.md` in Discord **before 6 PM**. |

**Standing admin (from the Week 2 forms):** repeat every room question into your mic before answering — every question, every time; the TAs have the same rule and one TA owns the Zoom room during the lab.

---

## 1. Your angle: the promise night

Do NOT open with "what is RAG" — the night defines it by building it. The cold-open script is on slide 1's speaker notes, verbatim; the wound-and-contract beat is slide 2. The room types along twice in the first 20 minutes (env ritual, run-along Demo 1) — protect both; they are the "more application" answer to the Week 2 forms.

---

## 2. The two things you must not screw up

**a) The citation moment (slide 14) must land honestly — in two beats.** Beat one, the teaching beat: `--ask "..." --show-prompt` prints the retrieval bars, then the grounded prompt — **the SOP's six real steps are INSIDE that prompt as the top extract; point at step 3 (the GD-104 pin) on screen.** The slide's terminal mock shows exactly this. Beat two, the encore: the same command with `--local` — **the answer is written on this laptop by Week 2's local model, citations intact, zero network.** The line to say: *"a 1.5B model just wrote a safe isolation answer. It could never have KNOWN this — it can WRITE it because retrieval already did the thinking."* No API key, no key decision, nothing to export. If the terminal dies anyway: the screenshot is on the desktop; *"this ran an hour ago in this room's prep; here is the frame."* Never debug in front of the room for more than 60 seconds.

**b) Demo measures → slide names it. Never the reverse.** Slide 19 shows 74 / 69 / 74 / 89 recall@1 — `prep_week3.py` asserts those exact numbers on lecture day, and Demo 4 re-prints them live before the slide appears (start it as slide 18 goes up; it computes while you explain fusion). Same rule for the 0.02 Urdu row and the 8× price factor. The order is the credibility. And reconcile the rupees on slide 16 before anyone else does: ₨3 lakh was the pilot department's invoice with estimated tokens; ₨6.2 lakh is tonight's measured, full-volume number.

---

## 3. Run of show (instructor block)

| Clock | Slide(s) | Beat |
|---|---|---|
| 0:00–0:10 | 1–4 | Cold open (slide 1 notes) · the wound + three-promise contract · the document pack · the two rules |
| 0:10–0:16 | 5–6 | Everyone types: `conda activate iai-week3`, `python code/00_env_check.py` · why Ctrl-F can't find "banging" · what an embedding IS |
| 0:16–0:28 | 7–10 | **DEMO 1 (run-along):** matrix → `--live` (**cap: two room phrases**) → `--urdu` · **[ANIM]** · cosine · the meaning tax · BM25 |
| 0:28–0:38 | 11–13 | The plan · chunking (measured sweep) · walk `02_build_the_assistant.py` — the room opens the file too; the six lines; the embed-the-title bug |
| 0:38–0:52 | 14–16 | **DEMO 2:** THE question → point at the pin inside the prompt — incident one closed · the robot question → the refusal · `--price` → the bill reconciled and re-priced |
| 0:52–1:04 | 17–19 | **DEMO 3:** three queries disagree · fusion + rerank — **start DEMO 4 as slide 18 goes up** · scoreboard prints → slide 19 names it (+ incident three corrected) |
| 1:04–1:12 | 20–22 | Wrong 20% — the debug tree (the interview question) · when NOT retrieval (45 s if tight) · lab handover |
| 1:12–2:00 | — | **TA block** → `handouts/ta_lab_guide.md`. TAs show slides 23–26 at ~1:55 (deck is already open — jump to 23). |

**Compression markers** (in order, if running long): cut Demo 1 `--urdu` (slide 9 keeps the fixture numbers) → cut the animation (the live demo already showed the map move) → slide 4 at 45 seconds → slide 21 to one sentence ("facts retrieve, behaviour fine-tunes — Week 11"). **Never cut:** the env ritual, Demo 2's citation + refusal, the scoreboard, slide 20.

---

## 4. Demo command crib

```bash
conda activate iai-week3 && cd week3-rag

# Demo 1 — embedding playground (MUST WORK; run-along)
python code/01_embedding_playground.py            # matrix; 0.60 vs 0.02
python code/01_embedding_playground.py --live     # two room phrases, then move
python code/01_embedding_playground.py --urdu     # the meaning tax

# Demo 2 — the assistant (MUST WORK; the night's core)
python code/02_build_the_assistant.py --ask "Isolation procedure - kiln ID fan bearing inspection?" --show-prompt
python code/02_build_the_assistant.py --ask "Isolation procedure - kiln ID fan bearing inspection?" --local   # the encore: written on this laptop
python code/02_build_the_assistant.py --ask "How do I reset the packing plant robot?"
python code/02_build_the_assistant.py --price

# Demo 3 — three ways (MUST WORK)
python code/03_three_ways.py

# Demo 4 — the scoreboard (START as slide 18 goes up; prints for slide 19)
python code/04_scoreboard.py
```

---

## 5. Contingency table

| If this breaks | Do this |
|---|---|
| Model cache missing at venue | It can't be — `prep_week3.py` proves it at home and nothing downloads at the venue. Fresh laptop anyway: desktop screenshots + `out/scoreboard.md`; the night survives on receipts. |
| PowerPoint / fonts / the pptx itself | Present the **deck PDF** from the fallback folder (prep step 27–33). Same slides, no animations chrome. |
| The animation mp4 won't play | Skip it — the `--live` playground already showed the concept moving. It's also first on the compression list. |
| `--live` gets a phrase that embeds weirdly | Gift, not failure: read the scores out, "the model was never taught your word — remember `preheater` from Week 2," move on. |
| Local writer down (Ollama not running) | `--show-prompt` carries the beat alone — the steps are inside the printed prompt, and the slide panel shows the extract, not the answer. Skip the encore; nothing else changes. |
| Cross-encoder slow on venue laptop | Demo 3 `--no-rerank`, quote the rerank rows from the desktop screenshot as "measured this afternoon." Demo 4 likewise. |
| "Why not just paste into the context / use ChatGPT?" | "We did — that's Incident Two. 11,281 measured tokens per question, every question, plus lost-in-the-middle. Slide 16 is that argument with a rupee sign." |
| "Why not a vector database?" | "58 sections fit in a numpy array. FAISS/pgvector/Qdrant earn their keep near ~100k chunks — the concepts transfer unchanged. Never install infrastructure before the array is the bottleneck." |
| "Can it read scanned invoices / photos?" | "Parsing the messy 90% is Week 6, Document Intelligence, an entire night. Tonight's manual is born-digital on purpose." |
| "Why did the reranker lose the part-number query?" | "Correct catch — rank 2, it's on the slide. No method wins every query type; that's why the decision is the aggregate, not any single demo." |
| Asked about coal mill / out-of-corpus questions the floor misses | "Hold that for the lab — Lane B is exactly that hunt, and you'll measure it yourself." Don't pre-empt the two-layer answer. |
| "How does the embedder work inside / is it a transformer?" | "A transformer encoder — cousin of Week 2's model. The anatomy gets its own night (Week 10). Tonight it's an instrument: we verify it with numbers, like a multimeter." |

---

## 6. Files in this folder
See [README.md](README.md) — one table, kept current there.
