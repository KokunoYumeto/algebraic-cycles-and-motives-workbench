# Paper 01 — Complete page-by-page PDF visual inspection

**Checker/model:** GPT-6 Astra Pro; inherited reasoning effort not exposed.  
**Date:** 2026-12-06 UTC.  
**Check type:** Actual visual inspection of a separately rendered image of every PDF page.  
**Verdict:** All 15 pages are visually acceptable for posting. No blocking visual defect was found. No manuscript or PDF was edited.

## 1. Exact inspected artifact

PDF:

    /workspace/scratch/8c71f5d0f6c2/audit_rebuilt/deliverables/WAITING/papers/01_kerr_yang_cyclotomic/posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_01.pdf

SHA-256:

    b3056970351db07c0825d705b0fe3aaa56afa5f888df90f5a29e52bb51bb73e7

The hash was calculated before rendering and rechecked after all page images had been viewed, at 23:39:53 UTC. It was unchanged. This report applies to those exact bytes.

Observed PDF metadata: 15 pages; A4 page size 595.276 × 841.89 points; zero page rotation; 411665 bytes; PDF version 1.7; pdfTeX-1.40.26 producer.

## 2. Actual visual method

The PDF skill's rendering-and-viewing workflow was used. Poppler rendered every page separately at 150 DPI:

    pdftoppm -png -r 150 /workspace/scratch/8c71f5d0f6c2/audit_rebuilt/deliverables/WAITING/papers/01_kerr_yang_cyclotomic/posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_01.pdf /tmp/paper01_visual_rebuilt_8tejtrnh/page

This produced 15 individual PNGs, page-01.png through page-15.png, under:

    /tmp/paper01_visual_rebuilt_8tejtrnh

Every one of those images was opened with the image-viewing tool and visually examined. The viewing batches were pages 1–3, 4–6, 7–9, 10–12, and 13–15; each page appeared as its own full-page image, rather than as an unreadably small contact-sheet tile.

The inspection covered displayed and inline mathematics, fraction bars, products and sums with limits, superscripts and subscripts, integral signs, page-edge clearance, the title footnote, paragraph wrapping, section/theorem/proof breaks, special and accented glyphs, bibliography wrapping, page numbering, white space, and unintended overlaps or blank pages.

Compiler diagnostics were not used to infer visual success. This is a visual-layout check of the actual rendered PDF; mathematical validation remains documented in the separate proof and referee reports.

## 3. Page-by-page findings

| Page | Material visibly inspected | Assessment |
|---|---|---|
| **1** | Single-line title and footnote marker; date; abstract; §1 heading and opening prose; beginning of Theorem A; four-line title footnote and its separator; footer. | **Pass.** The title fits within the page. Abstract and body have distinct, consistent widths and spacing. The footnote is legible, with a clear rule and separation from both body and page number. Theorem A begins with two lines near the bottom and continues on page 2; this is a readable continuation, not a clipped or detached heading. |
| **2** | Continuation of Theorem A; long surviving-prime tuple and product constraint; Theorem B's lattice and denominator displays; Theorem C's transfer denominator; closing tower statement. | **Pass.** Large parentheses, products, nested gcd arguments, powers, and infinity symbols render clearly. The wide denominator displays remain inside the text area. There is no collision between adjacent formula rows or prose. The final theorem lines and page number are visibly separate. |
| **3** | Prior-calculations paragraph; accented author names; references to the new arithmetic corollaries; §2 proof overview; §3 heading and opening convention paragraph. | **Pass.** Dense prose wraps evenly without overprinting. Accented and special alphabetic glyphs are readable. The section headings have suitable space and are followed by substantive text. The convention sentence continues normally onto page 4; no content is cut off. |
| **4** | Differential display; parameter notation; leading graph; first correction; ordinary and special second-correction tuples; central fractions; Lemma 3.1 and its proof. | **Pass.** Every tuple is legible in the available width. Fraction numerators and denominators have adequate separation, including the negative exponent in the special-term explanation. Parentheses, indexed products, and the final proof square are intact. No formula touches the page edge or another line. |
| **5** | Definition of the surviving prime with closure bar; Lemma 3.2; proof outline; full closure/nondegeneracy/multiplicity proof; Lemma 3.3 and its outline. | **Pass.** The closure bar and intersection-with-cube notation are distinct and correctly positioned. The lengthy proof is readable, with mathematical symbols at consistent baselines. Lemma 3.3's heading is followed by its statement and outline; its actual proof begins on page 6, without an isolated heading. |
| **6** | Source-admissibility proof; the displayed three possible face types; pole-multiplicity discussion; ordinary second-correction fraction; special product description; Theorem A proof outline and ordered-tail identity. | **Pass.** The face list and rational-function displays have clear spacing. The main tail identity fits on one line. The proof-ending square and subsequent heading do not collide. The theorem proof continues naturally onto page 7. |
| **7** | Conclusion of the ordered noncancellation proof; §4 heading; ordinary motivic notation; finite-field cohomology display; Lemma 4.1 and beginning of its proof. | **Pass.** The section transition is clear. Negative cohomological superscripts, twists, quotient notation, and cross-references are legible. The finite-field display stays within the margins. The page ends with a complete paragraph of the integral-comparison proof. |
| **8** | Completion of Lemma 4.1; Proposition 4.2; regulator normalization; special-value formula; functional equation; beginning of Theorem B's proof and lattice-coordinate display. | **Pass.** Tate powers, absolute-value bars, derivatives, the sine/Gamma expression, and the final two-coordinate display all render cleanly. The outlined and actual proof blocks remain visually distinct. No superscript, denominator, or end-of-proof square overlaps adjacent text. |
| **9** | Completion of Theorem B; Corollary 4.3; its two displayed conclusions; arithmetic source matching; \(K_{4k}(\mathbf Z)=0\) display; bottom coefficient-sequence injection. | **Pass.** The corollary formula's long gcd denominator is readable. The prime bounds and twists are not compressed into neighboring text. The final injection display remains above the footer with its subscripts intact; it is not clipped. Its surrounding proof continues onto page 10. |
| **10** | End of Corollary 4.3; Corollary 4.4; residual denominator definitions; verified-prime criterion; conductor-two formula; §5 heading, weight-four tuple, and numerical point. | **Pass.** The three denominator displays have consistent fraction spacing, and their superscript-zero notation is clear. The long corollary text wraps without overflow. The §5 heading retains an introductory paragraph and display beneath it. The weight-four tuple and numerical example fit comfortably. |
| **11** | Distinction between the two weight-four constructions; Proposition 5.1; transformed coordinates; the two rational functions and their derivatives; Corollary 5.2 and the start of its proof. | **Pass.** Both derivative displays fit side by side, with clear numerator/denominator alignment and no collisions. All tuple entries and powers remain legible. The final proof sentence continues onto page 12 after the word “by”; its continuation is present and readable. This is an ordinary paragraph break, not missing text. |
| **12** | Completion of Corollary 5.2; weight-three double-integral normalization; correction tuple and cut discussion; Proposition 5.3; parity projection and character-sum formula. | **Pass.** The double integral, differential fractions, congruence modulus, and long correction tuple are clearly rendered. The character formula near the bottom stays within the margins, including its product limits and conjugation bar. The final explanatory paragraph continues normally on page 13. |
| **13** | Completion of the character argument; translate identity; §6 heading; Theorem C proof; root-of-unity distribution relation and Möbius divisor sum. | **Pass.** The summation and product limits are legible, including repeated nested sums. The two main trace displays have adequate vertical separation from the prose. The new section has a clear opening and proof outline. Footer clearance is consistent with the earlier pages. |
| **14** | End of the conductor-two tower argument; \(N=4,m=5\) example; §7; method-and-records paragraphs; beginning of the references, entries [1]–[3]. | **Pass.** The numerical example's fractions and exponents are clear. The method paragraph and monospaced program name wrap normally. The references heading is followed by three complete entries; no entry is stranded or cut at the page break. Links are visibly distinguished without obscuring text. |
| **15** | Reference entries [4]–[15], including the Kerr–Yang page range, accented names, recent-source URLs, Weibel URL, and final DOI; final page number. | **Pass.** Hanging indents and numbering are consistent. Long URLs wrap inside the text area; the Weibel address breaks after “https:” and continues with “//”, with no text lost. Accented names and mathematical symbols in titles are legible. The space after the last reference is normal end-of-document white space; the page is not blank or partially lost. |

## 4. Cross-page checks and disposition

All 15 page numbers were visible and sequential. Every page contained expected material. No unintended blank page, missing-font box, replacement glyph, black rendering block, clipped line, overlapping object, or protruding display was observed.

The following ordinary page continuations were explicitly checked rather than inferred: Theorem A from pages 1 to 2; the cubical-convention sentence from pages 3 to 4; Lemma 3.3's proof beginning on page 6 after its statement and outline on page 5; Theorem A's proof from pages 6 to 7; the arithmetic proof from pages 9 to 10; Corollary 5.2's proof from pages 11 to 12; and the character argument from pages 12 to 13. None caused missing or unreadable content.

The title footnote is confined to page 1 and remains clear of the body and footer. Formula-heavy pages 2, 4, 6, 8–13 were all inspected directly. Bibliographic entries continue cleanly from page 14 to page 15, with the transition occurring between complete entries [3] and [4].

**Action required:** None for visual layout. The inspected PDF may proceed to posting with this exact hash. A later PDF with different bytes would require a new or explicitly scoped follow-up inspection; this report does not transfer automatically to a changed artifact.
