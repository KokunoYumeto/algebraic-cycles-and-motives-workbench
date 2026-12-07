# Referee report: prescribed Albanese varieties of nonliftable surfaces

## 1. Decision and exact scope

**Mathematical decision: PASS for every statement and proof in the examined candidate, with the imported theorems identified below. No unresolved mathematical clause, numerical discrepancy, or necessary weakening was found.** Before integration, correct the already known Milne locator and add the precise classical common-isotropic-subspace credit identified in this review. The remaining suggestions are small improvements to notation and scope, separately ranked below. This report does not certify the typeset pages; that inspection is a separate, subsequent task.

The examined source is `record/manuscript_candidate_01.tex`, 111,881 bytes, 791 lines, SHA256 `b1e61b0b4f414f4be63f3f1aa8e4828214bf83d5ecaaefa2563c420337097f6c`. All source line references below refer exclusively to those bytes. The entire source, including the opening, every proof, methodological disclosure, and bibliography, was read line by line. The mathematical date for the literature review is December 2026.

Reviewer: GPT-6 Astra Pro, inherited reasoning effort not exposed by the runtime. This is a separate same-model, nonauthor reading of the candidate text. It is not human review, different-model review, or formal verification. The reviewer did not write or edit the candidate, did not read an author computation program, and did not read another worker's proof report during this review. Earlier independently derived geometry arguments may have informed the candidate through the coordinating agent; that does not make this subsequent comparison a fresh statement-only proof.

The first candidate exposure was recorded at **2026-12-07T03:29:33.122623+00:00**, after both protected reports were frozen. The original paper09 manuscript and notes were authorized at that point but were not needed or read for this review. Status messages from the coordinating agent disclosed the known AV locator correction and the existence of other checks, not their proofs. No mathematical hint was requested from another worker.

### Protected records preserved unchanged

| Record | Freeze time (UTC) | SHA256 |
|---|---|---|
| `record/GEOMETRY_STATEMENT_ONLY_REPROOF.md` | 2026-12-07T03:17:21.542687Z | `54c81713da3cc42afa1ae5b786b31d8ef11480d8d527810e795c203cc7a4e92a` |
| Its freeze JSON | Same freeze | `202f7d3adb17acd4da3d8c863c7c61624ae15492a12c2e5be0168c22df50f312` |
| `record/PROPOSITION17_STATEMENT_ONLY_REPROOF.md` | 2026-12-07T03:26:31.291778Z | `e10a1406f9914d5aa32bc4a6e30d2e4db1477ffe8bb192029f7160c8fb7a621b` |
| Its freeze JSON | Same freeze | `1515d6110295836bfd831e24e395c4630122c723cb66382e1abd4eb8c3a8f08b` |

The original protected geometry packet remains bound to SHA256 `95f11f99b627ad30922d9ae5d8d335b0b6c5a0133b477daf8981576079e7ed2b`. The earlier geometry report's disclosure of an unsolicited public-search snippet is retained exactly; this review does not retroactively label that portion wholly unexposed. The separately supplied bare Proposition17 statement and its exposure history remain in its own protected record.

## 2. Required corrections and editorial findings

### Corrections to make before integration

**E1 — Bibliographic locator, already known before this review.** At lines231 and779, Milne's *Abelian Varieties*, version2.00, ChapterI, rational-map extension is **Theorem3.2**, not3.1. This is not a new discovery of this referee. The theorem supplies precisely the smooth-source extension used in the proof. Other checked locators in that source are Theorem10.15 (faithfulness on Tate modules), Theorem11.1(c) (cohomology of ample line bundles), and Theorem12.1 (exterior algebra description).

**E2 — Established common-isotropic-subspace results need credit.** Before the ordinary-boundary/adjacent-binary discussion at lines392–413, add a sentence such as:

> The common-isotropic subspace facts used below are classical; see Goldstein–Guralnick, Corollary2.13 and Lemma5.1. We include the special arguments needed for the split degenerations.

The precise reference is Goldstein, D., & Guralnick, R. M. (2007). *Alternating forms and self-adjoint operators*. Journal of Algebra, 308(1),330–349. https://doi.org/10.1016/j.jalgebra.2006.06.009. Corollary2.13, p335, gives complementary common isotropic halves for two alternating forms when one is nondegenerate. Lemma5.1 and its proof, p341, treat four forms on a4-space and three forms on a6-space. The primary article text was read in the author's Academia-hosted copy and its metadata was checked against the publisher. This overlap concerns linear ingredients, not the prescribed-Albanese surface theorem.

### Recommended precision changes; no mathematical repair needed

| ID | Source location | Recommendation and reason |
|---|---|---|
| E3 | Lines637–638 | Say “Choose N sufficiently large, with N>c.” Dominance of the elementary symmetric polynomial map was proved for sufficiently large N. The present existential choice is valid, but the explicit wording prevents a reader interpreting arbitrary N>c. |
| E4 | Line352 | Replace `q(S)=g=a+b` with `b_1(S)/2=g=a+b`, or define q(S) there. In characteristic p the letter q commonly denotes h¹(O), which need not equal b₁/2 for an arbitrary variety. They agree for this S because its full Picard scheme has already been proved smooth. |
| E5 | Line128 | Add “connected” to “smooth projective surface.” Connectedness is proved and matches the surrounding headline statements. |
| E6 | Line421 | The proof overview can say specialization in the nonsupersingular locus, matching line436. A constant-Newton open can also be chosen, but is stronger than what this particular argument uses. |
| E7 | Line722 | Prefer “the present construction does not exclude all liftable dominating varieties” to the categorical “remains open.” The proof establishes a precise limit of this linear argument, not an exhaustive present-day nonexistence of every other argument for these surfaces. |
| E8 | Lines121–123,724–734 | A short related-work credit is appropriate: incident3-planes are the upper radical of a four-linear alternating form in Cardinali–Giuzzi–Pasini, §1.2 and §2.3. Their kernel description and general nonemptiness discussion do not themselves state the full every-codimension3-subspace assertion together with the real conjugate-pair extension proved here. |

E8 reference: Cardinali, I., Giuzzi, L., & Pasini, A. (2017). *A geometric approach to alternating k-linear forms*. Journal of Algebraic Combinatorics,45,931–963. https://doi.org/10.1007/s10801-016-0730-6; https://arxiv.org/abs/1601.08115. The primary text's §2.3, equation(3) and Note7, identifies the upper radical with a Grassmannian section by the contraction kernel. For n≥9 the codimension3 assertion also follows immediately from this linear-section dimension argument; the n=8 boundary, real disjoint-conjugate choice, and extension formulation require the additional argument supplied in the candidate.

### Optional presentation points

The sentence about zeros of number-field zeta functions at line97 is correct but introduces an unexplained comparison that is not used later. The torsor-composition/withdrawn-preprint paragraph at line136 is also factually correct; a newcomer does not yet know why that detour matters. Either can remain if it serves the editorial history, or be shortened without changing a proof. The Rössler–Schröer bibliography entry could include its published reference, *Algebraic Geometry*9(1) (2022),93–121. These are not grounds for blocking integration. The AI provenance disclosure is explicit and consistent; this reviewer does not request its removal.

## 3. Complete statement coverage

The source contains eighteen numbered theorem/lemma/proposition environments: the original seventeen and the added F27 proposition. The table identifies each by its stable TeX label, avoiding confusion with original numbering.

| Candidate number / label | Statement lines | Proof lines | Result |
|---|---:|---:|---|
| 1 `thm-prescribed-albanese` | 28–34 | 313–355 | PASS, arbitrary complementary abelian factor and all algebraically closed extensions |
| 2 `thm-surface-two-three-factor` | 38–45 | 359–390 | PASS, both elliptic constructions and any additional factor |
| 3 `thm-surface-newton-fourfold` | 59–67 | 416–437 | PASS, both closed loci and all algebraically closed ground fields |
| 4 `thm-surface-algebraic-realization` | 71–73 | 441–467 | PASS, genuinely nonconical open sets and full Picard schemes |
| 5 `thm-surface-newton-fivefold` | 77–89 | 469–505 | PASS, all13 polygons,7 positive, no supersingular factor example |
| 6 `thm-surface-computable-newton` | 93–95 | 534–564 | PASS, polygon and individual-isogeny tests, divisor variant, numerical table |
| 7 `thm-surface-higher-dimensional` | 102–117 | 604–654 | PASS, each defining line bundle in the cone, exceptional(s,g)=(3,5),(3,6) |
| 8 `prop-surface-linear-saturation` | 121–123 | 719–735 | PASS, every codimension3 subspace, disjoint pairs, real construction |
| 9 `prop-surface-domination-extension` | 127–129 | 737–751 | PASS, smooth connected kernel, full Picard and unrestricted domination exclusion |
| 10 `lem-four-plane` | 152–158 | Same block | PASS, including n=4 |
| 11 `lem-surface-arbitrary-complement` | 160–201 | Same block | PASS, b=0, b=1 and b≥2 distinguished correctly |
| 12 `lem-dominating-irregularity` | 205–273 | Same block | PASS, smooth proper, arbitrary-dimensional and inseparable dominators |
| 13 `lem-symmetric-realization` | 280–294 | Same block | PASS, dominant polynomial map and dense cone grid |
| 14 `lem-incidence-surface` | 296–311 | Same block | PASS, embedded connected surface, group-scheme isomorphism |
| 15 `prop-surface-ordinary-fourfold-boundary` | 392–400 | Same block | PASS, linear facts need E2 credit |
| 16 `prop-f27-isogeny-contrast` | 510–532 | Same block | PASS, both Frobenius polynomials and different invariant spaces |
| 17 `lem-surface-stabilizer-witness` | 573–602 | Same block | PASS, exact integral certificate reproduced |
| 18 `prop-domination-four-plane-sharp` | 656–717 | Same block | PASS, both exact positive Chern numbers reproduced |

Detailed machine-readable rows cover the entire791-line source, including lines between environments, all explanatory claims, every numerical table, references and provenance. Those rows are a ledger of the review, not a claim that a program formally verified the proofs.

## 4. The central Hodge obstruction

Lines205–273 deserve special emphasis because every domination conclusion depends on them. The proof does not assume that a hypothetical lifting carries the rational map, the Albanese morphism, a polarization, or the chosen subspace of H¹.

First, a dominant morphism f:Z→X of smooth connected proper varieties injects rational étale cohomology. A closed point of its generic fibre has closure C of dimension dimX with f_*[C]=e[X], where e is a positive integer. The projection formula and Poincaré duality give injectivity; e is invertible in Qℓ even if f is inseparable. This handles differing dimensions and does not require Z to be projective.

For a rational map from Y, its composite to Alb(X) extends across the indeterminacy on smooth Y. The degree-one Albanese comparison, obtained from the reduced connected Picard scheme and Kummer theory, produces an injection j:H¹(X)→H¹(Y). A smooth projective alteration of the proper graph gives compatible pullbacks a*j=f* on H¹; properness of the graph means the projective compactification occurring in the alteration theorem does not leave unwanted boundary in the source over that graph. Injectivity of a* and f* then proves that the 2s-fold products of W=jH¹(X) span a **nonzero** line L in H²ˢ(Y). Their alternating form has exactly the original incidence property. This is the whole top-product statement needed later, not merely a nonzero selected coefficient.

If Y lifts smoothly and properly, its cohomology ring is the scalar extension of the rational cohomology ring of a smooth proper complex variety. The incidence condition on W and the requirement that its top products have exactly one-dimensional nonzero image are constructible conditions over Q on Grassmannians. Existence over Q̄ℓ therefore implies existence over Q̄ and then C. This argument transports a witness in the ring; it does not pretend the original W or L is a Hodge substructure.

Writing b₁(Y)=2q, both W∩H¹⁰ and W∩H⁰¹ have dimension at least2g−q. If either intersection has the prohibited r-plane size, absence of the incidence forces a nonzero top product with at least s+1 factors of that type. Since all top products lie in the same line, the two types force

\[
 L\subset F^{s+1}H^{2s}(Y_\mathbf C)\cap\overline{F^{s+1}H^{2s}(Y_\mathbf C)}=0,
\]

contradicting nonvanishing. Purity applies to smooth **proper**, possibly nonprojective, complex algebraic varieties (Deligne,1971, Corollary3.2.15(i), printedp39). Thus the use of proper lifts, arbitrary source dimension and inseparability is justified. The numerical conclusion is q≥2g−r+1; substituting the chosen r reproduces every stated bound.

Adverse cases checked: dimension drops in the rational graph, positive relative dimension, purely inseparable dominance, p=2, ℓ=2 with p≠2, nonprojective smooth proper Y, nonreduced Pic⁰(Y), and subsequent algebraically closed field extensions. Coefficients remain characteristic zero, so none of the alternating-form or denominator arguments changes when p is small. A nonreduced Pic⁰(Y) does not alter its rational Tate module.

## 5. Realization, connectedness and the entire Picard scheme

### Divisor-generated classes and every defining bundle

For d=g−2, the map e_d:M^N→P_d is dominant for sufficiently large N. The block specialization using d-th roots of unity isolates a nonzero scalar multiple of a sum of d-th powers. Powers span the degree-d symmetric algebra in characteristic-zero coefficients, hence their images span P_d. A rational basis chosen within a small convex subcone of the prescribed ample cone yields a positive integer grid of very ample line bundles; that grid is Zariski dense. Consequently the inverse image of the desired open set contains a tuple for which **every individual L_j** has its numerical class in the prescribed cone.

On A×P^{N−d}, take the N general divisors L_j⊠O(1). Bertini gives a smooth integral complete intersection of dimension2. The associated matrix has N rows and N−d+1 columns. The next rank-drop stratum has codimension2(d+1)>g, so it is absent for a general choice. Where a maximal relevant minor is nonzero, solving the matrix equations identifies the unique projective kernel with the image determinantal locus. These charts prove that projection is a closed immersion, not only a generically one-to-one map. Pushforward of the complete-intersection class is exactly e_d(c₁L_j).

For P∈Pic⁰(A), the negative columns of the Koszul resolution consist of (P⊗L_I^{-1})⊠O(−u). Ample line-bundle vanishing on A, Serre duality, and the projective-space calculation put every nonzero cohomology term in total degree at least g+(N−d)−N=2. Thus H⁰ and H¹ restriction are isomorphisms uniformly in P. Nontrivial P has no global section; this excludes all nonidentity geometric points in the kernel of Pic⁰(A)→Pic⁰(S). The tangent map is also an isomorphism by H¹. The kernel is therefore trivial as a group scheme, including its infinitesimal part. A proper monomorphism is a closed immersion; its image has dimensiong, while the target tangent space has dimensiong, forcing the connected target smooth and equal to the image. Duality then identifies the actual Albanese morphism up to translation.

For the higher-dimensional theorem, replace d by c=g−s. The same construction gives dimension s, and the critical inequality is

\[
 2(c+1)>g \quad\Longleftrightarrow\quad g>2s-2.
\]

It holds at the stated boundary g=2s−1. The Koszul total-degree lower bound becomes s≥3, so H⁰ and H¹ remain unchanged. This establishes the candidate's stronger line-bundle formulation; it is more precise than the independently frozen vector-bundle/determinant-direction version, and is not being accepted merely because that earlier proof existed.

### Arbitrary algebraic classes and nonconical open sets

Kleiman's preparation theorem is applied to an integral cycle from a scaled lattice spanning the algebraic-class space. The factorial needed in the Chern-class preparation does not obstruct Zariski density of that lattice. Lower Chern classes are scalar multiples of powers of the polarization; the selected top Chern class is the prescribed multiple of the cycle plus n₀h^c. Twisting produces a polynomial family

\[
 F_c[Z]+P(t)h^c,
\]

whose leading coefficient is nonzero, after adding trivial summands if necessary. At a root of P over the coefficient algebraic closure, this family meets the specified nonempty open set. Its inverse image is therefore a nonempty open subset of the affine line, so every sufficiently large integer outside finitely many exceptions works. This is why the argument applies to **nonconical** open sets. It never replaces membership by membership of a scalar multiple.

For large twist, uniform first-jet separation allows a determinantal smoothness argument in every characteristic. The second rank-drop locus has codimension2(c+1)>g. At the expected first rank-drop locus, failure of derivative surjectivity imposes total codimension g+1 in the space of values and first derivatives, so a general section avoids it. The incidence variety projects isomorphically to the smooth surface. Uniform Serre vanishing over Pic⁰(A) puts negative Koszul columns in total degree≥2, proving the same full Picard assertion. A positive leading intersection number ensures the surface is nonempty, and H⁰(O)=k gives connectedness. Finite presentation gives descent to a finite field when the ground field is F̄p. No separability assumption, conicality hypothesis, or reduced-Picard substitution has been smuggled into this proof.

## 6. Supersingular factors and small elliptic complements

The four-plane incidence imposes C(4,4)+C(4,3)(n−4)=4n−15 conditions on a fixed plane, one more than dimGr(4,n)=4n−16. The incidence image is closed, hence proper, including n=4. On a supersingular abelian variety, the quaternionic endomorphisms of a supersingular elliptic curve act faithfully on H¹; over Qℓ their algebra is M₂(Qℓ). Pullbacks of point classes through the resulting homomorphisms span all cross terms in H² of powers. Products span every even degree, and isogeny pullback remains invertible on rational cohomology even for inseparable isogenies.

For an arbitrary complementary factor of dimension b≥2, the form t₀+ω² forces the projection of an incident plane to the supersingular part to have dimension≤3 and its other projection to have dimension≤b. The b=1 argument needs t₀+αω: omitting this mixed term would fail. At an alleged five-plane, the intersection with the core has dimension3; testing core and complementary arguments forces the impossible isotropic configuration. The b=0 case is the original incidence. The resulting prohibited dimension b+4 gives b₁(Y)≥4a+2b−6. Since b₁(S)=2(a+b), the gap is2a−6≥2, including a=4.

For smaller supersingular factors, torus-fixed-plane reduction is legitimate because a nonempty projective invariant closed incidence fibre contains a torus-fixed point. In the independent elliptic directions, the critical plane choices have dimensions6 or4 on the supersingular side; the extra mixed forms impose3b or b independent conditions, giving the stated thresholds b=3 or5. For a repeated ordinary CM elliptic factor, Hermitian divisor classes span all coefficient matrices αᵢⱼ. For a fixed split profile s, each matrix imposes b²−s(b−s) independent vanishing conditions. At (a,b)=(3,2), the minimum is9 versus parameter dimension8; at(2,3), it is7 versus6. These strict inequalities prove properness of every incidence image.

An arbitrary additional abelian factor is then treated by the same polarization-complement argument, retaining the2-unit gap. The trace-one ordinary elliptic curve used later exists in every p, including2; α²−α+p has distinct ordinary valuations0 and1, and its imaginary quadratic field has p split. There is no hidden restriction to p≥5 or to pairwise nonisogenous elliptic curves.

The ordinary fourfold boundary and the two adjacent binary cases have been checked directly. Four hyperplanes meet the Klein quadric; in the general case they give two complementary planes. On a6-space a symplectic pencil has complementary common Lagrangians. The three-form case can be reduced to three symplectic eigenplanes and bilinear equations on (P¹)³; a general projective automorphism has two distinct fixed points, supplying complementary solutions. Closedness then treats degenerations. These correct elementary proofs are compatible with, but should credit, the older results in E2.

## 7. Newton classifications and the explicit F27 comparison

### Fourfolds

The eight admissible polygons are exhaustive by slope denominator and multiplicity. Except for the mixed-thirds polygon, centered weights have three blocks−h,0,h. The fixed split, Klein-quadric and symplectic-pencil arguments place the whole allowed coefficient space in Z₂,₂. In the exceptional mixed-thirds case the weights are−3,−1,+1,+3 with dimensions1,3,3,1. A general mixed pairing identifies the two3-spaces dually. The remaining operator on their exterior squares is diagonalizable on a dense open; the exterior-square action of GL₃ permits the required normal form. The displayed splitting then puts every allowed monomial, including the two exceptional volume terms, in bidegree(2,2). Closure handles nongeneric coefficients.

For arbitrary algebraically closed k, spread the abelian variety and the finitely many cycles, make their components flat, and choose a closed point in the nonsupersingular open. Smooth proper base change and specialization of cycle classes identify the tensor up to basis and Tate-line scaling. Both loci are invariant under these changes. Thus no Tate converse is needed in the negative direction. Supersingularity supplies the positive direction through divisor products.

### Fivefolds

There are six ordinary/central polygons, three with thirds, two with quarters, and two with fifths. The negative cases have the asserted fixed splitting or belong to its closure. The positive thirds cases use a simple threefold over F_{p³} with Weil number pα, where α²−α+p=0; the local Honda–Tate denominator is3, so the simple dimension is3. Combining m ordinary elliptic copies and2−m supersingular elliptic copies yields weights(−3,−1,0,1,3) of dimensions(m,3,4−2m,3,m). The normalized parameter has infinite order, proved by its nonzero p-adic valuation.

All weight-zero four-monomials are divisor products except the terms with three entries of weight±1 and one of weight∓3. Those terms come from an abelian fourfold factor, exactly within Broe's Theorem1.1. Hard Lefschetz and trace duality transfer the full invariant space to surface trace forms. The profile codimensions are independent coordinate conditions. The one-dimensional choice in the2-dimensional zero block when m=1 does not change those equations; subtracting it from the parameter dimension is justified by the SL₂ symmetry. All profile margins are strictly positive; their complete distributions were independently reproduced below.

### F27 proposition

The threefold polynomial (T²−3T+27)³ has the required Honda–Tate centre and index. The elliptic curves descend from trace1 and trace2 curves over F₃; their F27 traces are−8 and−10. For the first product, normalized eigencharacters are z^{±1} with multiplicity3 and z^{±3} with multiplicity2. Its invariant space has dimension50:46 balanced monomials and4 exceptional ones. The same positive-profile analysis applies.

For the second product, squaring normalized eigenvalues puts them respectively in Q(√−11) and Q(√−2). These quadratic fields are distinct. A torsion multiplicative relation can be raised to kill its torsion and conjugated in only one field; nonzero3-adic valuations then force both exponents to vanish. The two characters are independent. The resulting46-dimensional invariant space is balanced separately in both pairs, hence entirely split. This proves an isogeny-class distinction within one Newton polygon; no slope-only criterion is incorrectly being applied to the individual varieties.

## 8. The general finite criterion and its deep input

For g≤3 the answer is negative, as the source explicitly states. For g≥4, centered slopes determine an integer-weight coefficient space of zero-weight four-tuples. This is a necessary upper bound for geometric Tate classes by Frobenius, and spreading to the generic constant-Newton stratum transfers the negative conclusion to arbitrary algebraically closed k.

For the converse, choose α²−α+p=0 and an even common multiple N of all denominators. For a lower slope s set π_s=α^{N(1−s)}\barα^{Ns}. It is an integral Weil p^N-number; its centre is the quadratic field because its two p-adic valuations differ. The Honda–Tate index equals the reduced denominator of s. Taking the required copies and a supersingular central factor realizes exactly the required weights in every characteristic. Infinite order of the single normalized parameter ensures that the invariant space is exactly the zero-weight space, not merely contained in it.

Here the proof uses the **full Tate theorem for abelian varieties over finite fields**, stated as Theorem3.1 in Milne's December5,2026 note. The CM Hodge inputs are OpenAI's October6,2026 Theorem1.1 and van Hoften–Sempliner's TheoremI, version2. The latter explicitly credits and follows the OpenAI argument; the manuscript credits this accurately. Milne's1999 Theorem7.1 is the CM-to-Tate implication. These are imported results, not independently reproved in this audit. Their actual primary statements, chronology and applicability were checked. At the stipulated mathematical date this is an explicit theorem dependency, not an unacknowledged conjectural assumption. The fourfold and fivefold classifications have their separate earlier proofs and do not depend on this general full-Tate direction.

For the divisor variant, the allowed tuples are exactly those pairable into opposite weights. The larger torus scaling each opposite pair independently preserves the polarization and hard Lefschetz. Tate's divisor theorem supplies all needed pair classes. Thus this variant is genuinely independent of full Tate.

For each fixed profile, the incidence is a constant-rank vector bundle over a product of Grassmannians. Its projection to the coefficient space is proper. At a coordinate plane the derivative has one row per allowed quartet meeting the plane in at least3 entries; its columns replace an in-plane basis index by an out-of-plane index of the same weight. In characteristic zero, this projection is dominant exactly when the generic derivative has full row rank. Properness makes its image then the whole coefficient space. If no profile dominates, finitely many proper closed images cannot cover an affine space. This proves the exact finite rank criterion, including the c=0 case.

For an individual Frobenius polynomial, the connected Frobenius torus is determined by eigenvalues modulo roots of unity, and allowed quartets are those whose normalized product is torsion. These are exact finite algebraic-number computations. The candidate correctly uses those characters, not just one selected p-adic valuation. Repeated eigencharacters and arbitrary isogenies do not alter the test.

## 9. Independent exact arithmetic

The reviewer wrote `record/REFEREE09_INDEPENDENT_EXACT_CHECKS.py` from the mathematical descriptions, without reading an author program. SHA256: `b5eb8c3d035c565085bf05259bb6ee1027bd88094b5c8707725b9bfab2ad6250` (9,260 bytes). Its complete result is `record/REFEREE09_INDEPENDENT_EXACT_RESULTS.json`, SHA256 `2bd5952d2b01f18109b2df7cb8a0bdb6ed992c74ec66d5fa96388f654a5a8b43` (328,019 bytes). These are reproducible exact computations, not formal proofs of the surrounding geometry.

### Stabilizer and Chern numbers

The eight stabilizer determinants in the stated block order are

`−1290240, −230400, −2073600, −921600, −11289600, −8294400, −3686400, −2073600`.

Their residues modulo101 are `35,82,31,25,79,23,100,31`. Every entry matches the manuscript. The row-selection signs, replacement convention, XOR blocks, and the diagonal block were independently reconstructed. The involution D↦(trD/4)I−D in dimension8 correctly converts the covariant/contravariant actions.

The exact Grassmannian localization sums were evaluated with rational arithmetic for two distinct weight lists, t_i=i and t_i=i²+7. Both give:

| g | Integral | mod1009 | mod10007 |
|---:|---:|---:|---:|
| 5 | 785148 | 146 | 4602 |
| 6 | 1408575168 | 69 | 9862 |

The bundle roots h−t_j−t_k and the tangent denominator were checked against det(U*)⊗Λ²Q*. The dimensions are20 and28, matching the indicated Chern insertion. Positivity proves nonvanishing, so every section has a zero. The alternative Schur coefficient and Newton recurrence displayed in the source were checked algebraically; the numerical reproduction reported here is the independent exact localization calculation, not an assertion that both displayed algorithms were separately executed.

### Fivefold profile margins

| m | Coefficient dimension | Profiles | Complete distribution of c−d′ |
|---:|---:|---:|---|
| 0 | 64 | 14 | 5(2),7(2),9(2),10(3),12(1),14(2),17(2) |
| 1 | 30 | 38 | 1(4),2(2),3(5),5(7),6(8),8(8),10(4) |
| 2 | 50 | 28 | 2(4),6(2),8(6),9(6),11(8),12(2) |

### Newton counts

| g | All polygons | Positive for algebraic classes | Positive for divisor products | Unresolved decisions |
|---:|---:|---:|---:|---:|
| 4 | 8 | 1 | 1 | 0 |
| 5 | 13 | 7 | 5 | 0 |
| 6 | 20 | 11 | 8 | 0 |
| 7 | 31 | 17 | 13 | 0 |
| 8 | 47 | 26 | 20 | 0 |
| 9 | 70 | 40 | 31 | 0 |
| 10 | 103 | 63 | 47 | 0 |

Every affirmative decision is certified by structural rank deficiency for every profile: too few columns, a zero row, or an insufficient maximum matching in the nonzero pattern. Every negative decision has either no incidence equations or an explicit nonzero maximal minor after specialization modulo1009. The stored row gives the profile, deterministic trial, pivot columns and nonzero determinant. The specialization values are generated from the first8 bytes of SHA256 of the fixed string beginning `P09-referee-v1`; this merely selects integers. **No failure to find full rank by sampling is used as evidence of deficiency.** Therefore the table is not a Monte Carlo conclusion.

## 10. Higher forms, exceptional ranges and linear sharpness

For a fixed r-plane, the number of independent conditions on a2s-form is the sum of C(r,i)C(2g−r,2s−i) over i≥s+1. For r=s+1, the comparison reduces to C(m,s−1)>(s+1)m, with m=2g−s−1. At g≥2s−1 the only failures are s=3,g=5,6. Choosing r=5 there imposes55 or112 conditions, exceeding the corresponding Grassmannian dimensions25 or35. Thus the chosen open sets are nonempty. The realization and Hodge arguments give exactly4g−2s in general and4g−8 in the two exceptions. All inequalities are strict at the asserted nonliftability boundaries.

The Chern calculation proves that r=4 cannot replace r=5 in those two exceptional cases: every six-form has an incident four-plane. No existence of a dominating variety is inferred from this linear obstruction disappearing.

For the separate four-form saturation proposition, fix codimension3 W and write W=P⊕R, V=W⊕S, dimP=dimS=3, dimR=n−6≥2. The derivative of the incidence section on Gr(3,W) is a map R³→R*⊕S*. Three skew forms on R with zero common kernel give a surjection to R*: one symplectic form suffices in even dimension; in odd dimension≥3 use two maximal-rank forms with distinct kernel lines. Independently chosen two-P/one-R/one-S coefficients give every map R³→S*. Since the first kernel has dimension2dimR≥4, the second map can be onto there. This yields a surjective differential. The incidence is smooth, its projection proper, and the affine target irreducible; hence every form occurs.

Given one incident three-plane, apply the result in a complement to obtain a disjoint second plane. In the real case a projective-component argument gives one irreducible component meeting every codimension3 W. The open set of disjoint pairs in C×conjugate(C) is nonempty. Its real diagonal is Zariski dense: on a smooth analytic chart a polynomial identity in z and conjugate(z) has all coefficients zero. Hence a plane disjoint from its conjugate exists. A conjugation-stable complement then permits the two-copy construction; monomials have at most two entries from either incident plane, so the remaining covectors can be allocated to reach bidegree(2,2). Averaging with the conjugate preserves the pullback. This proves the real clause without a false assumption that an arbitrary incident plane has a disjoint conjugate.

The restriction n≥8 is substantive. At n=7, choose W of dimension4 and a four-form restricting to a volume on W; no3-plane in W can annihilate its contraction with all of W. Also, none of the linear extension constructions supplies rational Hodge classes, positivity, or a geometric dominator. The source correctly states that limitation.

## 11. The extension of van Dobben de Bruyn's seed

The candidate uses exactly Construction6.1 and Theorem6.3 of van Dobben de Bruyn: a surface X⊂J³ with the stated Picard property and the universal domination exclusion. This imported seed was read in the protected Proposition17 review, before candidate exposure. Its hypotheses include genus≥2 and supersingularity of the curve's Jacobian; no lifting of its maps is assumed.

For K=ker(A→J³) smooth connected and Y=A×_{J³}X, Y is smooth projective connected and both maps to J³ and X are torsors under the same constant abelian variety. Faithfully flat local triviality and translation invariance identify R⁰O and R¹O with the constant bundles k and H¹(K,O_K). In the low-degree Leray sequence for A→J³, the transgression vanishes because h¹(A,O_A)=dimJ³+dimK. Naturality makes the corresponding transgression vanish for Y→X. The two Leray sequences give H¹(A,O_A)≅H¹(Y,O_Y).

For P∈Pic⁰(A), a trivial restriction to Y first forces P|K trivial; dual exactness descends P from Pic⁰(J³). Its restriction to X is then trivial, forcing that descended bundle trivial. Thus geometric kernel points vanish, and the tangent isomorphism proves the full Picard-scheme isomorphism exactly as above. Smooth ample sections cut Y to a surface. Uniform Serre duality/vanishing preserves H⁰ and H¹ with all P twists at every cut down to dimension2, so the full Picard isomorphism survives. General cuts dominate X; equivalently, their ample intersections on the generic fibre have positive degree. A rational dominator of the resulting surface would compose to one of X, contradicting the seed theorem, after any algebraically closed extension.

No composition-of-torsors theorem is used. A single torsor and its base change suffice. Smoothness and connectedness of K are genuine hypotheses, and the source does not claim an arbitrary nonsmooth or disconnected isogeny kernel. DimensionK=0 reduces to the original seed and requires no cuts. A direct product with any abelian variety is included literally.

## 12. Current literature, imported results and novelty assessment

The search used both available search engines, with primary-source follow-up. Query families included prescribed Albanese/nonliftable surfaces; supersingular factors and fourfolds; smooth cycle realization with Picard preservation; four-linear forms, incident3-planes and isotropic subspaces; and the precise December2026 Tate/Hodge claims. Searches excluded the identified project workbench where appropriate so that an indexed copy of this manuscript was not counted as prior independent work. Absence of a search hit is not a proof of novelty.

The central novelty claim remains supported within the examined literature: the construction prescribes broad families of actual Albanese embeddings with the full Picard scheme and quantitative restrictions on every liftable smooth proper rational dominator. No examined primary source already supplies that complete assertion, its seven-of-thirteen fivefold classification, the finite polygon criterion, or the explicit F27 isogeny-class contrast. Classical realization, stabilizer and common-isotropic ingredients must remain credited; the report does not assign originality to them.

Primary comparisons and locators:

1. **Van Dobben de Bruyn (2021)**, *A variety that cannot be dominated by one that lifts*, Duke Mathematical Journal170,1251–1289, Construction6.1 and Theorem6.3, https://arxiv.org/abs/1902.07885. This is the antecedent for absolute domination exclusion and the explicit seed of the final proposition. It is not a theorem prescribing every supersingular fourfold as an Albanese embedding.
2. **Kleiman (1969)**, *Geometry on Grassmannians and applications to splitting bundles and smoothing cycles*, Publications Mathématiques de l'IHÉS36,281–297, Theorems5.2 and5.8, https://www.numdam.org/article/PMIHES_1969__36__281_0.pdf. The candidate correctly attributes the Chern-class preparation and smoothing mechanism. The uniform Picard calculation and nonconical-open conclusion are explicitly proved, not merely attributed to the old theorem.
3. **Rössler and Schröer (2022)**, *Moret-Bailly families and non-liftable schemes*, Algebraic Geometry9(1),93–121, TheoremA/5.1, https://people.maths.ox.ac.uk/rossler/mypage/pdf-files/MoretBaillyFamilies.pdf. The relevant theorem excludes projective lifts under d(p−1)≤g and p≥3. Its Albanese geometry is different from an embedded surface with the prescribed Picard scheme. The candidate retains the projective qualification correctly.
4. **Achinger and Zdanowicz (2017)**, *Some elementary examples of non-liftable varieties*, Proceedings of the American Mathematical Society145,4717–4729, Theorems2.1 and3.1, https://doi.org/10.1090/proc/13622. Blowups encode Frobenius or incidence configurations; the abstract and precise theorem scope do not duplicate the prescribed-Albanese claim. The arXiv title uses “schemes,” while the published title uses “varieties”; the candidate's published title is correct.
5. **Hu and Zhang (2026)**, *Non-liftable varieties via étale cohomology rings*, arXiv2607.18588v1, Theorem0.1 and Proposition2.5, https://arxiv.org/abs/2607.18588. Theorem0.1 states a simply connected example whose rational ℓ-adic ring has no Q-form; Proposition2.5 proves that ring property for the intermediate threefold. This is accurately distinguished from a first-cohomology trace obstruction preserving Albanese.
6. **Agugliaro (2026)**, *Examples for the standard conjecture of Hodge type*, Documenta Mathematica31,855–904, Theorems1.1 and1.3, https://ems.press/journals/dm/articles/14299434. Theorem1.3, printedp856, includes simple examples in every even dimension≥4 with Tate classes not arising from a CM lift's Hodge classes. The inequality≥4 was checked on an actual page image because the extracted text garbled it. This class-lifting obstruction does not imply the candidate's abstract surface nonliftability.
7. **Broe (2026)**, *The Tate conjecture for abelian fourfolds over finite fields*, arXiv2608.28651v1, Theorem1.1, §7, https://arxiv.org/abs/2608.28651. The primary statement is full codimension2 cycle-class surjectivity for every finite-field abelian fourfold, precisely the exceptional-coefficient input in dimension5. A later Broe–Jiang preprint, arXiv2611.30237, concerns further finitely generated fields; it is not needed for this proof and does not alter the attribution here.
8. **Milne (2026)**, *On the Hodge, Tate, and standard conjectures for abelian varieties*, December5, Theorem3.1, §§3.4–3.5, https://www.jmilne.org/math/xnotes/HTS.pdf. The exact full-Tate scope is confirmed. **Milne (1999)**, *Lefschetz motives and the Tate conjecture*, Compositio Mathematica117,45–76, Theorem7.1 with the author's corrections, https://www.jmilne.org/math/articles/1999b.html, is the credited implication.
9. **OpenAI (2026)**, *The rational Hodge conjecture for CM abelian varieties*, October6, Theorem1.1, https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf. The primary PDF and README were opened; this exact version states every codimension on every CM abelian variety. **Van Hoften and Sempliner (2026)**, *The Hodge conjecture for CM abelian varieties*, Hexagon2610.00259v2, TheoremI and §1.1.3, https://hexagonmath.org/2610.00259v2. Its version history gives October18 for v2; a separate page header is not a reason to change that date. Its express intellectual dependence on the OpenAI proof is acknowledged by the candidate.
10. **Antonyan (1981)**, *Classification of four-vectors of an eight-dimensional space*, Trudy Seminara Vektornogo i Tenzornogo Analiza20,144–161; Oeding translation, §§3.1–3.2, https://arxiv.org/abs/2205.09741. The Cartan subspace lies in the four-vector summand and its regular centralizer has zero intersection with sl₈. The candidate correctly presents generic trivial infinitesimal stabilizer as classical and its own tensor only as an explicit integral certificate.
11. **Goldstein–Guralnick (2007)** and **Cardinali–Giuzzi–Pasini (2017)**: precise overlaps and proposed credit are recorded in E2/E8. Their addition appropriately narrows any impression of novelty for the linear ingredients.
12. **Florence, Izquierdo, and Lucchini Arteche (2023)**, *On composition of torsors*, arXiv2206.14119v3, https://arxiv.org/abs/2206.14119, studies both positive and negative composition results for smooth connected groups. **Antei, Biswas, Emsalem, Tonini, and Zhang (2019)**, *Nori fundamental gerbe of essentially finite covers and Galois closure of towers of torsors*, Selecta Mathematica, arXiv1706.00739v2, concerns finite group schemes. The withdrawn arXiv1606.08671 explicitly records its replacement by that five-author article. These status claims were checked on the primary arXiv records; neither is an input to the candidate's torsor proof.

Further primary foundations used and checked for scope are de Jong(1996), Theorem4.1 on alterations; Deligne(1971), Corollary3.2.15(i) on purity; Milne's AV I10.15,11.1(c),12.1; Tate(1966), Theorem4 for divisor classes; Waterhouse(1969), §2 for Honda–Tate dimensions and local invariants; Katz(1979), Theorem2.3.1 and Corollary2.3.2 for Newton specialization; SGA6, exposéX, (7.13.10)–(7.13.12) for cycle specialization; Edidin–Graham(1998), Theorem3 for localization; and Darondeau–Pragacz(2017), Theorem1.1 for the stated Gysin formula. Bertini is valid in arbitrary characteristic for these very ample linear systems; Stacks Tag0G4G explicitly gives smooth irreducible hyperplane sections of smooth projective irreducible varieties of dimension≥2.

The review checks the applicability and actual stated scope of imported primary theorems. It does not claim to supply independent proofs of CM Hodge, full Tate, alterations, or all classical comparison theorems. No journal-referee or human endorsement of any AI-produced result is inferred from its availability online.

## 13. Separate newcomer reading

This was a first reading of the complete candidate, after narrower protected statement-only work. The opening now explains the actual problem: imposing nonliftability while prescribing the Albanese embedding. The numerical example for a supersingular fourfold makes the gap immediately visible. Definitions of a lift, the entire Pic⁰, translation in the Albanese embedding, coefficient-field algebraic closure, and the difference between a stratum and an isogeny class all appear before they are needed.

The proof overview correctly identifies the two hard transitions: preserving the Picard scheme while realizing a class, and extracting a Hodge contradiction without lifting the rational map or the chosen subspace. The dependency order is sensible. The “Proof idea” paragraphs are useful because they state what each ensuing calculation must achieve. The nonconical polynomial argument is intelligible in its present form and the full Picard proof explicitly deals with both points and tangent directions. The added F27 example makes the distinction between the polygon test and the individual-isogeny test concrete.

The densest passages are the exceptional fourfold normal form, the three fivefold profile tables, the generic Jacobian criterion, and the real-conjugate component argument. They are complete enough for a specialist to reconstruct each step. The numerical certificates are fully specified in the body rather than relegated to an inaccessible code claim. The higher-dimensional statement's phrase “defining line bundles” is explained before its statement and actually proved for each bundle. The closing scope distinguishes a linear bound from an actual dominating variety and isolates the stronger van Dobben de Bruyn extension.

The modest edits E3–E7 would make the exposition more literal. There is no unexplained quotient, hidden conical assumption, silent reduced-Picard replacement, missing source characteristic restriction, or unsupported change from morphisms to rational maps. No wholesale rewriting or further stylistic polishing is recommended. A reader still needs graduate algebraic geometry, étale cohomology and abelian varieties; that is appropriate for the intended research audience.

## 14. Remaining gate and artifact discipline

The source was not modified. The protected reports were not rewritten. Only this referee text, the review ledger, own computation files and freeze metadata are written as deliverables. Third-party PDFs and extracted source text remain outside the deliverable tree in the reviewer's temporary source directory. The downloaded-source metadata distinguishes successful retrievals from errors; no vanished temporary file is claimed to survive an earlier executor reset.

**Remaining gate:** apply the accepted citation/editorial changes, bind the next candidate by hash, compile, and inspect every actual rendered page. This report is the completed proof/statement/literature/newcomer gate for candidate01, not a substitute for that final visual gate.
