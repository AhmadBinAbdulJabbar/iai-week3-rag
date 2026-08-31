#!/usr/bin/env python3
"""
Week 3 take-home · read-only text-to-SQL starter
=================================================
The Week 4 agent will CALL this file as a tool. Your contract:

  1. Natural-language question in → SQL → answer out.
  2. The tool is READ-ONLY **by construction**, not by politeness:
     the guard below must survive any prompt, any model output, any typo.
  3. Refusals are answers too: an unanswerable question returns a clear
     message, never a guess.

What's given: the guard, the schema, and the loop. What you write:
  - the SQL generation (an LLM if you have a key, else your own rules —
    pattern-matching 10 question shapes is a legitimate v1 and grades fine)
  - 5 test questions WITH expected answers, in TESTS below, verified.

Usage:
  python sql_tool_starter.py "total spend with Indus Lubricants"
  python sql_tool_starter.py --schema         # print the table schema
"""

import re
import sqlite3
import sys
from pathlib import Path

DB = Path(__file__).resolve().parent / "po.db"

# ---------------------------------------------------------------------------
# THE GUARD — the part that makes this shippable. Do not weaken it.
# A single statement, starting with SELECT, no mutation keywords anywhere.
# ---------------------------------------------------------------------------
FORBIDDEN = re.compile(
    r"\b(insert|update|delete|drop|alter|create|replace|attach|detach|pragma|vacuum)\b",
    re.IGNORECASE)


def run_readonly(sql: str):
    if ";" in sql.strip().rstrip(";"):
        raise ValueError("refused: multiple statements")
    if not sql.lstrip().lower().startswith("select"):
        raise ValueError("refused: only SELECT is allowed")
    if FORBIDDEN.search(sql):
        raise ValueError("refused: mutation keyword present")
    # belt AND braces: SQLite's own read-only mode via URI
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    try:
        cur = con.execute(sql)
        cols = [d[0] for d in cur.description]
        return cols, cur.fetchmany(50)
    finally:
        con.close()


SCHEMA = """purchase_orders(po_no, supplier, item_code, description, qty,
unit_price_pkr, total_pkr, ordered_date TEXT iso, received_date TEXT iso|NULL,
status: received|open|partial)"""


def question_to_sql(question: str) -> str:
    """YOUR WORK STARTS HERE.
    v1 without any API key: match question shapes with regexes and fill SQL
    templates (total spend by supplier / count by status / spend per month /
    largest orders / pending deliveries). v2 with a key: ask the model for
    ONE SELECT against SCHEMA — and note the guard still runs on whatever
    it returns, because the model is not the trust boundary. YOU are."""
    q = question.lower()
    m = re.search(r"total spend with (.+?)\s*$", q)
    if m:                                            # one worked example
        return ("SELECT supplier, SUM(total_pkr) AS total_pkr "
                "FROM purchase_orders WHERE supplier LIKE '%" +
                m.group(1).strip().replace("'", "") + "%' GROUP BY supplier")
    raise ValueError(f"no rule matches: {question!r} — add one (or wire a model)")


TESTS = [
    # ("question", expected_substring_of_answer)  ← write five, verify them
    ("total spend with Indus Lubricants", ""),     # fill the expectation in!
]

if __name__ == "__main__":
    if "--schema" in sys.argv:
        print(SCHEMA); sys.exit(0)
    question = " ".join(a for a in sys.argv[1:] if not a.startswith("-")) \
        or "total spend with Indus Lubricants"
    try:
        sql = question_to_sql(question)
        print(f"Q: {question}\nSQL: {sql}")
        cols, rows = run_readonly(sql)
        print(" | ".join(cols))
        for r in rows:
            print(" | ".join(str(x) for x in r))
    except ValueError as e:
        print(e)
