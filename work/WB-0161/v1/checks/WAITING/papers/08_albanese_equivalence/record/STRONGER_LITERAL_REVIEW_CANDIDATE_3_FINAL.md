# Final exact-diff acceptance: candidate 3

## Decision

**PASS — candidate 3 is accepted for integration at the mathematical, source-credit, and literal-source scope of this review.** It resolves the remaining prior-work credit requirement from the candidate-2 addendum. No further mathematical or attribution correction is required by this reviewer.

The accepted exact file is **STRONGER_MANUSCRIPT_CANDIDATE_3.tex**, 94,060 bytes, 1,154 lines, SHA-256 **8df2148c8b97e6225ea3b1c480d231a3311eef561e7fbef3a61032bffa7233a2**.

The comparison file is candidate 2, SHA-256 **892206785ae15f39115e1d3d2228996d78a66b9db11451e220f7dc20c5e0faa0**. I recomputed candidate 3's hash and confirmed that STRONGER_CANDIDATE_3.diff is the complete actual unified diff. The earlier full literal review, 52 check rows, candidate-2 addendum, and separate Fermat substitution check remain frozen and unchanged.

Reviewer: GPT-6 Astra Pro, /root/albanese_cd_independent; inherited effort setting, exact value not exposed. This is a manuscript-visible exact-diff confirmation. No human, different model, additional worker, or formal proof checker was used. I edited no manuscript.

## Source overlap personally verified

I read the complete additional Schoen page relevant to these revisions: *On certain exterior product maps of Chow groups* (2000), printed p.185 / physical PDF9, including Proposition 3.1, Lemma 3.2, the text before Corollary 3.4, and Corollary 3.4 with its proof.

The primary PDF was /tmp/audit_geometry_inputs/sources/Schoen_exterior_2000.pdf, 247,371 bytes, SHA-256 **bb6aba1d21fd89d901a4e1ed93d6fc56702ae82d85d4489a9fc8fad60791fc07**. The publisher primary URL is https://intlpress.com/site/pub/files/_fulltext/journals/mrl/2000/0007/0002/MRL-2000-0007-0002-a004.pdf.

Those statements support the new credit: Schoen supplies the tensor argument from an infinite mod-ℓ Chow quotient and a group lemma controlling torsion; he recalls the Fermat-cube input for primes congruent to 1 modulo 3 and already constructs the associated abelian fourfold product. The manuscript's relative kernel formulation and full-N survival step are correctly separated from those prior results.

I had already personally read Colliot-Thélène–Schreieder, arXiv:2605.22494v1, Appendix A, pp.30–32. The candidate now credits its Theorem A.1 for the geometric homological-subgroup tensor nonvanishing, explicitly identifies its complex-field scope, and presents the short group proof as the formulation used to retain the specified tensor and its inclusion over a countable field. This avoids treating the extraction as a new geometric result.

The primary references are:

- Schoen, C. (2000). On certain exterior product maps of Chow groups. *Mathematical Research Letters, 7*(2–3), 177–194. Proposition 3.1, Lemma 3.2, and Corollary 3.4, p.185. https://doi.org/10.4310/MRL.2000.v7.n2.a4.
- Colliot-Thélène, J.-L., & Schreieder, S. (2026). *Divisibility phenomena in motivic Bloch–Ogus theory* [Preprint]. arXiv:2605.22494v1. Theorem A.1, pp.30–31. https://arxiv.org/abs/2605.22494v1. Author primary PDF: https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/CTSchreieder21May26.pdf.

The source-level finite-index wording caveat in the candidate-2 report is not imported into the manuscript. Its independent abstract-group proof remains intact.

## Exact change checks

| Candidate-3 change | Decision and reason |
|---|---|
| Introduction attributes the prior extraction step to Schoen and Colliot-Thélène–Schreieder | PASS. These sources cover the tensor mechanism and the geometric complex homological subgroup, respectively. |
| Section 9 calls the tensor argument known | PASS. It corrects the attribution without removing the manuscript's actual proof. |
| Paragraph before Lemma 9.2 identifies the relative form and complex/countable-field distinction | PASS. It accurately distinguishes the published/preprint statements from the precise abstract formulation applied here. |
| Fermat paragraph adds the earlier Schoen source and Corollary 3.4 | PASS. The primary p.185 text directly supports both the Fermat input and the abelian-fourfold product credit. |
| Method paragraph records the additional credit | PASS. It matches the actual source checks performed. |
| Bibliography adds the dated arXiv preprint and extends Schoen's locators | PASS. The exact theorem numbers, pages, URLs, and version date match the inspected sources. |

No main statement or proof environment changes from candidate 2. A mechanical comparison confirmed that all theorem, proposition, lemma, corollary, and main-theorem environments are identical, and all 18 proof environments are identical. Therefore the prior mathematical acceptance applies without a new proof premise.

The strengthened results remain: a normalized elliptic family on an abelian fourfold in codimension three with zero entire integral cycle class and an infinite-order value in the full relation quotient; a corresponding rational sixfold in codimension four; the stated projective-space propagation ranges; and the general integral rationalization correspondence. The credit additions do not weaken the whole-class or full-generated-subgroup clauses.

## Mechanical and rendering scope

A fresh scan found no duplicate labels, undefined cross-references, undefined citation keys, or unexpected control characters. In particular the warned-about Python escape produced no observed corruption of the actual TeX source.

This is not a successful-build certificate. My earlier isolated LaTeX attempt was blocked by the runtime's missing pdflatex.fmt before source processing. /root plans the separate three-pass build and rendered-page inspection after integration. No rendered-PDF inspection is claimed here.

**Final gate:** the exact candidate hash above passes this review; integration and the separately planned build/page checks may proceed. This is acceptance relative to the explicit primary imports and the written proofs, not a certificate of global novelty or formal verification.
