# Module 1 — Week 3 Assignment — Ground Something Real
**Industrial AI (IAI-26) · due Thursday 23:59 · submit in Google Classroom #week3-submissions**
Everything runs offline in `iai-week3` except the optional stretch. Working graduates: run Part B on your employer's documents **internally** — do not publish that URL; the register row IS the homework there.

---
## Part A — the scoreboard, reproduced (everyone)
1. `python prep_week3.py` → `python code/04_scoreboard.py` on the plant corpus.
2. Submit `out/scoreboard.md`.

## Part B — your own corpus (the real assignment)
1. A folder of 5+ documents from YOUR world (work docs, university regulations, a hobby manual — any text you can legally use; add the `## [ID] Title · Manual p. N` headers).
2. Your ten pre-work questions as `questions.jsonl`, gold labels written **before** you run anything.
3. `python code/04_scoreboard.py --corpus yourfolder/ --questions yourq.jsonl` → submit the table plus **three sentences**: which method won on your corpus, and your best guess why (part numbers? paraphrase? language?).

## Part C — one failure, diagnosed
Pick any wrong answer from A or B. Two sentences: **retrieval or generation**, and the per-question rank from `out/scoreboard.md` that proves it. (This is the interview question. Practise it on paper once and you own it.)

## Part D — the standing artifacts
- **Cost sheet p.2** (`handouts/cost_to_run_sheet_p2.md`): sections 1–3 with the plant numbers, section 4 with your scoreboard.
- **Licence register p.2** (`handouts/license_register_p2.md`): rows 2a–2c minimum; 2e/2f if you used them.

## Stretch (Month-1 portfolio)
`python code/05_gradio_app.py --share` on the **plant corpus** → screenshot of the public URL in Discord. Read the residency warning in the file first — that reading is part of the exercise.

---
# Module 2 — Take-home (graded)
**Industrial AI (IAI-26) · due Friday 23:59 · submit in submit in Google Classroom  #week3-submissions**

Challenge 01's other two data sources, so Week 4's agent has tools waiting:

1. **The messy spreadsheet** — `assignment/takehome/po_register_messy.xlsx`: merged cells, header drift at row 40, three date formats, numbers-as-text. Write `clean_spreadsheet.py` (pandas/openpyxl — no AI required, that is the point) producing one tidy CSV with ISO dates and real numbers. The walkthrough shows one approach; yours may be better.
2. **Read-only text-to-SQL** — `assignment/takehome/po.db` (SQLite, table `purchase_orders`). Extend `assignment/takehome/sql_tool_starter.py`: it must answer "total spend with supplier X this quarter?" style questions and must **refuse anything that is not a SELECT** (the starter shows the guard; your job is to keep it airtight and add 5 test questions with expected answers).

Both become tools the Week 4 agent calls. Ship them broken and next week's agent inherits the breakage — which is, incidentally, exactly how it works in industry.
