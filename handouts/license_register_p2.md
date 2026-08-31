# Licence & Data-Residency Register — Page Two (Week 3 rows)
**A standing artifact of IAI-26.** Row zero opened in Week 2 with the model you trained. Tonight adds the retrieval stack — and the register's most-ignored column does its first real work: **where does the DATA go?** In a retrieval system, *your documents* are the data — they flow through the embedder, sit in the index, and ride inside every prompt.

**The Week 3 lesson the register encodes:** an "open-source model" question in Week 2 becomes a **document-residency** question in Week 3. Embedding your SOPs through a hosted API = your SOPs leave the premises, chunk by chunk. `--share` on a demo app = your corpus behind a public URL. Both are register rows, decided BEFORE the first run.

---

## The rows to add tonight

| # | model / asset | version pinned | licence (exact name) | AUP? | commercial use? | derivative obligations | data residency: where does the DATA go? | decision | notes |
|---|---|---|---|---|---|---|---|---|---|
| 2a | all-MiniLM-L6-v2 (embedder) | HF revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41` (from `models/models--sentence-transformers--all-MiniLM-L6-v2/refs/main`) | Apache-2.0 | — | yes | notice file travels with redistribution | **fully local** — documents never leave the laptop; `models/` is a local cache, nothing is uploaded | **ADOPTED** for this project | 22M params, 384 dims. Trained mostly on English — and I **measured** the gap rather than assuming it: both Roman Urdu questions failed (`out/scoreboard.md`, ranks `None`/`None`), one of them at every method. This row is the reason row 2d exists |
| 2b | ms-marco-MiniLM-L-6-v2 (reranker) | HF revision `233902d25c440f23af6f7d6e94d2946bac0bee0a` | Apache-2.0 | — | yes | as above | fully local — reads (question, chunk) pairs on this machine | **MEASURED, NOT ADOPTED** | On my corpus reranking scored recall@5 80% against dense's 90%, because it can only reorder what fusion hands it. Kept in the register because I ran it and it saw every chunk — running something is what creates the row, not shipping it |
| 2c | **VU student regulations (my corpus!)** | Academic Rules **2021**, Examination Regulations (Conduct) **2021**, Admission Policy **2021**, Discipline & Conduct, HEC/VU Disability Policy — retrieved **2026-08-25** from `handbook.vu.edu.pk` | **© Virtual University of Pakistan — published public regulations, no explicit open licence** | VU website terms | **no — coursework only** | text reproduced unaltered; reformatted into section headers by `tools/build_vu_corpus.py`, provenance line on every section | **stays on my laptop.** Indexed locally, embedded locally, never uploaded. Not published, not shared, **not put behind a Gradio `--share` URL** | **ADOPTED for coursework, NOT for redistribution** | Public ≠ freely licensed. These are someone else's copyrighted documents; my rights extend to reading and analysing them, not republishing them. Owner: VU Registrar Office. Approved by: nobody but me — which is exactly the entry a real review would challenge |
| 2d | *(considered, not used)* multilingual-e5-small | HF revision `614241f622f53c4eeff9890bdc4f31cfecc418b3` (already cached by `prep_week3.py --full`) | MIT | — | yes | — | fully local | **NOT USED — the identified fix** | Part C traced my one total failure to row 2a's English-only training. This is the swap that Part C's diagnosis points at; the register records that I know the fix and have not yet measured it |
| 2e | **USED** — qwen2.5:1.5b-instruct via Ollama | Ollama tag `qwen2.5:1.5b-instruct` — **pin the digest before claiming this row** | Apache-2.0 | — | yes | notice file travels with redistribution | **fully local** — with this row filled the ENTIRE pipeline is a no-egress column | **ADOPTED — and exercised** | Ran via `tools/measure_latency.py --local`: every answer was written on this laptop, **zero network**. Answer cost ₨0/query, measured. With this row real, rows 2a+2b+2c+2e form a complete no-egress column — no VU text has ever left this machine. Caveat recorded honestly: at 1.5B the writer refused twice with the answer in its prompt and once ignored the grounding rules, so "local" here costs answer quality, not money |
| 2f | *(NOT used)* answering API (e.g. Claude) | — | proprietary — API terms | per ToS | yes | — | **would send retrieved chunks + question off-premises on every call** — region? retention? training-on-inputs? | **DECLINED for this submission** | No `ANTHROPIC_API_KEY` was ever set; every run printed the prompt instead of calling out, so **no VU text left this machine**. Worth stating positively: had I used one, only the ~1,109 retrieved tokens would travel, not the 46,738-token corpus — that is the residency argument *for* retrieval, and it is a smaller leak, not no leak |
| 2g | *(NOT used)* Gradio `--share` tunnel | — | — | — | — | — | **would put the corpus behind a public URL for 72h** | **DECLINED — deliberately** | The stretch task is explicitly scoped to the plant corpus (course-created, register row 2c in the original). Tunnelling someone else's copyrighted regulations to gradio.live is the exact failure mode this page exists to prevent |

---

## Fill-in guidance
- **Local embedder + local index + API answerer** is the common industrial compromise: only the retrieved half-page travels, not the corpus. Write that sentence in the residency column — it is the architecture argument this register exists to force.
- **Your own documents get a row the moment you index them.** Owner, sensitivity, and who approved the indexing. "It's just a demo" is how SOPs end up on gradio.live.
- **Pin versions.** "all-MiniLM-L6-v2" resolves to whatever HF serves today; your recall@1 was measured on a specific revision. The scoreboard is only reproducible if the row is.

---

## What this page cost me to fill honestly

Three entries were uncomfortable, which is how I know the exercise worked.
**2c** — I scraped a public website and indexed it; "it's public" felt like
permission until I had to write the licence column and found there isn't one.
**2b** — I nearly left it out because I am not shipping the reranker, but I ran
it, and running it means it read every chunk of the corpus. **2f** — the empty
row is the strongest one on the page: it records a decision not to send
anything, and the only reason I can prove it is that every run printed the
prompt instead of calling an API.

**The interview question this page answers:** *"You're deploying document search for a bank. Which parts of the stack see the documents, and which of those leave the building?"* — you answer it column by column, from this register.
