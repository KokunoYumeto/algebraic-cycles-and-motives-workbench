# Paper 01: targeted review after the independent reconstruction

## Status, phase boundary, and reproducibility

**Reviewer metadata:** GPT-6 Astra (OpenAI), ChatGPT Pro mode. The inherited effort setting is not exposed and is not asserted. Review date: 6 December 2026.

**Result:** The requested SGA1 locators support their stated uses. The added proof outlines accurately describe the corresponding arguments in the inspected surface component. The numerical deduplication is valid, including its application in the Hilbert-square construction. The original SGA7 I scans directly verify both the historical reversed inclusion in Proposition IX.3.5(ii) and the precise Néron mapping-property and isogeny-invariance sources used by the first proof. No mathematical correction to the theorem or to the inspected first-proof construction was identified in this targeted phase.

This is a distinct, expressly authorized phase of the audit. Before viewing the edited surface manuscript, I saved and froze the independent reconstruction:

- File: p01_independent.md.
- SHA-256: 91397a27438d510b735f7aa67216e41a69e742f5c91c707dff3c608c1895d864.
- Its disclosure of search-result-snippet contamination remains operative: the target paper's abstract/bibliography snippets had exposed the names of two strategies, although neither its text nor its proof had been opened. It should not be described as a completely blind choice of strategy.

Only after that record was saved did the parent authorize reading the surface component and checking its citations and editorial changes. This targeted review inspected:

- File: p01_surface_edited.tex.
- SHA-256 at the reviewed checkpoint: a32fe27b3c955d82a587a88b2c4cebc1e2a85516f09e76e2cbd31be0986fa04b.

The independent record was not revised after manuscript inspection. This report is not a second independent reconstruction of the Hilbert-square argument, and it does not represent a line-by-line validation of every statement in that second proof. No later paper was inspected.

## 1. SGA1 source witness and citation ledger

The supplied source read directly is:

SGA1_EN/01_SGA1_EN_COMPLETE_PUBLISHED_SCOPE_READER.tex, SHA-256 e8db4d89cde7bf94bdcf30acc0297de1458c510843bcb29c18af643028972e9d, under the supplied latex_sources directory.

The following comparisons concern the actual numbered statements and their hypotheses, rather than a search-result summary.

| Locator | Statement checked in the supplied reader | Manuscript use and assessment |
|---|---|---|
| Exposé V, Corollary 1.5 | Under the finite-group quotient setup, finite type of the original scheme over the auxiliary base gives finiteness of the quotient map; further conclusions concern affineness, separatedness, and finite type over a locally Noetherian base. | Appropriate in the relative invariant-algebra quotient construction. The manuscript also constructs the finite algebra directly, so finiteness is not being inferred without the relevant finite-type hypotheses. |
| Exposé V, the Corollary 1.8 following Proposition 1.8 | An action by automorphisms over a base on a scheme affine over that base is admissible, and the quotient is the relative spectrum of the invariant algebra. | Exactly the statement needed for the relative quotient of the finite morphism to the Hilbert square. The manuscript correctly distinguishes this corollary from the preceding proposition, which also bears number 1.8. |
| Exposé V, Proposition 1.8 | Admissibility is characterized by invariant affine neighborhoods, equivalently affine neighborhoods containing each orbit. | The citation distinguishes this from the following relative-affine corollary. No numbering confusion remains. |
| Exposé IX, Theorem 6.1 | For a geometrically connected quasi-compact scheme over a field, the arithmetic fundamental-group sequence is exact, with geometric kernel and absolute-Galois quotient. The printed theorem also treats an Artinian base. | Applies to the smooth projective geometrically integral models and to the Hilbert square. Both uses have the required geometric connectedness. |
| **Exposé IX, Corollary 6.4** | A rational point, or more generally a point with radicial residue extension, splits the sequence of Theorem 6.1. The proof explicitly obtains the splitting by functoriality from the point. | This is the most precise additional locator for the first proof's rational-point splitting. Adding it beside Theorem 6.1 improves the citation. The mathematical argument already gives the splitting, so its previous omission was not a proof gap. |
| Exposé X, Theorem 1.3 | For a proper separable morphism with geometrically connected fibers over a connected locally Noetherian base, finite étale covers descending from the base are characterized by the existence of a section on a geometric fiber. Here “separable” is the SGA scheme-theoretic hypothesis; a smooth morphism satisfies it. | Applicable over the open set where the model is an abelian scheme. The manuscript does not apply the theorem to the possibly singular fibers of the complete model. |
| Exposé X, Corollary 1.4 | Under the preceding hypotheses, the sequence from the geometric fiber group to the total-space group to the base group is right exact. There is no asserted injectivity at the left. | The displayed sequence and the explicit sentence that no left injectivity is needed are accurate. |
| Exposé X, Corollary 3.3 | Removing a closed subset of codimension at least two from a regular locally Noetherian scheme preserves the category of finite étale covers and its fundamental group. | Correct purity input for birational invariance. No resolution of an arbitrary high-dimensional rational map is required. |
| Exposé X, Corollary 3.4 | Regular schemes proper over the same field that are birational have canonically isomorphic fundamental groups after a compatible generic geometric base point is chosen. | Applies after base change to the algebraic closure, since the finite étale cover and the rebuilt model are smooth proper and have the same generic function field. |
| Exposé XI, Proposition 1.1 | Projective space over an algebraically closed field is simply connected. | Supports both the rational base argument and the projective-space/padding uses. |
| Exposé XI, §2 preceding Theorem 2.1 | A pointed connected finite étale cover of an abelian variety over an algebraically closed field has a unique compatible abelian-variety structure. The discussion first treats principal commutative covers and then establishes commutativity of the fundamental group. | Correct source for the geometric pointed-cover theorem. The manuscript supplies the additional descent argument over the imperfect field k(t), rather than silently treating that field as algebraically closed. |
| Exposé XI, Theorem 2.1 | The fundamental group of an abelian variety over an algebraically closed field is its product of Tate modules; in particular it is abelian. | Exactly sufficient for the quotient argument. The surrounding §2 discussion is the closer source for the pointed-cover structure itself. |
| Exposé XI, Proposition 6.4 and Corollary 6.6 | The Kummer sequence identifies first cohomology of the roots-of-unity group with torsion in the Picard group when global units admit the necessary roots. The corollary applies to a reduced proper scheme over an algebraically closed field. | Correct for every integer prime to p. The manuscript has global functions equal to the algebraically closed ground field, and Picard identity component zero. |
| Exposé XI, Propositions 6.7 and 6.8 | The Artin–Schreier sequence and its low-degree cohomology sequence relate constant p-torsors to the Frobenius-fixed part of coherent first cohomology, with the global-functions term explicit. | Correct application because the Artin–Schreier map on the algebraically closed field is onto. |
| Exposé XI, Corollary 6.10 | When the Artin–Schreier map on global functions is onto, first étale cohomology with constant group of order p identifies with the Frobenius-fixed subgroup of coherent first cohomology. | Gives the asserted vanishing of the order-p character group. Abelianness, already proved separately, is essential when concluding that the entire pro-p part vanishes. |

### Pagination qualification

The supplied English reader retains original French page numbers in its margins. Around the quotient statements the margin markers are original pages 108–109. I verified the named propositions/corollaries and their text. I did **not** independently verify the edited manuscript's additional corrected-edition pagination “89–90.” Attempts to open the corresponding arXiv PDF did not return the document. The reliable citation is therefore the exposé and exact statement number; the unverified corrected-edition page numbers may simply be omitted. This uncertainty does not affect the mathematical source match.

## 2. The finite-group and same-field constructions

### 2.1. The manuscript's open-locus argument is valid

The first proof chooses a nonempty open subset U of the rational base over which the family is an abelian scheme. The SGA1 homotopy sequence is applied there, with the section splitting the map to the base fundamental group. Normality gives a surjection from the fundamental group of this open total space to that of the complete model. The section subgroup maps trivially in the latter because the section extends over the geometrically simply connected projective line.

Consequently the complete model's geometric fundamental group is a quotient of the geometric generic abelian-variety group. This argument uses no assertion that a singular fiber is reduced and no global smooth-proper homotopy sequence for the complete model.

My independent record instead proved this quotient statement by examining each connected finite étale cover of the complete model: the extended section trivializes its pullback to the geometric projective line and supplies a point on its connected generic fiber, forcing that fiber to be geometrically connected. The cover-theoretic proof and the manuscript's open-locus proof are different valid derivations of the same surjectivity statement. The difference is not a required repair.

### 2.2. Kummer plus Artin–Schreier uses the necessary abelianness

The manuscript correctly establishes abelianness before passing from first-cohomology information to finiteness of the full group. Coherent irregularity zero implies the identity component of the Picard scheme is trivial. Kummer characters are then bounded by the finite torsion subgroup of the Néron–Severi group. Artin–Schreier excludes a quotient of order p, and hence excludes a nontrivial abelian pro-p part. Finite characters separate points of an abelian profinite group. No unwarranted inference from irregularity zero to finiteness of an arbitrary nonabelian fundamental group occurs.

### 2.3. The generic cover is pointed over the original function field

The first arithmetic cover is selected using the splitting supplied by the rational section. The image is a closed subgroup of finite index, hence open. Its intersection with the geometric group is trivial and its arithmetic image is all of the absolute Galois group. The resulting cover is geometrically connected and geometrically simply connected over the original finite field.

The entire section lifts. The generic cover therefore has a point over k(t) above the original zero point. Properness and integrality make its global-functions algebra a field; evaluation at the point forces that field to be k(t). Geometric connectedness follows from coherent base change. The pointed-cover theorem can now be applied geometrically.

The added imperfect-field descent explanation is sound. Two candidate descended additions or inversions are lifts through a finite étale morphism. Their equalizer is open and closed, and on every geometric source fiber it contains the identity and the source is connected. Thus they agree, including after the potentially nonreduced tensor-product base change. Faithfully flat descent then gives the maps and their identities over k(t).

### 2.4. Rebuilding is needed and the outline says so

The manuscript does not assume coherent irregularity zero survives the finite étale cover. It uses the prime-to-p isogeny to identify invariant-differential bundles on the Néron models, applies Yuan's model theorem again to the identical covered generic abelian variety, and transfers simple connectedness by proper regular birational invariance.

The two isogeny composites are multiplication by the cover degree, a unit on the base. Their differentials therefore exhibit the required bundle isomorphism. The revised outline identifies this compatibility as the key reason the second application of Yuan's theorem works. That is accurate.

## 3. Original SGA7 I pages: directly inspected evidence

The parent asked for an additional check of the original printing of Exposé IX, Proposition 3.5. I retrieved the original scanned page images and inspected them visually. The statement below is based on those images, not merely on a translated transcription.

| Original page | Exact primary-scan URL | SHA-256 of inspected bytes | Checked content |
|---|---|---|---|
| 321 | https://wstein.org/sga/sga/7-1/7-1t_321.jpeg | 0809aa083ecf4ee5da0aba142d629030174386170deac0b9ec12378cd386aaa0 | §1.1, formulas (1.1.1), (1.1.2), and (1.1.3): the smooth-test-scheme functor, the Néron restriction bijection on morphisms, and the identification of the generic fiber. |
| 350 | https://wstein.org/sga/sga/7-1/7-1t_350.jpeg | 0246058db5f540b6e7eea4a32e2ca7e0a60f41132562a2340ce249979401b5ac | Proposition 3.5, conditions (i)–(iv), its proof, and the beginning of Remark 3.5.1. Condition (ii) visibly prints the reversed inclusion. |
| 351 | https://wstein.org/sga/sga/7-1/7-1t_351.jpeg | f8b701e5c04703c53966c9f6ae5b9b7555a5a709c44b9585181c01affd7f7848 | Continuation of Remark 3.5.1 explicitly gives inheritance by abelian subvarieties, quotients, and isogenous abelian varieties. |

The page-350 image obtained from https://library.slmath.org/nonmsri/sga/sga/7-1/7-1t_350.jpeg has the same SHA-256 as the William Stein archive image. This is corroboration of byte identity, not a second independent historical edition.

The scans are external temporary working material. No scan or copied source page is retained in audit_work or intended for a checkpoint/final ZIP; the present record contains only URLs, locators, hashes, and the mathematical comparison.

### 3.1. What the printing actually shows

On page 350, Proposition 3.5(ii) prints

\[
V\subset V^\perp.
\]

The lower proof ends with the opposite inclusion

\[
V^\perp\subset U^I=V.
\]

Thus the manuscript's historical assertion that the printed condition has the inclusion reversed is directly confirmed. The sentence immediately before the final inclusion also has damaged quotient notation: its intended argument concerns the quotient U/V. The manuscript's explicit linear-algebra argument provides the required correction independently of that sentence.

### 3.2. Mathematical check of the corrected argument

Work in the rational Tate module U with its nondegenerate inertia-invariant polarization pairing and put V=U^I. For any inertia operator T,

\[
(\ker(T-1))^\perp
=\operatorname{im}((T-1)^*)
=\operatorname{im}(T^{-1}-1)
=\operatorname{im}(T-1).
\]

Taking the annihilator of the intersection of fixed spaces gives

\[
V^\perp=\sum_{T\in I}\operatorname{im}(T-1).
\]

Finite dimensionality justifies the sum even if I is infinite. A two-step filtration with trivial inertia action on both subquotients supplies a subspace F with

\[
(T-1)U\subset F\subset V
\quad\text{for all }T\in I.
\]

Therefore V-perpendicular is contained in V, as required. Equivalently, all products (T-1)(S-1) vanish. The quotient U/V is inertia-trivial. Good reduction gives V=U and V-perpendicular zero, which immediately rules out the reversed inclusion for a positive-dimensional abelian variety.

The relevant implication for the manuscript is also explicitly stated in the original Remark 3.5.1: condition (iv) depends only on the rational representation, so isogeny preserves it. This supports semistable reduction of the covered generic abelian variety without needing to derive the implication from the erroneous printed version of condition (ii).

Formula (1.1.2) on page 321 gives the Néron extension property used for the two isogenies. Its use over the global smooth base curve is local on the base: apply the local mapping property and glue by uniqueness. The source citation is appropriate.

### 3.3. Access log

The full-PDF route at the SLMath archive did not open through web search. The Springer book and chapter metadata opened, but their public page offered only subscription access and a first-page preview. The exact chapter identifier is 10.1007/BFb0068694, and its printed pagination is 313–523; the volume identifier is 10.1007/BFb0068688. Original individual scan-page HTML could be opened. Direct requests for the JPEG images succeeded with HTTP 200, even when a web-open call for the same image failed. No access control was bypassed.

## 4. Numerical formulas and the deduplication

The numerical calculation is intrinsically about a smooth projective threefold W and a very ample class H, followed by a smooth divisor Y in the linear system of dH. It does not use a morphism to the projective line. Moving its expansion into a single location and referring to it from the Hilbert-square two-cut lemma is therefore logically valid.

Adjunction gives K_Y=(K_W+dH)|Y, so

\[
K_Y^2=d^3H^3+2d^2K_WH^2+dK_W^2H.
\]

The tangent-bundle identity yields

\[
c_2(Y)=d^3H^3+d^2K_WH^2+d\,c_2(W)H.
\]

Both have positive leading coefficient H-cubed. Their difference is

\[
K_Y^2-c_2(Y)
=d^2K_WH^2+d\bigl(K_W^2H-c_2(W)H\bigr).
\]

It follows directly that the ratio tends to one and that the second Chern number is eventually positive. The Hilbert-polynomial argument independently gives

\[
\chi(\mathcal O_Y)=\frac{H^3}{6}d^3+O(d^2).
\]

Together with geometric connectedness and vanishing coherent first cohomology, this gives p_g(Y)=χ(O_Y)-1 tending to infinity. Eventual very ampleness of the ambient canonical twist and adjunction give very ampleness of the canonical bundle on Y.

The new calibration is correct:

\[
W=\mathbf P^3,\quad K_W=-4H,\quad c_2(W)=6H^2
\]

gives \(K_Y^2=d(d-4)^2\) and \(c_2(Y)=d(d^2-4d+6)\). At \(d=5\) these are 5 and 55. The geometric genus is 4, and Noether's formula gives \(\chi=5\), consistently. This example tests the signs of both lower-order terms; it is not evidence that the ratio is close to one at degree five.

In the Hilbert-square route the first divisor is fixed, producing a fixed threefold V and fixed very ample restriction D. The degree of the second divisor then grows. The replacement of W,H by V,D in the common calculation is exact. There is no unjustified simultaneous-degree limit and no loss of any required numerical condition through the deduplication.

## 5. Proof-outline consistency and targeted second-proof checks

The introductory overview and the local proof-idea paragraphs correctly identify the dependencies actually used:

- finite abelian geometric group first, then Kummer/Artin–Schreier;
- rational-section splitting and a pointed generic cover in the first proof;
- rebuilding after the cover, rather than assuming coherent vanishing survives;
- simultaneous smoothness using a total-space density and a closed-fiber density whose sum exceeds one;
- fixed penultimate threefold for the numerical limit;
- a separate coherent-vanishing argument for the Hilbert-square universal cover;
- a correspondence composite that is a nonzero scalar identity plus a divisor-valued operator;
- cyclic fixed-point computations followed by the same high-degree-cut construction for strictness.

The second proof's procyclic arithmetic-cover lemma was checked directly. For a lift of the arithmetic generator, integer powers extend to the profinite completion because they do so in each finite quotient. The resulting homomorphism splits the quotient map by density, and its image is a closed subgroup of the required finite index. A rational point is not needed for this argument. Its proof outline describes exactly this construction.

The additive-torsor injection argument was also read. A class killed by pullback becomes a trivial additive torsor upstairs. Differences of translates of a chosen section are constants because the upstairs variety is proper integral over an algebraically closed field. They define an additive character of the acting group. A fixed geometric point kills the character on the corresponding group element; the generating hypothesis kills it everywhere. Invariant sections descend on affine quotient patches through invariant rings, so flatness of the quotient map is not needed. The outline accurately identifies this mechanism.

The quotient construction relevant to the Exposé V citation was read together with its geometric-orbit and fixed-involution discussion. In the stated finite-over-base setup, taking the relative spectrum of the invariant finite algebra gives the asserted quotient scheme. The fixed-involution argument explains why the additive-torsor lemma can still be used in characteristic two. These checks do not replace a complete independent reconstruction of the Hilbert-square geometry or incidence pairing.

The strictness outline agrees with the printed example. The chosen orders are prime to the characteristic and at least five. Every nontrivial power has four distinct eigenvalues, so its projective fixed points are coordinate points, all absent from the Fermat hypersurface. The example is correctly quantified after allowing a suitable finite extension of the prime field; this is separate from the main theorem's fixed-field preservation.

## 6. Limitations and recommendations

1. Add SGA1, Exposé IX, Corollary 6.4 beside Theorem 6.1 for the rational-point splitting. This is a citation refinement, not a mathematical change.
2. Omit the unverified corrected-edition page numbers for the Exposé V quotient statements unless another reviewer independently confirms them. The exact statement labels are verified.
3. Keep the explicit correction of SGA7 IX.3.5(ii); the original scan now establishes that it is historically accurate. The explicit two-step-filtration argument is mathematically correct and makes the use of the source unambiguous.
4. Preserve the independence qualification in p01_independent.md if this review is summarized in provenance. The statement-led derivation preceded manuscript reading, but strategy names had appeared in search snippets.
5. Do not treat this targeted reading as a full independent validation of the Hilbert-square proof or as validation of later papers. The separate final referee is responsible for that wider scope.

The all-fields consequence has the scope already established in the frozen independent report: the restricted surface criterion must hold over every finite field of the chosen characteristic before invoking Ambrosi's all-fields consequence. The inspected corollary has that quantifier, so the earlier quantifier concern is resolved.

## Bibliography and primary-source locators

Grothendieck, A., et al. (2003). *Revêtements étales et groupe fondamental (SGA 1)* (Documents Mathématiques, Vol. 3). Société Mathématique de France. Original edition: Lecture Notes in Mathematics, Vol. 224, Springer, 1971. This review used the supplied complete English reader, with exact exposé and theorem/corollary locators recorded above. The additional corrected-edition page numbers were not verified.

Grothendieck, A., & Raynaud, M. (1972). Modèles de Néron et monodromie. In *Groupes de monodromie en géométrie algébrique (SGA 7 I)* (Lecture Notes in Mathematics, Vol. 288, pp. 313–523). Springer. https://doi.org/10.1007/BFb0068694. Exact inspected original pages: 321, 350, and 351, with public scan URLs and hashes in Section 3.

The independent report contains the Yuan, Poonen, Ambrosi, Morrow, SGA2, EGA, and other source log used for the statement-led reconstruction. Those entries have not been retroactively expanded or altered after reading the manuscript.
