# Week 3 scoreboard — retrieval quality, measured

| method | recall@1 | recall@5 | MRR |
|---|---|---|---|
| bm25 | 50% | 70% | 0.58 |
| dense | 70% | 90% | 0.80 |
| hybrid | 60% | 70% | 0.66 |
| hybrid+rerank | 70% | 80% | 0.75 |

Refusal floor 0.35: refused 1/3 out-of-manual questions.

## Per-question ranks (None = not in top 10)

| type | q | bm25 | dense | hybrid | hybrid+rerank |
|---|---|---|---|---|---|
| direct | What is the minimum attendance required to appear in the E | 1 | 1 | 1 | 1 |
| direct | minimum CGPA required for the award of a gold medal | 1 | 1 | 1 | 1 |
| paraphrase | my father passed away and I could not sit one of my papers | None | 1 | 9 | 2 |
| paraphrase | the marks on one of my answers were never added up - can I | 2 | 2 | 2 | 1 |
| paraphrase | I want to stop studying for one term because of illness -  | 3 | 2 | 1 | 1 |
| paraphrase | I am a blind student and need a writer and extra time in t | 1 | 1 | 1 | 1 |
| keyword | Annexure-G proforma change of research supervisor | 1 | 1 | 1 | 1 |
| keyword | one-half 50% limit credit hours transfer from another univ | 1 | 1 | 1 | 1 |
| roman-urdu | admission cancel kis surat mein hoti hai? | None | 1 | None | None |
| roman-urdu | jurmana jama karane ki muddat kitne din hai? | None | None | None | None |