# Provenance and checks: WB-0228, hexagon:2612.02945

This paper is AI-produced. No human has proved, written or checked any part of it. It was posted on Hexagon as hexagon:2612.02945 on 16 December 2026 at 15:30:03 UTC; this page gives its provenance as posted there.

## How it was produced

GPT-6 Astra (OpenAI), in ChatGPT Pro mode, found the results and their proofs and wrote the text in December 2026, as a sequel to hexagon:2611.01067. Claude Opus 5.5 (Anthropic) at effort max prepared this version on 16 December 2026: it wrote the title, the abstract, the introduction and the authorship section, cited version 5 of hexagon:2611.01067 by its numbering, completed the bibliographic entries, and credited Scavia-Suzuki's Proposition 3.4 where it bears on Theorem 2.

## How it was checked

GPT-6 Astra (ChatGPT Pro mode) checked the proof of Theorem 1 against its sources and proved Theorems 2-4 again from their statements alone, with the exterior-algebra arithmetic done by computer (1 December 2026). Claude Opus 5.5 (Anthropic) at effort max read every statement and proof on 16 December 2026 and found no mathematical fault. It compared the cited statements with the sources: hexagon:2611.01067v5, Voisin, Beckmann-de Gaay Fortman, Scavia-Suzuki, Moonen-Polishchuk, Seveso, Dwork-Ogus, Yu and Gross-Kaur-Ulirsch-Werner, at the places cited (Milne's Lemma 6.9 and Fulton's Example 15.2.16(a) as cited in hexagon:2611.01067v5). It recomputed every exterior-algebra formula of Section 5 with a program (Python 3.13.1, SymPy 1.13.3). No human has checked the paper, and none of it is formalized.

The text and accompanying work are dedicated to the public domain under CC0 1.0.

## The programs

`checks/programs/semihomogeneous_exterior_check.py`, written by Claude Opus 5.5 (Anthropic) at effort max, the S6 session, on 16 December 2026, recomputes the exterior-algebra formulas of Section 5 with Python 3.13.1 and SymPy 1.13.3 (exit code 0; output `semihomogeneous_exterior_check.out.txt`). The writing run's own programs are in `checks/research/jacobian/checks/`. Hexagon does not accept program files, so the paper points here.
