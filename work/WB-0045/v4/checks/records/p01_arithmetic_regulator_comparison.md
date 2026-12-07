# Paper 01: post-freeze comparison of the arithmetic and regulator proofs

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode. The inherited reasoning-effort setting is unavailable and is not asserted. Date: 6 December 2026.

## Mode change and immutable witness

The statement-led reconstruction was saved and its hash sent to the parent **before** either target proof was opened:

`audit_work/records/p01_arithmetic_regulator_independent.md`

SHA-256: `5c6868b9e55dd4913cf66d50d3ab0ffe61f4ab2176071fcfed877b8f3f2cf514`.

This file is left unchanged. This separate record begins the manuscript-led comparison phase.

Comparison source: `incoming/telegram_001/01_2612.00004v4/VOL_III_A_MOTIVES_papers_tate_brauer.tex`, SHA-256 `84cf95496181f2eba42e0dd4953fb9a5b1a2f9848ffa899d62c0a62ce3e7370a`.

The exact target proofs read were lines 3688–3732 (`thm-brauer-arithmetic-corank`, statement at line 3681) and lines 3895–3925 (`thm-brauer-two-boundary`, statement at line 3880). The tool excerpts also displayed adjoining material through line 3810 and lines 3929–4075; that incidental post-freeze exposure is not part of this comparison's certification. No source was edited, and no later paper was opened.

## Disposition

**Both supplied proofs agree with the independent reconstruction and pass this targeted comparison.** No mathematical correction to either statement or argument was identified. The qualifications concerning published inputs and conventional regulator compatibility in the frozen record remain in force. This is not a new audit of all neighboring results displayed by the tool excerpts.

### Arithmetic corank theorem

| Point checked | Comparison |
|---|---|
| Generic restriction and local support | Both proofs identify \(H^1(S,A)\) with classes trivial at finite places of \(S\). The manuscript spells out approximation from a smooth completed local point to a henselian point, in addition to the generic direct-image/Leray argument. This is compatible with the independent derivation. |
| Archimedean places | The manuscript includes the infinite places in the allowed support and uses the real component group. This is necessary at \(\ell=2\) and agrees with the reconstruction. |
| Exactness at the local sum | The manuscript explicitly says the final map to \(\mathcal S^D\) need not be onto. The reconstruction packages its kernel as \((L_D/I_D)^D\). These are equivalent formulations; no terminal surjectivity is being assumed. |
| Finite cotype and rank | Local duality, finite-level Selmer finiteness, and the compact Kummer sequence justify the finite-cotype and rank deductions. The reconstruction additionally gives the direct reference Milne, II, Proposition 5.1(a), for \(H^1(S,A)[\ell^\infty]\). |
| Dual Tate–Shafarevich dimensions | The polarization and quasi-inverse-up-to-an-integer argument is stated in the manuscript and is exactly the unconditional argument found independently. |
| Finiteness criterion | The two nonnegative terms force \(c=d\); the target of \(\delta\) is then zero, so the remaining corank is precisely the Tate–Shafarevich corank. Finite cotype converts its vanishing to finiteness. |

**Citation action:** the incoming proof cites the earlier González-Avilés–Tan main theorem and equation (6). Retain the parent's planned additional citation to the **published 2009 Theorem 1.1 and Remark 1.2**, making the completion convention explicit. This is a source-locator correction, not a mathematical defect in the proof's use of \(K_v\).

### Two-boundary theorem

| Point checked | Comparison |
|---|---|
| Geometric cohomology and indices | The manuscript uses the Mayer–Vietoris triangle for supports. Purity turns its terms into \(H^{2r-1}(D_a)(r)\), \(H^{2r-2}(S)(r-1)\), and \(H^{2r}(D_a)(r)\), with the correct signed Gysin map. The independent proof instead uses two successive smooth-pair Gysin sequences. Both give the same double residue. |
| Frobenius invariants | The manuscript explicitly uses invertibility of \(F-1\) on the lower-weight images: weight \(-1\) in the supports sequence and weight \(-2\) in the ambient localization sequence. This correctly eliminates both invariants and coinvariants and avoids a false general exactness assertion. |
| Motivic residue image | The manuscript constructs the corresponding support triangles from an open cover and smooth-stratum purity. The reconstruction proves the equivalent signed-union exactness directly at the Bloch cycle-complex level. Both show that the full \(\ker G\) lifts, because \(\mathrm{CH}^{r+1}(\mathbf P^{2r},1)_\mathbf Q=0\). |
| Finite-field vanishing | The vanishing used is the degree-one higher-Chow calculation, obtainable from projective bundles, dimension, and finite \(k^\times\). No Parshin-type hypothesis is required. |
| Hyperplane correction | Both proofs use the projection formula and \(\int_S h^{2r-2}=ab\ne0\) to obtain the surjection \(H_0\to H/\operatorname{cl}_V(V)\). Rational coefficients make this valid even if \(\ell\mid ab\). |
| Kernel quotient | The manuscript's \(\ker(\operatorname{cl}_C G)/(\ker G+\ker\operatorname{cl}_V)\) is precisely the intermediate quotient used in the independent derivation, and its identification with the displayed Chow obstruction is correct. |
| Canonical surface splitting | Both proofs use the nondegenerate intersection pairing on the entire geometric Néron–Severi space, the induced equivariant orthogonal complement, Kummer, and rational transfer of invariant divisors. This proves canonicity without a Tate or semisimplicity assumption. |
| Final equivalence | Injectivity of the two boundary cycle maps kills the first summand; the remaining Brauer invariant space vanishes exactly under the divisor Tate assertion over \(k\). |

No amendment is required for mathematical completeness. The frozen reconstruction contains a more explicit account of the ordinary higher-Chow vanishing and the direct union complex; these may serve as optional exposition, not repairs.

## Bibliographic erratum to the frozen record

The frozen source ledger gives Deligne (1974), Theorem 1.6, as printed p. 277. A final exact page check shows that the theorem is on **printed p. 276**, PDF page 5 in the inspected file. The theorem statement and file hash were correctly identified and read. This one-page locator correction is recorded here rather than modifying the immutable pre-proof witness. No other change to the reconstruction is implied.

## Exposure relevant to any future independent review of C–E

I am **not an unexposed instance** for main C, D, or E. The existing `p01_reader_review.md` records an editorial reading of the whole earlier merged text, including its Brauer proofs and proof outlines, at TeX SHA-256 `86e60154cc5a9d3ab49e3e6883281d58ac11d8795587e48b9ce196b03f1ec190`.

That reading included C's all-base rational Kummer comparison, D's universal finiteness and singular-base descent stage (the Section 13 perfection/v-topology introduction was one of my editorial comments), and E's localized torsor module and sectioned-curve converse. It was an editorial review rather than fresh mathematical certification, but proof exposure is definite. In the new input I also read the relevant earlier relative-Picard edge proof, conductor-period argument at lines 813–839, and affine-surface full-\(H^2\)/identity-shear dependencies. I have not specifically audited the latest strengthened D statement or its sharp-units converse.

A fresh instance is therefore appropriate for a statement-only reconstruction of C–E, especially the arbitrary-singular-base reverse implication. No further work on those statements was undertaken in this comparison.
