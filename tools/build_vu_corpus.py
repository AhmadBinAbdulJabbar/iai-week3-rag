#!/usr/bin/env python3
"""Turn the scraped VU handbook pages into a Week-3 RAG corpus.

Output: mydocs/*.md, using the course's own section header format
        '## [ID] Title · Manual p. N'

The only judgement call in here is what counts as a HEADING: the Word export
gives us numbered clauses at every level, and a numbered body sentence
('13. The student will have to pay...') must not become a section title —
the title is embedded with the body, so a bad title poisons retrieval.
"""
import re
from pathlib import Path

SRC, OUT = Path("para"), Path("mydocs")
RETRIEVED = "2026-08-25"

H_NUM   = re.compile(r"^(\d{1,2}(?:\.\d{1,2})?)[\.\)]?\s+(\S.*)$")
H_ALPHA = re.compile(r"^([A-Z])[\.\)]\s+([A-Z].*)$")
STOP    = ("Virtual University Of Pakistan", "Any other Co-opted", "Annexure")

# Two of the eight source documents are not numbered at all — their headings
# are bare phrases. Listing them explicitly beats loosening the detector and
# turning every short sentence in the other six documents into a section.
EXTRA = {
 "registrar": ["PROCEDURE:",
   "v Course Exemption/Transfer of Credit Hour(s) - General Policy",
   "v For Non-VU students in addition to General Policy",
   "v For VU-Students in addition to General Policy"],
 "cocurricular": ["Preamble:", "Proposal:", "Aims & Objective", "Management Structure",
   "Core Committee", "Standing Committee", "The Chief Organizer and Deputy Chief Organizer:",
   "Functions of Chief Organizer:",
   "Coordinators for Sports and Coordinator for Co-Curricular Activities",
   "Functions of Coordinator:", "Conveners & Co-conveners of Societies/Clubs and teams",
   "Central Management Committees of Societies/Clubs and Sports",
   "Student President at campus level", "Responsibilities of Student President:",
   "Reporting Mechanism:", "Criteria for Student President",
   "Who cannot apply for Student President?", "Budget :", "Awards And Honors.",
   "Evaluation criteria"],
}

def titleish(t):
    """Headings are Title Case or CAPS; body sentences are not."""
    words = [w for w in re.findall(r"[A-Za-z][A-Za-z’'\-]*", t) if len(w) > 2]
    if not words:
        return False
    if t.isupper():
        return True
    caps = sum(1 for w in words if w[0].isupper())
    return caps / len(words) >= 0.6

def is_heading(p, extra=()):
    if p.strip() in extra:
        return p.strip().lstrip("v ").rstrip(":.")
    if len(p) > 80 or p.rstrip().endswith((";", ",")):
        return None
    for rx in (H_NUM, H_ALPHA):
        m = rx.match(p)
        if m and titleish(m.group(2)):
            return m.group(2)
    if p.isupper() and 6 < len(p) < 80:
        return p
    return None

FIXES = {"Vu": "VU", "Cgpa": "CGPA", "Gpa": "GPA", "Gp": "GP", "Ms": "MS",
         "Mphil": "MPhil", "Phd": "PhD", "Hec": "HEC", "Bs": "BS", "Cac": "CAC",
         "Dac": "DAC", "Sops": "SOPs", "Tors": "TORs", "Opkst": "OPKST"}

def clean_title(t):
    t = re.sub(r"\s*[\.…]+\s*\d*$", "", t).strip(" :.-–")
    t = re.sub(r"\s+", " ", t)
    if t.isupper():
        t = t.title()
    out = []
    for w in t.split():
        core = w.strip("()/,.")
        rep = FIXES.get(core)
        out.append(w.replace(core, rep) if rep else w)
    t = " ".join(out)
    return t.replace("(S)", "(s)").replace("(Es)", "(es)")

def sections(name, lo=0, hi=None, context=None):
    lines = SRC.joinpath(name + ".txt").read_text(encoding="utf-8").splitlines()
    hi = len(lines) if hi is None else hi
    extra = EXTRA.get(name, ())
    out, title, body = [], None, []
    for p in lines[lo:hi]:
        h = is_heading(p, extra)
        if h:
            if title and body:
                out.append((clean_title(title), body))
            title, body = h, []
        elif title:
            body.append(p)
    if title and body:
        out.append((clean_title(title), body))
    out = [(t, b) for t, b in out if not any(s in t for s in STOP)]
    if context:                      # 'Final Year Project' means nothing alone
        out = [(f"{context} — {t}", b) for t, b in out]
    return out

def merge_small(secs, floor=55):
    merged = []
    for t, b in secs:
        n = sum(len(p.split()) for p in b)
        if merged and n < floor:
            pt, pb = merged[-1]
            merged[-1] = (pt, pb + [f"**{t.split(' — ')[-1]}.**"] + b)
        else:
            merged.append((t, b))
    return [(t, b) for t, b in merged if sum(len(p.split()) for p in b) >= 25]

def dedupe(secs):
    seen, out = {}, []
    for t, b in secs:
        seen[t] = seen.get(t, 0) + 1
        out.append((t if seen[t] == 1 else f"{t} (continued)", b))
    return out


def write_volume(fname, vol_title, doc_id, source, prefix, start_no, secs, start_page):
    OUT.mkdir(exist_ok=True)
    L = [f"# Virtual University of Pakistan — Student Regulations · {vol_title}",
         f"*Document {doc_id} · Source: {source}*",
         f"*Retrieved {RETRIEVED} from handbook.vu.edu.pk · reformatted for retrieval; "
         f"clause text unchanged*", ""]
    page = start_page
    for i, (title, body) in enumerate(dedupe(secs)):
        L += [f"## [{prefix}-{start_no + i}] {title} · Manual p. {page}",
              f"*Source: {source} · Owner: Registrar Office*", ""] + body + [""]
        page += 1
    (OUT / fname).write_text("\n".join(L), encoding="utf-8")
    return len(secs), page

PROG_CTX = [(469, 516, "Four-Year Bachelor Programme"),
            (516, 544, "BS Lateral / Two-Year Bachelor Programme"),
            (544, 574, "Associate Degree (Two-Year) Programme"),
            (574, 612, "Two-Year Master Programme"),
            (612, 730, "MS/MPhil Programme")]

prog = []
for lo, hi, ctx in PROG_CTX:
    prog += sections("academic_rules", lo, hi, context=ctx)

plan = [
  ("01_academic_rules.md", "Volume 1: Academic Rules & Semester System", "VU-ACAD-2021",
   "VU Academic Rules and Regulations, 2021", "ACAD", 101,
   merge_small(sections("academic_rules", 57, 469)), 5),
  ("02_programme_regulations.md", "Volume 2: Programme & Research Regulations", "VU-PROG-2021",
   "VU Academic Rules and Regulations, 2021 (Programme Regulations)", "PROG", 201,
   merge_small(prog), 25),
  ("03_examination_conduct.md", "Volume 3: Examination Conduct", "VU-EXAM-2021",
   "VU Examination Regulations (Conduct), 2021", "EXAM", 301,
   merge_small(sections("exam_regs", 121, 382)), 45),
  ("04_results_and_documents.md", "Volume 4: Results, Transcripts & Degrees", "VU-DOCS-2021",
   "VU Examination Regulations (Conduct), 2021", "DOCS", 401,
   merge_small(sections("exam_regs", 382, 612)), 62),
  ("05_admission_policy.md", "Volume 5: Admission Policy & Regulations", "VU-ADM-2021",
   "VU Admission Policy and Regulations, 2021", "ADM", 501,
   merge_small(sections("admission_policy", 3)), 80),
  ("06_discipline_and_conduct.md", "Volume 6: Student Discipline & Conduct", "VU-DISC",
   "VU Regulations Relating to Students Discipline and Conduct", "DISC", 601,
   merge_small(sections("discipline", 3)), 105),
  ("07_disability_support.md", "Volume 7: Students with Disabilities", "VU-DSA",
   "VU/HEC Policy for Students with Disabilities at Higher Education Institutions", "DSA", 701,
   merge_small(sections("disabilities", 2)), 120),
  ("08_exemption_and_activities.md", "Volume 8: Course Exemption & Co-Curricular Rules", "VU-REG",
   "VU Registrar Office — course exemption/transfer; rules for extra & co-curricular activities",
   "REG", 801, merge_small(sections("registrar") + sections("cocurricular")), 135),
]

total = 0
for fname, vt, did, src, pfx, n0, secs, p0 in plan:
    n, _ = write_volume(fname, vt, did, src, pfx, n0, secs, p0)
    w = sum(sum(len(p.split()) for p in b) for _, b in secs)
    print(f"{fname:34s} {n:3d} sections {w:6d} words  (avg {w//max(n,1):3d})")
    total += n
print(f"\nTOTAL: {total} sections")
