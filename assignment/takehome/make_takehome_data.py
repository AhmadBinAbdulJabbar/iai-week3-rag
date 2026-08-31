#!/usr/bin/env python3
"""
Week 3 take-home · data generator (already run — files ship with the repo).
Re-run only to regenerate: python make_takehome_data.py
Creates:
  po_register_messy.xlsx  — the spreadsheet as plants actually keep them
  po.db                   — SQLite purchase_orders, clean, for text-to-SQL
Deterministic (seeded) so everyone grades against the same data.
Requires: pip install openpyxl (xlsx part); sqlite3 is stdlib.
"""

import random
import sqlite3
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
random.seed(26)

SUPPLIERS = ["Zephyr Bearings Ltd", "Indus Lubricants", "PakSeal Industries",
             "Crescent Refractories", "MillTech Spares", "Karachi Filter House"]
ITEMS = [("GRS-KG320-25", "KG-320 open-gear grease 25kg", 48500),
         ("GRS-EP2-18", "EP2 lithium grease 18kg", 21500),
         ("OIL-VG68-209", "ISO VG68 turbine oil 209L", 92000),
         ("OIL-VG320-209", "ISO VG320 EP gear oil 209L", 118000),
         ("FIL-BAG-160", "PTFE filter bag dia160", 3900),
         ("PV-DIA-40", "pulse valve diaphragm kit", 5200),
         ("CP-GR-7", "grate plate pattern CP-GR-7", 61000)]


def rows():
    d0 = date(2026, 1, 6)
    for i in range(120):
        code, desc, unit = random.choice(ITEMS)
        sup = random.choice(SUPPLIERS)
        qty = random.choice([1, 2, 2, 3, 4, 6, 10])
        ordered = d0 + timedelta(days=random.randint(0, 210))
        received = ordered + timedelta(days=random.randint(3, 45)) if random.random() > .15 else None
        yield (f"PO-26-{1000+i}", sup, code, desc, qty, unit, qty*unit,
               ordered, received, random.choice(["received", "received", "received", "open", "partial"]))


def make_db(data):
    db = HERE / "po.db"
    db.unlink(missing_ok=True)
    con = sqlite3.connect(db)
    con.execute("""CREATE TABLE purchase_orders(
        po_no TEXT PRIMARY KEY, supplier TEXT, item_code TEXT, description TEXT,
        qty INTEGER, unit_price_pkr INTEGER, total_pkr INTEGER,
        ordered_date TEXT, received_date TEXT, status TEXT)""")
    con.executemany("INSERT INTO purchase_orders VALUES (?,?,?,?,?,?,?,?,?,?)",
                    [(r[0], r[1], r[2], r[3], r[4], r[5], r[6],
                      r[7].isoformat(), r[8].isoformat() if r[8] else None, r[9])
                     for r in data])
    con.commit(); con.close()
    print(f"wrote {db.name}: 120 rows")


def make_messy_xlsx(data):
    """The same data, the way the stores office actually keeps it:
    a merged title, units buried in headers, a header that CHANGES half-way,
    three date formats, numbers with commas as text, and a stray TOTAL row."""
    from openpyxl import Workbook
    wb = Workbook(); ws = wb.active; ws.title = "PO Register FY26"
    ws.merge_cells("A1:H1")
    ws["A1"] = "INDUS CEMENT (PVT) LTD — LINE 2 STORES — PO REGISTER — FY 2026 (Jan onwards)"
    ws.append([])
    ws.append(["PO Number", "Supplier", "Item", "Qty", "Unit Price (Rs.)",
               "Amount", "Date of Order", "Recd."])
    fmts = ["%d/%m/%Y", "%d-%b-%y", "%Y-%m-%d"]
    for i, r in enumerate(data):
        if i == 40:                      # the clerk changed the layout mid-year
            ws.append([]); ws.append(["-- format change w.e.f. May: amount now BEFORE qty --"])
            ws.append(["PO Number", "Supplier", "Item", "Amount (Rs.)", "Qty",
                       "Rate", "Order Dt", "Received Dt"])
        f = fmts[i % 3]
        od = r[7].strftime(f)
        rd = r[8].strftime(fmts[(i + 1) % 3]) if r[8] else ("pending" if i % 7 else "")
        amount = f"{r[6]:,}"             # number as text, with commas
        if i < 40:
            ws.append([r[0], r[1], f"{r[2]} {r[3]}", r[4], r[5], amount, od, rd])
        else:
            ws.append([r[0], r[1], f"{r[2]} {r[3]}", amount, r[4], r[5], od, rd])
    ws.append([]); ws.append(["", "", "TOTAL (approx)", "", "", "=SUM(F4:F43)", "", ""])
    out = HERE / "po_register_messy.xlsx"
    wb.save(out)
    print(f"wrote {out.name}: merged title, header drift at row 40, 3 date formats")


if __name__ == "__main__":
    data = list(rows())
    make_db(data)
    make_messy_xlsx(data)
