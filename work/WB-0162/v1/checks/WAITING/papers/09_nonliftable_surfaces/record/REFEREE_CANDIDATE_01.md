# Paper09: full expert review of candidate 01

**Reviewer:** /root/recover_archive. **Model:** GPT-6 Astra Pro. **Effort:** inherited setting; its exact value is not exposed by the runtime. **Date:** 7 December 2026 UTC. This is a manuscript-nonauthor review after the protected statement-only reports froze.

**Candidate:** record/manuscript_candidate_01.tex, 111,881 bytes, SHA-256
b1e61b0b4f414f4be63f3f1aa8e4828214bf83d5ecaaefa2563c420337097f6c.

**Verdict:** accept the mathematics and the stated computational evidence in this exact candidate. All 791 source lines, all eighteen formal statements and their proofs, the unnumbered assertions, and the nine delivered scientific programs were read. No mathematical blocker or manuscript correction is required by this review. Production, final-source integration, compilation and visual inspection remain separate gates owned by the parent; this report does not certify a later source hash or an unseen PDF.

## 1. Independence and review boundary

Before manuscript exposure, the following reports were frozen and their hashes sent to the parent:

- NEWTON_STATEMENT_ONLY_REPROOF.md, SHA-256 b3a23b969a2e3f3e17479223ebc64ce1c983bf52be16fa4a4b4d00588ff8d854, frozen 03:21:26.200418 UTC. It independently proves original statements 9, 11 and 12, including the geometric realization and domination clauses used there.
- PROP16_STATEMENT_ONLY_REPROOF.md, SHA-256 a52ccf28e88337b45b2afbbbf382f56e354bce1d74adc4caa96d9d6906637aae, frozen 03:21:26.202845 UTC. It independently proves the universal three-plane assertion, the two-disjoint-planes assertion and the real conjugate extension.
- SMOOTH_DENSITY_STATEMENT_ONLY_REPROOF.md, SHA-256 e9a85816cfebb0933cfcf0d17020d3babbd980a8221c2ff1f529deaa80d6995d, frozen 03:27:08.601842 UTC. It proves arbitrary nonconical density with entire Picard schemes and all-characteristic smoothness.

These reports remain unchanged. The subsequent full reading was explicitly authorized after all three freezes. I have not edited the manuscript. This is same-model statement-only independence from the author's proofs, not a human review, a different-model check, or a proof-assistant verification. The additional density proof openly reuses this agent's own earlier independent construction; it does not pretend to be independent of that earlier work.

The original rank-test paragraph was inspected for comparison. Its generic-rank method was already present in the supplied text and is mathematically sound. The present candidate explains and uses that method; it should not be described as a repair supplied by my separate elimination proof.

## 2. Statement-by-statement assessment

Numbers below are the sequential printed numbers of this candidate, which moves the headline results to the introduction. They differ from the original packet numbering.

| Candidate statement | Scope checked | Assessment |
|---|---|---|
| 1. Prescribed Albanese with supersingular factor | Every algebraically closed characteristic-\(p\) field, all \(p\); \(a\ge4\), arbitrary complementary abelian \(b\)-fold; whole \(\operatorname{Pic}^0\); rational and inseparable domination; all algebraically closed extensions | Pass. Supersingular elliptic endomorphisms span all mixed degree-two summands, hence all even cohomology. The complementary-factor construction really excludes \(D_{b+4}\), and \(2g-q<b+4\) gives \(b_1(Y)\ge4a+2b-6\). |
| 2. Smaller supersingular factors | The two binary-factor families and the two repeated ordinary CM-elliptic families, with any further factor | Pass. The fixed-plane reduction, Lagrangian/ordinary-Grassmannian parameter dimensions, independent restrictions of the mixed coefficients, and the separate one-dimensional complementary factor argument all close. The imaginary-quadratic hypothesis is explicit where needed. |
| 3. Fourfold Newton equivalence | Supersingularity iff some algebraic form is outside \(D_4\), iff some is outside the split closure; arbitrary algebraically closed field; geometric Tate negative statement | Pass. All eight polygons are exhausted. The mixed-third case includes both matrix components and both volume terms; its simultaneous normal form gives a genuine \(4+4\) splitting on a dense open. Proper closed containment then treats every coefficient. |
| 4. Arbitrary open-set realization | Fixed abelian \(g\)-fold, \(g\ge3\), arbitrary nonempty affine Zariski open, including nonconical opens; characteristic zero and positive characteristic; whole Picard scheme | Pass. The bundle preparation and polynomial \(P(t)\) give a point of the open over the coefficient field and hence all but finitely many integer twists. First jets avoid the bad rank strata in characteristic \(p\). The uniform twisted Koszul argument gives the full Picard isomorphism. The protected proof supplies an independent constant-term route to the same stronger density conclusion. |
| 5. All thirteen fivefold polygons | Seven affirmative and six negative strata; existence in an appropriate isogeny class, rather than every class; no-supersingular-factor example; \(b_1\ge12\) | Pass. The finite profiles agree with independent exhaustive counts. In the middle-third equality case the central binary line does not change the coefficient equations; the effective dimension reduction is justified by its \(\mathrm{SL}_2\) invariance. Broe's fourfold theorem suffices for the exceptional coefficients. |
| 6. General finite decision criterion | Every admissible polygon, characteristic independence, an explicit Honda–Tate product, an individual valid Frobenius polynomial, and the divisor-span variant | Pass. The quadratic construction attains the full slope-weight space. The profile rank criterion is exact, with a proof of dominance rather than a heuristic expected-dimension rule. The individual test uses equality modulo roots of unity and the connected torus, not merely equality of slopes. |
| 7. Higher-dimensional embeddings | \(s\ge3\), \(g\ge2s-1\), any prescribed open cone of ample directions; exceptional \(s=3,\ g=5,6\) bounds | Pass. The incidence codimension and its inequalities are correct. The second rank-drop stratum has codimension \(2(g-s+1)>g\). Negative Koszul columns begin in total degree \(s\), preserving \(H^0,H^1\) and the whole Picard scheme. |
| 8. Linear saturation | Every \(n\ge8\), every four-form, every codimension-three subspace, disjoint null three-planes, complex \((2,2)\) extension, real conjugate extension | Pass. A genuinely surjective differential makes the proper incidence projection surjective. The component argument and density of the conjugate diagonal supply a conjugate disjoint pair. Monomial allocation and averaging produce the real extension. No geometric dominator is asserted. |
| 9. Abelian extensions of the all-domination examples | Surjection \(A\to J^3\) with smooth connected abelian kernel; supersingular curve genus at least two; all algebraically closed extensions | Pass. The pullback is one torsor under a fixed abelian variety. Constant coherent direct images, naturality of the zero transgression, the dual exact sequence and high ample cuts justify the whole Picard scheme. The resulting surface dominates the van Dobben de Bruyn surface. |
| 10. Four-plane incidence lemma | Every coefficient-space dimension \(n\ge4\), including the exact \(n=4\) endpoint; pullback with an arbitrary kernel | Pass. \(1+4(n-4)\) independent equations exceed the Grassmannian dimension by one. Projecting an incident \((e+4)\)-plane to the core gives the required contradiction. |
| 11. Arbitrary-complement lemma | \(b\ge2\) symplectic square, the separate \(b=1\) mixed term, and \(b=0\) | Pass. For \(b\ge2\), the complementary projection has dimension at most \(b\). In the elliptic case an assumed five-plane has a three-dimensional core intersection and must contain the entire binary factor, contradicting the nondegenerate mixed pairing. |
| 12. Domination/Hodge lemma | Smooth connected proper varieties, arbitrary-dimensional dominators, dominant rational maps, inseparability, smooth proper mixed-characteristic lifts, field extensions | Pass. Generic multisection cycles give cohomological injectivity for actual morphisms. Albanese extension and a projective alteration recover the degree-one subspace and its nonzero one-dimensional top-product image. Constructibility transfers this datum to Betti cohomology; purity excludes its simultaneous holomorphic and antiholomorphic filtration positions. Projectivity of the lift is not assumed. |
| 13. Symmetric realization lemma | Arbitrary divisor-product span, sufficiently many variables, every prescribed nonempty open cone of ample directions | Pass. The roots-of-unity specialization isolates a spanning set of pure powers. A full integral grid inside a smaller rational convex cone is Zariski dense. Appending variables permits \(N>d\), including the \(d=1\) endpoint. |
| 14. Incidence surface lemma | \(g\ge3,\ N>d=g-2\), very ample line bundles, all characteristics, whole \(\operatorname{Pic}^0\) | Pass. The matrix chart proves scheme-theoretic embeddedness. The projective pushforward selects exactly \(e_d\). The twisted Koszul calculation handles geometric points and tangent spaces of the Picard kernel, then forces smoothness and equality of the connected target. |
| 15. Isotypic ordinary fourfold boundary | Supersingular \(a\le3\) factor times an ordinary elliptic power over \(\overline{\mathbf F}_p\) | Pass. The torus upper bound treats every algebraic class. The Klein quadric and common Lagrangian arguments handle the borderline cases. It is an obstruction boundary, not a liftability statement. |
| 16. Two \(\mathbf F_{27}\) isogeny classes | Explicit threefold and elliptic polynomials; identical Newton polygon; 50 versus 46 geometric Tate coefficients | Pass. The Honda–Tate centre and index are correct. Cubic base-change traces are \(-8,-10\). The two quadratic characters in the negative example are independent modulo torsion by conjugating one quadratic factor. The four extra coefficients in the positive example come from fourfold factors. |
| 17. Integral stabilizer witness | The specified fourteen coefficients, all eight determinant blocks, covariant cup-form stabilizer, every characteristic-zero coefficient field | Pass. The full \(70\times64\) action independently has rank 64 modulo both 101 and 103. The trace-twist map on \(\operatorname{End}(V)\) is an involution in dimension eight and transfers the contravariant result to the covariant form. The modulus does not restrict the characteristic of the surface. |
| 18. Exceptional four-planes for six-forms | Every six-form for \(g=5,6\); a nonempty open exclusion for \(g\ge7\) | Pass. The bundle is \(\det U^*\otimes\Lambda^2Q^*\), with the displayed rank and roots. Both rational localization and ordinary-Chern/Schur coefficient extraction give nonzero intersections. A nowhere-zero section would force the top Chern class to vanish, providing the universal conclusion. |

## 3. The generic rank criterion versus the independent elimination proof

The protected proof supplied a finite rational elimination algorithm on Grassmannian charts. It establishes decidability without depending on the author's tangent calculation. The candidate's rank criterion is a valid, more economical implementation in these block-invariant coefficient spaces.

Fix a profile \(r_w\), let \(B=\prod_w\operatorname{Gr}(r_w,n_w)\), and let \(M\) be either the full allowed quartet space or the divisor-pairable space. At a coordinate plane \(P\), the conditions are independent coordinate equations, one for each allowed quartet containing at least three indices of \(P\). The block general-linear group preserves \(M\), acts transitively on \(B\), and gives constant rank to the evaluation map. Thus the incidence \(I\to B\) is a vector bundle, hence smooth and irreducible. Its projection \(I\to M\) has closed image because \(B\) is projective.

At an incident \((P,t)\), the free coefficient variations cover all coefficient directions outside the forbidden rows. The quotient of the differential by those free directions is exactly the displayed replacement matrix. Each replacement changes one chosen index to an unchosen index of the same block; the sign is the sign of reordering the four entries. A quartet wholly inside \(P\) gives an identically zero derivative row, because replacing one entry leaves a forbidden three-inside quartet. The code treats this correctly.

If the profile image is all \(M\), generic smoothness in characteristic zero gives a point where the differential is surjective. Transitivity moves its plane to the coordinate \(P\), preserving the coefficient space. Conversely a surjective differential gives a dominant map, and the closed image is then all \(M\). Consequently full row rank over \(\mathbf Q(x_J)\) is exactly the criterion for this profile to cover \(M\). A finite union of proper closed profile images cannot cover the irreducible affine space \(M\). This proves the claimed all-profiles test, including the case of zero equations.

The original source already contains this reasoning. The independent elimination proof confirms the conclusion from a separate method; it does not reveal a defect in the original rank test.

For individual Frobenius polynomials, equal characters on the connected torus are exactly eigenvalue ratios that are roots of unity. Invariant quartets are exactly normalized quartet products that are roots of unity. Passing to a common power removes the finite component group. The resulting coefficient space is invariant under the full general-linear group of each equal-character block. The same argument therefore applies. The scientific program assumes a valid Frobenius polynomial; its reality/prime-power checks are not a complete Honda–Tate validity test, and it does not claim that they are.

## 4. Targeted review of the revised and particularly delicate arguments

### 4.1. Nonconical density and the \(g=3\) endpoint

The candidate first chooses a lattice class whose fixed factorial multiple lies in the prescribed open. Kleiman's preparation gives a bundle whose lower Chern classes are polarization multiples. Twisting produces a nonconstant polynomial \(P(t)\) with nonzero leading coefficient. A root of \(P\) over the coefficient field puts the polynomial curve at the chosen point of the open. Thus the curve is not contained in the closed complement, and all but finitely many integers belong to the open. This is valid for arbitrary affine open sets and does not use conicality.

The candidate's rank-stratum first-jet argument has the right dimensions: the bad smaller-rank locus has codimension \(2(c+1)>g\), and bad first derivatives along the rank-\(n-1\) stratum have total codimension \(c+(g-c+1)=g+1\). These strict inequalities remain valid for \(c=g-2=1\). The Koszul argument keeps all negative columns in total degree at least two. The uniformity over the dual abelian variety is essential and is explicitly present. Finite étale and infinitesimal Picard kernels are both eliminated.

The protected proof reaches the same nonconical conclusion by another specialization: prepare a bundle with all lower positive Chern classes zero, so the polynomial curve has constant term \((-1)^{c-1}(c-1)!\gamma\), and evaluate every vanishing polynomial at zero. The two arguments agree in their geometric construction and in the required all-characteristic Picard calculation.

### 4.2. The fivefold equality case and the weaker arithmetic input

An expected dimension of zero would not by itself prove a positive obstruction. In the \(m=1\) thirds case, the two-dimensional zero block contributes only degree zero or its determinant. Its \(\mathrm{SL}_2\) acts trivially on every coefficient tensor and transitively on its lines. Therefore a varying line in that block does not vary the incidence equations. Removing that one redundant parameter is justified; all thirty-eight profiles then have strictly positive effective codimension. This agrees with the four fixed coefficient hyperplanes found independently.

The protected proof used the available general Tate theorem for the two mixed-third positive cases. The candidate improves that dependency: every exceptional quartet consists of three entries from the threefold \(B\) and one from a single elliptic factor. It therefore comes from \(B\times E\), a fourfold. Broe's Theorem 1.1 makes the full invariant \(H^4\) on that factor algebraic. Pullback and hard Lefschetz give the whole required fivefold trace-form space. This is a valid strengthening of the dependency analysis; the full all-dimensional Tate theorem is needed only for the unrestricted general algorithm.

I independently opened the current official Broe arXiv page, read the actual Theorem 1.1, Assumption 4.1/Remark 4.2, and all of §7 of the local primary PDF. The finite-field extensions in the proof are removed by transfer, as stated there. No recursive reproof of the Markman/Ancona inputs is claimed.

### 4.3. Proper dominators and inseparable maps

The domination lemma correctly avoids assuming that a rational map lifts or that a proper lift is projective. A dominant morphism has a generic multisection cycle; the projection formula and Poincaré duality make its cohomological pullback injective. For a rational map, the map to the Albanese extends, and a smooth projective alteration of the graph compares degree-one maps. The one-dimensional image of the top cup product is consequently recovered inside the dominator's cohomology.

The rank-one product-image condition and forbidden-plane condition are constructible over the rational Betti algebra. Nonemptiness after coefficient extension gives a complex point. Pure Hodge structures on a smooth proper complex variety then make the intersection \(F^{s+1}\cap\overline F^{s+1}\) in weight \(2s\) zero. The proof does not invoke a polarization on the potentially nonprojective dominator. Inseparability only changes a positive degree in the trace calculation, which is invertible in rational \(\ell\)-adic coefficients.

### 4.4. Saturation and its real clause

The tangent proof does not infer existence from a favourable expected dimension. For \(k=n-6\), one symplectic form when \(k\) is even, or two skew forms with distinct one-dimensional kernels when \(k\) is odd, gives a surjection \(R^3\to R^*\). Its kernel has dimension \(2k\ge4\), so the independently variable mixed coefficients can surject onto the remaining three-dimensional target there. This yields an actual smooth point of a dominant proper incidence.

The real clause needs more than two unrelated complex planes. The candidate supplies the necessary component argument. The conjugate diagonal is Zariski dense in \(C\times\overline C\), by the local independence of the monomials \(z^\alpha\overline z^\beta\), so it meets the nonempty disjointness open. A conjugation-stable complement exists, and averaging preserves the \((2,2)\) summand because conjugation exchanges the two degree-two factors. The exact limiting dimension is \(2(n-3)=4g-6\) for \(n=2g\). The text correctly limits this to linear algebra.

### 4.5. Stabilizer, exceptional six-forms and the torsor extension

The explicit stabilizer calculation was checked against the full action rather than only the eight selected blocks. The determinant signs and trace involution are correct. Antonyan's generic result is now explicitly credited before the integral witness; the new role of the calculation is an explicit certificate.

For the exceptional six-form cases, the equivariant weights of \(Q^*\) are \(-t_j\), giving the numerator \(h_I-t_j-t_k\). In the ordinary calculation \(p_j(Q^*)=-\sum z_i^j\), with rank \(p_0=m\), and the pair-root and shifted-root power sums have the displayed factors. The total-degree argument makes the finite-grid extraction valid even when one individual monomial degree exceeds its grid size. Both exact integers and their residues reproduce.

For the extension of van Dobben de Bruyn's examples, the kernel hypothesis is used exactly: one torsor under a smooth connected abelian variety has translation-trivial coherent cohomology. The zero transgression for the original abelian extension transfers naturally to its pullback. The dual exact sequence and \((f_X)_*\mathcal O_Y=\mathcal O_X\) eliminate the geometric Picard kernel. Positive hyperplane intersection on a generic fibre proves that the final surface still dominates the original obstruction surface. The source's Construction 6.1 and Remark 6.5 allow increasing the very ample power while keeping a nonempty open of stably irreducible choices.

## 5. Unnumbered claims and exact scope

The following unnumbered claims were also checked:

- \(Z_{2,2}\subset D_g\), including closure, follows because each half of a split form is incident and \(D_g\) is closed.
- The adjacent binary thresholds \((a,b)=(2,4)\) and \((3,2)\) are valid for the specified restricted coefficient space. The secant-line argument gives complementary two-planes; the triangle of nonsingular bilinear equations gives two complementary common Lagrangians in the six-dimensional case. It does not impose the same negative conclusion after additional inter-factor correspondences enlarge the coefficient space.
- The dimension bound \(32+36=68<70\) for the fourfold split closure is correct.
- Exactly twenty-eight line bundles suffice in the fourfold divisor realization: the differential uses the invertible \(28\times28\) matrix with eigenvalues \(27,-1\), and wedge products span degree four.
- The positive/negative conclusions for the two explicit fivefold isogeny classes do not collapse into a statement about every member of their common Newton stratum.
- The general polygon table counts strata admitting some isogeny class with the obstruction; it does not count all isogeny classes, geometrically distinct varieties, or a classification of liftability.
- Proportional polarization classes give a symplectic square and therefore cannot yield this incidence obstruction.
- In dimensions at most three the four-form test has no obstruction. The six-dimensional Darboux description and the lower-dimensional alternating argument give this directly.
- The linear bound is not asserted to be achieved by a geometric liftable dominator.
- The claims concern smooth proper lifts over mixed-characteristic discrete valuation rings. No conclusion about \(W_2\)-lifts or arbitrary formal lifts is added.

The strongest scopes actually proved are retained: arbitrary complementary factors, all primes including two, nonprojective proper dominators, inseparable rational domination, entire Picard schemes, all algebraically closed extensions, \(g=3\) realization, and nonconical opens. I found no unused hypothesis whose removal would give a further immediate theorem that the text presently omits.

## 6. Computation review and final replay

The separate COMPUTATION_REVIEW_FINAL_CANDIDATE_01.md gives the per-program audit and output identities. The final replay evidence is
code/nonliftable_surfaces/referee_final_replay/REFEREE_FINAL_REPLAY.json,
SHA-256 d0c0db7e8924a92f1886c98dc2562b6c198fc51d917615bc4e84eb6c625917e8.

All twenty-three cases in the main delivered driver passed in fresh directories. The driver itself was executed from another freshly created directory containing only the nine delivered programs, the input manifest and the driver. The independent adverse checker, the protected independent Newton checker, and its own replay driver were each also run from separate fresh input-only directories. The latter driver created a further fresh checker directory. All top-level processes exited zero with empty stderr. The adverse output and protected Newton output match their earlier outputs byte for byte.

These runs reproduce finite arithmetic, not geometric existence, the universal correctness of every possible input, or the deep Hodge/Tate theorems. The symbolic-rank fallback is an exact algorithm on the inspected expressions, but the delivered \(g=4,\ldots,10\) table did not need that fallback: row counts, zero rows, support matching and full-rank modular witnesses decided its profiles. The report does not falsely claim runtime coverage of that unexercised branch.

## 7. Source credit, focus and limitations of this review

The manuscript correctly presents van Dobben de Bruyn's all-domination construction as prior work and distinguishes the prescribed-Albanese problem. It credits Kleiman's bundle preparation and smoothing rather than presenting that underlying mechanism as new. It credits Antonyan's generic stabilizer result and gives a new role only to the explicit integral certificate. The finite-dimensional arithmetic dependency on Broe is separated from the general CM-Hodge-to-Tate implication, and OpenAI, van Hoften–Sempliner and Milne receive explicit, correctly ordered credit.

The protected Newton task included seventeen independent literature queries and actual primary inspection of the current Tate inputs. The added density task used three Stacks-only queries for standard interfaces. After manuscript exposure I independently verified the current Broe and Antonyan official pages and read the relevant primary theorem/proof passages. I also read Kleiman's preparation/smoothing statements and proof mechanism, and van Dobben de Bruyn's construction, theorem, proof and the open-choice remark used by the extension. These are bounded source checks, not a claim to have recursively reproved every imported theorem or searched all possible literature.

A separate external-source error was found in the Oort 2007 finite-field course manuscript used during the independent Honda–Tate check: §15.9 says gcd where lcm is required for local-invariant denominators. OORT_SOURCE_INDEX_CORRECTION.md gives a literal page-image verification, the source's own correct §17.4(4), and an explicit Weil \(25\)-number with quartic centre and index two. This does not affect the candidate, whose cited Oort handbook item is a different work and whose Honda–Tate calculations use the correct rule. It is not a defect in an original paper09 main theorem.

The title and abstract give the prescribed-Albanese finding early. The main narrative now separates strata, individual isogeny classes, geometric realization and the linear limitation. The proof ideas prepare the reader for the exact technical obstacle in each argument. The final scope discussion accurately identifies the remaining all-domination question for the general construction. The report does not request further optional mathematics or broadened testing.

## 8. Acceptance requirements

No additional mathematical repair is required for source b1e61b0b4f414f4be63f3f1aa8e4828214bf83d5ecaaefa2563c420337097f6c.

Before public delivery the parent should bind the accepted text to the final source and PDF hashes, finish the production and page-view gates, and merge the retained review and replay events without overwriting the protected freezes. If the manuscript changes mathematically, the new text needs a targeted integration check; this acceptance is not a blanket acceptance of unreviewed changes.

