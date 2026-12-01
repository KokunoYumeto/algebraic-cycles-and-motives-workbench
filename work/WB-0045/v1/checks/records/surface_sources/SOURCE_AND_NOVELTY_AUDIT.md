# Fixed-field simply-connected surface test: source and novelty screen

**Final source/editorial status: PASS**, manuscript SHA-256 `660f451c7e8c4df62537135d047f48ae0f9f3f6c4819100887d0c53361284540`. Both complete proofs and all eleven bibliography entries were read in the full merged source; the final provenance/contents-depth delta was checked. The hash-bound details and preserved earlier core review are in `NEWCOMER_SOURCE_READ.md`. The Hilbert-square local and source gates are recorded separately in `HILBERT_SOURCE_GATE.md` and are now closed on the source-review side. This does not turn source checking into human verification or into an independent re-proof of every cited theorem.

Checked on 30 November 2026 (UTC) by GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode. A numerical effort setting is not exposed. This is a primary-source, scope, and literature screen. It is separate from the statement-only reconstruction. No candidate proof, draft, or proof hint was sent to that worker before its report was frozen at 06:10:35 UTC; only after that freeze was source-location coordination authorized and begun.

## Recommendation and exact contribution boundary

**Proceed as a short strengthening explicitly after Yuan, subject to the independent mathematical check.** The bounded search did not identify the exact conjunction of an unchanged finite field, geometric étale simple connectedness, and vanishing coherent irregularity as a previously stated universal surface test. This is not a priority claim or a proof of absence from the literature.

Yuan's Theorem 1.6 already gives the fixed-finite-field reduction to surfaces with `H^1(O)=0`. His proof supplies the ample-Hodge abelian variety, regular model, Tate/BSD transfer, and surface cuts. These are known inputs and should receive principal credit. Eventual canonical very-ampleness, large numerical invariants, and the Chern-number ratio tending to one are supporting consequences of high-degree cuts, not separate new reduction theorems.

The additional construction makes the geometric fundamental group finite and prime to the characteristic, chooses a cover over the original field using the section, and then **rebuilds the regular model**. The rebuild matters: vanishing of `H^1(O)` is not asserted to survive an arbitrary finite étale cover. A prime-to-characteristic isogeny preserves the needed Hodge bundle, and proper regular birational invariance preserves the trivial geometric fundamental group. This is not a literal special case of Yuan's stated `H^1(O)=0` theorem.

The scope excludes a proof of the residual Tate conjecture, a bound on the degree of cuts, and an extension of the fixed field during the main reduction. The finite constant extension in the Fermat strictness example is a separate scope qualification. No broad Brauer/torsor equivalence is sourced by this short packet.

## Candidate inspected

- `base/returns/RESEARCH_SA05/sections/b3_simply_connected_surface_gate.tex`: main statement lines 1–28 and proof lines 29–194, read in full.
- `base/returns/RESEARCH_SA05/sections/b3_irregularity_zero_surface_gate.tex`: fixed-prime lemma and irregularity-zero statement, and canonical numerical corollary lines 173–264, read.
- The original `RESEARCH_SA05` bibliography and previous source records were used as leads. Earlier claims of checking are not substituted for the renewed source openings below. Exact input hashes are in `VERIFIED_SOURCES.tsv`.

## Core source gates

| Input | Opened locator and scope | Assessment |
|---|---|---|
| Yuan's starting reduction | *Positivity of Hodge bundles of abelian varieties over some function fields*, Compositio 157 (2021), 1964–2000; author PDF Theorem 1.1 p.2, Theorem 1.6 p.5, §1.6 p.7; arXiv source labels `positivity main`, `reduction main` | The finite field is explicitly fixed; the author's varieties are geometrically integral. Main source of the reduction, not a new result here. |
| Regular model of the identical generic fibre | Yuan Theorem 4.5, author pp.33–34; source label `model`, lines 1997–2029 | Gives a projective flat regular model of the prescribed semistable abelian variety over the same connected Dedekind base and `R^1 psi_* O = Lie(A^vee)`. Neither a new isogeny nor a field extension appears in the conclusion. |
| Tate/BSD and isogeny transfers | Yuan Lemmas 4.2, 4.4 and Theorem 4.3, author p.33; source lines 1913–1990 | Rank-form BSD only. Product and isogeny invariance, birational invariance for smooth projective surfaces, and the fibre-Jacobian comparison are explicitly stated. Do not cite Tate's 1966 refined conjectural formulation as though that text alone proved the modern general comparison. |
| Same-field smooth cuts | Yuan §4.2, Steps 1–4, author pp.34–36; raw TeX lines 2036–2145; Poonen Theorem 1.1, author p.2 | The total-space and one closed-fibre smoothness conditions have densities whose sum exceeds one after choosing a high-degree smooth closed point. Positive limiting density gives arbitrarily large degrees. This is Yuan's argument, not an independence assertion about the two conditions. |
| Homotopy and arithmetic exact sequences | SGA 1, IX Theorem 6.1 p.195; X Theorem 1.3 pp.202–203 and Corollary 1.4 p.203 | Arithmetic sequence is short exact for a geometrically connected variety. The proper separable homotopy sequence is only the displayed right-exact sequence; no unjustified left injectivity. French primary TeX and attached English fragments opened. |
| Abelian fundamental group and pointed covers | SGA 1, XI §2 and Theorem 2.1 pp.221–222 | The paragraph preceding the theorem gives the unique group structure on a pointed connected finite étale cover over an algebraically closed field. Descent to the given field uses uniqueness; no blanket assertion about unpointed covers. |
| Finite prime-to-characteristic fundamental group | SGA 1, XI Proposition 6.4, Corollary 6.6 and following paragraph pp.234–235; Propositions 6.7–6.8 and Corollary 6.10 pp.236–237 | Kummer, finite Néron–Severi torsion, and Artin–Schreier are the exact classical inputs. The added finiteness conclusion also uses the abelian nature of this particular fundamental group. |
| Projective space simply connected | SGA 1, XI Proposition 1.1 p.219, source lines 17854–17878 | Includes the elementary genus-formula argument for projective one-space. |
| Proper regular birational invariance | SGA 1, X Corollaries 3.3–3.4 pp.213–214 | Exact regular/proper hypotheses match the two models. Source argument also opened. |
| Néron morphisms and isogeny invariance | SGA 7 I, IX §1.1 formulas (1.1.1)–(1.1.3), p.321; Proposition 3.5 and Remark 3.5.1 pp.350–351 | Mapping property and explicit preservation of semistable reduction under isogeny. Attached machine source matched visually to all three original scan pages. This replaces an unnecessary unopened BLR-only dependency. |
| Fundamental-group Lefschetz | SGA 2, XII Corollary 3.5, corrected p.120, original p.152 | Smooth projective ambient dimension at least three satisfies the depth/purity hypotheses, yielding an isomorphism. Full corollary and its immediate proof read in French TeX and attached English text. |

Yuan's arXiv record has one version, v1 submitted 12 August 2018. The downloaded source was previously named `Yuan2021.tex`; that filename is not a version date. The author PDF is a later 38-page typeset version. The relevant statements and §4.2 argument agree in mathematical scope; Theorem 1.1's author wording makes the isogeny direction explicit. The publisher page verifies the 2021 bibliographic metadata, but redirects to an abstract/access page. This audit therefore gives exact **author-page** locators, not newly verified published-page locators. Yuan's Theorem 4.5 is used as the published author's theorem; this audit does not claim to have reopened all of Faltings–Chai, Künnemann, or Nguyen's thesis.

## Standard inputs for the prime lemma and numerical tail

The following are opened source locators, not new results. Attached Stacks machine sources were read and their stable tags matched to current webpages on 30 November 2026.

| Input | Exact source |
|---|---|
| Surface Hodge index in arbitrary characteristic | Kleiman, *The standard conjectures* (1994), §5 pp.16–17; p.17 opening paragraph explicitly states the surface case and credits Segre and Grothendieck. Original scan p.17 visually reopened. |
| Frobenius polynomial independent of ell, and Weil weights | Deligne, *La conjecture de Weil I*, Publ. Math. IHES 43 (1974), Théorème (1.6), **p.276 / PDF5**; trace formula (1.5.1), p.275. The common off-by-one p.277 locator is not used. |
| Eventual very-ampleness | Stacks `0FVC`, Lemma 29.40.8. The statement is correct; the live proof has a harmless final projection-symbol typo (`j` instead of the chosen immersion `j_d`), also noted in a posted comment. |
| Serre vanishing | Stacks `0B5U`, Lemma 30.17.1(1) implies (2), in `coherent.tex`. |
| Serre duality and top differential identification | Stacks `0FVV`, Lemma 48.27.1(5),(7); `0FVZ`, Lemma 48.27.5(4), in `duality.tex`. Smooth varieties are Cohen–Macaulay; locally free sheaves give the usual cohomology dualities. |
| Conormal exact sequence | Stacks `06BB`, §37.63(2); when the closed subscheme is smooth over the field, the conormal sequence is short exact. Its determinant gives adjunction. |
| Multiplicativity of total Chern class | Stacks `02UI`, Lemma 42.40.3, in `chow.tex`. Applied to the tangent-normal sequence, it gives the displayed Chern-number polynomial. |
| Euler polynomial and its leading coefficient | Stacks `0BEM`, Lemma 33.45.1; `0BEP`, Definition 33.45.3; `0BEV`, Lemma 33.45.9; `0BJ8`, Proposition 33.45.13. The first is a polynomial for all integer twists; the last identifies the positive leading coefficient. |
| Free finite-group quotient | Stacks `07S7`, Lemma 66.14.2, in `spaces-properties.tex`, gives the quotient scheme and torsor. For the finite constant group the torsor is finite étale. |
| Projectivity of the Fermat quotient | The diagonal action linearizes the hyperplane bundle. Effective fpqc descent of that linearized line bundle is Stacks `023T`; ampleness descends through the finite surjective cover by `0B5V`, Lemma 30.17.2. Properness descends from the finite cover. This supplies the projectivity assertion rather than treating it as part of the statement of `07S7`. |
| Descent over the imperfect generic field | Stacks `023Q`, fpqc coverings are universal effective epimorphisms, supplies descent of the uniquely compatible pointed addition and inversion maps. The core manuscript prints the compatibility argument over the possibly nonreduced tensor product of algebraic closures. |

## Bounded literature screen and recent context

`LITERATURE_SEARCHES.tsv` preserves each query, date, purpose, observed result, limit, and follow-up. The required routes were searched: arXiv, journal/publisher records, author pages, ECCC, Hexagon, and forward-citation leads. Batched-search results are identified as such: a combined output does not justify claiming an individual query had zero hits.

The closest verified antecedent is Yuan's exact fixed-field coherent-irregularity-zero theorem. Ertl–Keller–Qin, *Comparison of different Tate conjectures*, arXiv:2012.01337v4, Remark 4.13, author p.56, still describes that reduction and credits de Jong, Morrow, and Yuan. Its arXiv submission date is **1 August 2025**; its PDF is dated **4 August 2025**. Both dates are retained rather than conflated. That remark is recent context, not an input to the present proof.

Forward-citation leads included Qin's *On the Brauer groups of fibrations*, Math. Z. 307, article 18 (2024), whose opened abstract concerns higher relative-dimensional Brauer/Tate–Shafarevich comparison, and Ambrosi's *Perfect points of abelian varieties*, Compositio 159 (2023), 2261–2278, whose opened abstract concerns points over perfect closures. These abstract-level checks do not claim full-paper exclusion of all related assertions.

Hamacher–Yang–Zhao's recent *On the Tate conjecture for divisors on varieties with h^(2,0)=1 in positive characteristics*, DOI 10.1515/crelle-2025-0042, was opened at Theorems B and C. Its theorem proves Tate in specified families; Theorem C has `p>=5`, `p_g=K^2=1`, `q=0`, and ample canonical divisor. It is not the present universal fixed-field equivalence. Search results about simply connected surfaces over local fields, K3 surfaces, topological classifying spaces, or special elliptic surfaces likewise do not establish this exact test-class strengthening.

No exact containing Stacks theorem was identified by this screen; the listed tags are operation-level inputs. The root agent owns the separate attached Stacks placement audit. Search absence, an abstract, publisher metadata, a failed retrieval, and an earlier AI record each support only their stated limited roles.

## Verification and retrieval limits

- External originals remain under `/tmp/VOL_III_A_MOTIVES_sources/surface/`, or earlier `/tmp` caches explicitly listed in the source table. No original source was copied into the output tree.
- The attached English SGA 1 and SGA 2 sources are supplemental readings. The renewed audit also opened the primary French source archives, so no theorem is verified solely through the supplied translation.
- SGA 1 corrected PDF page = printed page +16 for the cited body pages; SGA 2 XII p.120 is PDF128. SGA 7 I printed pp.321,350,351 are physical PDF326,355,356, all viewed.
- The initial oversized candidate read was truncated and was not counted as read. The candidate statement and proof were subsequently reopened in bounded chunks. Truncated portions of later combined outputs were likewise reopened where used.
- Poonen's source download is a gzip-compressed single TeX file, not a tar archive. An initial tar extraction failed without changing the source; it was subsequently decoded correctly and the exact theorem source read.
- No claims of full independent re-proving of the broad standard theorems, exhaustive citation indexing, or human verification are made.
- The current candidate source read and later newcomer read are recorded separately; this report does not certify a subsequently edited draft without a hash-bound addendum.

## Subsequent Hilbert-square source gate

After the statement-only reconstruction was frozen, its substantially different Hilbert-square route was authorized for a separate source audit. `HILBERT_SOURCE_GATE.md` records the exact scope. Biswas–Hogadi Corollary 1.3 and Fogarty Proposition 2.3, Theorem 2.4 and Corollary 2.6 have been opened in primary sources. The characteristic-two double-cover description, gluing, trace identity, wild quotient and coherent-vanishing argument are now printed and were read in the whole merged source; they are not silently attributed to those external statements. The first Yuan-model route does not depend on the second proof.

The additional bounded searches for the Hilbert-square method did not identify the exact fixed-field universal test in the returned material. Strong known Hilbert-scheme inputs remain explicitly credited. No first-example, first-method or absence-from-literature claim is made. The final paper contains one main equivalence and two proofs of it; canonical and numerical thresholds remain supporting geometry.
