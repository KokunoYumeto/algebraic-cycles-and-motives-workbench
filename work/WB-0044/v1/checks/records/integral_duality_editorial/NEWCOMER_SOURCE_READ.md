# Complete newcomer, source and credit read — PASS

**Checker:** GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode. Numerical effort setting not exposed. **Date:** 30 November 2026 UTC.

**Final source reviewed:** `papers/03_integral_incidence/VOL_III_A_MOTIVES_03_integral_incidence.tex`, SHA256 `fab241b9e38acfab3d9b7f4c2e3a3dbb8e52643309f5887196abe23b3237921f`.

**Outcome: PASS for newcomer readability, statement scope, source locators, bibliography and historical credit. No unresolved edit is requested.** This record is separate from the mathematical expert review, the statement-only independent reconstruction, and page-image quality assurance.

## Extent of the read

The full 333-line manuscript was read at SHA256 `fb0862252ae7e7e71a23b6737ba43a02f9641e8af479f06231a14d6cf3f36582`: title, abstract, all explanatory prose, every displayed formula, each of the six formal statements and their proofs, the alternative dimension argument, scope discussion, method statement and all bibliography entries. The ensuing final changes were then read at the final hash above: the Stacks perfection citation; the Bloch-correspondence compatibility citation; the explicit ordinary-fiber deduction; the degree/dual-isogeny citation; and the expanded ten-item bibliography. The parent identified those changes, and the final file hash was checked directly. No manuscript edit was made by this checker.

## Newcomer assessment

The opening states a concrete obstruction and immediately defines the additional integral compatibility it tests. The normalized integral family, incidence divisor, induced homomorphism and sign convention are all available before the theorem. The fields, perfect closure, generic curve, Jacobian and algebraic representative are specified explicitly. Thus a reader does not need the earlier workbench or historical ledger to determine the assertion.

The proof overview explains the three essential steps in their logical order: the translation family produces a factor two; symplectic monodromy and an ordinary specialization bound the representative's dimension; and the original field makes the forced degree-eight kernel incompatible with the generic two-torsion representation. The separate sections implement this outline. The alternative dimension argument is clearly marked as conditional on the incidence hypothesis and does not replace the unconditional proposition silently.

The integral translation calculation is especially effective editorially. It uses the degree-two addition map and the symmetric theta divisor, and includes an explicit automorphism of the triple product to justify the incidence intersection and its multiplicity. There is no remaining dependence on an inaccessible cohomological Poincaré-formula citation. The branch-point description of two-torsion and the short permutation-module proof are included in full.

The source's unnecessary descent claim has been removed correctly. The manuscript explains why the family map is already defined over the original field and why that suffices for the forbidden kernel. This also explains to a newcomer why a geometric compatible isomorphism can be excluded by an arithmetic argument.

## Scope and contribution

The main theorem excludes a compatible isomorphism of abelian varieties over the algebraic closure, with its exact all-families integral identity. It does not assert failure of abstract self-duality, rule out rational incidence duality, or impose an unproved identification of the incidence quotient with the universal regular representative. These distinctions are stated in the introduction and the scope section.

The author does not claim a first example. Murre's incidence formalism, Beauville's formulation and uniqueness, Saito's isogeny duality, and ACMV's algebraic-representative inputs are credited. The paper attributes the contribution to the particular characteristic-five obstruction and its dimension/Galois argument. It expressly leaves ACMV's universal-\(CH_0\)/rational-connectedness questions outside its conclusion. No overstatement of the bounded novelty search occurs in the paper.

## Source and bibliography checks

All ten final bibliography keys were checked against the verified primary material and the scope of their uses:

| Key | Exact verified use and final assessment |
| --- | --- |
| `BeauvilleIntegral` | Definitions 3.4.1–3.4.2 and Remark 3.4.3, printed p. 347. Correct historical incidence and uniqueness credit; no attribution of the new obstruction to Beauville. |
| `SaitoIntegral` | §4.1, Proposition 4.4 and Corollary 4.5, pp. 112–113. Isogeny and integer-multiplier scope is preserved. |
| `ACMVRegularIntegral` | Definitions 1.3/1.7–1.8; Lemma 4.7; Proposition 5.1; Theorems 5.10/6.1; Proposition 8.2. The field extension is separable because the chosen field is perfect. The realization excludes primes dividing the miniversal multiplier and does not assert an isomorphism at every torsion prime. |
| `ACMVDiagonalIntegral` | Theorem 1, pp. xiv–xvi; Theorem 4.4, pp. 22–24; §12.3.1, diagram (12.3), p. 65; §13.2, pp. 74–75. The general diagram precedes the stronger full-Bloch-image assumption in §12.3.2, so the alternative dimension argument cites the appropriate scope. |
| `ACMVBlochIntegral` | Proposition A.23, author PDF pp. 40–41, matched to `blochmap.tex` lines 3203–3226 in arXiv:2007.07180v2, dated 18 February 2021. Smooth-projective correspondence compatibility supports the spreading identification. Publisher metadata was independently opened: *Rationality of Varieties*, Progress in Mathematics 342 (2021), pp. 15–73, DOI 10.1007/978-3-030-75421-1_2. The author-page locator is clearly distinguished from published chapter pagination. |
| `AchterPriesIntegral` | Theorem 3.4 and Corollary 3.5, author pp. 13–14, with odd prime and characteristic restrictions respected. Publication metadata Math. Ann. 338 (2007), 187–206, is retained alongside the author/source locator. The monic-septic transfer is proved in the manuscript rather than attributed verbatim to this theorem. |
| `AchterHoweIntegral` | §§2.5 and 3.1, author pp. 7–8. The revised text describes the coefficient formula and Frobenius congruence accurately, and derives ordinarity using invertibility and reciprocity. Publication metadata Contemporary Mathematics 722 (2019), 1–18, was confirmed on Howe's author page. |
| `MilneJacIntegral` | Corrected 12 June 2021 version: Theorem 5.1 p. 16, Corollary 5.5 p. 19, Theorem 6.6 p. 21, Summary 6.11 p. 24. These support birationality, degree two, and the canonical principal theta polarization. |
| `MilneAVIntegral` | Corrected 2 January 2022 version: Proposition 8.1 p. 12, Theorem 8.2 p. 13, Theorem 11.1 p. 18; Theorem 15.1 p. 27; Theorem 19.1(a) pp. 40–41 and Lemma 19.2. The final text correctly distinguishes Frobenius integrality from Frobenius–Rosati reciprocity. |
| `StacksIntegral` | Tag 04DZ, Theorem 59.45.2, topological invariance of the small étale site. Its use for purely inseparable perfection is within the verified statement. |

The inaccessible Matsusaka original, the misattributed CWI/Welters search hit, and metadata-only discoveries do not appear as theorem inputs. Original PDFs and TeX remain outside the output tree. Detailed hashes and retrieval limitations are in `records/integral_duality_sources/`.

## Historical and current checking credit

The method statement preserves the 20 November original production and the 22 November Claude Opus 5.5, effort max, **targeted proof reading** as historical events. It does not upgrade that reading to an independent reconstruction or claim that the historical checker opened every cited source; the underlying ledger specifically records that Achter–Pries was not opened then. Current primary-source verification is a separate 30 November task by GPT-6 Astra Pro.

The statement-only reconstruction is described as a separate instance of the same model, and the paper explicitly avoids calling it independent human review. The exact-arithmetic script is not described as a formal proof of the geometric inputs. These are accurate limitations of the checks performed.

## Final disposition

The requested source edits have been incorporated, the remaining source dependencies have exact opened locators, and the narrow contribution remains clearly distinguished from its classical framework. The source at the final hash above passes this editorial/source gate. The separately supplied PDF hash `9a8dd8c935ed6473f4b617c144552733c87640615777e0cb3f7a4f0131ed4ae7` is recorded only as the parent's corresponding nine-page build; this report does not substitute for that PDF's visual inspection.
