# Paper08 computation inventory

**Reviewer:** GPT-6 Astra Pro. **Effort:** inherited from the coordinating session; the exact effort setting is not exposed by the runtime. **Date:** 7 December 2026. **Source:** original `VOL_III_A_MOTIVES_papers_albanese_parameters.tex`, SHA-256 `f7496480806c29dc02fbe897da1b49aa08e1500ee803ff2e3513669da9e7c9a0`.

## Supplied material and provenance

The original paper does not advertise an executable, numerical certificate, machine-generated result, or replay. Its paper folder contains the source and `notes/BUILD.md`, `notes/DEPOSIT.md`, and `notes/REFEREE_albanese_parameters.md`. Searches using `rg --files -uuu` of the original archive, the paper folder and `WAITING/run_records/MOTIVES`, including program names and Albanese/Schoen terms, found no Albanese-specific script, input or expected output.

The supplied MOTIVES code folders are `code/cyclotomic` and `code/nonliftable_surfaces`. Their trace-denominator, Frobenius, Newton, incidence, four-form and higher-surface programs are not computations for this manuscript. Unrelated HODGE files mentioning Schoen are also not an Albanese replay. Historical Albanese rows in the MOTIVES checking ledger concern mathematical proof checks; they are not executable evidence. They were not counted as current verification.

Consequently there is no missing advertised program to reconstruct and no supplied-code replay to claim. The new package `deliverables/code/albanese_equivalence` records the explicit calculations that actually help check the manuscript and its proposed generality. It is labelled as new audit work.

## Complete explicit-calculation inventory

| Manuscript calculation or decisive control | Current treatment | Limit |
|---|---|---|
| Integral projective-bundle coefficient recursion and hyperplane left inverse | Formal integer polynomial arithmetic for ranks 1–6, compared with an independent finite-series matrix inverse | The pushforward formula and the all-rank proof are mathematical, not inferred from six cases |
| Exceptional divisor self-intersection and integral left inverse, including codimension two | Formal coefficient extraction in codimensions 2, 3 and 4; retain the deliberately wrong positive sign | The Chow blow-up theorem is a source/proof input |
| Theorem C range i≥4, d≥i+2 | Seven explicit boundary/adverse cases, and written equivalence to 0≤i−4≤d−6 | No numerical threshold for the Friedlander existence theorem is invented |
| Theorem D rational range i≥5, d−i≥3 and dimensions 6⊂8 | Six explicit boundary/adverse cases; 5+1, 6+2 and codimension-two check | The embedding in a quadric and rationality are geometric source/proof inputs |
| D² and one-cycle exceptional and stabilization indices | Six blow-up dimension/codimension inputs, four stabilization inputs, and the general inequalities in the review | Finite indices do not prove endpoint vanishing |
| E/F5: y²=x³−x | Enumerate all points and doubling, compute discriminant and two-torsion | Point count does not prove the diagonal action on H¹ or torsion of every algebraic-closure point |
| Necessity of universality in the Albanese torsion-lifting argument | A finite 4-torsion-grid partition for the bad map [2], plus the exact geometric disjoint-graph proof | Finite graph labels alone are not connected-component computation of a variety |
| Divisibility of a source does not imply divisibility of a kernel | Exact Q→Q/Z proof, with rational order-two and order-three witnesses | No universal group assertion is inferred from sampled rationals |
| Enriques family has 72 coefficients; first-row zero locus has intersection degree 12; expected dimension is three | Monomial counts and exact multiplication in Z[a,b]/(a²,b³) | Smoothness, distinctness, generic transversality and parity are proved/source-checked separately |
| Nonprimitive algebraic lattice and tensor disappearance | B=2Z⊂H=Z, computed modulo two | This illustrates the exact tensor issue; it does not calculate the actual threefold's Hodge lattice |

The remaining statements—parameter comparison in positive characteristic, one-motivic reflection, torsion-killing correspondence statement, the Lawson/morphic obstruction, generic-point spread, Walker-kernel divisibility, support decomposition, explicit torsion survival, and the arbitrary-product degree obstruction—are mathematical arguments and primary-source dependencies. They are not represented as finite computations.

## Deliverables and run status

The new package contains two executables, `audit_albanese.py` and `replay.py`, one case file, a standard-library requirement declaration, generated output, an initial-run record, a replay record and documentation. Both executables passed the required fresh-directory gate; the replay driver starts its own independent fresh directory for the checker. The output has 24,794 bytes and SHA-256 `19d8ccf01679b7810adb19952a2f7418d93746366d4cff122a0e4f8b0b325dce`. See `COMPUTATION_REVIEW.md` for exact mathematics, retained adverse outcomes and hash/command details.
