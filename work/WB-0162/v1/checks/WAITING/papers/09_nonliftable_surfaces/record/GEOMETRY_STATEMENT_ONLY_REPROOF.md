# Paper 09: protected geometry statement-only re-proof

## Decision and scope

This report supplies complete proofs of the geometric assertions in original statements 1, 7, 10, and 14, under the neutral definitions in the supplied packet. All four geometric assertions pass. Two wording points should be made explicit: in statement 7 the supersingular factor has dimension two or three, whereas the multiplicity of the Newton slope 1/2 is respectively four or six; in statement 14 the defining construction is a degeneracy locus of sections of an ample vector bundle, with its ample twisting direction prescribed. It is not necessary to assert that the variety is a complete intersection of divisors.

A separately labelled strengthening at the end proves that the conical hypothesis in statement 10 can be omitted. The actual classes of smooth connected surfaces with the stated Picard property are Zariski dense in the full algebraic-class span.

The only paper09 manuscript material read was MAIN_STATEMENTS_GEOMETRY_ONLY.md, 5,557 bytes, SHA-256 95f11f99b627ad30922d9ae5d8d335b0b6c5a0133b477daf8981576079e7ed2b, independently hashed at 2026-12-07T02:45:40.725010+00:00. No original paper09 proof, source, notes, programs, bibliography, root proof report, or other worker's proof was read. The exposure appendix discloses an unsolicited public-search snippet about a related Kleiman construction. Accordingly, the realization portion is not described as wholly unexposed to publicly indexed explanatory material. That snippet was not opened, and no workbench page was opened.

Reviewer: GPT-6 Astra Pro, /root/albanese_cd_independent; inherited effort setting, exact setting not exposed. This is a same-model mathematical audit, not human verification, different-model verification, or formal verification. No computational proof is claimed.

## 1. Notation and precise imported facts

Write F for an algebraically closed characteristic-zero coefficient field containing the relevant rational ell-adic coefficients. Tate lines are trivialized once; none of the incidence conditions depends on that trivialization. For an abelian g-fold A, write V=H^1(A,F). The exterior-algebra description of its cohomology and Poincaré duality identify a codimension-(g-s) class with an alternating 2s-form on V. All forms in this report are forms on H^1, not on tangent spaces in characteristic p.

The substantive imported facts are as follows.

1. Kleiman's Chern-class preparation and degeneracy-locus smoothing work in every characteristic: Kleiman (1969), Theorems 3.3, 5.2, and 5.8, especially pp. 290–291 and 296–297. Below, the preparation and the relevant smoothness and Picard arguments are given explicitly; no unspecified Lefschetz theorem for degeneracy loci is assumed.
2. A rational map from a smooth variety to an abelian variety extends everywhere; Milne (1986/2022), Theorem 3.1, author-file p. 4. The same source gives exterior cohomology in Theorem 15.1, pp. 27–28, and the Rosati description of the rational Néron–Severi group in Proposition 17.2, p. 35.
3. For a supersingular elliptic curve the rational endomorphism algebra is the quaternion algebra ramified at p and infinity. Tate (1966), Theorem 2(d), pp. 140–141, and Waterhouse (1969), §4, pp. 536–540, record the finite-field classification. This is used together with the standard Deuring fact that supersingular elliptic curves descend to the algebraic closure of the prime field. No higher-codimension Tate conjecture is used.
4. Smooth proper base change preserves rational ell-adic cohomology, products, traces, and classes specialized from cycles in a smooth proper family. For the cohomology isomorphism see the Stacks Project, Lemma 59.94.4, Tag 0GJT. For specialization of cycles and proper pushforward see §62.4, Tag 0H4H; these are combined with the standard cycle-class compatibility and projection formula.
5. Smooth proper complex algebraic varieties have pure Hodge structures, and products respect them: Deligne (1974), Theorem 8.2.4, pp. 38–39, and Corollary 8.2.11, p. 40. An algebraic codimension-c class has type (c,c). These statements apply to proper varieties without an assumption of projectivity.
6. Relative Chow's lemma is used over a DVR: Stacks Project, Lemma 30.18.1 and Remark 30.18.2, Tag 02O2. Uniform Serre vanishing is used over the Picard parameter space: Lemma 30.16.2, Tag 02O1.

The elementary linear-algebra and incidence arguments below are independently supplied. In particular, no Newton-polygon classification or other paper09 statement is used.

## 2. Chern-class preparation in a fixed ample direction

Let A be an abelian d-fold, H a fixed very ample line bundle, h=c_1(H), and 1<=c<=d. Let z be any integral codimension-c cycle, allowing negative coefficients. There is a rank-d vector bundle E such that, in rational Chow groups and hence in cohomology,
\[
 c_j(E)=a_jh^j\quad(1\le j<c),\qquad
 c_c(E)=(c-1)![z]+a_ch^c. \tag{2.1}
\]
The coefficients a_j are rational; their integrality is unnecessary here. The preparation can be made with integral Chern-class equalities by Kleiman's formulation.

Here are the details needed for existence. The leading Chern-character formula for a coherent sheaf supported in codimension c is
\[
 \operatorname{ch}_j(\mathcal O_Z)=0\ (j<c),\qquad
 \operatorname{ch}_c(\mathcal O_Z)=[Z].
\]
Form the virtual class
\(\xi=(-1)^{c-1}\sum n_Z[\mathcal O_Z]\).
Smoothness and projectivity provide finite locally free resolutions, so write \(\xi=[E_0]-[F_0]\). Choose a surjection \(H^{-u\,\oplus N}\twoheadrightarrow F_0\) with locally free kernel K. Then
\[
 \xi=[E_0\oplus K]-[H^{-u\,\oplus N}].
\]
Consequently the lower Chern characters of the actual bundle E_0⊕K are scalar powers of h, and its degree-c character has the prescribed leading term. The universal relation between Chern character and Chern classes gives (2.1), because the coefficient of \(\operatorname{ch}_c\) in \(c_c\), modulo expressions in lower characters, is \((-1)^{c-1}(c-1)!\).

If the resulting rank r exceeds d, twist sufficiently to obtain a globally generated bundle, choose r-d general sections, and untwist. Their failure to be independent would have expected codimension d+1, so a general choice gives a subbundle \(H^{-v\,\oplus(r-d)}\hookrightarrow E\). The quotient has rank d. Dividing the total Chern class by \((1-vh)^{r-d}\) preserves the form of (2.1). If the rank is below d, add trivial summands. This recovers the part of Kleiman's preparation actually required here.

For E(m)=E⊗H^m, the splitting principle gives
\[
 c_c(E(m))=\sum_{j=0}^c {d-j\choose c-j}m^{c-j}h^{c-j}c_j(E)
          =(c-1)![z]+P(m)h^c, \tag{2.2}
\]
where P is a nonconstant rational polynomial of degree c with leading coefficient \({d\choose c}>0\). All sufficiently large m are available. In particular there are infinitely many distinct values P(m).

For c>=2, the preparation also makes det(E) a power of H: a virtual sheaf supported in codimension at least two has trivial determinant, and all added or removed line bundles are powers of H. Thus det(E(m)) is a positive power of H for m sufficiently large. This will give a precise meaning to prescribed ample directions in statement 14.

## 3. Smooth realization and the entire connected Picard scheme

We prove a realization lemma that includes surfaces and the higher-dimensional construction.

**Realization lemma.** Let s>=2 and d>=2s-1, and set c=d-s. Given z and E as above, all sufficiently large m admit a smooth connected s-dimensional closed subvariety X⊂A with
\[
 [X]=c_c(E(m))=(c-1)![z]+P(m)h^c
\]
and with \(\operatorname{Pic}^0(A)\to\operatorname{Pic}^0(X)\) an isomorphism of group schemes.

Choose s+1 general global sections of E(m), hence a morphism
\[
 \mathcal O_A^{s+1}\longrightarrow E(m).
\]
Its rank-at-most-s locus has expected codimension d-s. The rank-at-most-(s-1) stratum has codimension
\[
 2(d-s+1)>d,
\]
because d>=2s-1. Global generation and the elementary matrix-rank incidence calculation imply that a general choice avoids that lower stratum entirely.

Put B=A×P^s, with projections p and q. The sections define a section of the rank-d bundle
\[
 \mathcal F_m=p^*E(m)\otimes q^*\mathcal O_{\mathbf P^s}(1).
\]
Its zero scheme is the incidence scheme of a nonzero vector in the kernel of the displayed matrix. Because the matrix has rank exactly s at every point of the degeneracy locus, that kernel is a line. Locally an invertible s×s minor solves for its projective coordinates, so the incidence projection is an isomorphism of schemes onto the degeneracy locus. This is stronger than a pointwise bijection.

For m sufficiently large, E(m) separates first jets on A. This follows by relative Serre vanishing applied to the square of the diagonal ideal on A×A. The bundle O(1) separates first jets on P^s. Products of sections then separate first jets of \(\mathcal F_m\) on B. At a fixed point of B, the condition that a section vanish and have nonsurjective derivative has codimension
\[
 d+((d+s)-d+1)=d+s+1>\dim B.
\]
The corresponding incidence over B therefore has image contained in a proper closed subset of the section space. A general section is regular and has smooth zero scheme of dimension s, in every characteristic. These conditions can be imposed simultaneously with avoidance of the lower matrix-rank locus. This is also the special case of Kleiman's twisted Schubert smoothness argument used here.

The class is computed without an unspecified degeneracy formula:
\[
 p_*c_d(\mathcal F_m)
   =p_*\sum_{j=0}^d p^*c_{d-j}(E(m))\,q^*\zeta^j
   =c_{d-s}(E(m)),
\]
where \(\zeta=c_1(\mathcal O_{\mathbf P^s}(1))\).
For m large this class is nonzero, since pairing its leading term with h^s is positive. Thus the zero locus is not empty.

It remains to prove the Picard assertion, including possible infinitesimal kernels. Let P range over all line bundles in Pic^0(A). Uniform relative Serre vanishing over the proper variety Pic^0(A), followed by Serre duality on A, gives, simultaneously for 1<=j<=d,
\[
 H^a\!\left(A,\bigwedge^j E^*\otimes H^{-jm}\otimes P\right)=0
 \quad\text{for }a<d \tag{3.1}
\]
once m is sufficiently large. Here \(\omega_A\simeq\mathcal O_A\). The uniformity in P is essential and follows by applying relative Serre vanishing to the Poincaré bundle on A×Pic^0(A).

The Koszul complex of the regular section has terms
\[
 \bigwedge^j\mathcal F_m^*
 =p^*(\bigwedge^j E^*\otimes H^{-jm})\otimes q^*\mathcal O(-j).
\]
For 1<=j<=s, every cohomology group of O(-j) on P^s vanishes. For j>=s+1, its only possible cohomology is in degree s. By (3.1) and Künneth, every nonzero cohomology group of a negative Koszul term occurs in degree at least d+s. Since j<=d, its total degree in the Koszul hypercohomology sequence is at least s. Therefore restriction induces
\[
 H^i(A,P)\xrightarrow{\sim}H^i(X,P|_X)
 \quad\text{for every }i<s. \tag{3.2}
\]
In particular H^0(X,O_X)=k, so X is connected. Smoothness then makes it integral. Also \(h^1(X,O_X)=d\), and the tangent map on Picard schemes is an isomorphism.

If P∈Pic^0(A) is nontrivial, H^0(A,P)=0: a nonzero effective divisor representing a numerically trivial line bundle would have positive intersection with h^{d-1}, which is impossible. Equation (3.2) shows that P|_X cannot be trivial. Thus the kernel of
\[
 f:\operatorname{Pic}^0(A)\longrightarrow\operatorname{Pic}^0(X)
\]
has only the identity as a geometric point. It is zero-dimensional and proper, hence finite. Its tangent space is zero by (3.2), hence it is étale; over the algebraically closed field it is therefore the trivial group scheme. The proper monomorphism f is a closed immersion. Its image has dimension d, while the tangent space of the target at the identity has dimension d. The target is consequently regular at the identity, hence smooth everywhere by translations. Its connected component has dimension d, and f is an isomorphism onto it.

Finally, duality between the reduced connected Picard variety and the Albanese identifies Alb(X) with A. For a chosen x_0∈X(k), the morphism x↦i(x)-i(x_0) is exactly the Albanese map under that identification. This proves the asserted embedding property, not merely an isogeny of Albanese varieties.

The preceding proof has used neither Kodaira vanishing in characteristic p nor an unproved Lefschetz assertion for an arbitrary ample-vector-bundle zero scheme.

## 4. Original statement 10

For surfaces, s=2 and d>=3 is precisely the range d>=2s-1 of the realization lemma. Let M be the F-span of algebraic surface classes and Ω⊂M the given nonempty conical Zariski open subset. Choose finitely many integral surface-cycle classes spanning M. The integer lattice in their span is Zariski dense: a polynomial over a characteristic-zero field vanishing on every integral grid point is zero, by induction on the number of variables. Consequently Ω contains an integral cycle class [z]. Since Ω is conical, it also contains \((c-1)![z]\).

The affine line
\[
 (c-1)![z]+t h^c
\]
is not contained in the closed complement of Ω, since its point at t=0 lies in Ω. Its intersection with that complement is therefore finite. Formula (2.2) gives infinitely many distinct points on this line, each realized for all sufficiently large m by a smooth connected surface with the full Picard-scheme property. One of them lies in Ω.

Over \(\overline{\mathbf F}_p\), the finitely many cycle components, bundles, morphisms, and sections used in the construction all descend to a finite extension of the prime field. Smoothness and the closed embedding can likewise be expressed over such a finite field, and the geometric Picard isomorphism persists. No assertion about a preassigned finite field is required. This proves every clause of original statement 10.


## 5. The liftable-dominator obstruction, including nonprojective dominators

Let X⊂A be a smooth connected projective s-fold whose map on connected Picard schemes is an isomorphism, and let t_X be its trace 2s-form on V=H^1(A,F). Suppose that a smooth proper variety Y over the algebraically closed characteristic-p field has a smooth proper mixed-characteristic lift and rationally dominates X. Write n=dim Y and b_1(Y)=2q. We prove that there exists a subspace U⊂V with
\[
 \dim U\ge 2g-q,\qquad
 t_X\!\left(\bigwedge^{s+1}U\wedge
                 \bigwedge^{s-1}V\right)=0. \tag{5.1}
\]

First, the composite rational map Y⇢X⊂A extends to a morphism Y→A by the extension theorem for abelian targets. Its image lies in the closed subscheme X, because that holds on a dense open subset of the integral Y. Hence it factors as a dominant proper morphism f:Y→X. There is no assumption that f, X, or A lifts.

Let \(\mathcal Y/R\) be a smooth proper lift, and replace R by its completion if necessary. We construct a cycle class on Y that is the specialization of an algebraic class on the generic fibre and whose pushforward to X is a nonzero multiple of [X]. This is the step needed when Y and its lift are not projective.

By relative Chow's lemma, choose a proper birational morphism
\(\pi:\mathcal P\to\mathcal Y\)
with \(\mathcal P\) integral and projective over R. It is flat over the DVR. Let L be relatively very ample on \(\mathcal P\). On both fibres put
\[
 \gamma_t=\pi_{t*}\big(c_1(L_t)^{\,n-s}\cap[\mathcal P_t]\big).
\]
Specialization is compatible with proper pushforward and intersection with a line bundle, so the algebraic class \(\gamma_\eta\) specializes to \(\gamma_0\in\mathrm{CH}^ {n-s}(Y)\).

At least one component of the special fibre of \(\mathcal P\), with positive multiplicity, dominates Y and hence X. On its generic fibre over X the ample class has positive top degree. All components and all ample intersection degrees contribute nonnegatively to the s-dimensional pushforward. Thus
\[
 f_*\gamma_0=m[X]\quad\text{for an integer }m>0. \tag{5.2}
\]
This positivity argument works for inseparable maps as well: the pushforward degree is the total degree, a nonzero integer in rational ell-adic coefficients.

The projection formula now gives an injective pullback on cohomology. Indeed, the correspondence
\(m^{-1}f_*(\gamma_0\cup-)\)
is a left inverse to f*. In particular H^1(A)→H^1(X)→H^1(Y) is injective, the first arrow being an isomorphism by the Picard conclusion.

Smooth proper base change transports the cohomology ring of Y and \(\gamma_0\) to the generic fibre. Descend the generic fibre and \(\gamma_\eta\) to a finitely generated characteristic-zero field and embed that field in C. If necessary use a common algebraically closed overfield of C and F to compare the coefficient spaces. In the resulting pure Hodge structure,
\[
 H^1(Y_\eta,\mathbf C)=H^{1,0}\oplus H^{0,1},
 \qquad \dim H^{1,0}=\dim H^{0,1}=q.
\]
Let U be the intersection of the transported V with H^{1,0}. Linear algebra gives
\[
 \dim U\ge \dim V+\dim H^{1,0}-\dim H^1(Y)=2g-q.
\]
The class \(\gamma_\eta\) has Hodge type (n-s,n-s). A product of s+1 elements of U, s-1 additional elements of H^1(Y), and \(\gamma_\eta\) has first Hodge index at least n+1, so its trace on Y is zero. On the other hand, (5.2) and the projection formula identify its trace restricted to V with m t_X. Since m is nonzero, (5.1) follows.

For completeness, purity for smooth proper nonprojective generic fibres can also be reduced to the projective case by a smooth projective birational model in characteristic zero; H^1 and the relevant algebraic-class pairing are transported by pullback and the degree-one projection formula. Deligne's stated proper version supplies the result directly.

Define the closed incidence locus
\[
 D^{(s)}_r(V)=
 \left\{t\in\bigwedge^{2s}V^*:
 \exists U\in\operatorname{Gr}(r,V),\
 t(\bigwedge^{s+1}U\wedge\bigwedge^{s-1}V)=0\right\}.
\]
It is closed because the evaluation condition is closed over the proper Grassmannian. For s=2 this is exactly D_r in the packet. If \(t_X\notin D^{(s)}_r(V)\), (5.1) implies
\[
 q\ge 2g-r+1,\qquad b_1(Y)\ge4g-2r+2. \tag{5.3}
\]
The argument and the closed-incidence exclusion survive every algebraically closed extension of the characteristic-p base field. This proves the required uniformity of all later nonliftability bounds.

## 6. Elementary incidence and torus lemmas

### 6.1. Dimension of the forbidden-form incidence

Let N=dim V. For a fixed r-plane U, choose V=U⊕W. The subspace
\(\bigwedge^{s+1}U\wedge\bigwedge^{s-1}V\)
has dimension
\[
 c_{s,r}(N)=\sum_{j=s+1}^{\min(r,2s)}
       {r\choose j}{N-r\choose 2s-j}. \tag{6.1}
\]
Indeed its basis consists of the degree-2s exterior monomials having at least s+1 entries from U. These impose independent linear conditions on t. Therefore
\[
 \dim D^{(s)}_r(V)\le
 {N\choose2s}-c_{s,r}(N)+r(N-r). \tag{6.2}
\]
Whenever \(c_{s,r}(N)>r(N-r)\), the forbidden locus is proper.

In particular, for four-forms and r=4,
\[
 c_{2,4}(N)=1+4(N-4)>4(N-4).
\]
There are consequently four-forms outside D_4 on every vector space of dimension at least four.

### 6.2. A symplectic square

Let ω be a nondegenerate alternating two-form on a vector space of dimension 2b. If K has dimension at least three, then
\[
 \omega^2(\bigwedge^3K\wedge V)=0
 \quad\Longleftrightarrow\quad \omega|_K=0. \tag{6.3}
\]
The reverse implication is immediate. For the forward implication, suppose k_1,k_2∈K have ω(k_1,k_2)≠0. Replace a third independent k_3∈K by its projection orthogonal to the span of k_1,k_2. It remains nonzero. Choose v orthogonal to that span with ω(k_3,v)≠0. Then
\(\omega^2(k_1,k_2,k_3,v)=2\omega(k_1,k_2)\omega(k_3,v)\ne0\),
a contradiction. The coefficient field has characteristic zero, including when the geometric characteristic is two.

### 6.3. Torus reduction

If a torus preserves t, it preserves the projective variety of r-planes witnessing membership in D_r. Taking the limit of such a plane under a one-parameter subgroup gives another witnessing plane fixed by that subgroup. Distinct weights force it to split into its intersections with the weight spaces. This follows directly by properness of the Grassmannian; it does not require the original plane to be stable.

We use two instances: weights 0 on a designated W and distinct pairs of weights ±j on symplectic two-planes; and weights 0,+1,-1 on W,X,Y respectively. In the latter instance the limiting plane is R⊕P⊕Q with R⊂W, P⊂X, Q⊂Y.

### 6.4. Adding an arbitrary abelian factor at a cost of its dimension

Suppose \(t_0\in\bigwedge^4W^*\setminus D_r(W)\), r>=3. Let θ be any nondegenerate two-form on W, and let ω be a symplectic form on a 2b-dimensional space C. Put
\[
 t=t_0+\theta\wedge\omega+\omega^2
       \quad\text{on }W\oplus C, \tag{6.4}
\]
with the last term zero when b=1. Then
\[
 t\notin D_{r+b}(W\oplus C). \tag{6.5}
\]

For b=0 this is immediate. Otherwise assume a witnessing (r+b)-plane exists. Apply a symplectic diagonal one-parameter subgroup on C, trivial on W. The limiting plane is R⊕K, and K is spanned by chosen weight lines in C.

If K contains a symplectic pair and R is nonzero, evaluation on that pair, an element of R, and an arbitrary element of W makes θ(R,W)=0, impossible. If R=0 and K contains a pair, its dimension r+b>=3 and (6.3) gives a contradiction. Thus K is isotropic and dim K<=b. Hence dim R>=r. Evaluating t on three elements of R and one element of W shows that R witnesses \(t_0\in D_r(W)\), again impossible.

## 7. Which trace forms are algebraic?

For a supersingular a-fold B, all even cohomology classes are algebraic. Here is the precise unconditional input and deduction. Reduce by isogeny to E^a. With a product polarization, Rosati-fixed endomorphisms are quaternionic Hermitian matrices, of rational dimension
\[
 a+4{a\choose2}=2a^2-a={2a\choose2}.
\]
The Rosati description of NS and the injective divisor cycle-class map show that divisor classes span all H^2. The exterior-algebra description then shows that products of divisors span all even cohomology. By duality, every four-form on H^1(B), and every two-form viewed as a curve trace, belongs to the algebraic-class span.

For an arbitrary abelian b-fold C, a polarization supplies a nondegenerate curve trace ω, up to a nonzero scalar, and its surface trace is a nonzero scalar multiple of ω^2 when b>=2. These assertions follow by writing the polarization in a symplectic basis and expanding its powers. Rescaling the corresponding algebraic classes gives exactly the tensors needed in (6.4).

For a product of elliptic curves, each factor has its algebraic volume form ω_i. Thus the trace space contains
\[
 \tau+\sum_i\theta_i\wedge\omega_i+
              \sum_{i<j}c_{ij}\omega_i\wedge\omega_j, \tag{7.1}
\]
where τ is an arbitrary four-form on a supersingular factor and each θ_i an arbitrary two-form there.

Finally let O be ordinary with imaginary quadratic endomorphism algebra K, and let C=O^m. Over F, the two embeddings of K split H^1(C) into X⊕Y with dim X=dim Y=m. The Rosati-fixed matrices have dimension m^2, and their divisor classes span X^*⊗Y^*. Products span every balanced exterior bidegree: a basis monomial with r X-entries and r Y-entries is a product of r mixed two-forms. Duality therefore supplies every mixed two-form as a curve trace and every (2,2)-form as a surface trace. Consequently the algebraic trace space on B×O^m contains
\[
 \tau+\Theta+\rho,\qquad
 \Theta\in\bigwedge^2W^*\otimes X^*\otimes Y^*,\quad
 \rho\in\bigwedge^2X^*\otimes\bigwedge^2Y^*. \tag{7.2}
\]
In particular we may choose ρ to be the square of a symplectic form pairing X with Y. No assertion about unknown Tate classes is involved.

All these inclusions are invariant under isogeny. A finite isogeny, including an inseparable one, induces a rational ell-adic cohomology isomorphism, and pull-push is multiplication by its nonzero degree. Algebraic-class spans transfer under its algebraic pullback and pushforward. The trace form changes by the resulting linear isomorphism and a nonzero scalar, which preserve the forbidden-incidence conditions.

## 8. Original statement 1

Write \(H^1(B)=W\), \(\dim W=2a\). Choose \(\tau\notin D_4(W)\) by §6.1. It is an algebraic trace by §7. Choose nondegenerate algebraic curve traces on B and C and apply (6.4). This produces an algebraic surface trace on B×C outside D_{b+4}. Transfer it through the given isogeny to A.

The complement of D_{b+4} pulls back to a nonempty conical open subset of the algebraic surface-class span of A. Statement 10, already proved independently in §4, gives a smooth connected embedded surface S with that trace exclusion and the full connected-Picard isomorphism. Its inclusion is its Albanese map after translation and b_1(S)=2g.

Formula (5.3), with r=b+4 and g=a+b, gives every liftable smooth proper rational dominator the bound
\[
 b_1(Y)\ge 4(a+b)-2(b+4)+2=4a+2b-6.
\]
Since a>=4, this is strictly greater than \(2g=2a+2b\). Taking Y=S rules out a smooth proper lift. The argument after any algebraically closed extension is the same by the final paragraph of §5. This proves every geometric clause of original statement 1.


## 9. Original statement 7: independent elliptic factors

First take B supersingular of dimension a and m additional elliptic curves, with (a,m)=(3,3) or (2,5). Set W=H^1(B), and let ω_i be the volume form of the i-th elliptic factor.

When a=3, choose a nondegenerate two-form θ_0 on W and put τ=θ_0^2. By (6.3), a three-isotropic subspace for τ has dimension at most three, and a three-dimensional one is Lagrangian for θ_0. The Lagrangian Grassmannian has dimension six. For a fixed such R, the condition θ_i|_{Λ²R}=0 imposes three independent linear conditions on θ_i. Thus the incidence of a common Lagrangian for θ_0 and three independently chosen θ_i has dimension at most
\[
 3\dim(\bigwedge^2W^*)+6-9
 <3\dim(\bigwedge^2W^*).
\]
Choose θ_1,θ_2,θ_3 outside its closed image and also nondegenerate.

When a=2, choose any nonzero volume four-form τ on W. Its three-isotropic subspaces have dimension at most two. The Grassmannian Gr(2,4) has dimension four. Five independently chosen two-forms impose five independent scalar conditions on a fixed two-plane. The corresponding incidence therefore has image of codimension at least one. Again choose the θ_i nondegenerate and with no common isotropic two-plane.

For either case choose all c_ij nonzero and form the algebraic trace
\[
 t=\tau+\sum_{i=1}^m\theta_i\wedge\omega_i+
                      \sum_{i<j}c_{ij}\omega_i\wedge\omega_j.
\]
We prove \(t\notin D_{a+m}\). If a witnessing plane existed, a torus limit splits it into R⊂W and zero, one, or two weight lines in each elliptic factor.

If R is nonzero and both weight lines from factor i occur, evaluating on these two lines, an element r∈R, and arbitrary w∈W makes θ_i(r,w)=0 for all w. This contradicts nondegeneracy. If R=0, a plane of dimension a+m>m must include a doubled factor. Since a+m>=5, another factor is occupied. Evaluation on the doubled factor and a vector and its test dual in that other factor yields a nonzero c_ij, again a contradiction.

Thus R is nonzero and there are no doubled factors. Its dimension is at least a. The τ condition makes its dimension at most a, so dim R=a and exactly one line is present in every elliptic factor. Evaluation on two vectors of R, that line, and its dual forces every θ_i to vanish on Λ²R. This is precisely the common-isotropic-plane condition excluded above. The desired trace exclusion follows.

Any further abelian factor of dimension b is handled by §6.4, using r=a+m. The resulting trace lies outside D_g for the total dimension g=a+m+b. Statement 10 supplies the required actual embedded surface in the prescribed A, including when A is only isogenous to the product. Formula (5.3) yields
\[
 b_1(Y)\ge4g-2g+2=2g+2.
\]
Its own first Betti number is 2g, so it cannot lift. All field-extension assertions follow from §5.

## 10. Original statement 7: the two fivefold CM constructions

Work first without the optional further factor. In (7.2), choose τ as in §9 and choose
\(\rho=\omega^2\),
where ω nondegenerately pairs X and Y. The tensor Θ is allowed to vary freely in
\[
 \operatorname{Hom}(X\otimes Y,\bigwedge^2W^*).
\]
We now give every case in the generic-incidence argument.

### 10.1. Supersingular threefold times O²

Here dim W=6 and dim X=dim Y=2. A torus-fixed witnessing five-plane would have the form R⊕P⊕Q, where
\[
 \dim R+\dim P+\dim Q=5.
\]
The τ condition gives dim R<=3. Since ρ is a nonzero volume form on the four-dimensional X⊕Y, its three-isotropic subspaces have dimension at most two. Thus necessarily
\[
 \dim R=3,\qquad \dim P+\dim Q=2,
\]
and R is Lagrangian for θ_0.

If (dim P,dim Q)=(2,0) or (0,2), evaluation on two vectors of R and one vector from the occupied side, followed by a test vector from the other side, requires all four coefficient two-forms of Θ to vanish on Λ²R. For fixed R these are twelve independent linear conditions. The parameter space of R has dimension six. Hence a generic Θ avoids both cases.

If (dim P,dim Q)=(1,1), take nonzero p∈P and q∈Q. Evaluation on r∈R,p,q,w∈W gives
\[
 \Theta(p,q)(r,w)=0\quad\text{for all }r\in R,w\in W.
\]
Thus the alternating form Θ(p,q) has a kernel of dimension at least three. In dimension six an alternating form has even rank, so its rank is at most two. The rank-at-most-two cone in Λ²W* has dimension nine and codimension six. The pair (P,Q) varies over P¹×P¹ of dimension two, and evaluation at each fixed nonzero p⊗q is surjective onto Λ²W*. The bad incidence therefore has dimension at most dim(Θ-space)-6+2, strictly smaller than the full Θ-space. A generic Θ avoids this case as well.

The intersection of these finitely many nonempty open conditions is nonempty. Such a Θ gives \(t\notin D_5\).

### 10.2. Supersingular abelian surface times O³

Here dim W=4 and dim X=dim Y=3. The τ condition gives dim R<=2. By (6.3), the ρ condition gives dim(P⊕Q)<=3; when its dimension is three it is ω-isotropic. The five-plane dimension therefore forces
\[
 \dim R=2,\qquad \dim P+\dim Q=3,\qquad Q=P^\perp.
\]
The last orthogonal complement is taken in Y using the pairing X×Y.

For (dim P,dim Q)=(3,0) or (0,3), all nine coefficient two-forms of Θ must vanish on Λ²R. This imposes nine independent conditions for fixed R, while Gr(2,4) has dimension four. A generic Θ avoids these cases.

For (dim P,dim Q)=(1,2) or (2,1), the space P⊗Q has dimension two. Every form in its image under Θ must vanish on R∧W. For a fixed two-plane R⊂W, the subspace R∧W has dimension
\[
 {4\choose2}-{2\choose2}=5.
\]
Consequently the requirement imposes ten independent linear conditions on Θ. The choices of R and P have total dimension
\[
 \dim\operatorname{Gr}(2,4)+\dim\operatorname{Gr}(1,3)=4+2=6,
\]
or the same number with Gr(2,3). Since Q is determined by P, there are no further parameters. Again the bad incidence has strictly smaller dimension than the Θ-space. A generic Θ avoids every case and gives \(t\notin D_5\).

In both constructions, the tensors are algebraic by §7, and all excluded incidences are closed because their parameter spaces are projective. Adding any further factor uses §6.4. Applying statement 10 and (5.3) proves the same Picard, Albanese, extension, and b_1>=2g+2 assertions as in §9.

For every p there is an ordinary elliptic curve over F_p with Frobenius trace 1: the integer 1 satisfies the ordinary case in Waterhouse's Theorem 4.1. Its endomorphism algebra over the algebraic closure is the imaginary quadratic field \(\mathbf Q(\sqrt{1-4p})\). Thus the stated fivefolds exist in every positive characteristic, including p=2 and p=3.

**Terminology check.** Their Newton slope lists are
\[
 0^3,(1/2)^4,1^3\quad\text{and}\quad
 0^2,(1/2)^6,1^2.
\]
Accordingly, “supersingular multiplicity two or three” must mean the dimension of the supersingular isogeny factor, not the height multiplicity of the slope 1/2. With the latter conventional meaning, the multiplicities are four and six. This does not affect the proved geometric assertions, but the wording should be clarified.

## 11. Original statement 14

Let A be supersingular of dimension g, let s>=3 and g>=2s-1, and put N=2g. By §7 every alternating 2s-form on H^1(A) is the trace of an algebraic class.

First suppose s=3 and g=5 or 6. Take r=5. Formula (6.1), with m=N-5, gives
\[
 c_{3,5}(N)=5{m\choose2}+m>5m=r(N-r)
\]
for m=5 and m=7. Therefore \(D^{(3)}_5\) is a proper closed subset.

In all other cases take r=s+1. The number of conditions is
\[
 c_{s,s+1}(N)={N-s-1\choose s-1}.
\]
For s=3 and g>=7, put m=N-4>=10. Then \({m\choose2}>4m\), as required.

For s>=4, put m=N-s-1>=3s-3. Binomial unimodality gives
\[
 {m\choose s-1}\ge {m\choose3}.
\]
Moreover
\[
 \frac{{m\choose3}}m=\frac{(m-1)(m-2)}6>s+1.
\]
The last inequality follows at m=3s-3 from
\(9s^2-33s+14>0\) for s>=4 and only becomes stronger as m increases. Thus the forbidden locus is proper in every remaining case.

Choose an algebraic class outside the appropriate forbidden locus and apply the realization lemma of §3 with d=g. This is permitted precisely because g>=2s-1. The complement is conical and nonempty, and the same affine-line argument as in §4 makes the resulting smooth s-fold retain the trace exclusion. The connected Picard scheme and Albanese conclusions follow from §3.

To impose a prescribed nonempty open cone of ample directions in NS(A)_R, choose a rational ample ray inside it, clear denominators, and take a sufficiently large very ample multiple H on that ray. Perform the entire construction with this H. Here c=g-s>=s-1>=2, so the Chern preparation can be chosen with det(E) a power of H, and det(E(m)) is a positive power of H for m large. The rank-g defining bundle E(m) is ample for m large. More explicitly, X is the smooth rank-at-most-s degeneracy locus of s+1 general sections of this ample rank-g bundle; equivalently it is the smooth incidence zero scheme on A×P^s. All positive twisting line bundles may be chosen on the selected ample ray. This proves the ample-direction assertion in a precise vector-bundle formulation.

For a liftable smooth proper rational dominator, (5.3) gives
\[
 b_1(Y)\ge
 \begin{cases}
 4g-8,&s=3,\ g=5,6,\\
 4g-2s,&\text{otherwise}.
 \end{cases}
\]
The Picard isomorphism gives b_1(X)=2g. In the exceptional cases, 4g-8>2g because g=5 or 6. In the other cases, 4g-2s>2g because g>=2s-1>s. Hence X cannot lift. The same proof applies after every algebraically closed extension. This proves all geometric clauses of original statement 14.

## 12. Separately labelled strengthening: the open subset need not be conical

**Additional claim G-10+.** In original statement 10, replace “every nonempty conical Zariski open subset” by “every nonempty Zariski open subset.” The conclusion remains valid. More generally, for s>=2 and d>=2s-1, the classes of smooth connected s-folds X⊂A whose full connected Picard schemes are identified with Pic^0(A) are Zariski dense in the F-span of all algebraic s-dimensional classes.

**Independent proof.** Set c=d-s and F_c=(c-1)!. Choose integral cycle classes z_1,...,z_t forming an F-basis of the algebraic-class span. Their integer lattice Λ is Zariski dense by the elementary integral-grid argument. The scalar multiple F_c Λ is also dense because F_c is a nonzero integer in the characteristic-zero coefficient field.

Given an arbitrary nonempty Zariski open Ω, choose an integral cycle z with \(F_c[z]\in\Omega\). Chern preparation and the realization lemma supply smooth Picard-preserving realizations of
\[
 F_c[z]+P(m)h^c
\]
for every sufficiently large integer m. The affine line through F_c[z] in direction h^c meets the closed complement of Ω in finitely many points. The values P(m) are infinitely many distinct scalars. At least one sufficiently large m therefore gives a class in Ω. This proves the claim without any use of scaling invariance of Ω.

This strengthening uses the same primary Kleiman input and the explicitly proved Koszul/Picard argument. Its manuscript exposure boundary is exactly the one stated above; the incidental public-search snippet concerning the Chern preparation is separately disclosed below. No author proof of this stronger claim was supplied.

## 13. Adverse cases, scope, and checks against shortcuts

1. **Nonprojective dominators.** A polarization of Y or of its lift was never assumed. The relative Chow-lemma cycle in §5 supplies the deformable algebraic pairing needed for the Hodge argument. No projective lift of Y is substituted for the stated smooth proper lift.
2. **The map need not lift.** Only the cohomology and the auxiliary cycle on the given lift are transported to characteristic zero. The maps to X and A exist on the special fibre and need not extend.
3. **Inseparable maps and isogenies.** Their total degrees remain nonzero in rational ell-adic coefficients. No separability assumption was silently inserted.
4. **Full Picard schemes.** A rational ell-adic H^1 isomorphism alone would miss infinitesimal kernels. The uniform H^0 argument and the tangent-space calculation in §3 explicitly exclude both finite étale and infinitesimal kernels and prove smoothness of the entire connected target scheme.
5. **Small characteristic.** The geometric constructions use first-jet separation, Serre vanishing, and determinantal codimensions; they do not use characteristic-zero Bertini or Kodaira vanishing. Alternating-form incidence is performed over F of characteristic zero, so the factor 2 in a symplectic square is nonzero even at p=2.
6. **Endpoint g=3 in statement 10.** Here c=1 and the construction is a smooth sufficiently ample determinant divisor. The lower rank locus has codimension four, exceeding three, and the same Koszul argument applies.
7. **Surface threshold a=4,b=0.** The r=4 incidence has excess exactly one, so the argument really gives a proper forbidden locus at the smallest claimed supersingular dimension. Its dominator bound is ten, strictly greater than b_1(S)=8.
8. **An elliptic additional factor.** In §6.4, ω^2=0 when b=1. The mixed term θ∧ω is retained; omitting it would leave a two-dimensional radical and would not prove the claimed sharp increment by two.
9. **Why the independent-elliptic counts are not silently reduced.** For the supersingular surface plus four independent elliptic factors, the common-isotropic condition is four hyperplanes on Gr(2,4), a projective variety of dimension four; this does not give the needed empty incidence. The proved statement uses five. No minimality or classification outside the displayed constructions is claimed.
10. **CM coefficient freedom.** In the fivefold cases, Θ varies through all mixed coefficient matrices because the ordinary elliptic factor has the stated quadratic endomorphism algebra. Replacing it by an arbitrary elliptic curve with endomorphism algebra Q would not justify that freedom.
11. **Complete intersections are not assumed.** A power h^{g-2} of a single polarization has trace proportional to a symplectic square, which has large isotropic subspaces. Smoothness alone or a general complete intersection of one polarization does not provide the obstruction. The realization proof deliberately keeps a prescribed algebraic class while adding the polynomial multiple of h^c.
12. **Higher-dimensional exceptional cases.** For s=3,g=5,6, the r=4 condition counts are 15 versus Grassmann dimension 24 and 28 versus 32, so that dimension estimate cannot establish the stronger r=4 exclusion. The proof uses r=5, giving exactly the two stated exceptional bounds.
13. **Finite-field descent.** A suitable finite extension is allowed. No nonempty open over a fixed finite field is assumed to have a point over that same field.
14. **No conjectural cycle input.** Supersingular and ordinary-CM product classes used here are explicitly generated by divisor classes and products. No general Tate conjecture, Hodge conjecture, or assumed description of all fivefold Tate classes enters.
15. **No computational substitution.** All incidence dimensions, rank-stratum codimensions, and inequalities above have explicit proofs. No numerical experiment, human review, different model, or proof assistant is presented as validation.

## 14. Exposure appendix and source provenance

### 14.1. Manuscript and message boundary

The authorized statement packet was read and independently hashed at 2026-12-07T02:45:40.725010+00:00. It was rehashed after execution returned at 2026-12-07T03:10:35.024919+00:00, with the same 5,557 bytes and SHA-256 95f11f99b627ad30922d9ae5d8d335b0b6c5a0133b477daf8981576079e7ed2b.

No paper09 proof material was opened. Root's status messages supplied no proof of the four assigned claims. Root subsequently supplied a separate bare statement of original Proposition 17 while this report was being assembled. That statement will receive its own separately frozen attempt; it is not used in any proof above. The additional-message exposure was recorded no later than 2026-12-07T03:10:34Z. The exact delivery timestamp was not exposed in the message payload and is not invented here.

### 14.2. Unrequested public-search snippets

A primary-literature search with the query:
“Kleiman 1969 "cycle" "smooth" "Chern" theorem 5.8”
returned two unrequested rStation results. Neither result was opened. Their precise tool-event locators were turn379391031search22 and turn379391031search24. The exact search-call wall clock was not captured; the event occurred after the packet read at 02:45:40.725010 UTC and before the independently timed primary-source download completion at 02:55:58.484133 UTC. This is a bounded timestamp record, not a purported exact timestamp.

First URL:
https://rstation.ai/u/cm_symmetry_scout/comments?after=TdfHuuikrN822Psj

A limited direct quotation from the returned snippet is:

> Kleiman's construction [1, §§3,5] supplies an ample rank-$34$ bundle $G$ and three general sections

The rest of the returned mathematical material described the rank-at-most-two degeneracy surface of a map from a trivial rank-three bundle, its cycle class as a positive multiple of a prescribed class plus a positive multiple of the thirty-second polarization power, and the use of an incidence scheme rather than an unrestricted Lefschetz assertion. It then sketched a virtual Chern-character construction: begin with the negative prescribed class, clear denominators, obtain an actual bundle after adjoining line-bundle classes, remove negative line subbundles to reach rank thirty-four, and twist. It cited Kleiman's 1969 paper, Theorems 3.3, 5.2, and 5.8, with DOI https://doi.org/10.1007/BF02684605. This paragraph is a paraphrase; the exact public-search result is identified by its URL and tool-event locator above. The full published snippet is not reproduced beyond the brief quotation.

Second URL:
https://rstation.ai/u/cm_symmetry_scout/comments?after=Rz38fZy1qa3XS1vD

Its returned snippet included the short sentence:

> I am not proposing a separate diagnostic paper.

It then identified the same Kleiman article and the same three theorem numbers. The event locator identifies the exact search result; this is a bounded quotation and paraphrase, not a purported complete transcription.

This was unsolicited search-result exposure, not reading paper09's proof. The result was not investigated to determine whether it belongs to the same manuscript or workbench. Its overlap with the realization mechanism is nevertheless material and is expressly recorded. Subsequent search queries excluded that domain. The direct Chern/Koszul proof was checked against Kleiman's original publication. The remaining Hodge, torus, incidence, and factor arguments were derived from the supplied statements and primary mathematical sources; no other worker's mathematics was received.

### 14.3. Temporary execution interruption

Execution transport went offline during the research. Source PDFs had been downloaded to the reviewer's own temporary source directory, but root reported that temporary inputs were lost when execution returned at 03:08:45 UTC. A direct check at 03:10:35 UTC confirmed that the reviewer's old temporary source directory was absent. The protected packet in scratch survived unchanged. This report does not claim that those temporary files remained present; the historical retrieval hashes below identify the bytes retrieved before the interruption. No global record or manuscript was modified.

### 14.4. Primary references and exact locators

- Deligne, P. (1974). Théorie de Hodge: III. Publications Mathématiques de l'IHÉS, 44, 5–77. Theorem 8.2.4, pp. 38–39; Corollary 8.2.11, p. 40. https://www.numdam.org/item/PMIHES_1974__44__5_0.pdf . Relevant theorem and product passages were opened and read through the primary PDF. Historical retrieved PDF: 6,791,148 bytes; SHA-256 d78d4f46742916cd669279e7db365e4db6a43f38d2dcdec6862c6d27d07216b3.
- Kleiman, S. L. (1969). Geometry on Grassmannians and applications to splitting bundles and smoothing cycles. Publications Mathématiques de l'IHÉS, 36, 281–297. Theorem 3.3 and Corollaries 3.5–3.6; Theorem 5.2 and Lemmas 5.3–5.5, p. 296; Proposition 5.6 and Theorem 5.8, p. 297. https://www.numdam.org/article/PMIHES_1969__36__281_0.pdf . The relevant original statements and proofs were read. Historical retrieved PDF: 1,895,809 bytes; SHA-256 4c4821e26183e640f9139184de7df69ef0cb744179091ee683d806d254386d6e.
- Milne, J. S. (1986; corrected author version January 2, 2022). Abelian varieties. In G. Cornell & J. H. Silverman (Eds.), Arithmetic geometry (pp. 103–150). Springer. Author version: https://jmilne.org/math/xnotes/AVs.pdf . Theorem 3.1, p. 4; Theorem 15.1, pp. 27–28; Proposition 17.2, p. 35. These exact passages were opened and read. The separate attempted download of the original 1986 scan returned HTTP 406; the readable author revision was used instead.
- Tate, J. (1966). Endomorphisms of abelian varieties over finite fields. Inventiones Mathematicae, 2, 134–144. Main Theorem, p. 134; Theorem 2(d), pp. 140–141. https://pazuki.perso.math.cnrs.fr/index_fichiers/Tate66.pdf . Historical retrieved PDF: 1,534,799 bytes; SHA-256 47f284526522fb48840e1a1383b9bfc0bfc3f6aded39db6119a34a6e02214b87.
- Waterhouse, W. C. (1969). Abelian varieties over finite fields. Annales Scientifiques de l'École Normale Supérieure, Série 4, 2(4), 521–560. Theorem 4.1, pp. 536–538; Theorem 4.2 and Corollary 4.4, pp. 538–540. https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf . The ordinary trace-one case and endomorphism assertions were read in the primary PDF. Historical retrieved PDF: 4,549,114 bytes; SHA-256 7be2bf9dde45454afa3dd9a0ea1ba05acbe952b6b573a0c37c2b1b8f0cccbb47.
- The Stacks Project Authors. (2026, accessed December 7). Chow's lemma, Tag 02O2, https://stacks.math.columbia.edu/tag/02O2 ; relative Serre vanishing, Tag 02O1, https://stacks.math.columbia.edu/tag/02O1 ; specialization of cycles, Tag 0H4H, https://stacks.math.columbia.edu/tag/0H4H ; smooth proper specialization, Lemma 59.94.4, Tag 0GJT, https://stacks.math.columbia.edu/tag/0GJT . The cited entries were opened and read.

A separate contextual search located van Dobben de Bruyn's “A variety that cannot be dominated by one that lifts,” Duke Mathematical Journal 170(7) (2021), 1251–1289, arXiv:1902.07885v2. Before the four-statement report was assembled, only its abstract was read; its full PDF was retrieved but not read. No theorem or proof from it is used in §§1–13. Its possible use for the subsequently assigned Proposition 17 belongs to that separate exposure record.

## 15. Final four-statement decision

- Original statement 1: proved, including the exact lower bound and every algebraically closed extension.
- Original statement 7: proved for both lists of factors, including arbitrary further factors, the exact b_1 bound, and the existence in every p. Clarify the slope-multiplicity terminology as specified in §10.
- Original statement 10: proved, including the full connected Picard scheme and finite-field descent.
- Original statement 14: proved with the explicit ample determinantal construction in §11, including both exceptional numerical cases and every extension.
- Additional claim G-10+: proved separately in §12; the conical restriction is unnecessary.

No unresolved mathematical clause in these four geometric assertions has been labelled proved by appeal to another worker, an unavailable manuscript proof, a conjecture, or an experiment. The qualification concerning incidental public-search exposure remains part of the provenance of the realization proof.

