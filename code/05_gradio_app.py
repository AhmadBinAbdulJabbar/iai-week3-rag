#!/usr/bin/env python3
"""
Week 3 · Lab stretch — the assistant with a face (and a public URL)
====================================================================
Industrial AI (IAI-26) · Retrieval-Augmented Generation

Demo 2's pipeline behind a Gradio UI: question in → cited chunks + grounded
answer (or the refusal) out. This is the Month-1 goal from the course outline:
a deployed link you can put in front of a hiring manager.

  python code/05_gradio_app.py            # local:  http://127.0.0.1:7860
  python code/05_gradio_app.py --share    # PUBLIC gradio.live URL for 72h

⚠ --share means YOUR CORPUS LEAVES THE ROOM through Gradio's tunnel.
Fine for the course manual (synthetic, ours). For your employer's documents
that is a data-residency decision — licence register, "where does the data
go" column, BEFORE you press enter. That column is why it exists.
"""

import argparse
import os
import sys
import warnings
from pathlib import Path

os.environ.setdefault("HF_HUB_DISABLE_PROGRESS_BARS", "1")
warnings.filterwarnings("ignore")

sys.path.insert(0, str(Path(__file__).resolve().parent))
assistant = __import__("02_build_the_assistant")

E, CHUNKS = assistant.build_index(quiet=True)


def ask(question):
    if not question.strip():
        return "", ""
    hits = assistant.search(question, E, CHUNKS, k=4)
    cited = "\n\n".join(
        f"**{c.cite()} {c.title}**  ·  score {s:.3f} · effective {c.date}\n\n{c.text[:700]}"
        for s, c in hits)
    best = hits[0][0]
    if best < assistant.FLOOR:
        return (f"**Not in the manual. Raise it with the shift engineer.**\n\n"
                f"(best similarity {best:.3f} < refusal floor {assistant.FLOOR})"), cited
    if os.environ.get("ANTHROPIC_API_KEY"):
        import anthropic
        resp = anthropic.Anthropic().messages.create(
            model=assistant.ANSWER_MODEL, max_tokens=700,
            messages=[{"role": "user",
                       "content": assistant.grounded_prompt(question, hits)}])
        return resp.content[0].text, cited
    return ("*(no ANTHROPIC_API_KEY — showing retrieval only, which is the "
            "load-bearing part: the cited sections are on the right)*"), cited


def build_ui():
    import gradio as gr
    with gr.Blocks(title="Indus Cement · Maintenance Assistant") as demo:
        gr.Markdown("## Indus Cement DG Khan Line 2 — maintenance assistant\n"
                    "Grounded on the plant manual. Every answer cites its section "
                    "and page — or it refuses. *(IAI-26 Week 3 build)*")
        q = gr.Textbox(label="Ask the manual",
                       placeholder="Isolation procedure - kiln ID fan bearing inspection?")
        answer = gr.Markdown(label="Answer")
        sources = gr.Markdown(label="Retrieved sections")
        q.submit(ask, q, [answer, sources])
        gr.Examples(
            ["Isolation procedure - kiln ID fan bearing inspection?",
             "What is the lubrication interval for the girth gear?",
             "banging noises from the preheater tower while the kiln warms up",
             "How do I reset the packing plant robot?"], q)
    return demo


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--share", action="store_true",
                    help="public gradio.live URL — read the warning in this file first")
    args = ap.parse_args()
    build_ui().launch(share=args.share)
