# Exact-diff addendum: candidate 2

## Decision and object

**All mathematical changes in candidate 2 pass. An additional prior-work credit, discovered after the first literal review, is required before integration.** The required credit concerns Colliot-Thélène–Schreieder Theorem A.1, described below. It does not require changing any theorem or proof in the candidate.

Candidate: **STRONGER_MANUSCRIPT_CANDIDATE_2.tex**, 92,706 bytes, 1,151 lines, SHA-256 **892206785ae15f39115e1d3d2228996d78a66b9db11451e220f7dc20c5e0faa0**.

Baseline for this addendum: the fully reviewed first candidate, SHA-256 **bca66bbc6dbc6160e2b3b23a88b4b349ec1ee2a05c0101c96cdecda41db76ab2**. I recomputed candidate 2's hash and verified that the supplied complete diff, STRONGER_CANDIDATE_2.diff, is exactly the unified diff of the actual files. There are no additional undisclosed changes outside it.

Reviewer: GPT-6 Astra Pro, /root/albanese_cd_independent; inherited effort setting, exact value not exposed. This is a manuscript-visible literal-diff confirmation. The earlier protected proof and the first literal review remain unchanged. No human, other model, formal proof checker, or additional agent was used.

## Changed assertions checked

| Change | Result |
|---|---|
| Abstract and introduction identify an abelian fourfold | Valid: the already proved initial target is E×A_C. |
| Main C explicitly permits an abelian target at (i,d)=(3,4) | Valid and precisely scoped. Projective-space propagation is not incorrectly called abelian. |
| Overview specifies a projective line | Matches the construction M×P¹. |
| Lemma 9.2 adds its proof idea and clarifies the F_ℓ rank bound | Mathematically unchanged and correct. The cardinality being bounded is that of the independent collection. |
| Explicit Fermat-cube alternative | Valid under the independently checked substitution; the original Totaro proof is retained. |
| Schoen's priority for ℓ=7 is attributed through Scavia Theorem 1.1 | Accurate and transparent about the inspected source. The stronger ℓ>5 statement and ordinary product consequence are separately credited to Scavia. |
| The Fermat alternative works for every E with j(E) transcendental over Qbar | Correct: extraction uses only F³, and Schoen applies to each such E over the original k=Qbar. |
| The extracted z remains existential | Correct qualification; no explicit representative is supplied. |
| Sheaf kernel renamed from K_T to calligraphic K_T | Every occurrence within the affected proof is consistently renamed; the earlier Suslin-homology kernel is unchanged. |
| Closing section renamed and classification language corrected | Resolves the previously identified scope overstatement and explicitly points to the fixed-target and support results. |
| Scavia bibliography entry | Correct publication and author-version locators; its statement of the older Schoen result is made explicit. |

No weakened cohomology claim or restricted version of N is introduced. Lemma 9.1 still handles arbitrary defining generators, the extraction still uses the integral cycle-map kernel, and Proposition 10.1 still gives the full relative integral split correspondence. All dimension/codimension ranges persist unchanged.

A fresh static scan found no duplicate labels, undefined cross-references, or undefined citation keys. I did not repeat the unsuccessful PDF-build attempt; the first literal review's environment limitation remains the scope of my own build verification.

## Newly identified primary overlap

After candidate 2's mathematical diff had been read, /root identified a further prior source. I personally opened the author-hosted primary PDF and read Appendix A, pp.30–32, including the complete proof of Theorem A.1.

Colliot-Thélène, J.-L., & Schreieder, S. (2026). *Divisibility phenomena in motivic Bloch–Ogus theory* [Preprint]. arXiv:2605.22494v1. Theorem A.1, pp.30–31; Corollary A.2, p.32. https://arxiv.org/abs/2605.22494v1. Personally accessed author PDF: https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/CTSchreieder21May26.pdf.

The local primary PDF inspected has 706,260 bytes and SHA-256 **b5bee6f48365dbb903ec9acd12d78475bd9284062a51bbcde632fe0f150762c9**, at /tmp/audit_geometry_inputs/sources/ColliotThelene_Schreieder_divisibility_2026.pdf. No source extract or third-party PDF is saved in deliverables.

Theorem A.1 gives nonzero \(M\otimes\mathbf Q_\ell/\mathbf Z_\ell\) for the Jacobian of a very general complex genus-three curve whenever \(M\subset\mathrm{CH}^2\) has finitely generated cokernel. Hence it already covers the homological-kernel geometric nonvanishing needed by the Totaro-based construction. It is not a theorem about the Albanese-equivalence quotient.

Indeed take

\[
M=\ker\bigl(\mathrm{CH}^2(X)\longrightarrow H^4(X,\mathbf Z)\bigr).
\]

The quotient is the integral cycle-map image, a subgroup of a finite-rank free abelian group. It is therefore free and finitely generated. In addition to allowing application of A.1, freeness splits the inclusion of M and ensures that its nonzero tensor embeds into the tensor of the full Chow group. These are elementary consequences of the stated theorem and of the torsion-free integral cohomology of an abelian variety.

The theorem is stated for X/C. If one uses it as an alternative imported input for the exact two-field exterior-product construction, finitely many cycle representatives defining a nonzero tensor can be descended to a countable algebraically closed subfield. A relation making their tensor zero over that smaller field would remain zero over C, so its nonvanishing persists. The integral homological vanishing is still tested after extension to C. A new elliptic curve with transcendental j-invariant can then be chosen over this countable field. No assertion that A.1 is literally stated over every countable field should be made.

Lemma 9.2 is an abstract-group formulation, with a direct proof from an infinite mod-ℓ quotient, finite fixed-order torsion, and a finite-rank free image. That exact general formulation is not the literal statement of A.1. It may remain as a useful self-contained tool, but the manuscript should not claim novelty for its geometric homological-kernel consequence. A brief credit immediately before the lemma is an appropriate repair.

### Ancillary source wording caveat

In A.1's proof, the source describes the inclusion of the Griffiths group in \(\mathrm{CH}^2/\!\sim_{\rm alg}\) as having finite index. Literally that is false for this abelian threefold: the quotient contains the nonzero integral cohomology class of a squared polarization and its integer multiples. The correct property is finitely generated cokernel. This is a source wording defect, and the subsequent torsion argument uses the torsion-free cohomology inclusion rather than finite index. Our independently supplied group proof does not rely on that sentence or on A.1 as an imported proof step. It does not affect the required prior-overlap acknowledgement.

## Integration gate

The exact candidate 2 mathematics is accepted. Its first-review editorial repairs and its Fermat alternative are accepted. Final integration remains pending a short candidate-3 diff adding the geometric extraction credit above. No unresolved mathematical claim in candidate 2 is being silently treated as proved, and no global novelty claim is certified by this review.
