#!/usr/bin/env python3
"""Cost-sheet p.2 · section 4 — the error budget.

Page one's forgotten line: what a WRONG answer costs, times how often you are
wrong. Every input below is an assumption YOU own — edit them, and the sheet
records the reasoning, not just the total.

    python tools/error_budget.py
"""

# --- 1 · SEVERITY: cost of ONE wrong answer that someone acts on ------------
# Failure path costed: the assistant overstates the fine-payment window that
# DISC-609 sets at ten (10) days; the student misses it; per that clause their
# name is struck off the rolls and they must be re-admitted.
SEVERITY = {
    "Registrar staff time to handle the appeal (3 h x PKR 1,500 loaded)": 4_500,
    "Re-admission / processing fee the student pays again":              5_000,
    "One semester of delay (student's semester fee — LOOK UP the real":  0,
    "  figure at vu.edu.pk/FeeStructure.aspx and replace this zero)":     0,
}

# --- 2 · EXPOSURE: not every wrong answer becomes a harm --------------------
# Most students cross-check a surprising answer with the office. This is the
# fraction who act on it without verifying. Estimated, not measured — and the
# single most sensitive input on this page.
P_ACTED_ON = 0.10

# --- 3 · WRONG-ANSWER RATE: two floors, both measured -----------------------
RATES = {
    "retrieval only (1 - recall@1 = 1 - 0.70)": 0.30,
    "end-to-end with the 1.5B local writer (2 of 5 correct, n=5!)": 0.60,
}

QUERIES_PER_DAY = 1_300      # the course's teaching constant, NOT VU traffic
COMPUTE_PKR_DAY = 2_215      # retrieval column, cost sheet section 3

severity = sum(SEVERITY.values())
print(f"\n  1 · severity of one acted-on wrong answer")
for k, v in SEVERITY.items():
    print(f"      {k:<62} PKR {v:>9,}")
print(f"      {'TOTAL':<62} PKR {severity:>9,}")

expected = severity * P_ACTED_ON
print(f"\n  2 · x P(acted on without verifying) = {P_ACTED_ON:.0%}"
      f"   ->  expected cost per wrong answer  PKR {expected:>9,.0f}")

print(f"\n  3 · x wrong-answer rate  ->  the error budget\n")
print(f"      {'basis':<52}{'per query':>12}{'per day':>14}")
print("      " + "-" * 78)
for label, rate in RATES.items():
    per_q = expected * rate
    print(f"      {label:<52}{'PKR ' + format(per_q, ',.0f'):>12}"
          f"{'PKR ' + format(per_q * QUERIES_PER_DAY, ',.0f'):>14}")
print("      " + "-" * 78)

worst = expected * max(RATES.values()) * QUERIES_PER_DAY
print(f"\n  4 · the comparison that matters")
print(f"      compute cost (retrieval)   PKR {COMPUTE_PKR_DAY:>12,} / day")
print(f"      error budget (worst case)  PKR {worst:>12,.0f} / day"
      f"   = {worst / COMPUTE_PKR_DAY:,.0f}x the compute bill")
print("\n      If that ratio holds, the token bill is not the expensive part of")
print("      this system — being wrong is. Optimising the PKR 2,215 while")
print("      ignoring the error rate is optimising the wrong number.\n")
