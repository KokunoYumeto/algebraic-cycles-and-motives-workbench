# Sources and exposure log

Agent: **GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; numerical effort not exposed**.

Task: statement-only reconstruction of A–D and Q for the active Jacobian-index packet. All access below occurred on 30 November 2026. The reconstruction is an independently composed proof conditional on identified primary theorems; it is not independent re-proving of every cited theorem.

## 1. Project-input boundary

The only local project input opened was:

`/workspace/scratch/965af167b71f/VOL_III_A_MOTIVES_output/records/jacobian_handoff/STATEMENT_ONLY_CORE.md`

Its observed SHA256 was:

`ad9d36d765b08e0254906d53bcc564b7497d577e6378e9fd8b57f98eb69945a6`

The read was a single shell call performing `sha256sum` and `cat` on that exact path. No local directory inventory, project source, historical check, other worker's file, or completed-paper artifact was opened. Files written by this agent are confined to `records/jacobian_core_blind/` and may be read there for its own verification and hashing.

No proof or source text was requested from another agent before freezing. Status messages to the root described progress and disclosed the accidental search exposure; they did not solicit comparison information. No subagent was used inside this independent attempt.

## 2. Incidental public-project search exposure

The first broad literature search unexpectedly returned the following apparent project-related hits among its results. These URLs were **not opened**, followed, downloaded, or cited as mathematical evidence:

* `https://aixiv.online/problems/integral-hodge-conjecture-for-curve-classes-on-abelian-varieties`
* `https://aixiv.online/abs/2611.02974`
* `https://hexagonmath.org/pdf/2611.01067v1`

Their displayed snippets included the title and portions of abstract/theorem statements of the multiplication-by-two/six paper. The parts about the active paper repeated assertions already supplied in the packet; no project proof was displayed in those snippets.

The same result batch also included apparent project-family hits about other Hodge-conjecture papers, including `ameskandari.github.io/ai4math/family/032/`, `open-math-atlas.com/famille/032-the-rational-hodge-conjecture-for-cm-abelian-varieties`, `mathcommunity.github.io/oai-math-revised/.../paper.pdf`, `rstation.ai/problems/hodge_conjecture/papers/136`, and `wcook04.github.io/plectis-atlas/families/032.html`. Those were likewise not opened. Some of their snippets contained abstract-level claims or method descriptions concerning those different papers. They were irrelevant to the present proof and were not used. This fuller disclosure is necessary: the incident was not literally limited to the three active-paper snippets.

The initial result batch is identifiable in the tool transcript as `turn996599155...`. After recognizing it, discovery was directed to named external authors, arXiv identifiers, original journal pages, and university-hosted primary sources, with domain filters and exclusions where searches were needed.

**Independence classification:** statement-only local project access, with incidental public-project search snippets. This record must not be described as having zero public-project exposure. It did not access the active project's source proof, a historical proof check, or another agent's reconstruction before freezing.

## 3. Imported primary results: exact versions and locators

### [S1] Beauville: Prym dominance

Arnaud Beauville, *Prym Varieties and the Schottky Problem*, Inventiones Mathematicae **41** (1977), 149–196.

Original author-hosted journal scan: <https://math.univ-cotedazur.fr/u/beauvill/pubs/pv.pdf>.

Locators: §6, Proposition 6.4 and its proof, pp. 177–178; Theorem 6.5, pp. 178–181. The latter expressly works away from characteristic two. The reconstruction uses the complex dominance assertion, computes the coefficient two using adjoints, and reaches all other characteristics by principal-polarization lifting and specialization. It does not claim that Beauville's characteristic-not-two theorem directly covers characteristic two.

Access: original PDF text, including the relevant pages. Tool references include `turn622619661view1`, `turn107402121view1`, and `turn368643506view2`.

### [S2] Alexeev–Donagi–Farkas–Izadi–Ortega: exponent six

Valery Alexeev, Ron Donagi, Gavril Farkas, Elham Izadi, Angela Ortega, *The uniformization of the moduli space of principally polarized abelian 6-folds*, Journal für die reine und angewandte Mathematik **761** (2020), 163–217.

Inspected version: **arXiv:1507.05710v3**, submitted 15 March 2018; the arXiv metadata marks it as the version to appear in that journal.

Stable links: <https://arxiv.org/abs/1507.05710v3>, <https://arxiv.org/html/1507.05710v3>.

Locators in the inspected version: Theorem 0.1, generic Prym–Tyurin exponent six; Corollary 0.2, the class `6 theta^5/5!` on every complex ppav of dimension six. The reconstruction uses these geometric facts, not the paper's numerical rank computation independently.

Access: arXiv metadata and primary full-text HTML excerpts. Main theorem/corollary located in `turn622619661view2`. Journal bibliographic data also confirmed by the primary reference list in [S7], `turn741706064view2`.

### [S3] Oort: lifting and full polarization quotient

Frans Oort, *Finite group schemes, local moduli for abelian varieties, and lifting problems*, Compositio Mathematica **23** (1971), no. 3, 265–296.

Original journal scan: <https://www.numdam.org/item/CM_1971__23_3_265_0.pdf>.

Locators: §2.4, Theorem 2.4.1 and Corollary 2.4.2, pp. 286–287, for lifting separably polarized abelian varieties; the remark immediately following Theorem 2.4.1 on p. 286 states that any polarization is pulled back from a principal polarization along an isogeny and cites [S4], p. 234, Corollary 1.

Only the principal case of lifting is needed. For polarization quotients the unrestricted remark is needed; a prime-to-characteristic-only isogeny result is insufficient for the whole of A.

Access: original PDF, the precise §2.4 text, and bibliography identifying [S4]'s edition. Tool references `turn408062595view0`, `turn107402121view0`, `turn283646783view0`.

### [S4] Mumford: classical polarization and duality theorems

David Mumford, *Abelian Varieties*, Tata Institute of Fundamental Research Studies in Mathematics **5**, Oxford University Press, 1970.

Essential locator: Corollary 1, p. 234, polarization quotient by an isogeny to a principally polarized variety. This exact statement and locator were checked in [S3], p. 286, which explicitly restates it. The book itself was not obtained in this session; do not mark it as directly inspected.

Additional classical locators confirmed through [S9]: the Riemann–Roch degree identity, p. 150; faithfulness on Tate modules, Theorem 3, p. 176; symmetric homomorphisms and divisor classes, pp. 188–189. The reconstruction provides the needed calculations explicitly and uses these as background facts. The finite-group-scheme version of the polarization quotient is an explicit external dependency, not a new proof supplied here.

### [S5] Beckmann–de Gaay Fortman: products of Jacobians

Thorsten Beckmann and Olivier de Gaay Fortman, *Integral Fourier transforms and the integral Hodge conjecture for one-cycles on abelian varieties*, Compositio Mathematica **159** (2023), no. 6, 1188–1213, DOI <https://doi.org/10.1112/S0010437X23007133>.

Inspected version: **arXiv:2202.05230v2**, submitted 8 February 2023; PDF date 9 February 2023; final version to appear in the journal.

Stable links: <https://arxiv.org/abs/2202.05230v2>, <https://arxiv.org/pdf/2202.05230v2>.

Essential locator: Theorem 1.2, PDF p. 2, the integral Hodge conjecture for one-cycles on a finite product of curve Jacobians. This is the sole substantial external input in the square-divisibility direction of B. The proof of that theorem and the nearby low-dimensional observation were also visible through tool excerpts; they are not claimed as independently checked in full.

Access: arXiv metadata, full-text HTML excerpts, pinned PDF theorem. References include `turn157659890view2`, `turn295464296view1`, `turn339478187view1`, `turn500195068view0`. Publication details were checked on the publisher's primary page, `turn385119615search3`.

### [S6] Engel–de Gaay Fortman–Schreieder: even minimal multiples

Philip Engel, Olivier de Gaay Fortman, Stefan Schreieder, *Matroids and the integral Hodge conjecture for abelian varieties*.

Inspected version: **arXiv:2507.15704v3**, submitted 27 March 2026; PDF date 31 March 2026; 85 pages. It is treated here as a publicly released primary preprint, not relabeled as a refereed journal publication.

Stable links: <https://arxiv.org/abs/2507.15704v3>, <https://arxiv.org/pdf/2507.15704v3>.

Locators: Theorem 1.1 and Corollary 1.2, PDF p. 2; the latter supplies the exact curve-class index two in dimensions four and five. The proof locators in §8.3 were displayed by a `find` result, but the long degeneration/matroid proof was not reproduced or computationally verified.

Access: metadata, HTML, pinned PDF theorem/corollary. References `turn401833602view0`, `turn385119615view3`, `turn339478187view0`, `turn500195068view1`, `turn500195068view2`.

### [S7] Engel–de Gaay Fortman–Schreieder: index six in dimension six

Philip Engel, Olivier de Gaay Fortman, Stefan Schreieder, *Optimality of the Prym–Tyurin construction for A_6*.

Inspected version: **arXiv:2512.04902v1**, submitted 4 December 2025; PDF date 5 December 2025; 15 pages. Primary preprint.

Stable links: <https://arxiv.org/abs/2512.04902v1>, <https://arxiv.org/pdf/2512.04902v1>.

Essential locator: Theorem 1.2, PDF p. 2. It gives the smallest positive algebraic multiple of the minimal curve class as six. The paper's proof involves a combinatorial computation; that computation was not rerun here.

Access: metadata, HTML theorem and reference-list excerpts, pinned PDF theorem. References `turn559536371view2`, `turn295464296view2`, `turn741706064view0`, `turn339478187view2`.

### [S8] Engel–Schreieder: all primes up to the bound

Philip Engel and Stefan Schreieder, *On the degree of subvarieties on abelian varieties*.

Inspected version: **arXiv:2606.31894v1**, submitted 30 June 2026; PDF date 1 July 2026; 19 pages. Primary preprint.

Stable links: <https://arxiv.org/abs/2606.31894v1>, <https://arxiv.org/pdf/2606.31894v1>.

Essential locators: Theorem 1.1 and Corollary 1.2, PDF p. 1. Applying them to `k=g-1` gives prime divisibility for the minimal curve index; B then transfers those primes to `s_J`. The theorem explicitly extends by linearity to cycles, which is needed because the packet allows negative coefficients.

Access: metadata, HTML, pinned PDF theorem/corollary and automatically returned proof excerpts. References `turn401833602view1`, `turn559536371view1`, `turn741706064view1`, `turn339478187view3`.

### Version caution

The arXiv HTML renderings of several papers displayed a generic “August 24, 2026” date, including older versions. The pinned PDF mastheads and arXiv submission histories were checked to resolve this. The reconstruction identifies papers by explicit arXiv version and records the distinct submission/PDF dates above; it does not treat the HTML display date as a new release.

## 4. Other primary material consulted, not used as an unstated shortcut

### [S9] Scavia–Suzuki

Federico Scavia and Fumiaki Suzuki, *On direct summands of products of Jacobians over arbitrary fields*, **arXiv:2507.09821v2**, submitted 22 July 2025, 22 pages.

Links: <https://arxiv.org/abs/2507.09821v2>, <https://arxiv.org/html/2507.09821v2>.

Read portions: introduction and Theorem 1.1, §2.1 on symmetric homomorphisms/NS, Proposition 3.4 and parts of its proof, and search-returned excerpts locating Mumford facts. Its general theorem is not silently substituted for D: D's exact integral coefficient and the one-prime implication are proved in §3 of the reconstruction. References `turn559536371view0`, `turn157659890view1`, `turn741706064view3`.

### [S10] Voisin

Claire Voisin, *Cycle classes on abelian varieties and the geometry of the Abel-Jacobi map*, Pure and Applied Mathematics Quarterly **20** (2024), no. 5, 2469–2496; journal scan <https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/PAMQ-20-5-a14-VOISIN.pdf>.

Read portions: introduction; Proposition 2.1, Corollary 2.5, associated remarks and portions of the proof, printed pp. 2474–2478. This is permitted external primary literature. It confirms the curve/polarization calculation and the utility of the Poincaré bundle on `A x widehat A`; the quantitative scalar arguments are supplied in the reconstruction. References `turn765154876view0`, `turn622619661view4`.

### [S11] Milne notes and errata

J. S. Milne, *Abelian Varieties*, version 2.0, 16 March 2008, <https://www.jmilne.org/math/CourseNotes/AV.pdf>, with the author's errata page <https://mail.jmilne.org/math/CourseNotes/errata.html>.

Read portions: Proposition 13.8, Corollary 13.10, and adjoining remarks. These statements impose prime-to-characteristic conditions and therefore were deliberately not used to justify unrestricted polarization quotienting in A. The errata discussion also warns about fields that are not algebraically closed. The packet's base field is algebraically closed. References `turn622619661view0`, `turn766620108view0`, `turn766620108view2`, `turn639553161search0`.

### [S12] Norman–Oort metadata only

Peter Norman and Frans Oort, *Moduli of abelian varieties*, Annals of Mathematics **112** (1980), 413–439, <https://annals.math.princeton.edu/1980/112-2/p06>, DOI <https://doi.org/10.2307/1971152>.

Only the journal metadata page was opened. No result from this paper is needed by the final proof; the weaker principal-polarization lifting theorem in [S3] suffices. Reference `turn408062595view1`.

## 5. Search/access chronology

This is an exposure log, not a list of mathematical authorities. A search result may be logged without being relied on.

1. Read and hashed the packet only.
2. Broad `system2` searches: “abelian varieties minimal curve classes very general divisibility primes integral Hodge conjecture 2025 2026”; “principally polarized abelian varieties dimension five twice minimal class Prym characteristic two”; “abelian variety direct summand product Jacobians index Euler characteristic”. This is the accidental snippet batch disclosed in §2.
3. Opened arXiv metadata for 2507.15704, 2606.31894, 2507.09821 and Philip Engel's university homepage. The homepage returned no readable text.
4. Opened pinned HTML versions of those papers and the metadata for 2512.04902, discovered through [S6].
5. Used a primary-source `system1` query for Beckmann and integral Fourier transforms; opened 2512.04902 HTML and located theorem/citation passages in [S6] and [S9].
6. Searched primary domains for Abel–Prym curve coefficients and the A_6 Prym–Tyurin construction. Opened [S7]'s introduction, [S9]'s Proposition 3.4, and metadata for 2202.05230.
7. Searched primary domains for abelian surfaces/threefolds and Jacobian summands, then opened Voisin's journal scan, 2202.05230v2 HTML, and 1507.05710 metadata. Nonrelevant search hits were not followed.
8. Searched primary domains for polarization quotients and Beauville §6.5; opened 1507.05710v3 HTML and located [S5] Theorem 1.2 and [S7] Theorem 1.2.
9. Opened Milne's notes and Beauville's original scan, locating the A_6 main theorem and Voisin's Proposition 2.1.
10. Checked Milne's prime-to-characteristic limitation and searched for finite-subgroup-scheme versions of polarization descent. Search snippets from secondary material were discovery only, not relied-on proof.
11. Searched for Mumford p. 231/p. 234 and unrestricted principal quotienting; checked the author's Milne errata snippet. Also searched Norman–Oort/polarized lifting and found Oort's 1971 original journal scan.
12. Opened Oort's scan and the Norman–Oort metadata page. Located Oort's §2.4 statement and Corollary 2.4.2.
13. Searched for direct access to Mumford's book and the Oort–Ueno paper. The needed original Mumford page was not obtained. The exact claim and locator are nevertheless directly restated in Oort's published primary source. Read that §2.4 passage and Beauville §6 in detail.
14. Checked Oort's bibliography for the exact Mumford edition. Additional automatically returned Beauville/ADFIO bibliography or surrounding excerpts were visible but not additional inputs to the proof.
15. Located ADFIO's journal citation in [S7], confirmed standard Mumford locators through [S9], and opened pinned PDFs 2512.04902v1 and 2606.31894v1.
16. Opened pinned PDFs 2507.15704v3 and 2202.05230v2; checked the theorem, corollary, and date passages needed for C and B.
17. Wrote the reconstruction, source/exposure log, and self-audit in the assigned directory; froze and hashed those records before any comparison.

All numerical conclusions about indices in the reconstruction are mathematical deductions from the packet and the sources above. No project-authored public snippet is accepted as support for them.
