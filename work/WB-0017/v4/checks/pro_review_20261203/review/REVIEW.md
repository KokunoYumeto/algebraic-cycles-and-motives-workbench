# Review of hexagon:2611.01067v2 and the public v3 continuation

Reviewer/writer: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 3 December 2026. The supplied original, all 7 posted diff hunks, the four named change records, every proof of posted v2, and the mathematical additions of public v3 were read. VERDICTS.tsv records each substantive change. Publicv3 was verified before selecting the baseline.

## Mathematical verdict

The main projector/summand/curve-class equivalence and its stated bounds, index comparison, inverse-correspondence criterion and surface parity criterion pass the present proof reading. The universal-cycle consequences added to posted v2 follow from Voisin's exact hypotheses together with that equivalence and the EGFS results. The CT corollary added in public v3 uses the generic point of J and CT's cubic-threefold equivalences in their actual scope. It is preserved.

The new comparison identifies the map between ordinary and etale Chow groups and proves the specific failure of lifting the first projectors. The new order-enlargement proposition corrects an actual source lemma with a complete minimum-degree formula and explicit counterexample. Both changes were checked by a separate worker before insertion; the correspondence and lattice arguments are printed in full.

## Checks and boundaries of the record

STATEMENTS.tsv and CHECK_EVENTS.tsv contain a separate row for every displayed statement and the actual checks performed. The supplied computation was rerun: 23 named checks and 20,577 bounded rank cases pass. These finite checks complement the all-rank mathematical proofs. SOURCES.tsv gives the exact primary locators and the scope actually read, with retained-file hashes where obtained; inaccessible direct downloads are not given invented hashes.

A separate worker read every proof and produced REFEREE_JACOBIANS_REVIEW_INCIDENCE.md with its answers. That worker's search exposed the key proof device during an attempted statement-only reconstruction, so the event is explicitly recorded as targeted reconstruction, not an independent reproof. The separate unexposed reconstruction is sealed in `../E_IIIA_04_SURFACES_V2/JACOBIANS_INDEPENDENT_ATTEMPT.md`: it proves the retract-to-projector implication and the dimension-one case, while leaving the extraction implication open. This partial result does not close the full independent-reproof gate. No historic check was silently counted as a new one. The final PDF inspection and build receipts identify the inspected bytes.


## Fresh independent reconstruction after the first checkpoint

A fresh separate worker sealed a complete proof of Theorem A at 09:02:58 UTC on 3 December, before target-proof exposure. Root checked the entire sealed proof, including integral K-theory extraction, vertical-component removal and actual curve homomorphisms. The proof, full exposure log, source verification and root check are in `fresh_blind_extraction/`. This closes the complete independent-reproof gate for Theorem A; other main theorems retain their individually recorded check scopes.

Next version: next_version/VOL_III_A_MOTIVES_papers_jacobians_review_v4.tex and PDF; preserves public v3, proves the exact Chow comparison and order-enlargement correction, and shortens the abstract.
