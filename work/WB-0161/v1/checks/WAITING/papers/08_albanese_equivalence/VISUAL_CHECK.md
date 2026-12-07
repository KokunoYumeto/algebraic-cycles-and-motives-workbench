# Final every-page visual inspection — paper 08

**Result: PASS. All 23 pages were actually viewed individually. No visual defect requiring correction was observed.**

## Exact artifact and time boundary

- Reviewer: `/root/albanese_cd_independent`, GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
- Inspection began: **2026-12-07T02:24:54.267494+00:00**.
- All individual page views were complete by: **2026-12-07T02:26:40.671494+00:00**.
- Report frozen: **2026-12-07T02:27:58.483544+00:00**.
- PDF inspected: `/tmp/paper08_final_candidate4_build/AUDIT_GEOMETRY_PAPERS_20261206_08.pdf`.
- PDF size: **509,328 bytes**; **23 pages**.
- Independently calculated PDF SHA-256: `37038700f5a43ffbb1c725fbeb4226031326f8f144f6b03152861074e8bddc71`.
- Accepted source: `record/STRONGER_MANUSCRIPT_CANDIDATE_4.tex`, **94,194 bytes**, SHA-256 `0d3d085e79dbfa3e2288bd9ab6ce1fbb91f473c804f3a5b8cff1f83d0c16f748`.
- The installed `posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_08.tex` was independently confirmed byte-identical to that accepted source during this pass.
- Images actually inspected: `/tmp/audit_geometry_render08_0d3d085e/page-01.png` through `page-23.png`, each **1241 × 1754 pixels**, RGB, supplied by root as 150-DPI renders of the identified PDF. The adjacent JSON row record includes each image's individual SHA-256 and byte size.

## Method, exposure, and scope

Each of the 23 page images was opened in a separate `tools.view_image` call and actually displayed to this reviewer. An earlier multi-image response was truncated and was **not counted** as inspection; all pages were subsequently viewed individually. Coverage was therefore actual page-by-page image review, not an inference from text extraction, a contact sheet, a successful build, or the absence of warnings. The PDF hash and source identity were checked independently. The raster-to-PDF derivation was supplied by root; this reviewer did not regenerate the rasters.

The review checked visible mathematical glyphs and scripts, complete displays and equation tags, paragraph and proof flow, heading placement, page breaks, the title provenance footnote, bibliography accents and URL wrapping, page numbers, margins, clipping, and overlaps. No rendering defect, unreadable displayed formula, missing glyph, obscured footnote, or damaging page break was found at the supplied image resolution. PDF hyperlinks were inspected visually, not clicked. No optional style revisions are requested.

This visual gate is **separate from the completed whole-source mathematical and newcomer/editorial review**. The earlier complete-source review of the original stronger candidate is frozen in `record/STRONGER_LITERAL_REVIEW.md` and `record/STRONGER_LITERAL_CHECK_ROWS.json`; later exact-diff acceptances culminate in `record/STRONGER_LITERAL_REVIEW_CANDIDATE_4_FINAL.md` and its paired JSON. The latter is bound to the exact accepted source hash above. It records that candidate 4 changed only the accepted explicit-Fermat main-statement clause and retained every other source byte, including all 18 proof environments. Those source reviews provide the distinct mathematical and whole-manuscript reading basis; this report supplies the previously outstanding actual rendered-page check.

Root reported a successful three-pass final build during 02:22:34–02:22:46 UTC, with zero warnings/overfull boxes on passes 2 and 3. That compilation report is not represented as a compilation independently performed by this reviewer. No human, different-model, or formal check is claimed. No manuscript edit or frozen-record modification was made in this visual pass, and no new literature search was undertaken.

## Page-by-page observations

Every row below records a completed individual image view. All margins and page numbers were included in the observed full-page image.

| Page | Material actually seen | Actual visual observation | Status |
|---:|---|---|---|
| 1 | Title, abstract, beginning of Section 1, and title provenance footnote | The two-line title, superscript footnote marker, date, and abstract are readable. The long provenance footnote and its blue links fit above the page number. Main text ends cleanly above the footnote rule; no overlap or clipping. | PASS |
| 2 | Definitions and Theorems A–D | Chow/Albanese subscripts, primary-torsion notation, the projective-bundle direct sum and arrow, and all four theorem labels render clearly. The new explicit Fermat equation, F_C^3, and Q-bar hypothesis are visible and intact. Each theorem statement remains readable across its ordinary line wraps. | PASS |
| 3 | End of introduction, proof overview, Section 3, and Lemma 3.1 | Section headings have accompanying text. Suslin-homology notation, Picard notation, Lemma 3.1, and its opening proof render correctly. The proof continues to page 4 at an ordinary sentence break without missing material or an isolated heading. | PASS |
| 4 | Lemma 3.1 proof and Section 4 / Proposition 4.1 | Bars over completed curves, refined-pullback notation, and the proof-ending square are legible. Section 4 and Proposition 4.1 fit comfortably. The numbered proof begins with sufficient text; the final sentence continues normally onto page 5. | PASS |
| 5 | Torsion-lifting proof, steps 1–3, displays D2–D3 | The exact sequence D2 and factorization D3 are fully visible with their right-hand tags. Superscripts, quotient notation, overbars, and arrow labels render correctly. The display at the foot of the page remains clear of the footer. | PASS |
| 6 | Torsion-lifting proof, steps 3–6, displays D4–D6 | The labelled maps, equivalence arrow in D5, and surjectivity arrow in D6 are legible and aligned. No collision occurs between formulas and equation tags. The final proof-ending square remains inside the text area. | PASS |
| 7 | Section 5 / proof of Theorem A and start of Section 6 | The alteration correspondence display, primary-prime conditions, and Bloch-map display are intact. Both section headings have sufficient following text. Theorem B starts at the foot with a normal continuation on page 8. | PASS |
| 8 | Proof of Theorem B, Example 6.1, and Section 7 | Finite-field overbars, Tate-module notation, the cohomological-action display, and the elliptic equation in Example 6.1 are clear. Theorem B ends visibly before the example. Section 7 begins without an orphaned heading. | PASS |
| 9 | Section 8 projective-bundle proof and Section 9 / Lemma 9.1 | The nested parentheses and summation indices in the coefficient-extraction formula fit without collision. The long Section 9 heading stays within the text width. Lemma 9.1 and its opening explanation are complete and legible. | PASS |
| 10 | Main spread-and-compactification portion of Lemma 9.1 | The finite relation, local-system map, Albanese-valued sum, and final homomorphism identity all fit inside the margins. Calligraphic families, bars, double subscripts, and primary-torsion superscripts are readable. The bottom sentence continues normally onto page 11. | PASS |
| 11 | End of Lemma 9.1, source-credit paragraph, Lemma 9.2, and main C construction | The completion of the torsion argument and its proof-ending square are clear. The Schoen / Colliot-Thélène–Schreieder credit paragraph renders correctly. Lemma 9.2, its long labelled kernel map, the nonzero tensor, the nonzero exterior product, and the bottom family formula have no clipping or collisions. | PASS |
| 12 | Completion of C, explicit Fermat alternative, and Proposition 10.1 | The entire-class vanishing and dimension-range paragraph are legible. The bold explicit-choice heading, Fermat equation, Q-bar notation, prime 7, and cited scope paragraph are intact. Proposition 10.1 and both split-injection formulas fit; its proof begins cleanly. | PASS |
| 13 | Proposition 10.1 proof, Theorem D proof, and start of Section 11 | The exceptional-correspondence formula visibly includes the minus sign in L_R, and the surrounding pullback/pushforward stars remain distinct. Theorem D has its own proof-ending square. The long Section 11 heading and Proposition 11.1 fit without overflow. | PASS |
| 14 | Proposition 11.1 proof and Theorem 11.2 | Dense inline Picard and cohomology formulas retain legible superscripts/subscripts. The calligraphic sheaf notation and both identifications in Theorem 11.2 are clear. Paragraph and theorem boundaries remain distinguishable; no clipped text. | PASS |
| 15 | Theorem 11.2 proof and Section 12 / Proposition 12.1 | The calligraphic kernel K_T is visibly distinct from ordinary K notation. The long Section 12 heading fits within the margins. The rectangle expression, finite-field overbars, and proposition statement are intact; the proof continues normally onto page 16. | PASS |
| 16 | Rectangle proof and Section 13 / Walker-isogeny setup | The graph-correspondence display has complete arrow subscripts and correct spacing. The Walker-factorization display and definition of D^i render clearly. The long Section 13 heading remains inside the text width; no overlap or clipping. | PASS |
| 17 | Theorem 13.1 and start of fixed-target subsection | The theorem, blow-up direct-sum formula, degree-transfer formulas, and proof-ending square are legible. The subsection heading 13.1 has its defining paragraph directly below. Accents, superscripts, and summation indices show no visible defects. | PASS |
| 18 | Proposition 13.2 and dense fixed-target proof | All equivalences in the proposition are visible. Dense inline kernel, quotient, product, and generic-point notation stays within the margins and remains readable. The page ends in an ordinary proof continuation; no heading or display is stranded. | PASS |
| 19 | End of Proposition 13.2, support Proposition 13.3, and Proposition 13.4 | The support statement and its superscripted Jacobian isomorphisms render correctly. Proof endings are visible. Proposition 13.4 and several lines of its explanation remain together before the continuation on page 20. | PASS |
| 20 | Explicit order-two example and Corollary 13.5 | The parity congruence, Legendre equation, tensor notation, and Deligne/cohomology expressions are intact. The proof-ending square is placed correctly. Corollary 13.5 is fully visible at the foot of the page without clipping. | PASS |
| 21 | Degree-obstruction proof, Scope of the examples, and Method and records | The Hodge-class quotient and its accompanying definition fit cleanly. The Scope heading and construction-range inequalities are legible. The method/provenance paragraph continues normally to page 22; the page number remains unobstructed. | PASS |
| 22 | End of Method and records; references 1–16 | The continuing provenance links and References heading are clear. New references 1–6, including accented author names and exact source locators, render legibly. Long URLs wrap inside the text area, including references 1, 12, and 16; no entry or link is clipped. | PASS |
| 23 | References 17–29 | The remaining bibliography is complete in the image. Épijournal and other accents, section symbols, DOI strings, and wrapped URLs render clearly. The final reference and final page number have ample clear margin; no missing terminal text or clipping. | PASS |

## Final gate decision

**PASS — 23/23 actual page views; zero visual defects identified.** The exact accepted source and the identified final PDF are cleared by this visual inspection. The complete-source mathematical acceptance remains the separate frozen source-review decision described above. No correction or additional discretionary visual pass is requested.

Machine-readable page observations and individual raster hashes: `record/CD_SECOND_INDEPENDENT_FINAL_VISUAL_ROWS.json`. Exact report/row hashes and freeze metadata: `record/CD_SECOND_INDEPENDENT_FINAL_VISUAL_FREEZE.json`.
