# Paper 01: independence-status reconciliation for A, B, F, G, K, L and M

## Basis and scope

Date: 6 December 2026. Reviewer: GPT-6 Astra, ChatGPT Pro mode; reasoning-effort setting not exposed.

This is a metadata reconciliation, not a new mathematical audit. After execution access returned, I actually read the exposure, outcome, scope and comparison passages in the records identified below. I also read the current main-statement declarations to fix the letter-to-label mapping. These findings therefore replace an inference from retained context.

Correction to my earlier progress message: the main corollary shares the main-theorem counter. In the current manuscript, A is the fixed-field surface criterion, B is its all-divisors positive-characteristic corollary, and C is the Kummer comparison. The internal Claim A of p01_brauer_independent.md is current C, not current B. The reservations in that older record concern current C–E and must not be assigned to B.

No manuscript, global ledger, original frozen reconstruction, or existing comparison record was edited.

## Status table

| Main result and stable label | Exact recorded independence status | Frozen reconstruction and comparison evidence |
|---|---|---|
| A — thm-surface-criterion | Complete reconstruction of the regular-model route relative to the explicitly stated published inputs. The record does not reconstruct the alternative Hilbert-square proof. It discloses incidental target abstract/bibliography snippets exposing the names of the Yuan and Hilbert-square strategies, without opening target proof text; thus the choice of strategy was not completely blind. | p01_independent.md, especially the opening, §§2–10 and §13. p01_independent_targeted_review.md records the freeze before target-manuscript exposure and the later authorized comparison. |
| B — cor-surface-all-divisors | Complete deduction in the same frozen record, using A together with the inspected Ambrosi and de Jong–Morrow inputs. Section 11 explicitly handles the all-finite-fields quantifier, open-subgroup convention and rational trace. It shares A's disclosed strategy-snippet exposure; no separate fresh reconstruction record is claimed. | p01_independent.md, §11 and the source ledger; the shared freeze is confirmed by p01_independent_targeted_review.md. |
| F — thm-affine-line-torsors, with its constant-curve Brauer corollary | Complete reconstruction before the newly supplied proofs were opened. The record discloses prior review of the older manuscript and its characteristic-two example, visibility of the auxiliary finite-flat-cohomology statement, and incidental arguments inside later extracted example environments; it says those example arguments were not used. | p01_new_affine_independent.md, exposure/outcome section and full reconstruction. REFEREE_2612.00004v4_DEC03.md confirms the pre-proof freeze and subsequent agreement of the new proof and corollary. |
| G — cor-brauer-prescribed-zeta | Complete reconstruction of the new prescribed-point/zeta and Chern-ratio refinement, conditional on the earlier basic simply-connected, coherent-irregularity-zero reduction. That baseline theorem was not reproved in this particular attempt; A has its separate reconstruction. Incidental older abstract strategy exposure is disclosed. This is a qualified complete refinement, not a partial attempt at the new refinement. | p01_geometry_period_cylinder_reconstruction_frozen.md, opening status table and §1; p01_geometry_period_cylinder_reconstruction_freeze.json; p01_geometry_period_cylinder_proof_comparison.md, opening table and §1, PASS. |
| K — thm-brauer-universal-ordinary-cylinder | Complete independent reconstruction using the opened Cartier and Serre–Tate inputs, before reading this new target proof. Earlier manuscript-led constant-torsor, conductor, flat-Kummer and proper-descent results were available background, as expressly disclosed. No complete prior isolation is claimed. | p01_geometry_period_cylinder_reconstruction_frozen.md, opening status table and universal-ordinary-cylinder section; the same freeze JSON; p01_geometry_period_cylinder_proof_comparison.md, opening table and §4, PASS. |
| L — thm-brauer-arithmetic-corank | Complete statement-led reconstruction before its supplied proof was opened, relative to corrected global duality and the other stated published inputs. Prior reading of other sections, published duality, statement labels and parent descriptions is disclosed. | p01_arithmetic_regulator_independent.md, exposure/outcome and arithmetic sections; p01_arithmetic_regulator_comparison.md, immutable-witness declaration and arithmetic comparison, PASS. |
| M — thm-brauer-two-boundary | Complete statement-led reconstruction before its supplied proof was opened, relative to purity, higher-Chow localization, Hodge index and conventional realization/Gysin compatibility. The record does not reconstruct realization at the level of individual étale cochains. This status concerns M itself, not every neighboring SNC, Chow-support or Weil–étale result. | p01_arithmetic_regulator_independent.md, exposure/outcome and two-boundary sections; p01_arithmetic_regulator_comparison.md, immutable-witness declaration and two-boundary comparison, PASS. |

The partial entry in the older four-statement geometry/period/cylinder record is J's nonconstant-j elliptic classification. It is not G or K. The parent has separately supplied the updated fresh-reconstruction dispositions for C–E, H–I and J; those later records should carry those statuses without rewriting the older frozen partial attempt.

The old p01_theorem_F_independent_supplement.md concerns the explicitly displayed characteristic-two example under the older numbering. The correct independent witness for the current main F is p01_new_affine_independent.md.

## Actual on-disk hashes read after access returned

| Record | SHA-256 |
|---|---|
| p01_independent.md | 91397a27438d510b735f7aa67216e41a69e742f5c91c707dff3c608c1895d864 |
| p01_independent_targeted_review.md | 77a88ec59cb7478effd33bdc5dcf3e46384d4847e5c5903dc30b3ceeb8732336 |
| p01_new_affine_independent.md | 396389bb4b8e6f8ce0ed20f411808616933fbff3f65d41229762958dc4efe4c9 |
| p01_geometry_period_cylinder_reconstruction_frozen.md | 0512fbc7c37185e10a0a1ae818166f6a7099458510058a6d07282e9de0ab8a7d |
| p01_geometry_period_cylinder_reconstruction_freeze.json | 032c8412b891b7d165c4dd39dc80b41d7dc85b8929c2de17046f400fbf363851 |
| p01_geometry_period_cylinder_proof_comparison.md | 053b633268950588314a3dfe55c26e5d0e735e4032861e279952999d5f214123 |
| p01_arithmetic_regulator_independent.md | 5c6868b9e55dd4913cf66d50d3ab0ffe61f4ab2176071fcfed877b8f3f2cf514 |
| p01_arithmetic_regulator_comparison.md | 7e22d11b9580abfd6a6301be9d7e1d2f9fea849436fb318d3d74eb713a8892b0 |

All paths in this table are under /workspace/scratch/26bba572f9b0/audit_work/records.

## Permissible provenance wording

These seven main results have completed statement-led arguments at the scope and dependency level specified in their frozen records. G's reconstruction takes the earlier basic surface reduction as an input. A/B, F, K and L/M have the distinct prior-exposure qualifications recorded above. The later manuscript-led comparisons are separate from the pre-proof reconstruction records.

An unqualified claim that every proof was reconstructed by a completely unexposed instance would be inaccurate. In particular, A's second proof was not independently reconstructed in p01_independent.md; the old relative-period attempt had earlier Abel-map-proof exposure; and older incomplete C–E/J attempts remain historical incomplete records even when later fresh attempts succeed.

This reconciliation does not itself approve final release. Persistence/comparison of the remaining fresh records, final metadata, the exact final build and changed-page visual review, and the final nonediting release disposition remain separate gates.
