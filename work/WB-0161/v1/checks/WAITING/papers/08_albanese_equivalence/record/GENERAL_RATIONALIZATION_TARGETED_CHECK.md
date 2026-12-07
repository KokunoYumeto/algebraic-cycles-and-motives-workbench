# Targeted check: general rationalization by two dimensions

**Reviewer:** GPT-6 Astra Pro, `/root/recover_archive`. **Effort:** inherited from the coordinating session; the exact effort setting is not exposed by the runtime. **Date:** 7 December 2026 (UTC).

## Exact candidate and verdict

I independently read and challenged `record/GENERAL_RATIONALIZATION_AUTHOR.tex`, **4,067 bytes**, SHA-256 **`bac1727303f79b50f76da1f416c974f83a53571762220599b18b23d98f9e0273`**, with the hash independently recalculated before this report. I did not edit the candidate or manuscript and did not contact either protected worker. This is a targeted visible-proof check, not a statement-only re-proof.

**PASS.** For every smooth projective connected complex n-fold X, n≥1, the proof constructs a smooth projective rational (n+2)-fold R and integral correspondence maps

\[
I:\mathrm{CH}^r(X)\longrightarrow\mathrm{CH}^{r+1}(R),
\qquad
L_R:\mathrm{CH}^{r+1}(R)\longrightarrow\mathrm{CH}^r(X),
\qquad L_RI=1,
\]

in every stated codimension. The same split injections descend to P. The identities also hold after taking products with a smooth projective parameter, so normalization, zero whole integral cycle class, zero cylinder, and nontorsion quotient values are preserved.

The finite morphism to the hypersurface is the decisive improvement. It identifies X with the normalization of H. The resolved strict transform therefore has a proper birational morphism **to X**, allowing direct use of a_*a*=1. No one-cycle, defect, or weak-factorization hypothesis remains. This general argument supersedes the restriction in the earlier rationalization lemma without invalidating that earlier proof.

There is no mathematical blocker. One optional clarification is to write explicitly “take θ=0 and s=0” when C(X)=K; the zero section is allowed because the first n+1 sections already generate L. The current text's assertion that no additional generator is needed is mathematically sufficient.

## 1. Basepoint-free finite projection to Pⁿ

Connected smooth X over C is integral and normal: distinct irreducible components of a regular scheme are disjoint, and connectedness leaves one component. Let V=H⁰(X,L), where L is very ample.

General n+1 sections have no common zero. One can verify the exact count by incidence. For a fixed x∈X, vanishing of all n+1 sections gives n+1 independent linear conditions on V^{n+1}, because evaluation of each section at x is surjective. The incidence variety over X therefore has dimension at most dim(V^{n+1})−1. Its image in V^{n+1} is closed since X is projective, and is proper by this dimension bound. Thus a nonempty open set of tuples generates L everywhere. The tuple may also be chosen linearly independent; h⁰(L)≥n+1 by very ampleness.

These sections give a morphism f₀:X→Pⁿ with f₀*O(1)=L. It is proper. If a geometric fibre had positive dimension, it would contain a proper integral curve; the restriction of the ample L to that curve has positive degree, whereas the pullback of a line bundle from the point is trivial. This contradiction proves finite fibres. Properness and finite fibres imply finiteness; this implication was checked in the primary Stacks Project, tag **02OG**.

Finiteness preserves the dimension of the image. Since the image is closed of dimension n in Pⁿ, it is all of Pⁿ. Therefore the rational functions s₁/s₀,…,s_n/s₀ are algebraically independent, and

\[
K=\mathbf C(s_1/s_0,\ldots,s_n/s_0)
\subset F=\mathbf C(X)
\]

is a finite extension. It is separable in characteristic zero. Nonreduced zero-dimensional fibres cause no problem; finiteness concerns the scheme morphism, not only a cardinality count of reduced points.

## 2. A primitive generator can be chosen with complex coefficients

Extend the sections to a basis of V. On s₀≠0 the ratios of all basis sections are coordinate functions of the complete-linear-system embedding. They generate F as a field. Thus the remaining ratios generate F over K.

Let r₁,…,r_m be those remaining ratios. There are finitely many K-embeddings σ:F→F^normal. For distinct σ and τ, at least one r_j has σ(r_j)≠τ(r_j), since σ and τ already agree on K and the r_j generate F. The condition

\[
\sum_j c_j\sigma(r_j)=\sum_j c_j\tau(r_j),\qquad c_j\in\mathbf C,
\]

defines a proper complex linear subspace of C^m. This remains a complex linear subspace even though the displayed coefficients lie in the normal closure: their complex span is finite dimensional, and writing them in a basis gives finitely many complex linear equations. A finite union of proper linear subspaces cannot fill C^m.

Choose coefficients outside the union. All K-conjugates of θ=Σc_jr_j are distinct, so [K(θ):K]=[F:K] and K(θ)=F. This is the exact primitive-element assertion required; it does not call for coefficients from K that would introduce denominators not representable by sections of L. The chosen θ is s/s₀ for s=Σc_jt_j∈H⁰(X,L).

If F=K, no additional generator is required: θ=0 and the zero section s suffice. If there are no remaining basis sections at all, this is necessarily that trivial-extension case. Adding a zero section still defines the morphism to Pⁿ⁺¹ because the original tuple is basepoint-free.

## 3. Finiteness, birationality and normalization of the image

The n+2 sections s₀,…,s_n,s define f:X→Pⁿ⁺¹. Again f*O(1)=L, so the same proper/finite-fibre argument proves that f is finite onto its image. Its function field is generated by the section ratios and therefore equals K(θ)=F. The image H is an integral closed subvariety of dimension n, and f:X→H is finite birational.

H is a hypersurface: its homogeneous prime ideal has height one in the polynomial homogeneous coordinate ring of Pⁿ⁺¹ and is principal. Smoothness or normality of H is neither assumed nor needed.

A finite birational morphism from a normal integral scheme realizes the normalization. Locally, if A⊂B⊂Frac(A) represents H and X, then B is integral over A and integrally closed. Every element integral over A is also integral over B and therefore lies in B; conversely B consists of elements integral over A. Hence B is the full integral closure. This proves X=H^ν without assuming that a merely birational morphism has this property.

As a corroborating primary check, Stacks tag **0B1N**, Lemmas 43.23.1–2, supplies finite general projection and birationality near a chosen nonsingular point when the target dimension exceeds the variety dimension. The candidate's own section-and-primitive-element proof is complete and does not depend on citing a stronger generic-projection singularity theorem.

## 4. Embedded resolution gives a morphism to X

Apply Włodarczyk (2005), Theorem 1.0.2, to H⊂Pⁿ⁺¹. As checked directly in the primary published PDF, it supplies ambient blow-ups with smooth centers and a smooth final strict transform Y, preserving the original smooth open. Consequently the ambient M is smooth projective and rational, and Y is a smooth projective integral n-fold with a proper birational morphism b:Y→H.

Because Y is normal and b is dominant, the universal property of normalization gives a unique factorization

\[
Y\xrightarrow{a}X=H^\nu\longrightarrow H.
\]

This exact universal property was checked in Stacks tag **035Q**, part (4), including its local proof. An element of the normalization is a rational function integral over the local functions on H. Its pullback is integral over the corresponding normal local ring of Y and is therefore regular. The local extensions agree in the function field and glue. There is no assumption of flatness, étaleness or smoothness of H in this factorization.

The map a is birational since all three varieties have the same function field. It is proper, indeed projective: Y is projective over C and X is separated, so its graph realizes a as a projective morphism. We do not need a to be finite or a known composition of smooth-center blow-ups. That is why weak factorization can be omitted entirely.

## 5. Integral Chow retraction and the P quotient

Since X and Y are smooth of the same dimension, a* is the ordinary refined/intersection-theoretic pullback on Chow cohomology. It is represented by the transposed graph. It exists even when a is not flat. Proper pushforward is represented by the graph. The projection formula gives

\[
a_*(a^*\alpha\cap[Y])=\alpha\cap a_*[Y]=\alpha\cap[X],
\]

because a is proper birational of degree one. Under the smooth Chow-cohomology identification, this is a_*a*=1 integrally in every codimension. The argument does not assert the usually false reverse identity a*a_*=1 on all Chow groups.

Both graph correspondences preserve algebraic equivalence. They also preserve N: compose either graph with each original smooth-projective-parameter correspondence, leaving the parameter and its Albanese-zero zero-cycle unchanged. Thus their identity descends to the algebraically trivial quotient P in every degree. No prior birational invariance of P is required, and no torsion or divisibility qualification appears.

The same calculation applies to id_T×a for every smooth projective parameter T. In particular it is an identity on the Chow groups of T×X, not merely an identity on the images of their point fibres.

## 6. The exceptional correspondence and its degree

Y is a smooth divisor in the (n+1)-fold M. Therefore Y×{o} is a smooth codimension-two center in M×P¹. Blowing it up gives a smooth projective R of dimension n+2, birational to the rational variety M×P¹ and hence rational.

For j:D→R and q:D→Y, with ξ=c₁(O_D(1)), q has relative dimension one and the exceptional normal bundle is O_D(−1). Define

\[
I=j_*q^*a^*,\qquad L_R=-a_*q_*j^*.
\]

The codimension changes are exact. I raises codimension by one: a* and q* preserve it, and j_* raises it by one. L_R lowers codimension by one: j* preserves codimension, q_* lowers it by the relative dimension one, and a_* preserves it. Their composition is

\[
L_RI=-a_*q_*\bigl(j^*j_*q^*a^*\bigr)
=a_*q_*\bigl(\xi q^*a^*\bigr)
=a_*a^*=1.
\]

This uses j*j_*=-ξ and q_*ξ=1. The minus sign and the exponent one are essential and correct. All coefficients are integers. The identity proves a split injection for all CH^r and, because all these operations preserve algebraic equivalence and N, for all P^r in the stated range.

## 7. Relative normalization, cohomology and endpoint tests

Products of these maps with id_T commute with refined restrictions to parameter fibres. Hence a zero origin fibre remains zero as an integral Chow class. Naturality of the integral cycle class under smooth pullback, refined Gysin pullback and proper pushforward preserves zero whole cohomology class. It also preserves a zero rational cylinder if only that weaker vanishing is assumed. The integral left inverse ensures that a nontorsion quotient value remains nontorsion.

At r=0, CH⁰(X)=Z and I sends its generator to the exceptional divisor class; L_R sends that class back to [X]. P⁰ is zero, consistently. At r=n, zero-cycles on X map to one-cycles on R, since dim R−(n+1)=1. Thus the assertion does not conflict with the trivial degree-zero CH₀ of a rational variety: it does not inject the source's zero-cycles into CH₀(R).

For n=1, X is a smooth curve, H is a possibly singular plane curve, and the smooth strict transform maps birationally to its normalization X. The construction gives the familiar possibility of a curve summand in the Chow groups of a rational threefold. Every step and the exceptional sign work without an n≥2 assumption.

The excluded n=0 case is harmless and can be handled directly: a point is embedded in P¹, and its exceptional divisor after blowing up a point in P¹×P¹ supplies the same split CH injection. The article's n≥1 formulation keeps this degenerate case out of the main discussion; there is no hidden failure at its minimal stated dimension.

The geometric and Chow arguments also work over characteristic-zero fields with the appropriate integral-variety formulation. The candidate states the complex case, which is the paper's setting and the natural setting for its integral singular cycle class. No positive-characteristic embedded resolution is assumed or claimed.

## 8. Challenges resolved and source credit

| Potential gap | Resolution |
|---|---|
| A birational hypersurface model alone need not map to X. | Finite birational projection makes X the normalization; normality of Y supplies the morphism. |
| Primitive elements might require rational-function coefficients. | Finitely many embedding comparisons permit constant complex coefficients, so θ is a ratio of actual sections of L. |
| A morphism with finite fibres might not be finite. | The morphism is proper, and the target is Noetherian; Stacks tag02OG applies. |
| Birational pullback might require flatness or denominators. | Smooth Chow cohomology/refined graph pullback is integral and satisfies the projection formula. |
| General P groups might fail birational invariance. | Only a one-sided retraction a_*a*=1 is used; no invariance claim is made. |
| The two-dimension construction might only preserve one-cycle defects. | The correspondence identity holds on every Chow group and all relative products, so it descends to all P degrees. |
| The top-degree source would contradict rational CH₀. | The codimension shift sends source zero-cycles to target one-cycles. |

The construction combines standard finite projection, normalization, embedded resolution and the integral exceptional-divisor formula. It should be presented with these sources and its concrete application, without claiming discovery of those standard mechanisms. The limited additional literature search found no exact prior n+2 formulation to cite; that is not an exhaustive novelty statement.

## Primary sources and retained snapshots

The Stacks Project Authors. (2026, accessed December 7). **Normalization**, tag [035Q](https://stacks.math.columbia.edu/tag/035Q), part (4); **proper morphisms with finite fibres**, tag [02OG](https://stacks.math.columbia.edu/tag/02OG); and **Projections**, tag [0B1N](https://stacks.math.columbia.edu/tag/0B1N), Lemmas 43.23.1–2. Their statements and the relevant proofs were personally read. The current numbering is recorded only as a locator; the stable tags identify the sources. The downloaded HTML snapshots are:

| Snapshot in `/tmp/audit_geometry_inputs/sources` | Bytes | SHA-256 |
|---|---:|---|
| `Stacks_035Q_20261207.html` | 26,531 | `5e61b2665633f37a030a1848e08311c12ac0cc65f29292be7120c95cc56b86d1` |
| `Stacks_02OG_20261207.html` | 16,953 | `3cfc0c3eafc462940325711eb845198de72eccace0bbb89ecb378e5b9caf8ed6` |
| `Stacks_0B1N_20261207.html` | 33,345 | `be4b172ebf17ac2948e36e7bdfcb1dd86522f8006feb54f1dd9a3f88a5b6f6e0` |

Exact URLs and retrieval times appear in `paper08_general_rationalization_stacks_sources.json`. Web references are `turn130881569view0`, `turn130881569view1` and `turn175169893view0`.

Włodarczyk, J. (2005). Simple Hironaka resolution in characteristic zero. *Journal of the American Mathematical Society, 18*(4), 779–822. https://doi.org/10.1090/S0894-0347-05-00493-5. Theorem 1.0.2, printed p.781/PDF3; following remarks p.782/PDF4. Local primary PDF `Wlodarczyk_embedded_resolution_2005.pdf`, SHA-256 `bb2d56aa9b250c1aecaabbd053efa0f49ffa315d88e414fc4fbed0a2d65abf2f`. This is the exact embedded input personally checked earlier and applied here; its resolution algorithm is imported, not claimed independently re-proved.

The integral self-intersection and projective-bundle formulas are the same previously source-checked Fulton inputs and algebraic identities used in the existing computation and full-referee records. No new numerical experiment or formal verification is needed or claimed for this proof.
