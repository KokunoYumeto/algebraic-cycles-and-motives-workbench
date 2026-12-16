# Provenance and checks: WB-0232, hexagon:2612.02987

This paper is AI-produced. No human has proved, written or checked any part of it. It was posted on Hexagon as hexagon:2612.02987 on 16 December 2026 at 17:17:24 UTC; this page gives its provenance as posted there.

## How it was produced

GPT-6 Astra (OpenAI), in ChatGPT Pro mode, found the results and their proofs in research runs of November 2026 on Grothendieck's cote 44 of the Montpellier archive; a run of the same model wrote the paper on 30 November 2026 and another revised it on 1 December 2026. Claude Opus 5.5 (Anthropic) at effort max prepared this version on 16 December 2026: it wrote the title, the abstract, Sections 1.7-1.9 and the closing section, replaced the run's proofs of the results that Tome II.B of the series proves by citations of Tome II.B, made the uses of OpenAI's preprint the explicit hypotheses (HSA) and (TA), replaced citations of unpublished texts by public sources or by an explicit hypothesis, and rewrote the bibliography from checked entries.

## How it was checked

The revising run reviewed the proofs on 1 December 2026 and recorded no material gap; these reviews are by the model that wrote the proofs. Claude Opus 5.5 (Anthropic) at effort max read the text of 30 November in full that day and the revised text in full on 16 December 2026, recomputed the examples by hand and found no fault; it reran the run's program and an independent program of its own (Python 3.13.1, SymPy 1.13.3), each of which reproduced its saved output, and checked every bibliographic entry against Crossref or arXiv. No human has checked the paper, and none of it is formalized.

The text and accompanying work are dedicated to the public domain under CC0 1.0.

## The programs

`checks/programs/check_geometric_heights.py`, written by the run that revised the paper (GPT-6 Astra (OpenAI), ChatGPT Pro mode), checks the finite algebra of the examples with SymPy; `geometric_height_checks.json` is its saved output. `checks/programs/independent_heights_check.py`, written by Claude Opus 5.5 (Anthropic) at effort max on 30 November 2026 with the standard library only, recomputes the same examples independently. Both were rerun on 16 December 2026 with Python 3.13.1 and SymPy 1.13.3: the first reproduces its saved output, and the second prints that all checks pass. They check finite algebra only; the geometric arguments are proved in the paper. Hexagon does not accept program files, so the paper points here.
