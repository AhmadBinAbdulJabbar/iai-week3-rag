#!/usr/bin/env python3
"""
Week 3 · Demo 2 (MUST WORK) — Build the Assistant
==================================================
Industrial AI (IAI-26) · Retrieval-Augmented Generation

The Indus Cement copilot, rebuilt the right way, in one readable file:

    parse   the plant's own manual into chunks that remember where they came from
    embed   every chunk once  →  a matrix of vectors  (the index)
    search  embed the question, cosine against the matrix, take the top k
    answer  put ONLY the retrieved chunks in front of the model,
            demand a citation — or refuse when nothing scores above the floor

The entire search engine is the six lines inside `search()`. Everything else
is honest bookkeeping. No framework, no vector database — numpy, on a laptop,
over 58 sections of manual. (You outgrow this at ~100k chunks: FAISS/pgvector.
The concepts do not change, only the index structure.)

Usage:
  python 02_build_the_assistant.py --build            # parse + embed + save index
  python 02_build_the_assistant.py --ask "Isolation procedure - kiln ID fan bearing inspection?"
  python 02_build_the_assistant.py --ask "..." --show-prompt   # print the grounded prompt, no API
  python 02_build_the_assistant.py --ask "..." --local  # answer written ON THIS LAPTOP (Ollama)
  python 02_build_the_assistant.py --price            # what this architecture does to the ₨3 lakh bill
  python 02_build_the_assistant.py --chunk-words 160  # sub-section chunking (for the Act IV sweep)

Offline by design: retrieval never touches the network, and with --local the
ANSWER doesn't either — Week 2's local model (qwen2.5:1.5b via Ollama, pulled
once at home) writes the wording from the grounded prompt. It can, precisely
because retrieval already did the thinking: the SOP extract sits in the prompt
verbatim. Without --local: the assembled prompt and citations are shown (which
IS the teaching demo), or the hosted API answers if ANTHROPIC_API_KEY is set.
Requires: prep_week3.py run once (downloads the embedding model to ../models).
"""

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path

import numpy as np

# ---------------------------------------------------------------------------
# Paths and constants — everything lives inside week3-rag/, nothing hidden.
# ---------------------------------------------------------------------------
ROOT       = Path(__file__).resolve().parent.parent
MANUAL_DIR = ROOT / "data" / "manual"
OUT_DIR    = ROOT / "out"
MODEL_DIR  = ROOT / "models"                 # pre-pulled by prep_week3.py
EMBED_MODEL = "all-MiniLM-L6-v2"             # 384 dims, 22M params, Apache-2.0
ANSWER_MODEL = os.environ.get("IAI_ANSWER_MODEL", "claude-haiku-4-5-20251001")

# The local writer (--local): Week 2's local-model story returns as tonight's
# answer step. A 1.5B model can write this answer ONLY because retrieval has
# already done the thinking — the SOP extract is inside the prompt verbatim.
LOCAL_MODEL = os.environ.get("IAI_LOCAL_MODEL", "qwen2.5:1.5b-instruct")
LOCAL_URL   = os.environ.get("IAI_LOCAL_URL",
                             "http://localhost:11434/v1/chat/completions")
FLOOR      = 0.35    # cosine floor: below this, the honest answer is "I don't know"

# One section header looks like:   ## [SOP-KILN-012] Title · Manual p. 57
SECTION_RE = re.compile(
    r"^## \[(?P<sid>[A-Z]+-[A-Z0-9-]+)\] (?P<title>.+?) · Manual p\. (?P<page>\d+)\s*$"
)
META_RE = re.compile(r"^\*Effective (?P<date>[0-9-]{10})[^*]*\*\s*$")


@dataclass
class Chunk:
    """One retrievable unit. The metadata is not decoration — the citation the
    model gives, and the date that makes a policy answer defensible, live here."""
    sid: str        # section id, e.g. SOP-KILN-012
    title: str
    page: int
    date: str       # effective date of the section's document
    source: str     # file it came from
    part: int       # 0 for whole-section chunks; 1..n when a section is split
    text: str

    def cite(self) -> str:
        tag = self.sid if self.part == 0 else f"{self.sid}·{self.part}"
        return f"[{tag} p.{self.page}]"

    def embed_text(self) -> str:
        # Embed the heading WITH the body: a manual's headings carry half its
        # meaning ("— isolation for bearing inspection"). Leaving them out was
        # this file's first real bug, found by measuring, not by reading.
        return f"{self.title}. {self.text}"


# ---------------------------------------------------------------------------
# 1 · PARSE — the manual's own structure is the best chunker it has
# ---------------------------------------------------------------------------
def parse_manual(manual_dir: Path = MANUAL_DIR, chunk_words: int = 0) -> list[Chunk]:
    """Split the manual at its section headings; carry id, page and date on
    every chunk. chunk_words=0 keeps whole sections (~90-340 words each).
    chunk_words=N re-splits section bodies into ~N-word pieces with overlap —
    exists so we can MEASURE what chunk size does, not to be clever."""
    chunks: list[Chunk] = []
    for path in sorted(manual_dir.glob("*.md")):
        sid = title = date = None
        page = 0
        body: list[str] = []

        def flush():
            if sid is None:
                return
            text = "\n".join(body).strip()
            if not text:
                return
            if chunk_words <= 0:
                chunks.append(Chunk(sid, title, page, date or "", path.name, 0, text))
            else:
                words = text.split()
                step = max(chunk_words - 30, 30)          # 30-word overlap
                for i, start in enumerate(range(0, len(words), step)):
                    piece = " ".join(words[start:start + chunk_words])
                    if len(piece.split()) < 15 and i > 0:
                        break                              # skip trailing slivers
                    chunks.append(Chunk(sid, title, page, date or "", path.name, i + 1, piece))

        for line in path.read_text(encoding="utf-8").splitlines():
            m = SECTION_RE.match(line)
            if m:
                flush()
                sid, title, page = m["sid"], m["title"], int(m["page"])
                date, body = None, []
            elif sid is not None:
                mm = META_RE.match(line)
                if mm and date is None:
                    date = mm["date"]
                else:
                    body.append(line)
        flush()
    return chunks


# ---------------------------------------------------------------------------
# 2 · EMBED — every chunk becomes a point in meaning-space, once
# ---------------------------------------------------------------------------
_model = None

def embedder():
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer(EMBED_MODEL, cache_folder=str(MODEL_DIR))
    return _model


def build_index(chunk_words: int = 0, quiet: bool = False) -> tuple[np.ndarray, list[Chunk]]:
    """Embed the whole manual → (matrix, chunks). Cached in out/ so the venue
    demo re-embeds nothing; delete out/index_*.npz to rebuild from scratch."""
    # Read MANUAL_DIR at CALL time, not from the def-time default: the lab
    # harness points a run at another corpus by rebinding this global
    # (04_scoreboard.py --corpus), and a default argument never sees that.
    chunks = parse_manual(MANUAL_DIR, chunk_words)
    tag = "section" if chunk_words <= 0 else f"w{chunk_words}"
    if MANUAL_DIR != ROOT / "data" / "manual":   # keep corpora in separate caches
        tag += "_" + MANUAL_DIR.name
    cache = OUT_DIR / f"index_{tag}.npz"
    meta  = OUT_DIR / f"chunks_{tag}.json"
    if cache.exists() and meta.exists():
        stored = json.loads(meta.read_text(encoding="utf-8"))
        same = (isinstance(stored, dict) and stored.get("model") == EMBED_MODEL
                and len(stored["chunks"]) == len(chunks)
                and all(s["text"] == c.text and s["title"] == c.title
                        for s, c in zip(stored["chunks"], chunks)))
        if same:
            return np.load(cache)["E"], chunks
    if not quiet:
        print(f"  embedding {len(chunks)} chunks with {EMBED_MODEL} "
              f"(~seconds on a laptop, once) ...")
    E = embedder().encode([c.embed_text() for c in chunks],
                          normalize_embeddings=True,      # unit length → dot = cosine
                          show_progress_bar=False)
    OUT_DIR.mkdir(exist_ok=True)
    np.savez_compressed(cache, E=E.astype(np.float32))
    meta.write_text(json.dumps({"model": EMBED_MODEL,
                                "chunks": [asdict(c) for c in chunks]},
                               ensure_ascii=False, indent=1), encoding="utf-8")
    return E, chunks


# ---------------------------------------------------------------------------
# 3 · SEARCH — the entire retrieval product. Six lines.
# ---------------------------------------------------------------------------
def search(query: str, E: np.ndarray, chunks: list[Chunk], k: int = 4):
    """Embed the question into the same space as the manual, measure the cosine
    to every chunk at once, return the k nearest. That's the whole engine."""
    q = embedder().encode([query], normalize_embeddings=True)[0]   # question → vector
    scores = E @ q                                                 # cosine vs ALL chunks
    top = np.argsort(-scores)[:k]                                  # k best, best first
    return [(float(scores[i]), chunks[i]) for i in top]


# ---------------------------------------------------------------------------
# 4 · ANSWER — grounded prompt: citation, or refusal. Never a naked guess.
# ---------------------------------------------------------------------------
# The corpus is swappable (--corpus); the prompt that DESCRIBES the corpus must
# be too, or a university's regulations get answered by a cement-plant persona.
# A corpus folder may carry its own _corpus.json with any of these keys; the
# plant defaults below are unchanged, so --price and prep_week3.py still assert
# the same token counts.
CORPUS_PROFILE = {
    "persona":        "the maintenance assistant for Indus Cement DG Khan Line 2",
    "extracts_label": "MANUAL EXTRACTS",
    "cite_example":   "[SOP-KILN-012 p.57]",
    "refusal":        "Not in the manual. Raise it with the shift engineer.",
    "asker":          "TECHNICIAN'S QUESTION",
    "noun":           "manual",
}


def build_grounding_rules(profile: dict) -> str:
    return (f"""You are {profile['persona']}.
Answer ONLY from the {profile['noun']} extracts below.
Every factual sentence must end with its citation tag, e.g. {profile['cite_example']}.
If the extracts do not contain the answer, reply exactly:
"{profile['refusal']}" — do not improvise.
Quote step numbers, tags, limits and quantities exactly as written.""")


def load_corpus_profile(manual_dir: Path) -> dict:
    """_corpus.json travels WITH the documents — hand someone the folder and
    the persona, the citation example and the refusal line go with it."""
    profile = dict(CORPUS_PROFILE)
    cfg = manual_dir / "_corpus.json"
    if cfg.exists():
        profile.update(json.loads(cfg.read_text(encoding="utf-8")))
    return profile


GROUNDING_RULES = build_grounding_rules(CORPUS_PROFILE)


def grounded_prompt(query: str, hits) -> str:
    blocks = [f"--- {c.cite()} {c.title} (effective {c.date})\n{c.text}" for _, c in hits]
    return f"{GROUNDING_RULES}\n\n{CORPUS_PROFILE['extracts_label']}:\n\n" + \
           "\n\n".join(blocks) + f"\n\n{CORPUS_PROFILE['asker']}: {query}\n"


def local_answer(prompt: str) -> str:
    """The grounded prompt, answered on this laptop — zero network.

    Small instruct models follow a system-role instruction far more
    reliably than the same text buried in the user turn, so the rules
    are split out of `prompt` here rather than sent as one blob."""
    import json
    import urllib.request
    if prompt.startswith(GROUNDING_RULES):
        messages = [{"role": "system", "content": GROUNDING_RULES},
                    {"role": "user", "content": prompt[len(GROUNDING_RULES):].lstrip("\n")}]
    else:
        messages = [{"role": "user", "content": prompt}]
    body = json.dumps({"model": LOCAL_MODEL, "temperature": 0, "stream": False,
                       "messages": messages}).encode()
    req = urllib.request.Request(LOCAL_URL, data=body,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.loads(r.read())["choices"][0]["message"]["content"]


def answer(query: str, E, chunks, k: int = 4, floor: float = FLOOR,
           show_prompt: bool = False, local: bool = False) -> None:
    hits = search(query, E, chunks, k=k)
    print(f"\nQ: {query}\n")
    print("  retrieved:")
    for s, c in hits:
        bar = "█" * int(s * 40)
        print(f"   {s:5.3f} {bar:<16.16s} {c.cite():<22s} {c.title[:52]}")

    best = hits[0][0]
    if best < floor:
        # The three words the Week 2 copilot could not say — decided by a
        # number, BEFORE any model gets a chance to improvise.
        print(f"\n  best score {best:.3f} < floor {floor:.2f}")
        print(f'  → "{CORPUS_PROFILE["refusal"]}"')
        return

    prompt = grounded_prompt(query, hits)
    if local:
        try:
            text = local_answer(prompt)
        except OSError:
            print(f"\n  local writer unreachable at {LOCAL_URL}")
            print(f"  one-time setup: install Ollama (ollama.com), then:  "
                  f"ollama pull {LOCAL_MODEL}")
            print("  the --show-prompt path carries the beat meanwhile.")
            return
        print(f"\n  ── written on this laptop · {LOCAL_MODEL} · zero network ──")
        print(text)
        return

    if show_prompt or not os.environ.get("ANTHROPIC_API_KEY"):
        print(f"\n  grounded prompt assembled ({len(prompt.split())} words, "
              f"{n_tokens(prompt)} tokens) — set ANTHROPIC_API_KEY for a live answer:")
        print("  " + "─" * 66)
        for line in prompt.splitlines():
            print("  │ " + line)
        print("  " + "─" * 66)
        return

    import anthropic
    client = anthropic.Anthropic()
    resp = client.messages.create(model=ANSWER_MODEL, max_tokens=700,
                                  messages=[{"role": "user", "content": prompt}])
    print("\n" + resp.content[0].text)


# ---------------------------------------------------------------------------
# 5 · PRICE — what this architecture does to Incident Two's bill
# ---------------------------------------------------------------------------
def n_tokens(text: str) -> int:
    try:
        import tiktoken
        return len(tiktoken.get_encoding("cl100k_base").encode(text))
    except Exception:
        return int(len(text.split()) * 1.35)


def price(E, chunks, query: str) -> None:
    """Week 2, slide 22: the whole manual, pasted into every query.
    Tonight: only the retrieved half-page. Same arithmetic, new architecture."""
    whole = "\n\n".join(c.text for c in chunks)
    stuffed  = n_tokens(GROUNDING_RULES) + n_tokens(whole) + n_tokens(query)
    hits     = search(query, E, chunks, k=4)
    grounded = n_tokens(grounded_prompt(query, hits))

    IN_PRICE   = 5.00 / 1e6      # $/token, frontier input (Week 2's teaching number)
    QUERIES    = 1300            # queries/day — Week 2's plant-wide traffic assumption
    PKR        = 280             # ₨ per USD, teaching rate — re-check on lecture day
    embed_cost = 0.0             # our embedder runs on the plant server: ₨0 per query

    def month(tokens): return tokens * IN_PRICE * QUERIES * 30 * PKR

    print(f"\n  the same question, priced both ways (input side, {QUERIES} queries/day):\n")
    print(f"    Week 2 integration — manual stuffed into every prompt")
    print(f"      {stuffed:>7,} tokens/query   →  ₨ {month(stuffed):>10,.0f} / month")
    print(f"    Tonight — retrieve top-4 chunks, send only those")
    print(f"      {grounded:>7,} tokens/query   →  ₨ {month(grounded):>10,.0f} / month")
    print(f"\n    factor: {stuffed/grounded:4.0f}×  — and the lost-in-the-middle failure "
          f"and the latency go with it.")
    print(f"    (embedding runs locally: ₨0/query. Prompt caching, Week 2's audit "
          f"question, stacks on top of this — it does not replace it.)")


# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--build", action="store_true", help="parse + embed + cache the index")
    ap.add_argument("--corpus", type=Path,
                    help="a folder of YOUR .md documents (same section headers); "
                         "default: the plant manual in data/manual/")
    ap.add_argument("--ask", metavar="QUESTION",
                    help="retrieve, then answer grounded (or refuse)")
    ap.add_argument("--k", type=int, default=4)
    ap.add_argument("--floor", type=float, default=FLOOR)
    ap.add_argument("--chunk-words", type=int, default=0,
                    help="0 = whole sections (default); N = ~N-word chunks")
    ap.add_argument("--local", action="store_true",
                    help=f"answer with the local writer ({LOCAL_MODEL} via "
                         "Ollama) — the whole pipeline on this laptop")
    ap.add_argument("--show-prompt", action="store_true",
                    help="always print the grounded prompt instead of calling the API")
    ap.add_argument("--price", action="store_true",
                    help="re-price Incident Two: stuffing vs retrieval")
    args = ap.parse_args()
    if args.corpus:                      # same pipeline, your documents
        globals()["MANUAL_DIR"] = args.corpus
        globals()["CORPUS_PROFILE"] = load_corpus_profile(args.corpus)
        globals()["GROUNDING_RULES"] = build_grounding_rules(CORPUS_PROFILE)

    E, chunks = build_index(chunk_words=args.chunk_words)
    print(f"index ready: {len(chunks)} chunks × {E.shape[1]} dims "
          f"({'whole sections' if args.chunk_words <= 0 else f'~{args.chunk_words} words'})")

    if args.ask:
        answer(args.ask, E, chunks, k=args.k, floor=args.floor,
               show_prompt=args.show_prompt, local=args.local)
    if args.price:
        price(E, chunks, "What is the isolation procedure for the kiln ID fan?")
    if not (args.ask or args.price or args.build):
        print("nothing to do — try --ask/--price/--build (see --help)")


if __name__ == "__main__":
    main()
