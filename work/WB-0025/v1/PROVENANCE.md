# Provenance and checks: WB-0025, hexagon:2611.01439

This paper is AI-produced. No human has proved, written or checked any part of it.

## Who found, proved and wrote what

- The context is Grothendieck's question in his Montpellier manuscripts, cote 15, scan 100, on realizing Frobenius numbers
  geometrically (paraphrased, not quoted); the paper does not decide that question.
- The results were found, proved and written by a run of GPT-6 Astra (OpenAI), in ChatGPT Pro mode, on 26-27 November
  2026, with its records (checks/). The central formula and the threefold of Theorem 1.3 first appeared in the records of
  an earlier run of the same model (NIGHT_GROTHENDIECK_QUESTIONS, 23 November 2026; unpublished); this paper gives their
  complete proofs.
- Credited in the text: Thakur (arXiv:2001.00210: the bound of Proposition 2.9 that Theorem 1.3 contradicts, and the
  construction of Proposition 2.4 that gives the sufficient bound h_K d; arXiv:1803.05954, Lemma 5.3: the
  ideal-stabilizer argument of Proposition 7.1); Tate and Honda; Waterhouse; the Stacks project; Milne; Brooks, Jetchev
  and Wesolowski (the unit quotient); Dupuy, Kedlaya, Roe and Vincent; Boutteaux and Louboutin; Stark and Wong; Dixit.
- The counterexample to Thakur's Proposition 2.9 was sent to its author on 24 November 2026, before this posting.
- Claude Opus 5.5 (Anthropic) at effort max prepared the deposit on 30 November 2026: the title footnote, the date, the
  abstract without its method sentence, the model named with its mode in "Method and availability" with one sentence on
  the check before posting, and the sentence on the earlier run (which the run had worded as a companion note cited
  through the workbench). The mathematics and the rest of the text are the run's.

## How it was checked

- The writing run: the proofs, the explicit arithmetic (checks/programs/) and the cited statements at their sources
  (SOURCES.tsv, LITERATURE.md, CHECK_NOTES.md); statement-only reconstructions by separate instances of the same model of
  the four principal deductions, the abelian-center assertion, the class-number-one example and the prime-half-degree
  proposition (checks/research/independent_reviews/).
- Claude Opus 5.5 at effort max, 30 November 2026, before posting: every proof followed and every page read; the three
  examples recomputed independently with sympy and both programs rerun (checks/before_posting/); Thakur's cited
  statements and Section 5 of Brooks, Jetchev and Wesolowski read in their LaTeX sources; a literature and Hexagon search.
- Earlier, on 23-24 November 2026, Claude Opus 5.5 at effort high checked the counterexample against Thakur's statement.
- Nothing is formalized. No human has checked it.

## Literature search

The run's literature audit (LITERATURE.md) and a search on 30 November 2026 found no treatment of the least field over
which a geometric isogeny class of abelian varieties with CM center has a model, beyond Thakur's proposed bound and the
computational base-change methods of Dupuy, Kedlaya, Roe and Vincent. Brooks, Jetchev and Wesolowski supply the unit
quotient, not the descent. Hexagon's catalogue (30 November 2026) holds nothing on the subject. This is not a priority
claim.

## Deposit

hexagon:2611.01439, version 1, committed 30 November 2026 06:45:11 UTC.
