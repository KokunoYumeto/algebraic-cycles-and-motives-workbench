# Paper 01 — Complete page-by-page PDF visual inspection

**Checker/model:** GPT-6 Astra Pro; inherited reasoning effort not exposed.  
**Date:** 2026-12-06 UTC.  
**Check type:** Fresh visual inspection of every changed page, plus exact pixel equality for every unchanged page against the previously viewed full-page images.  
**Verdict:** All 15 pages are visually acceptable for posting. No blocking visual defect was found. No manuscript or PDF was edited.

## 1. Exact inspected artifact

PDF:

    /workspace/scratch/8c71f5d0f6c2/audit_rebuilt/deliverables/WAITING/papers/01_kerr_yang_cyclotomic/posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_01.pdf

SHA-256:

    037697ecf2e351558f47444f52f728cbf62aae42fcb7b3a590601970c3cbefdc

Current source SHA-256, independently calculated from the adjacent posting-ready TeX file:

    f16ab6823adebcbceb98ce239181213151fba0a34cb13f9a169b2c04ced70b38

The current PDF hash was calculated before rendering and checked again after the changed-page inspection. This report applies to those exact current bytes.

Observed PDF metadata: 15 pages; A4 page size 595.276 × 841.89 points; zero page rotation; 411652 bytes; PDF version 1.7; pdfTeX-1.40.26 producer.

The earlier complete visual report is preserved byte for byte as VISUAL_CHECK_previous_b3056970.md, with SHA-256

    29f8398b016e7ae3c9c472394dbdaa8c30d309829102def02be4a009e1f20449

That earlier report applies to PDF SHA-256 b3056970351db07c0825d705b0fe3aaa56afa5f888df90f5a29e52bb51bb73e7. Its historical evidence is not silently relabelled as a direct viewing of the revised pages.

## 2. Actual visual method

The PDF skill's rendering-and-viewing workflow was used. Poppler rendered every page separately at 150 DPI:

    pdftoppm -png -r 150 /workspace/scratch/8c71f5d0f6c2/audit_rebuilt/deliverables/WAITING/papers/01_kerr_yang_cyclotomic/posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_01.pdf /tmp/paper01_visual_final_kq3_wl5z/page

This produced 15 individual PNGs, page-01.png through page-15.png, under:

    /tmp/paper01_visual_final_kq3_wl5z

Every page of the prior PDF had already been opened as a separate full-page image and visually examined, in batches 1–3, 4–6, 7–9, 10–12, and 13–15. Those prior images remain under /tmp/paper01_visual_rebuilt_8tejtrnh.

For the current PDF, each newly rendered image was compared against its corresponding prior image using exact equality of decoded RGB pixels at equal dimensions, 1241 × 1754 pixels. Pillow ImageChops.difference was used; raw RGB SHA-256 values, changed-pixel counts, and difference bounds are preserved in VISUAL_PIXEL_COMPARISON.json.

Only pages **1 and 2** changed. Both current images were then actually opened with the image-viewing tool and visually inspected in full. Pages **3–15** are exactly pixel-identical to their individually viewed predecessors; they were not falsely counted as freshly opened current images.

| Current page coverage | Result |
|---|---|
| Page 1 | Changed; 265213 RGB pixels differ; bounding rectangle [153, 538, 1089, 1583]; current full-page image actually viewed. |
| Page 2 | Changed; 297221 RGB pixels differ; bounding rectangle [152, 156, 1088, 1483]; current full-page image actually viewed. |
| Pages 3–15 | Zero changed pixels on every page; exact pixel equality to the previously viewed corresponding page. |

The inspection covered displayed and inline mathematics, fraction bars, products and sums with limits, superscripts and subscripts, integral signs, page-edge clearance, the title footnote, paragraph wrapping, section/theorem/proof breaks, special and accented glyphs, bibliography wrapping, page numbering, white space, and unintended overlaps or blank pages.

Compiler diagnostics were not used to infer visual success. This is a visual-layout check of the actual rendered PDF; mathematical validation remains documented in the separate proof and referee reports.

## 3. Page-by-page findings

| Page | Material visibly inspected | Assessment |
|---|---|---|
| **1** | Single-line title and footnote marker; date; revised abstract explicitly crediting Kerr and Li; §1 heading and opening prose; four-line title footnote and its separator; footer. | **Pass — current page freshly viewed.** The expanded abstract wraps cleanly, including the ordinary “Ex-tending” line break. Its last line stays clear of §1. The body finishes before the footnote with adequate separation. The title, footnote, and page number are intact. Theorem A has moved entirely onto page 2, removing the former page-1 theorem opening. |
| **2** | Entire Theorem A beginning at the top; long surviving-prime tuple and product constraint; Theorem B's lattice and denominator displays; Theorem C's transfer denominator; closing tower statement. | **Pass — current page freshly viewed.** All three main theorem statements fit legibly on the page. Theorem A's heading and opening are together. Large parentheses, products, gcd arguments, powers, and infinity symbols remain clear. Wide displays are inside the margins, with no row/prose collisions. The final theorem lines remain separate from the page number. |
| **3** | Prior-calculations paragraph; accented author names; references to the new arithmetic corollaries; §2 proof overview; §3 heading and opening convention paragraph. | **Pass — pixel-identical to the previously viewed page.** Dense prose wraps evenly without overprinting. Accented and special alphabetic glyphs are readable. The section headings have suitable space and are followed by substantive text. The convention sentence continues normally onto page 4; no content is cut off. |
| **4** | Differential display; parameter notation; leading graph; first correction; ordinary and special second-correction tuples; central fractions; Lemma 3.1 and its proof. | **Pass — pixel-identical to the previously viewed page.** Every tuple is legible in the available width. Fraction numerators and denominators have adequate separation, including the negative exponent in the special-term explanation. Parentheses, indexed products, and the final proof square are intact. No formula touches the page edge or another line. |
| **5** | Definition of the surviving prime with closure bar; Lemma 3.2; proof outline; full closure/nondegeneracy/multiplicity proof; Lemma 3.3 and its outline. | **Pass — pixel-identical to the previously viewed page.** The closure bar and intersection-with-cube notation are distinct and correctly positioned. The lengthy proof is readable, with mathematical symbols at consistent baselines. Lemma 3.3's heading is followed by its statement and outline; its actual proof begins on page 6, without an isolated heading. |
| **6** | Source-admissibility proof; the displayed three possible face types; pole-multiplicity discussion; ordinary second-correction fraction; special product description; Theorem A proof outline and ordered-tail identity. | **Pass — pixel-identical to the previously viewed page.** The face list and rational-function displays have clear spacing. The main tail identity fits on one line. The proof-ending square and subsequent heading do not collide. The theorem proof continues naturally onto page 7. |
| **7** | Conclusion of the ordered noncancellation proof; §4 heading; ordinary motivic notation; finite-field cohomology display; Lemma 4.1 and beginning of its proof. | **Pass — pixel-identical to the previously viewed page.** The section transition is clear. Negative cohomological superscripts, twists, quotient notation, and cross-references are legible. The finite-field display stays within the margins. The page ends with a complete paragraph of the integral-comparison proof. |
| **8** | Completion of Lemma 4.1; Proposition 4.2; regulator normalization; special-value formula; functional equation; beginning of Theorem B's proof and lattice-coordinate display. | **Pass — pixel-identical to the previously viewed page.** Tate powers, absolute-value bars, derivatives, the sine/Gamma expression, and the final two-coordinate display all render cleanly. The outlined and actual proof blocks remain visually distinct. No superscript, denominator, or end-of-proof square overlaps adjacent text. |
| **9** | Completion of Theorem B; Corollary 4.3; its two displayed conclusions; arithmetic source matching; \(K_{4k}(\mathbf Z)=0\) display; bottom coefficient-sequence injection. | **Pass — pixel-identical to the previously viewed page.** The corollary formula's long gcd denominator is readable. The prime bounds and twists are not compressed into neighboring text. The final injection display remains above the footer with its subscripts intact; it is not clipped. Its surrounding proof continues onto page 10. |
| **10** | End of Corollary 4.3; Corollary 4.4; residual denominator definitions; verified-prime criterion; conductor-two formula; §5 heading, weight-four tuple, and numerical point. | **Pass — pixel-identical to the previously viewed page.** The three denominator displays have consistent fraction spacing, and their superscript-zero notation is clear. The long corollary text wraps without overflow. The §5 heading retains an introductory paragraph and display beneath it. The weight-four tuple and numerical example fit comfortably. |
| **11** | Distinction between the two weight-four constructions; Proposition 5.1; transformed coordinates; the two rational functions and their derivatives; Corollary 5.2 and the start of its proof. | **Pass — pixel-identical to the previously viewed page.** Both derivative displays fit side by side, with clear numerator/denominator alignment and no collisions. All tuple entries and powers remain legible. The final proof sentence continues onto page 12 after the word “by”; its continuation is present and readable. This is an ordinary paragraph break, not missing text. |
| **12** | Completion of Corollary 5.2; weight-three double-integral normalization; correction tuple and cut discussion; Proposition 5.3; parity projection and character-sum formula. | **Pass — pixel-identical to the previously viewed page.** The double integral, differential fractions, congruence modulus, and long correction tuple are clearly rendered. The character formula near the bottom stays within the margins, including its product limits and conjugation bar. The final explanatory paragraph continues normally on page 13. |
| **13** | Completion of the character argument; translate identity; §6 heading; Theorem C proof; root-of-unity distribution relation and Möbius divisor sum. | **Pass — pixel-identical to the previously viewed page.** The summation and product limits are legible, including repeated nested sums. The two main trace displays have adequate vertical separation from the prose. The new section has a clear opening and proof outline. Footer clearance is consistent with the earlier pages. |
| **14** | End of the conductor-two tower argument; \(N=4,m=5\) example; §7; method-and-records paragraphs; beginning of the references, entries [1]–[3]. | **Pass — pixel-identical to the previously viewed page.** The numerical example's fractions and exponents are clear. The method paragraph and monospaced program name wrap normally. The references heading is followed by three complete entries; no entry is stranded or cut at the page break. Links are visibly distinguished without obscuring text. |
| **15** | Reference entries [4]–[15], including the Kerr–Yang page range, accented names, recent-source URLs, Weibel URL, and final DOI; final page number. | **Pass — pixel-identical to the previously viewed page.** Hanging indents and numbering are consistent. Long URLs wrap inside the text area; the Weibel address breaks after “https:” and continues with “//”, with no text lost. Accented names and mathematical symbols in titles are legible. The space after the last reference is normal end-of-document white space; the page is not blank or partially lost. |

## 4. Cross-page checks and disposition

All 15 page numbers were visible and sequential. Every page contained expected material. No unintended blank page, missing-font box, replacement glyph, black rendering block, clipped line, overlapping object, or protruding display was observed.

Theorem A now starts wholly at the top of page 2, as confirmed by freshly viewing both changed pages. The remaining ordinary page continuations were checked in the prior visual inspection, and their current pages are pixel-identical: the cubical-convention sentence from pages 3 to 4; Lemma 3.3's proof beginning on page 6 after its statement and outline on page 5; Theorem A's proof from pages 6 to 7; the arithmetic proof from pages 9 to 10; Corollary 5.2's proof from pages 11 to 12; and the character argument from pages 12 to 13. None causes missing or unreadable content.

The title footnote is confined to page 1 and remains clear of the body and footer, as freshly viewed. Formula-heavy page 2 was freshly inspected; pages 4, 6, and 8–13 retain their directly inspected pixel-identical renderings. Bibliographic entries continue cleanly from page 14 to page 15, with the transition occurring between complete entries [3] and [4]; both current reference pages are pixel-identical to those previously viewed.

**Action required:** None for visual layout. The inspected PDF may proceed to posting with this exact hash. A later PDF with different bytes would require a new or explicitly scoped follow-up inspection; this report does not transfer automatically to a changed artifact.
