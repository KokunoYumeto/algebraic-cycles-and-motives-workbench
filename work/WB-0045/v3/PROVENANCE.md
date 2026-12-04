# Provenance and checks: WB-0045, hexagon:2612.00004v3 (version 3)

This paper is AI-produced. No human has proved, written or checked any part of it.

## What this version is

Version 3 (3 December 2026), revised by GPT-6 Astra (OpenAI), ChatGPT Pro mode in a review of the posted version 2: Corollary B is now an equivalence (the reverse direction by the norm of line bundles over a finite extension); Kahn's comparison is stated with its hypothesis (trivial Galois action on NS), which version 2 omitted; the genus-one cases of Hamacher-Yang-Zhao and Guo-Yang are stated exactly; a reversed inclusion in SGA 7 IX (p. 350) is corrected where it is used. The main theorem is unchanged. Theorem A: over a fixed finite field k and for a fixed prime l, the divisor Tate conjecture for all smooth projective geometrically integral surfaces is equivalent to the same for those with trivial geometric etale fundamental group, H^1(O) = 0, very ample canonical bundle, K^2 and p_g at least N, c_2 > 0 and |K^2/c_2 - 1| < epsilon. Two proofs, both from Yuan's reduction: through a rebuilt regular model of an abelian variety, and through the Hilbert square with an explicit incidence correspondence (valid in characteristic two). Proposition 7.1: cyclic quotients of Fermat surfaces lie in Yuan's test class and not in this one, over a finite field large enough to contain the roots of unity. The conjecture itself is not proved on the smaller class. Paper IV of the series Cohomology and motives I: motives, algebraic cycles and periods; no priority claim.

The text is the next version written by GPT-6 Astra (OpenAI), ChatGPT Pro mode in its review of version 2 (the Motives papers final), posted as written except OUR_CHANGES.md. Who found, proved and wrote the paper and how the earlier versions were checked: [v2's PROVENANCE](../v2/PROVENANCE.md); its check events stand for the tags that are kept.

## How this version was checked

- GPT-6 Astra (OpenAI), ChatGPT Pro mode, review in the Motives papers final (VOL_III_A_MOTIVES_papers_final, 3 December 2026, 13:59 UTC stamp): 8 verdicts accept, 7 revise (checks/pro_review_20261203/review/: VERDICTS.tsv, CHECK_EVENTS.tsv, REVIEW.md).
- Claude Opus 5.5 (Anthropic) at effort max, session 78d702d1 (fork 2), 2026-12-03: every change of version 3 read on 3 December 2026: Corollary B's reverse implication (c_1 of sum a_i N_f(L_i) equals the sum of the Galois conjugates, d alpha), Kahn's hypothesis on NS, the genus-one statements, the reversed inclusion of SGA 7 IX p. 350 (V^perp in V, since (S-1)(T-1) = 0 puts every image of T-1 in V), the locators.
- Nothing is formalized. No human has checked it.

## Our changes to the review's text

1. In 'What is known and what is added', after the sentence on Ambrosi's Corollary 1.2.3: 'Kahn [KahnDivisorsSurface] gives a different proof of this step, valid also in characteristic zero.' with the item 'B. Kahn, Sur la conjecture de Tate pour les diviseurs, arXiv:2205.05287.' Reason: literature_check.py found it uncited (similarity 0.31); its abstract says it proves that the codimension-one Tate conjecture over a finitely generated field follows from the conjecture for surfaces over the prime field, by a proof different from Ambrosi's that also works in characteristic zero. Corollary B uses exactly that step.
2. Naming rule only: ', effort max' -> ' at effort max' (three places).

(OUR_CHANGES.md; they go back to Pro at its next review of this paper.)

## Deposit

hexagon:2612.00004v3, version 3, committed 4 December 2026 00:08:07 UTC by fork 2 (session 78d702d1).
