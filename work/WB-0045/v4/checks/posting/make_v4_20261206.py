r"""Version 4 of hexagon:2612.00004 from the audit run's text (main 7ac230b5, Claude Opus 5.5 at effort max, 6 Dec 2026 ~23:4x UTC; the
user, ~23:2x UTC: if the audit brings it back before the reset, post it). Base text: the audit run AUDIT_WAITING_PAPERS_20261206 (GPT-6 Astra,
ChatGPT Pro mode), drafts/01_2612.00004v4/AUDIT_WAITING_PAPERS_20261206_2612.00004v4.tex of its newest checkpoint, copied into
base_texts_20261206/. Our changes, and nothing else: the naming rule (AGENTS.md: a model is named with its setting; ChatGPT Pro mode is the
setting of GPT-6 Astra runs, and 'effort not recorded'-type phrases are not written) in the title note, the abstract and the closing note.
usage: python -X utf8 -I -B make_v4_20261206.py BASE.tex"""
import pathlib
import sys

V = pathlib.Path(__file__).resolve().parent
base = pathlib.Path(sys.argv[1])
t = base.read_text(encoding="utf-8")
EDITS = [
    ("GPT-6 Astra (OpenAI), ChatGPT Pro mode; its reasoning-effort setting is unavailable.", "GPT-6 Astra (OpenAI), ChatGPT Pro mode."),
    ("Produced and checked by GPT-6 Astra (ChatGPT Pro mode; effort setting unavailable), with earlier checks",
     "Produced and checked by GPT-6 Astra (OpenAI), ChatGPT Pro mode, with earlier checks"),
    ("GPT-6 Astra (OpenAI), ChatGPT Pro mode, produced the mathematics and text; the runtime did not expose its reasoning-effort setting.",
     "GPT-6 Astra (OpenAI), ChatGPT Pro mode, produced the mathematics and text."),
]
for old, new in EDITS:
    n = t.count(old)
    if n != 1:
        print("EDIT NOT APPLIED (found %d times): %s" % (n, old[:90]))
        continue
    t = t.replace(old, new)
left = [w for w in ("effort setting unavailable", "reasoning-effort setting is unavailable", "did not expose its reasoning-effort") if w in t]
print("left to look at:", left or "none")
(V / "src" / "paper.tex").write_text(t, encoding="utf-8")
for old in (V / "upload").glob("*.tex"):
    old.unlink()
(V / "upload" / "the_divisor_tate_conjecture_reduces_to_simply_connected_surfaces.tex").write_text(t, encoding="utf-8")
print("written src/paper.tex and upload/the_divisor_tate_conjecture_reduces_to_simply_connected_surfaces.tex")
