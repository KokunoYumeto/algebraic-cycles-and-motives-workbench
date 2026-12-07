# Paper 01: visual inspection of merged PDF pages 19–36

## Review identity and exact artifact

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode. The inherited effort setting is not exposed and is not asserted. Date: 6 December 2026.

The inspected file was:

audit_work/drafts/01_2612.00004v4/AUDIT_WAITING_PAPERS_20261206_2612.00004v4.pdf

**PDF SHA-256:** 2d6df8ddb117b79567bd94106b96e6b5098c99ce3466f19a29bfaa92e3b85dbe

The corresponding TeX checkpoint was:

audit_work/drafts/01_2612.00004v4/AUDIT_WAITING_PAPERS_20261206_2612.00004v4.tex

**TeX SHA-256:** 86e60154cc5a9d3ab49e3e6883281d58ac11d8795587e48b9ce196b03f1ec190

Both hashes were checked at the start and again after the inspections and were unchanged. The PDF has 54 pages, A4 page size, no encryption, and no form fields. This record covers only physical PDF pages 19–36, whose printed page numbers are also 19–36.

## Method and overall result

I read the PDF skill and rendered the 18 requested pages individually with Poppler at 115 dpi:

    pdftoppm -f 19 -l 36 -r 115 -png INPUT.pdf tmp/pdfs/p01_middle/page

Each rendered page was opened and visually inspected at readable size. This was an image review, not merely a text-extraction or compilation-log check. The images are temporary files outside audit_work.

**Result: all 18 assigned pages passed this visual inspection.** No clipped body text, overlapping mathematical material, equation-number collision, missing mathematical glyph, unexplained black box, unresolved citation/reference placeholder, unreadable diagram, or missing printed page number was observed. The text is dense but consistently typeset and readable.

Several proofs and displayed equations continue normally across page boundaries. The long Section 10 title breaks “comparison” across two lines on page 27; the break is readable and does not create an overflow or an orphaned heading. No source edit is requested on visual grounds.

## Individual page record

| PDF / printed page | Content visually inspected | Assessment |
|---|---|---|
| 19 | Finite-flat trace-correspondence proof; characteristic-two boundary-divisor remark; Section 7.2; Lemmas 7.5 and 7.6 and the arithmetic-cover proof idea. | Pass. Formula subscripts, graph notation, divisor multiplicities, and section heading are legible. No collision or clipping. |
| 20 | Arithmetic fundamental-group sequence and cover proof; additive-torsor injection, Lemma 7.7; opening of Lemma 7.8. | Pass. Long exact sequence and coherent-cohomology maps fit. The proof-idea paragraph at the foot is readable and its continuation is orderly. |
| 21 | Product cover, wreath-product action, relative invariant-algebra quotient, stabilizer argument, and local blowup charts. | Pass. Equation (19), semidirect-product notation, and the two affine-chart expressions are intact. The proof continues normally onto page 22. |
| 22 | Blowup coherent cohomology and invariant groups; fixed involutions; Lemma 7.9 and equations (20)–(24); start of ampleness proof. | Pass. Mathematical superscripts and integral expressions remain readable; equation numbers do not overlap content. |
| 23 | Pairing expansion and exceptional contribution; Section 7.4 and Lemma 7.10; first ample-cut proof. | Pass. The factor one-half, exceptional self-intersection term, and the two-cut class are clear. Bottom display continues in the usual proof flow. |
| 24 | Second ample cut and numerical cross-reference; Section 7.5; incidence maps, Chow-group operations, and adjoint pairing. | Pass. Equation (26) and the horizontal sequence of cycle operations fit within the text block. No obscured arrows or cut-off formula. |
| 25 | Operator identity (27), descent of Tate, second proof of Theorem A, Section 8, and beginning of the Fermat quotient example. | Pass. Section transitions are clear; displayed Fermat equation and diagonal action are fully visible. |
| 26 | Completion and scope qualification of the strictness example; Section 9; finite-coefficient and localization lemma and beginning of proof. | Pass. Numbered lemma conditions and torsion notation are consistent and legible. No excessive heading gap or overflow. |
| 27 | Completion of localization proof; section-normalization lemma; relative-curve-with-section lemma; Section 10 heading and opening prose. | Pass. Spectral-sequence indices and exact sequences are readable. The long Section 10 title breaks across two lines without clipping. |
| 28 | Section-lattice lemma and proof; opening of the smooth-base Kummer-splitting lemma. | Pass. Dense text remains aligned, and completion/torsion subscripts are distinguishable. |
| 29 | Multiplication-eigenspace argument; Kummer compatibility; beginning of Theorem C proof; restriction square. | Pass. The small commutative diagram at the foot has clear arrows, spacing, and labels. No text/diagram overlap. |
| 30 | Restriction retraction, nilpotent reduction, arithmetic comparison, equation (28), and start of Corollary 10.3. | Pass. Long cohomology displays and the corollary heading fit, with the printed page number separate from the body. |
| 31 | Completion of constant-case corollary; Section 11; relative Brauer comparison statement and opening proof. | Pass. The list of equivalent conditions and relative Picard exact sequence are readable and do not collide. |
| 32 | Relative Picard and Brauer sequences; equations (29)–(31); relative Abel map and normalized lift. | Pass. The extended map identity (31) fits the page. Arrows, twists, and labels are intact. |
| 33 | Integral comparison, finite errors, equations (32)–(35), rational Leray interpretation, and opening Remark 11.2. | Pass. Multirow displays align properly; the final display near the foot remains clear and above the footer. |
| 34 | Completion of finite-errors remark; blowup-closure example; transgression remark; Section 12 and first unit-cup lemma. | Pass. The long group-cohomology display fits within the margins, and heading hierarchy is consistent. |
| 35 | Unit-lattice valuation argument; prime-uniform quotient lemma; start of proof and geometric finiteness equation (36). | Pass. Matrix notation, invariant superscripts, source citations, and the equation number are distinct and legible. |
| 36 | Geometric-to-arithmetic Brauer comparison; alteration and trace identity (37); norm compatibility; continuation at the foot. | Pass. Long cup/norm formulas do not overflow. The continuation to the next page is normal, with no missing text suggested visually. |

## Scope and limitations

This visual inspection does not certify mathematical correctness of the Brauer and torsor arguments appearing after the surface section. Those pages were inspected for rendering as assigned. The separate manuscript-led mathematical review of the entire Hilbert-square second proof, including strictness, is recorded in p01_hilbert_second_review.md.

These findings apply to the exact PDF hash above. A later build with changed text or pagination requires inspection of the affected pages. No source file was edited, and no external source scan is included in this record or in audit_work.
