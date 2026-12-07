# Targeted check: rationalizing a one-cycle family

**Reviewer:** GPT-6 Astra Pro, `/root/recover_archive`. **Effort:** inherited from the coordinating session; the exact effort setting is not exposed by the runtime. **Date:** 7 December 2026 (UTC).

## Candidate, independence boundary and decision

I independently read and challenged the exact author candidate `record/RATIONALIZATION_ONE_CYCLES_AUTHOR.tex`, **3,709 bytes**, SHA-256 **`dd237a7832567692ab296d21e8f8ca33e81c11ca5b83f2ffd5605fd910a5d655`**. I recomputed that hash before this report. I did not edit it or the manuscript. This is a targeted proof check with the author argument visible, not a statement-only re-proof.

**PASS at the stated conditional scope.** A normalized integral one-cycle family on a smooth projective complex n-fold, with zero rational singular cylinder and nontorsion image in the specified Albanese-equivalence quotient, gives the asserted family on a smooth projective rational (n+2)-fold. The target codimension is n. The exact embedded-resolution input exists, the weak factorization can be chosen projective, and the defect transport preserves the actual family properties required for the application.

This report does not certify the existence of the separately announced fourfold seed. I have not seen that protected proof and have sent no hints, mathematical messages or source leads to either protected worker. The rational-sixfold conclusion remains conditional until the seed is separately frozen and checked.

## 1. Zero cylinder puts the values in the correct defect

Write i=n−1. For a normalized family over E, the ordinary Abel–Jacobi map of its fibre differences is a pointed homomorphism of complex abelian varieties

\[
E\longrightarrow J_a^{n-1}(X).
\]

Its action on rational first homology is obtained from the rational singular cylinder by the usual intermediate-Jacobian lattice construction. A homomorphism of complex abelian varieties with zero rational first-homology map is zero: its linear map on the universal covers, and hence the homomorphism, vanishes. No conclusion that an arbitrary abstract homomorphism from a divisible group to a torsion group vanishes is being used.

Consequently all values of u_Z lie in

\[
D^{n-1}(X)=\ker\bigl(P^{n-1}(X)\to J_a^{n-1}(X)(\mathbf C)\bigr).
\]

The use of the full defect is correct. The argument does not replace it by only its finite quotient, torsion subgroup, or maximal divisible subgroup. This matters because the retained image is nontorsion. Possible torsion in singular homology causes no gap: rational vanishing already suffices to kill the abelian-variety homomorphism.

The proof uses the previously checked correspondence compatibility of ordinary Abel–Jacobi and the fact that the defining Albanese-kernel relations are killed by a regular homomorphism. These were established in the current manuscript's Theorem 13.1 and the beginning of Proposition 13.2, whose frozen full proof review is recorded separately.

## 2. A birational hypersurface model is sufficient

In characteristic zero the finitely generated field C(X) has a separating transcendence basis t₁,…,t_n. It is finite and separable over C(t₁,…,t_n), hence has a primitive element θ. A primitive polynomial obtained by clearing denominators in the minimal polynomial of θ is irreducible in C[t₁,…,t_n,T]. Its zero locus is an integral affine hypersurface with function field C(X). Taking its integral projective closure gives H⊂Pⁿ⁺¹ birational to X.

If the field extension is trivial, one may take a linear equation. No nontriviality of that extension is required. The construction asserts birationality only. It does not assert that a projection of X is an embedding, that H is normal, or that its singularities are harmless without resolution.

### Exact primary embedded-resolution input

Włodarczyk (2005), **Theorem 1.0.2**, printed **p.781**, physical **PDF page 3**, gives embedded desingularization of a subvariety of a smooth characteristic-zero variety by successive ambient blow-ups with smooth centers. The final strict transform is smooth, and the centers avoid the original subvariety's regular locus. The remarks on printed p.782 specify that these centers can be taken to have codimension at least two. This theorem directly applies to H⊂Pⁿ⁺¹; its primary author-hosted published PDF was personally opened and the statement read.

Each blow-up of a closed center is projective, so starting with Pⁿ⁺¹ yields a smooth projective ambient M. Blow-ups are birational, so M is rational. The strict transform Y is closed in M, hence projective, and remains birational to H because a dense smooth open is preserved. Thus Y is a smooth projective n-fold birational to X. These projectivity and rationality conclusions are elementary consequences of the supplied embedded resolution, rather than extra unstated promises of an abstract resolution theorem.

Only smoothness of the strict transform is needed. The stronger normal-crossings assertions of the cited theorem play no further role. This is a use of the published theorem, not an independent re-proof of resolution of singularities.

## 3. Weak factorization supplies the required projective correspondences

Abramovich, Karu, Matsuki and Włodarczyk's Theorem 0.1.1 factors a birational map between complete nonsingular characteristic-zero varieties into smooth-center blow-ups and blow-downs. Its continuation at the top of physical PDF page 2 explicitly allows every intermediate variety to be projective when both endpoints are projective. I read both the initial statement and this projectivity continuation in the primary text. Thus the maps here remain within the smooth projective category in which the quotient and its correspondence action have been defined.

For a blow-up π:T̃→T of an n-fold along a smooth center C of codimension c≥2, the already checked integral splitting gives

\[
D^{n-1}(\widetilde T)
=D^{n-1}(T)\oplus
\bigoplus_{j=1}^{c-1}D^{n-1-j}(C).
\]

Since dim C=n−c, every exceptional index satisfies

\[
n-1-j\ge n-c=\dim C.
\]

At equality this is the zero-cycle endpoint, whose defect vanishes because the diagonal family identifies the quotient with Albanese. At a larger index the Chow group is outside range. If the center is zero-dimensional, its algebraically trivial degree-zero group also vanishes. Thus every exceptional summand is zero. For a codimension-one center the blow-up is an isomorphism and introduces no case requiring the displayed splitting.

Therefore π* is an isomorphism of the full one-cycle defects. Its inverse is π_* because the integral Chow identity π_*π*=1 holds. The proof does not require π*π_*=1 on the entire Chow group or on the entire P quotient; those stronger identities would fail in general. It uses that reverse identity only on the identified defect summand.

Following the factorization in either direction therefore gives an integral degree-zero Chow correspondence Γ from X to Y, inducing an isomorphism of their full one-cycle defects. No strong factorization theorem is assumed. The finite sequence can alternate blow-ups and blow-downs, and the appropriate pullback or pushforward is used at each step.

## 4. Transport of the family, not just of its abstract image

Apply each correspondence relative to E. A proper map between the smooth projective n-folds gives its graph action by pushforward and its transposed graph action by refined pullback. Since the relative maps are products with the identity of E, refined fibre restriction commutes with them. Consequently

\[
(Z_Y)_e=\Gamma_*Z_e
\]

for every e, including the origin. If Z₀=0 as a Chow class, then (Z_Y)₀=0. Thus the normalization is genuinely retained.

The quotient maps satisfy u_{Z_Y}=Γ_*u_Z. They are defined integrally because every composed correspondence preserves the subgroup generated by projective-parameter Albanese-zero relations. As u_Z(E(C)) lies in D^{n−1}(X) and Γ is injective on that group, a nontorsion value remains nontorsion. This is an injectivity statement, not an inference from nonzero ordinary Chow classes alone.

Functoriality of the singular cycle class and the Künneth cylinder construction gives cyl(Z_Y)=Γ_*cyl(Z). Hence the rational cylinder is still zero. In dimensions, the initial one-cycle cylinder is H₁(E,Q)→H₃(X,Q); the degree-zero correspondence carries it to H₃(Y,Q). Neither the particular choice of the birational model nor dependence of Γ on a factorization affects this existence argument.

## 5. Codimension-two blow-up into a rational target

The embedding Y⊂M has codimension one. Therefore Y×{o}⊂M×P¹ has codimension two. This center is smooth and projective. The ambient has dimension n+2 and is rational. Its blow-up R is again smooth projective and rational, being birational to that ambient.

Let j:D→R be the exceptional divisor and p:D→Y its P¹-bundle. For the convention ξ=c₁(O_D(1)), the maps

\[
I=j_*p^*:P^{n-1}(Y)\to P^n(R),
\qquad
L=-p_*j^*:P^n(R)\to P^{n-1}(Y)
\]

are integral and preserve the generated relations. The exceptional normal bundle is O_D(−1), so

\[
LI=-p_*\bigl(-\xi\,p^*(-)\bigr)=1
\]

by p_*ξ=1. The minus sign is necessary. It is the same sign already challenged in the delivered symbolic blow-up audit; no new numerical experiment is needed to justify this identity.

Applying I relatively over E gives an integral codimension-n family on E×R, still normalized. Its nontorsion image survives by the explicit integral left inverse. The cylinder now takes values in H₅(R,Q), since the exceptional correspondence raises the cycle dimension by one; it is the image of the zero H₃(Y,Q) cylinder and remains zero. The statement correctly claims codimension n in dimension n+2, not a one-cycle family on the final rational target.

## 6. Scope and adverse checks

| Potential failure | Outcome |
|---|---|
| An arbitrary n-fold need not embed as a smooth hypersurface in Pⁿ⁺¹. | No such claim is made. A birational hypersurface model is resolved inside an iterated ambient blow-up. |
| Abstract resolution need not provide the requested rational ambient. | The cited embedded-resolution theorem does; ambient blow-ups preserve rationality. |
| Weak factorization might leave the projective category. | The explicit projective-intermediate clause prevents this. |
| Full P in one-cycle degree need not be a birational invariant. | Only D^{n−1}, into which zero cylinder puts the image, is transported isomorphically. |
| Vanishing of finite/torsion invariants might lose a nontorsion family. | The proof uses the entire defect, whose relevant exceptional summands vanish integrally. |
| Pullback and pushforward are not mutual inverses on all of Chow. | The proof uses π_*π*=1 generally and the inverse property only on the proven defect summand. |
| Rational cylinder vanishing might allow a nonzero finite-image Abel–Jacobi map. | A pointed algebraic homomorphism of connected abelian varieties with zero rational H₁ map is zero. |
| The final blow-up could kill the class or change normalization. | Relative refined fibres and the integral left inverse rule this out. |
| The conclusion could silently establish the announced fourfold seed. | It does not. This is a conditional amplification only. |

The n=2 hypothesis is harmless but vacuous for a nontorsion zero-cylinder seed because D¹=0. No claim is made that seeds exist in every allowed dimension.

There is one valid natural scope refinement: the elliptic parameter E can be replaced throughout by **any abelian variety A**. The first step still uses the zero rational H₁ map of a homomorphism of abelian varieties, and all later operations are relative to the unchanged parameter. The exact E statement passes without alteration; the broader A statement is also established by this same proof. No generalization to arbitrary abstract divisible parameter groups or to positive characteristic is asserted.

Conditionally on a validated fourfold seed in codimension three, n=4 gives a rational sixfold in codimension four. Projective-bundle propagation then gives rational targets for i≥4 and d≥i+2. The seed itself propagates to general targets for i≥3 and d≥i+1. These inequalities follow by taking the nonnegative projective-space exponent j=i−i₀ and total projective-space dimension d−d₀. They are statements about what the conditional construction supplies, not claims of optimality or a replacement for checking the seed.

## Source records

Włodarczyk, J. (2005). Simple Hironaka resolution in characteristic zero. *Journal of the American Mathematical Society, 18*(4), 779–822. https://doi.org/10.1090/S0894-0347-05-00493-5. Theorem 1.0.2, printed p.781 / physical PDF3; the following remarks, printed p.782 / PDF4. Primary author-hosted published PDF: https://www.math.purdue.edu/~wlodarcz/singularities/Resolution.pdf. Local file: `/tmp/audit_geometry_inputs/sources/Wlodarczyk_embedded_resolution_2005.pdf`, 544,827 bytes, SHA-256 `bb2d56aa9b250c1aecaabbd053efa0f49ffa315d88e414fc4fbed0a2d65abf2f`. The matching extracted text and `paper08_embedded_resolution_source.json` record the download and exact scope. Web source `turn703014057view0`.

Abramovich, D., Karu, K., Matsuki, K., & Włodarczyk, J. (2002). Torification and factorization of birational maps. *Journal of the American Mathematical Society, 15*(3), 531–572. Primary text inspected: https://arxiv.org/pdf/math/9904135, version 4, Theorem 0.1.1 and its continuation on physical PDF1–2. Local file `/tmp/audit_geometry_inputs/sources/AKMW_factorization_math9904135.pdf`, SHA-256 `55bbc2c58f29d4b9dbe965035f80f3844f6968eaf98076ac625132ac3b3977a5`. Web source `turn703014057view1`. I imported the factorization theorem and checked its exact projectivity conclusion; I did not re-prove factorization.

The fresh source queries were: “Wlodarczyk Simple Hironaka resolution characteristic zero embedded desingularization smooth centers strict transform theorem pdf”; “Bierstone Milman embedded desingularization theorem smooth strict transform sequence blowings up smooth centres characteristic zero pdf”; and “Abramovich Karu Matsuki Wlodarczyk weak factorization theorem 0.1.1 projective intermediate varieties projective”. They located the primary texts above. Search leads alone were not treated as source verification.

The needed integral correspondence, defect and exceptional-sign facts were checked in the manuscript and the earlier full referee; their reuse is explicit. No program, numerical certificate, optional finite simulation or claim of formal verification is attached to this proof check.
