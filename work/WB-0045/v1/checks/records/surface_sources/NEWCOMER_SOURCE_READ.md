# Whole core manuscript: newcomer, credit and source read

## Final merged version — PASS

The complete expanded manuscript was read in full at SHA-256 **`56dde742663ac9c25ce6588dd752e8aa5e67e67c974da018fcd98964573afd6f`**, all **1029 lines**, in five bounded, untruncated chunks: 1–210, 211–420, 421–630, 631–840 and 841–1029. This includes both proofs, the characteristic-two local calculations, all **16 formal environments** (one main theorem, ten lemmas, four propositions, one remark), the method statement, and all **11 bibliography entries**.

The final source SHA-256 is **`660f451c7e8c4df62537135d047f48ae0f9f3f6c4819100887d0c53361284540`**. Its complete diff from the fully read snapshot was inspected: (1) the abstract now accurately distinguishes the original 19 November GPT-6 Astra argument from the current text, second proof and renewed GPT-6 Astra Pro checks on 30 November; (2) `tocdepth` is set to1. There is no additional mathematical delta. **Final newcomer, credit and source verdict: PASS.** This is a source/text review, not a rendered-page QA certificate.

The opening explains both methods and gives their principal known inputs explicit credit. The second proof is a distinct method for the same theorem, not another main theorem manufactured from the numerical refinements. Its arithmetic cover keeps the original field and needs no rational point; its coherent-vanishing argument is printed independently of simple connectedness. Wild quotients are handled through relative invariant algebras; averaging occurs only for the subgroup of order prime to the characteristic. The characteristic-two boundary multiplicity is explicit, the universal-family formula requires no division by two, and the final rational cohomological transfer permits ell=2 when the characteristic differs from2.

The two-cuts statement now says “geometric and numerical properties,” removing an accidental reference to the unrelated Tate implication. The geometric-genus calculation uses the same verified Hilbert-polynomial input as the core. The duplicate auxiliary-prime proof and duplicate main equivalence have been replaced with references to the existing lemma and a second proof of Theorem A. The SGA1 original-page ambiguity is removed; corrected pp.89–90 are used. Fogarty is credited for the named Hilbert-scheme properties, Biswas–Hogadi for Corollary1.3, and the remaining local calculations are proved rather than assigned unverified citations.

The end-of-paper historical and current provenance matches the records described below. The abstract now matches that fuller statement. The residual Tate conjecture and the strictness example's separate constant-field qualification remain explicit. No further changes were requested. No manuscript edits were performed by this reader.

The earlier core-version report below is preserved as review history.

## Version and verdict

**PASS for the inspected core version.** No blocking readability, credit, bibliographic, or source-scope issue was found.

- File: `papers/04_simply_connected_surfaces/VOL_III_A_MOTIVES_04_simply_connected_surfaces.tex`.
- SHA-256: `a96ad68793c0cc3c6a520e7d1b0648dc0a06a072452864ad54a9b90ea884dc67`.
- Scope: all 325 lines, including title, abstract, all six formal statements and their proofs, historical method declaration, and all nine bibliography entries.
- Current reader: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode, 30 November 2026 UTC. Numerical effort setting not exposed.
- This is a reading and source-applicability check, not a replacement for the separately frozen statement-only reconstruction or for the expert mathematical review. It does not certify an uninspected later insertion.

The source was read in bounded chunks, lines 1–170 and 170–325, without truncated output. The hash was checked again after the read and was unchanged.

## Opening and newcomer requirements

The title identifies the question and gives Yuan principal credit. The abstract states the fixed-field strengthening, the numerical refinements, the actual additional mechanism, the separate finite-constant-extension qualification for strictness, and the AI provenance. The opening defines divisor Tate at the chosen prime, the full arithmetic invariant group, geometric étale simple connectedness, coherent irregularity, and the numerical invariants before stating the equivalence. The simultaneous thresholds and unchanged finite field are explicit.

The known/new subsection accurately separates Yuan's fixed-field irregularity-zero reduction and classical SGA inputs from the cover/rebuild step. The numerical tail is explicitly supporting geometry. The proof overview explains why a second model is necessary: coherent irregularity zero is not asserted to persist through the intermediate étale cover. This is the main conceptual point a new reader needs. The end states the residual conjecture and does not present the reduction as a solution of Tate.

The proof uses distinct names for the original abelian variety, its covered dual, the rebuilt model and the final Jacobian. The fixed-prime lemma avoids assuming global Frobenius semisimplicity. The imperfect-field descent paragraph prints the uniqueness and fpqc compatibility argument rather than treating algebraic-closure descent as automatically separable. The two-density Bertini argument identifies its source and explains why arbitrarily high degrees remain available. The Chern-number formula is expanded sufficiently to check its signs. The strictness proposition states an existential finite field in each characteristic and does not claim every smallest field.

## Source and bibliography check

Every bibliography entry marked “Verified” has an opened primary statement in `VERIFIED_SOURCES.tsv`. The markings refer to named statements and fragments, not to independent re-proofs of entire books. Yuan's article metadata is verified; author-page locators are distinguished from journal pagination in the supporting source audit. The paper itself uses theorem labels, which avoid that ambiguity. EKQ is correctly presented as recent context, with the arXiv v4 submission date 1 August 2025; the PDF's separate 4 August date is retained in the source records.

SGA 1's homotopy sequence is used only as right exact; the pointed-cover theorem is combined with a printed descent argument. SGA 7 IX 1.1 and 3.5/3.5.1 carry exactly the Néron mapping and semistability assertions needed. SGA 2 XII 3.5 applies at the dimension-three-to-two cut. Deligne (1.6), p.276, supports the auxiliary-prime and Weil-bound assertions; Kleiman §5, p.17, supplies the all-characteristic surface Hodge index input. The Stacks tags have been opened and their relevant attached source labels inspected. Quotient existence is not over-attributed to projectivity: descent of the linearized ample line bundle is printed separately.

One optional bibliographic completion was sent to the root: add **SGA 1 XI Proposition 1.1, printed p.219**, to the verified list for the claim that projective one-space is simply connected. Its primary French statement and proof have already been opened and are in the source ledger. This is not an unclosed mathematical gate.

## Historical checking credit

The method paragraph matches the exact historical entries in `records/inventory/HISTORICAL_CHECK_INDEX.tsv` for `E:RESEARCH_SA05:thm:B-simply-connected-surface-gate`.

- Original producer/check rows are dated 19 November 2026 and identify GPT-6 Astra (OpenAI), Pro research run / ChatGPT Pro mode. Earlier “independent” labels are not upgraded into fresh statement-only checks here.
- Historical row `#H0012`: Claude Opus 5.5 at effort max, 21 November 2026; **statement read only**. Original locator `results_register/horizontal/sweep3/SA05/INTAKE_RESEARCH_SA05_20261121_full_CHECK_EVENTS.tsv:175`; global `CHECKS.tsv:124319`.
- Historical row `#H0013`: same model and effort, 22 November 2026; **targeted-proof-check of the finite-fundamental-group step**. The outcome breaks off while beginning to discuss later steps. Original locator in that intake at row196; global `CHECKS.tsv:124339`. It cannot certify the complete argument.
- Current statement-only report was frozen separately at 06:10:35 UTC, SHA-256 `38f7d925d659b2d93a2ca923027ec200d2ef94aa41a47cd3bcd3a68db47cb8ce`; exposure and source manifests are separate. Source coordination occurred only after that freeze.

The paper accurately limits these checks and states that there has been no human verification. Current checking metadata uses the **Astra Pro** suffix; historical names are preserved.

## Later changes

The Hilbert-square second proof was outside the initial core snapshot. It has now been read in full and in the full merged manuscript, as recorded in the final-version section above and in `HILBERT_SOURCE_GATE.md`. No main manuscript was edited by this reader.
