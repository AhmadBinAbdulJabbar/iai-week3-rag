import re
from bs4 import BeautifulSoup
from pathlib import Path

BLOCKS = ["p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "div", "td"]

def paras(f):
    soup = BeautifulSoup(f.read_text(encoding="windows-1252", errors="replace"), "html.parser")
    for t in soup(["script", "style"]):
        t.decompose()
    out = []
    for el in soup.find_all(BLOCKS):
        if el.find(BLOCKS):      # only leaf-ish blocks
            continue
        txt = re.sub(r"\s+", " ", el.get_text(" ")).strip()
        txt = txt.replace(" ", " ").strip()
        if txt and (not out or out[-1] != txt):
            out.append(txt)
    return out

for f in sorted(Path("raw").glob("*.html")):
    if f.stat().st_size < 5000:
        continue
    ps = paras(f)
    Path("para").mkdir(exist_ok=True)
    (Path("para") / (f.stem + ".txt")).write_text("\n".join(ps), encoding="utf-8")
    print(f"{f.stem:20s} {len(ps):5d} paras {sum(len(p.split()) for p in ps):6d} words")
