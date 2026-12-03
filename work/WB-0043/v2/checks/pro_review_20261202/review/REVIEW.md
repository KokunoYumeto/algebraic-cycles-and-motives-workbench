# Review — E_IIIA_01_PERIODS_v2

Model: GPT-6 Astra Pro (OpenAI); separate mode and effort setting not exposed by the runtime. 2 December 2026.

**Post the complete corrected text in next_version/.** The nine numbered statements and their nine proofs are retained verbatim. The mathematical correction makes a coordinate substitution unambiguous, restores its original scope caveat, and corrects the historical review account. The final13-page PDF builds without warnings and every page has been visually inspected.

## Decisions on the submitted changes

The named assurance that no statement or proof changes is true for the nine numbered statement blocks and nine proof environments. It is too broad if read as saying that no mathematical explanation changed: the actual diff rewrites the paragraph identifying E7 with Ellenberg's family. Every one of the four hunks has an explicit verdict and supporting reasoning.

For Ellenberg's source coordinates X,Y and u²=1/(1+i), the forward point map is x=u²X,y=u³Y. Equivalently, substitute X=x/u²,Y=y/u³ into the source equation. The new coefficients are2 and1/2+i. The submitted arrow was correct as equation substitution but ambiguous as a point map. The revision supplies distinct coordinates, rather than declaring a correct calculation false.

The special parameters A=1,B=−2 require no large-exponent Fermat-solution hypothesis. The nonsingular family and its explicit isogeny suffice. The original caveat is restored. Ellenberg's author preprint of22July2003 was opened at§4,equation4.7,p15 and the conjugate two-isogeny onp16. Its attribution of the antecedent to Darmon is accurate. A later Darmon author text corroborates that antecedent; no claim is made to have inspected the1995 typeset original.

The date3December is retained as a planned release, with1December preparation and the actual2December review distinguished. The original first-version scope of the30November checks and the exact documented1December AstraPro/unexposed-mode sentence are restored. The inserted historical Claude check has no supporting record identified in this review and is not recertified; its removal is not a claim that it never occurred.

## Connected proof review

The full source and all its proofs were read after exposure. The joint torsor calculation, normalized splitting, stabilizers, uniform constructible fibres and relative transcendence bounds are sound. The relative first-coordinate bound uses normality and constant orbit dimensions at the actual comparison point; it does not subtract two unrelated upper bounds. The other two relative bounds follow from the product description in splitter/inverse-composite coordinates. Genericity is used only for equality.

The rational elliptic example and E7 are correct. E7 has discriminant40+80i and j=(−56512+38144i)/25, with norm929714176/125. Its nonintegral norm excludes CM and its nonreal j excludes a real model. The printed rational map has degree two, and scaling the conjugate by u0²=−2 gives its target. The resulting motivated isomorphism implies v=0. Commensurable period lattices give a rational fractional-linear relation between τ and its conjugate; the existing Schneider import then yields exact bigrading transcendence degree one.

The proof correctly distinguishes isogeny to the conjugate from real descent. The former gives v=0; the stronger exact field equality K=k(α) is only asserted under the real-model hypothesis.

## Computations and reproducibility

The new189-line exact program verifies the normalization, general two-isogeny, its nontrivial involution, invariant scaling, both elliptic examples and the rank-two matrix calculation. A rational section in independent c,d,D coordinates verifies the image dimension three. Separate complete code reads and executions agree byte for byte.

The actual historical programs were found at work/WB-0043/v1 of the cited workbench, pinned to commit1d31cf37e338ce1e16b24c3575d3d8921f69b893. Both the36-line period_matrix_check.py and46-line check_arithmetic.py were fully inspected and executed separately by the computation instance and root. Both current outputs match the pinned historical outputs byte for byte. The companion includes all three programs, dependencies, fresh outputs, provenance and a relative runner that was independently read and executed from a relocated directory. Symbolic checks certify the displayed algebraic identities; they are not numerical-period genericity or formal motivic certificates.

## Sources, scope and catalogue overlap

This is a Pro-origin item. Every changed citation was opened at its operative locator. Eleven unchanged bibliography entries are explicitly carried without claiming a new full-source audit. The source ledger distinguishes retrieved papers, historical records, supplied records and unretrieved originals.

The period entry in BY_SUBJECT identifies this same13-page Hexagon2612.00002 predecessor and an84-page antecedent. The public predecessor and pinned intake records identify the same six-dimension theorem and real elliptic corollary. The84-page original itself was not retrieved and is not claimed read. These are the paper's own lineage, not additional theorems to duplicate. The supplied RH results remove no hypothesis from the present arguments and do not supply numerical period genericity for a fixed motive.

All current proof checks are labelled targeted checks, since the proofs were visible. No current independent pre-exposure re-proof or fresh formal checker run is claimed. The original title footnote, CC0 dedication, series and all URLs are preserved.

## Final artifacts

The complete TeX,13-page PDF, Hexagon version note, full diff against the supplied posting text and portable calculation companion are in next_version/. VERDICTS.tsv and VERDICT_PROOFS.md give the decisions and complete reasoning. Statement/proof/diff coverage tables and canonical check events identify the exact scope.

Final source SHA256: d90e6e96ef8a71c49f14b75adc715056a44a6a6c8098480f7c5165b055f0bdc0.

Final PDF SHA256: 9f9afe161441fd53a128bed58ae32c1a00b4ef7b3c99935eebde46db7ccfb4de.

post the text in `next_version/`
