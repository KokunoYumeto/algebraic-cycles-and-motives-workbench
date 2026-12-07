# Paper 01 — final nonediting release review

## Disposition

**APPROVED for posting-ready assembly at the exact TeX and PDF hashes below. No required mathematical, presentation, provenance, source-ledger or visual correction remains in the reviewed release.**

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode. The runtime does not expose its reasoning-effort setting. Review completed on 6 December 2026, following the final checks at 23:42 UTC. This is a same-model AI referee disposition, not human endorsement or formal verification.

This report closes the final gates after the complete manuscript-led review in REFEREE_2612.00004v4_DEC03.md, the separate frozen reconstruction records and their post-exposure comparisons. It is not a claim that every proof was freshly reconstructed by this reviewer or that every external theorem was reproved.

## 1. Exact approved artifacts

| Artifact | Actual bytes | SHA-256 |
|---|---:|---|
| audit_work/drafts/01_2612.00004v4/AUDIT_WAITING_PAPERS_20261206_2612.00004v4.tex | 582,192 | 12e31bd7a4db2ddf76c715f2e61efe79235b9d20bd7bd1a59d7267619e388ee4 |
| tmp/p01_release_build/AUDIT_WAITING_PAPERS_20261206_2612.00004v4.pdf | 1,340,697 | 3b70e58e36336812e05dbab1a649a6118d79a58504e50abbbe8e53fa7e56cde0 |

Both hashes were computed directly from the actual files and matched the final build record. Paths are relative to /workspace/scratch/26bba572f9b0.

The final source contains 113 formal statement environments and 105 proof environments. Its thirteen main statements comprise eleven main theorems and two main corollaries. There are 220 citation commands containing 222 individual key occurrences, using exactly 103 bibliography keys. All 103 keys are defined, and there is no uncited manuscript bibliography key.

## 2. Final source delta and presentation

I read the complete unified diff from the preserved comparison source 6302fe72339904fb235f3676a5de54a2b52f3932f560cc93b7a863d6ed6977b4 to the approved source. Only two regions changed: the Method and availability prose and the abstract's sentence identifying Parts I and II. No mathematical statement, proof or bibliography entry changed in this delta. The earlier Hartlieb–Pi comparison, focus changes and citation-spacing corrections had already received the separate review recorded in the existing reports.

The title states the principal fixed-field surface reduction and credits Yuan. The abstract has **197 visible whitespace-separated words**, after normalizing TeX accents and nonbreaking spaces, and exactly matches DEPOSIT.md. It explicitly states that Part I gives the results and Part II contains the complete proofs and further results.

The specialist presentation requirement is satisfied. All main statements remain complete in Section 1; Part I provides their context and the proof overview; Part II is explicitly named Complete proofs and further results and locates the additional constructions, classifications and examples. No distinct theorem or proof has been removed. The public Hilbert-square alternative and characteristic-two analysis remain included. The previous whole-paper review of long-proof outlines and complete proof coverage applies unchanged, since this final delta alters no mathematical argument.

The author field remains empty. The workbench and permanent-record links and CC0 1.0 dedication remain present.

## 3. Fresh reconstruction and comparison gates

I read the complete saved H–I comparison, all 279 lines, and the complete saved J comparison, all 361 lines. I independently checked their saved byte counts, SHA-256 digests and read-only modes, together with the corresponding frozen reconstructions.

| Record | Bytes | SHA-256 | Disposition |
|---|---:|---|---|
| p01_relative_affine_fresh_independent.md | 34,935 | f2da28afd5218ea69794a9b8b034b82592f3a1229193a0f6d18add701b1406b5 | Complete fresh H–I reconstruction; frozen before authorized target-proof exposure |
| p01_relative_affine_fresh_comparison.md | 26,923 | e07f1d019752ac6f13581d2d0b3b5870209253299fa5b982dbf5bed30a7669d7 | PASS; no required change to H, I or their checked dependencies |
| p01_elliptic_fresh_independent.md | 48,653 | 9803e7b5f9bbb118ba68f82ad2848b8b887e4a3169d56e8f5bd1a4a1e51af72d | Complete fresh J reconstruction, with public-source leads and assistance disclosed |
| p01_elliptic_fresh_comparison.md | 33,274 | c0ea48bce8366efe9edef877759b30094badfbbc0394834ab78e2c97ccffcc20 | PASS for the complete stated elliptic classification and required dependencies |

These comparisons were performed on the preserved 6302fe72… source. Their verified transfer to the 55d8731b… method-note revision, together with my full comparison to the final 12e31bd7… abstract revision, establishes that the compared mathematics is unchanged.

H–I's independent and manuscript proofs use different valid mechanisms for the local Brauer comparison and generic-function construction. The comparison explicitly checks full cohomology versus its torsion, finite Picard period versus actual line degree, the canonical comparison and exact cyclic kernel, arbitrary singular/nonreduced/nonseparated bases, and inseparable transfer. Its PASS is not inferred merely from agreement of final answers.

J's independent norm/monogenic-ramification proof and the manuscript's logarithmic-Cartier proof are distinct. The comparison checks the manuscript's exclusion of infinite height, every finite Ulm multiplicity, globalization in arbitrary base dimension, supersingular fibres, constant j, all characteristics and every finite positive number of affine coordinates. Its own Fuchs-preview access limitation is expressly preserved; the required countable-group criterion was directly checked in Kulikov before freeze, and the earlier exact Fuchs-page verification by other readers remains separately attributed.

The completed fresh C–E reconstruction and comparison were already read and accepted in the preceding phase: frozen reconstruction SHA-256 94a212ed2e39601721f5253cc5dc18fb44fd1fd084ae8d4d6e359d9a518c87fd; comparison SHA-256 a0c1f635f46ade849cf9285e58047e9d12ac9ee4a20907beb71cd8e234481f44. The original incomplete singular-base attempt and the separate partial auxiliary J attempt remain historical incomplete records; neither is silently relabelled.

The exact A/B/F/G/K/L/M statuses and qualifications are in p01_independence_status_reconciliation.md. In particular A's first route has a completed reconstruction with disclosed strategy-snippet exposure, G's new refinement takes the separately checked basic surface reduction as an input, K has disclosed related-proof background, and L/M have target-proof-independent reconstructions with their prior background stated. The Method and availability section accurately refers to these records rather than claiming completely blind reconstruction of every proof.

## 4. Provenance, literature and computation metadata

REVIEW.md, DEPOSIT.md, CHANGES.md, DECISIVE_STEPS.md and the active check ledgers were read in the final review. The active ledgers now record the completed reconstructions and comparisons separately from the prior partial/exposed attempts. Model and effort descriptions are attributed accurately: the GPT-6 Astra effort setting is unavailable, and the earlier Claude Opus 5.5 effort-max checks remain attributed historical evidence.

The final literature consolidation is complete. I read LITERATURE.md and the consolidation manifest's new-source roles, exact locators, scope qualifications and matched-source updates, and verified the three resulting file hashes against the manifest. The counts distinguish:

- 103 manuscript-used bibliography keys and 222 citation occurrences;
- 123 entries in the consolidated bibliography, including 20 audit-only entries;
- 122 TSV rows and 113 normalized distinct works, with the retained Stacks tag aliases counted as one work;
- 93 normalized manuscript-cited works and 20 audit-only works.

All manuscript-used keys occur in the consolidated bibliography with one verified metadata field. No duplicate verification/date/record field remains. The duplicate-field cleanup retained identical values and changed no author, title or citation field.

The source ledger distinguishes the Spriano chapter actually used before the J freeze from the separate CJM corroboration read afterward; Beli's inspected 2018 arXiv version from its 2017 initial submission; theorem inputs from inspected background; successful later downloads from historical access failures; and each reader's personal access limitations. CTOP's ordinary-henselization scope and the reconstruction's additional approximation are not conflated. The relevant Stacks all-dimensional regular-base remark is identified precisely. No background-only source is promoted to a missing theorem premise.

The external CM-Hodge results remain exact-statement-checked theorem inputs, whose entire proofs and formal certificates were not independently rerun. Kahn's universal Weil–étale equivalence remains explicitly credited as an established result. The universal surface Tate assertion remains an open hypothesis in the conditional equivalences.

The finite-control statements in the method note agree with the recorded scope. I checked the new Elliptic Group Controls clean-run receipt: isolated Python -I execution exited zero with no stderr and byte-matched expected output. The actual delivered program and expected-output hashes match that receipt. The other control groups retain their earlier verified isolated-run evidence. No finite computation is represented as a proof of infinite-height exclusion, geometric existence, v-descent or the external CM theorem.

## 5. Corrections raised in this final pass

Every required correction raised in this pass was confined to checking records or metadata and has been made and reread:

| Item | Final disposition |
|---|---|
| Fuchs access wording in CHANGES | Corrected to exact indexed primary-page/proof access, with no full-book download or audit claimed |
| Current page and abstract counts | 147 pages and 197 visible abstract words; historical earlier counts remain clearly historical |
| DECISIVE_STEPS arithmetic row L | The E11 finite Z/2 is correctly assigned to the place 11; its connected real locus contributes zero |
| Broken Markdown continuation after row F | Repaired, so G–M remain part of the actual table |
| Manuscript-key versus literature-work counts | Distinguished explicitly after audit-only source consolidation |
| Fresh comparison status | H–I and J are now recorded as separately completed post-freeze PASS comparisons |

The arithmetic summary correction is documented as an audit error in p01_decisive_summary_erratum.md. The manuscript's local calculation was already correct. The five earlier overbroad statement summaries are likewise preserved with explicit errata and corrected active summaries; the full five-statement reread is saved in p01_referee_five_statement_recheck.md.

## 6. Build and visual closure

The exact final PDF has 147 pages. The final build record documents three pdfLaTeX passes, all exiting zero, with no undefined citations/references, rerun warning or overfull box. The earlier log-parser match on the rerunfilecheck package-description line was correctly distinguished from an actual warning; no unnecessary build or purported failure is inferred from that parser issue.

I actually opened and visually inspected every assigned full-page image 139–147 of the pre-abstract release PDF ca52d218…. All nine passed. The page-specific observations and PNG hashes are in p01_release_visual_referee_139_147.md, SHA-256 5eec3f22f87e0919124179145a9e9e2398e543758464059514fc50e30d09470b.

For the approved final PDF, I independently compared all sixteen carried PNG renderings byte for byte with their pre-abstract versions. Each matched its recorded hash, including all nine images I had actually viewed. Root's separate report records actual inspection of pages 2, 3, 4, 12, 13, 14 and 15 and the final revised page 1. The earlier complete visual pass supplies the other 130 unchanged pages. Thus the collective final coverage is 130 unchanged previously inspected pages and 17 changed pages actually inspected by root or referee. I do not claim personal inspection of all 147 pages.

The full evidence is p01_release_build.json, p01_final_visual_inheritance.json, p01_release_visual_root.md and the earlier visual reports listed by that build record. The final source, PDF and image equivalence were checked from actual files, not solely from another reader's conclusion.

## 7. Metadata snapshot at acceptance

The hashes below identify the metadata actually checked. A routine later ledger entry recording this approval, or copying these approved artifacts into posting_ready, is an assembly event and does not change the mathematical approval attached to the exact TeX/PDF.

| File | SHA-256 |
|---|---|
| audit_work/WAITING/papers/01_2612.00004v4/REVIEW.md | 6a136978227960a0312cf7d23fd5a6930c68a6cfd1275e95b7a34a7845a4d95b |
| audit_work/WAITING/papers/01_2612.00004v4/DEPOSIT.md | 63652a92cb45e5b5572551606e705d1456af53afedba8f5a1723d2ce5ab16542 |
| audit_work/WAITING/papers/01_2612.00004v4/CHANGES.md | fac69f4ddbed73d8f491083d1fa059bf8adcbcdf6ca0b576bd2a76780a15eda1 |
| audit_work/DECISIVE_STEPS.md | e405a68478be368fd87e2d9f97d97dc8318947a6178ca1f2f7d1af313789b9ed |
| audit_work/CHECK_EVENTS.tsv | 369a94c6efa08f4b1b31e07f1996945046ac2ee5a04770d1ad6937016f0bd32c |
| audit_work/WAITING/papers/01_2612.00004v4/CHECK_EVENTS.tsv | 369a94c6efa08f4b1b31e07f1996945046ac2ee5a04770d1ad6937016f0bd32c |
| audit_work/records/p01_release_build.json | 38a54529ec811ad6fec6c9cb525f85c6835dd09eab96abfd3515979bd389bf84 |
| audit_work/records/p01_final_visual_inheritance.json | f48a4e165770ddc9aa04e2d5d819b361d41aae7fb6f8304b3eb0bb0477553226 |
| audit_work/records/p01_release_visual_root.md | bba11105b3e3e580a9b6029582cc4fce5f41f6152b6272c99caa24c0ecb6921f |
| audit_work/records/p01_fresh_literature_consolidation.json | 6225f8c697b6088ae74e276976d2d5d3c3ad940d87ae67412614f453b96017ca |
| audit_work/LITERATURE.tsv | 6297c9fd36a9dd9b9b713c290f86668e2bc3f20f09fbd8746b26ea55b6152379 |
| audit_work/LITERATURE.md | b7e0015b393f1740b6dc9fd9d1cd3be2e2ee86af4213acd92942b446754080af |
| audit_work/AUDIT_WAITING_PAPERS_20261206_references.bib | 945a170299e9f0bd16383bb21713bbd3621ed7f8e41394b3448891011c5e0177 |

## 8. Final release instruction

All remaining review gates for paper 01 are closed at the approved hashes. Root may assemble the posting-ready packet with these exact TeX/PDF files and the complete checking records, including the independent freeze/comparison evidence, metadata errata and program receipts. No additional mathematical rechecking, optional proof expansion, source change or build is requested by this referee.

This approval does not itself constitute an external publication or transmission. No manuscript edit, global-ledger edit, external message or later-paper audit was performed by this referee in completing this final review.
