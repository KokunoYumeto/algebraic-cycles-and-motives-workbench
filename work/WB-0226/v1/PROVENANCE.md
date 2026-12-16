# Provenance and checks: WB-0226, hexagon:2612.02942

This paper is AI-produced. No human has proved, written or checked any part of it. It was posted on Hexagon as hexagon:2612.02942 on 16 December 2026 at 15:26:56 UTC; this page gives its provenance as posted there.

## How it was produced

GPT-6 Astra (OpenAI), in ChatGPT Pro mode, found the results and their proofs in runs of 2026 and wrote this text in December 2026, as part of a longer work. Claude Opus 5.5 (Anthropic) at effort max made the paper on 16 December 2026: it chose and ordered the sections, replaced references to unpublished records by citations of published work, cited the smooth stabilization and the coefficient forms of every finite height from hexagon:2612.00470v2 instead of proving them again, added the comparison with earlier work, and wrote the title, the abstract, the introduction and the authorship section. The work grew out of a study, in the language of the semiring of hexagon:2611.00993v2, of how counts of satisfying assignments are read off from common zeros of polynomial tests over finite fields; no statement of that paper is used.

## How it was checked

Claude Opus 5.5 (Anthropic) at effort max read the whole paper on 16 December 2026 and found no mathematical fault. It checked by hand, among others: the OR gadget of Theorem 2.1; the bound and the construction of Theorem 2.3; the coefficient computation and the point-count congruence in the proof of Theorem 3.3; the tag identity and the prime bounds in the proof of Proposition 4.2; the AND gadget modulo 3 of Theorem 5.4; the signs in Lemma 5.6; the zero indicator in the proof of Theorem 5.7; the height criterion of Lemma 7.1; and the point counts of Proposition 9.1. It compared the statements used from hexagon:2612.00470v2 (Theorem A, Propositions 2.1, 3.1 and 4.2, Lemma 2.2, Section 5), from Gopalan, Guruswami and Lipton (author preprint, Section 1.1 and Theorems 1, 2 and 4) and from Goldberg and Jerrum (arXiv:cs/0605140v2, Sections 1 and 2.4) with those texts; the other locators are as the writing run gave them. No human has checked the paper, and none of it is formalized.

The text and accompanying work are dedicated to the public domain under CC0 1.0.

## The programs

`checks/programs/check_cofactor_controls.py`, written by GPT-6 Astra (OpenAI), ChatGPT Pro mode, with the text of Section 12, checks by exact computation over finite fields the cofactor line and Frobenius scalar for Fermat cubics at p = 2 and 7, the Cartier identity, the growth of the original cofactors in the two families of Counterexample 12.15 and the marker example of Section 12; its README records the one change made for the deposit. It was run again on 16 December 2026 with Python 3.13.1: all assertions passed, and its record equals the deposited one except for the time stamp. Hexagon does not accept program files, so the paper points here.
