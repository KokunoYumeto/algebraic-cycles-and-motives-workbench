# Late literature addendum: tensor extraction and a local source correction

**Referee:** GPT-6 Astra Pro, `/root/recover_archive`; inherited effort (exact setting not exposed by runtime).

**Date:** 7 December 2026 UTC. This addendum concerns concrete sources found while checking a specific inference in Scavia's proof of Corollary 1.4. It does not reopen the whole-paper search indefinitely and does not alter any frozen earlier report. No manuscript edit was made. No protected worker was contacted.

## 1. Source identities and actual inspection

All local source paths below are under `/tmp/audit_geometry_inputs/sources/`.

| Source | File | Bytes | SHA-256 | Personally inspected scope |
|---|---|---:|---|---|
| Colliot-Thélène–Schreieder, 2026 preprint | `ColliotThelene_Schreieder_divisibility_2026.pdf` | 706,260 | `b5bee6f48365dbb903ec9acd12d78475bd9284062a51bbcde632fe0f150762c9` | Introduction scope; entire Appendix A, pp. 30–32; actual rendered p. 31. |
| Schoen, 2000 | `Schoen_exterior_2000.pdf` | 247,371 | `bb6aba1d21fd89d901a4e1ed93d6fc56702ae82d85d4489a9fc8fad60791fc07` | Earlier Theorem 0.2/§2 checks remain recorded separately; fresh full reading of printed pp. 184–186, especially Proposition 3.1, Lemma 3.2 and Corollaries 3.3–3.4 on p. 185. |
| Scavia, arXiv v2 | `Scavia_Chow_mod_primes_2024.pdf` | 300,559 | `d0853e4e4592c733b23f59378a4fe7776b27c8f76b0152a9e8225fdfa537b1e6` | Statements in the introduction and proof of Corollary 1.4 on p. 16; this addendum is not a new whole-paper proof audit. |

The CTS PDF was retrieved from the author's institutional site at `2026-12-07T02:11:37.382941+00:00`. Its manifest is `ColliotThelene_Schreieder_divisibility_2026_source.json`, 360 bytes, SHA-256 `4c725b3f2767f1dca69ecccfc824cab1da663f61e562292fc5e9d126ff71c4e1`. The actually viewed image is `ColliotThelene_Schreieder_divisibility_2026_p31.png`, 398,009 bytes, SHA-256 `6ecad79db05a4abba4883f18f28f82eb00a430dc8cd0e54b249ed802d94731d9`.

## 2. Required prior credit: extraction is already known

Schoen's Proposition 3.1 proves that infinite `CH^2(W)/ell` gives infinite corank after tensoring with `Q_ell/Z_ell`. His Lemma 3.2 gives the abstract-group version under finiteness of `A_tors/ell`; the proof passes through the torsion-free quotient and its flatness. The same page contains the projective-space propagation and an elliptic exterior-product application to a fourfold. These are direct prior sources for the tensor-extraction step, in addition to Theorem 0.2 for the exterior-product injection.

Colliot-Thélène–Schreieder's Theorem A.1 states that for a very general genus-three Jacobian and every subgroup of its second Chow group with finitely generated cokernel, tensoring that subgroup with `Q_ell/Z_ell` is nonzero for every prime. Its proof invokes Totaro. Corollary A.2 propagates this by projective spaces.

Thus paper08 should give both the earlier group-theoretic credit and the recent exact subgroup consequence. A short proof can still be retained for transparency and for the particular integral-homological representative used later, without a novelty claim for tensor extraction.

Suggested comparison sentence:

> The tensor-extraction step is the group argument of Schoen (2000, Proposition 3.1 and Lemma 3.2); the corresponding nonvanishing for every subgroup with finitely generated cokernel on a very general genus-three Jacobian is stated by Colliot-Thélène and Schreieder (2026, Theorem A.1).

For final prose, “finitely generated cokernel” is the precise conventional phrase; no finite-index assertion is intended. The separate quotient-survival argument and the general split rationalization construction are not supplied by these source results.

## 3. CTS p. 31: exact local correction

**Finding `T08-CTS-FINITE-INDEX`.** The actual page states that `Griff^2(X)` is a finite-index subgroup of `A^2(X)=CH^2(X)/alg`. This is false for the Jacobian in question. The correct statement is that its cokernel is a finitely generated free group, namely the image of the integral cycle-class map.

Here is a direct adverse check. Let `theta` be the principal polarization on the threefold. The cohomology class `theta^2` is nonzero: pairing with `theta` gives the positive integer `deg(theta^3)=3!=6`. If a nonzero multiple of the corresponding codimension-two cycle lay in the Griffiths subgroup, that multiple would have zero cohomology, contrary to torsion-freeness and this pairing. Its multiples therefore give infinitely many cosets. The subgroup has infinite index.

The complete correction is to delete the finite-index clause or replace it by “has finitely generated free cokernel.” No part of the proof of Theorem A.1 needs the false stronger clause. The torsion inclusion used next follows because the cohomology of an abelian variety is torsion-free. The previously established finiteness of the ell-primary Griffiths torsion then yields finiteness of the torsion reductions, which is the actual input in the subsequent vector-space argument. The later contradiction uses the explicitly assumed finitely generated cokernel of `M`, not finite index of the Griffiths subgroup.

**Disposition:** the local source claim is corrected; Theorem A.1 and its use for comparison credit remain valid. This is a source-proof correction, not a counterexample to its theorem. Root independently read Appendix A and confirmed the same correction before this addendum was finalized.

## 4. Precise relationship to the paper08 integral-homology kernel

Let `G=CH^2(A)` over the countable algebraically closed field used for the seed, and let `K` be the kernel of its integral Betti cycle map after the selected embedding in `C`. The quotient is the cycle-class image in `H^4(A(C),Z)`. It is a finitely generated free abelian group because the ambient cohomology is free. Hence the short exact sequence `0 -> K -> G -> G/K -> 0` splits as a sequence of abstract groups.

The already checked direct argument therefore gives both facts needed for the seed: `K/ell` is infinite, while `K[ell]` is finite by the Merkurjev–Suslin input for `G`. The map from `K/ell` to `K tensor Q_ell/Z_ell` has finite kernel, so a nonzero image represented with denominator `ell` exists. The abstract splitting makes its image in `G tensor Q_ell/Z_ell` nonzero as well. This supplies an integrally homologically trivial representative suitable for the exterior-product family.

This elementary application is compatible with the earlier source results and makes the chosen small field and exact representative explicit. CTS's theorem is stated over `C`; its comparison credit need not be overstated as a separately verified small-field descent theorem. The present seed's direct small-field argument remains in place.

## 5. Scavia's displayed injection: what was and was not checked

Scavia's proof of Corollary 1.4 invokes Schoen to assert an injection from `CH^i(Y)/ell` into the ell-torsion of the exterior product. Schoen's theorem gives the tensor-product injection. For a general abelian group `G`, the map

\[
G/\ell G\longrightarrow G\otimes\mathbf Q_\ell/\mathbf Z_\ell,
\qquad \bar g\longmapsto g\otimes(1/\ell+\mathbf Z_\ell),
\]

can have a nonzero kernel. If `T=G_tors`, its kernel is exactly the image of `T/ell T`: apply tensor exactness to `G -> G/T`, then use flatness of the torsion-free group `G/T` in the sequence `0 -> Z/ell -> Q_ell/Z_ell -> Q_ell/Z_ell -> 0`. In particular `G=Z/ell` is a definition-based adverse example to an unconditional inference of injectivity.

This does not prove that the injection is false for Scavia's particular Fermat-product varieties. A torsion-divisibility input for those particular groups would establish it. The bounded follow-up found no verified theorem with that exact scope, and no such premise is being silently supplied.

The **infinitude conclusion** is nonetheless justified without that stronger injection. For the seed `G=CH^2(E^3)`, finite `G[ell]` implies finite `T/ell T`, so the kernel above is finite; infinite `G/ell` then has infinite image. Schoen's Proposition 3.1 and Corollary 3.3 already package precisely the required conclusion and its projective-space propagation. Thus the inference needed for the existence construction can be repaired while leaving the exact larger injection unresolved. Paper08 already uses this careful finite-kernel/tensor route, so this issue does not block the seed.

**Disposition:** a source inference requiring an additional premise was identified, but no false theorem for the Fermat example is asserted. No further search is required for the currently used input.

## 6. References and search record

Colliot-Thélène, J.-L., & Schreieder, S. (2026). *Divisibility phenomena in motivic Bloch–Ogus theory* [Preprint]. arXiv:2605.22494v1, submitted 21 May 2026; the inspected PDF is dated 22 May 2026. https://arxiv.org/abs/2605.22494 . Inspected author PDF: https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/CTSchreieder21May26.pdf . Exact locators: Theorem A.1, pp. 30–31; Corollary A.2, p. 32; corrected clause on p. 31.

Schoen, C. (2000). On certain exterior product maps of Chow groups. *Mathematical Research Letters, 7*, 177–194. https://doi.org/10.4310/MRL.2000.v7.n2.a4 . Exact new locators: Proposition 3.1, Lemma 3.2 and Corollaries 3.3–3.4, p. 185. Publisher source: https://intlpress.com/site/pub/files/_fulltext/journals/mrl/2000/0007/0002/MRL-2000-0007-0002-a004.pdf .

Scavia, F. (2024). Varieties over the algebraic closure of the rationals with infinite Chow groups modulo almost all primes. *Journal of the London Mathematical Society, 110*(4), e12994. https://doi.org/10.1112/jlms.12994 . Inspected mathematical version: arXiv:2307.05729v2, 28 January 2024; Corollary 1.4 and its proof, pp. 2 and 16. The published journal and the inspected preprint are distinguished; no claim of a separate complete publisher-facsimile check is made here.

Exact fresh query strings and successful primary web reference identifiers are retained separately in `REFEREE_LATE_LITERATURE_SEARCH.json`. This bounded follow-up ended after the concrete source checks above, as directed. The next required gate is literal integration review of the revised paper08 manuscript.
