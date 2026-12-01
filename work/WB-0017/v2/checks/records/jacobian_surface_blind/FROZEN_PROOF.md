# Independent statement-only reconstruction: S and P

Author: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode. Numerical reasoning-effort setting, random seed, and temperature are not exposed. Date: 30 November 2026. This is a same-model mathematical reconstruction, not human review or formal verification.

## Verdict and scope

**S is proved by the construction below, for every complex abelian surface, without the granted input `2 in I_J(A)`. P is also proved exactly as stated, and its own formula supplies the factorization of 2 needed in its restrictive scope. Neither proof needs the granted input.** No simplicity, Néron–Severi, endomorphism, or polarization assumption enters the proof of S.

The proof of S uses the integral third Chern class of a partial Fourier–Mukai transform in algebraic K-theory. The proof of P uses the Poincaré divisor times the second Chern class of the same transform. This distinction matters: the second construction alone gives `3 id` from the first Künneth projector, whereas the third Chern class gives `id` directly.

An appendix records a dimension-independent extension of the argument. That extension was not part of the requested statement packet and should receive a separate independent review before being promoted. It is recorded because it is a strong audit consequence of the same calculation, not as a novelty claim.

## 1. Conventions

Let A be a complex abelian surface, B a second copy of A, and `X = A x Ahat`. The factors of `A x B x Ahat` are numbered 1, 2, 3. Write

- `P = c_1(P_A)` for the normalized Poincaré class on X;
- `P_23` for its counterpart on `B x Ahat`;
- `Q = P^3 / 6` in `H^6(X,Z)`;
- `z_ab` for the component of a class of bidegree `(a,b)` on a product.

All bidegrees in this document are **ordinary cohomological degrees on the two factors**, not Hodge bidegrees. Classes in the cohomology of abelian varieties are torsion free. Thus rational cohomological identities between integral classes are also identities in integral cohomology.

The correspondence convention is the one in the packet:

`Z^*(alpha) = (p_1)_*([Z] cup p_2^* alpha)`.

Consequently, `delta_i` has bidegree `(i,4-i)`. All cycle constructions below use integral Chow groups. Rational Chern characters are used to calculate the cohomology classes of integral Chern-class cycles; no rational Chow transform is asserted to preserve integral cycles.

## 2. The mixed homomorphism attached to a curve

Let an integral curve cycle on X be represented as

`Gamma = sum_i n_i (f_i,g_i)_*[C_i]`,

where each C_i is the smooth normalization of an irreducible curve, `f_i:C_i -> A`, `g_i:C_i -> Ahat`, and `n_i` is an integer, possibly negative. Subtracting values at basepoints defines the induced homomorphisms on Jacobians. Let `lambda_i:J(C_i) -> J(C_i)^hat` be its canonical principal polarization. Set

`M_Gamma = sum_i n_i (f_i)_* lambda_i^{-1} (g_i)_*^hat : A -> A`.

Every summand is a homomorphism of abelian varieties. A product of the J(C_i), with the integers n_i absorbed in the outgoing homomorphism, gives an actual factorization of M_Gamma. Thus, if `M_Gamma = [m]_A`, then `m in I_J(A)`.

The induced map on integral first homology depends only on the `(3,3)` component of `[Gamma]`. Indeed, its mixed pairing is computed by integrating `f_i^* alpha cup g_i^* beta` over C_i, for degree-one classes alpha on A and beta on Ahat. On X this is `integral_X [Gamma] cup alpha cup beta`, so only bidegree `(3,3)` contributes. The canonical polarization of a Jacobian identifies the intersection pairing on its first homology with the map appearing in the displayed composition. This proves that the geometric construction and the mixed pairing agree, with the normalization checked next.

Choose an oriented integral basis `x_1,...,x_4` for `H^1(A,Z)` and its Poincaré-dual basis `y_1,...,y_4` for `H^1(Ahat,Z)`, so that

`P = sum_i x_i y_i`,

and the products `x_1 x_2 x_3 x_4` and `y_1 y_2 y_3 y_4` have integral 1. The second orientation agrees with the complex orientation in dimension two. In the exterior algebra,

`Q = - sum_{|I|=3} x_I y_I`,

and

`integral_X Q x_i y_j = delta_ij`.

Therefore `M_Q = id_A`, in the normalization required in the packet. For any integral curve cycle whose `(3,3)` component is `mQ`, its mixed homomorphism is exactly `[m]_A`. Equality of homomorphisms follows from equality on integral first homology, since the homology realization of homomorphisms of complex abelian varieties is faithful.

This argument does not require A to be simple and does not require the remaining Künneth components of the curve cycle to vanish.

## 3. An integral K-theory construction

Represent `Z in CH^2(A x B)` by an integral sum of codimension-two irreducible subvarieties and put

`kappa_Z = sum_i n_i [O_{Z_i}] in K_0(A x B)`.

Since `A x B` is smooth and projective, coherent sheaves admit finite locally free resolutions and this is an integral algebraic K-class. The leading-term property of the Chern character gives

`ch_0(kappa_Z) = ch_1(kappa_Z) = 0`,

`ch_2(kappa_Z) = [Z]`.

Higher Chern-character terms can be nonzero; they will be tracked, not discarded. The leading-term statement and proper pushforward are the standard Riemann–Roch facts recorded in [S3]. Define

`E_Z = (q_13)_! ( q_12^* kappa_Z tensor [P_23] ) in K_0(X)`.

Here `!` means the alternating sum of the coherent higher direct images. This operation is integral in K-theory. Smoothness of X allows the resulting class to be treated as a virtual vector bundle. In particular, `c_2(E_Z)` and `c_3(E_Z)` are ordinary integral Chow classes, even if the transform is not an actual vector bundle and has virtual rank zero or negative rank.

Grothendieck–Riemann–Roch yields

`ch(E_Z) = (q_13)_*( q_12^* ch(kappa_Z) exp(P_23) )`.

The relative tangent bundle is the pullback of `T_B`, which is trivial. Thus the relative Todd factor is 1. This is the usual partial Poincaré transform on Chern characters; existence of the integral Fourier–Mukai operation itself is classical [S2]. Its categorical equivalence is not needed here.

### 3.1 The bidegree calculation

An input term in `ch_j(kappa_Z)` of bidegree `(a,2j-a)` can contribute only by being multiplied by `P_23^k/k!` with

`2j - a + k = 4`.

Its output bidegree is therefore

`(a,k) = (a,a+4-2j)`.

As `j >= 2`, the output always has first degree at least second degree. It has equal degrees exactly when `j=2`. Consequently the diagonal bidegrees of the output depend only on `[Z]`, and no higher Chern-character error can enter them.

For clarity, the only higher-term possibilities on a surface are:

| Input term | Input bidegree | Output bidegree |
|---|---|---|
| `ch_3(kappa_Z)` | `(2,4)` | `(2,0)` |
| `ch_3(kappa_Z)` | `(3,3)` | `(3,1)` |
| `ch_3(kappa_Z)` | `(4,2)` | `(4,2)` |
| `ch_4(kappa_Z)` | `(4,4)` | `(4,0)` |

Thus `c_1(E_Z)` has only bidegrees `(1,1)` and `(2,0)`, while `ch_2(E_Z)` has only `(2,2)`, `(3,1)`, and `(4,0)`. This remains true if the transformed class has nonzero rank.

### 3.2 Normalization on diagonal components

Let F denote the rational cohomological partial transform in the displayed Riemann–Roch formula. Then

`F(delta_i) = P^i/i!` for `0 <= i <= 4`.

One can establish this without any convention about an inverse Fourier transform. The partial transform of the diagonal structure sheaf is the normalized Poincaré line bundle on X. The normal bundle of the diagonal is trivial, so `ch(O_Delta) = [Delta]`. Hence `F([Delta]) = exp(P)`. Bidegrees identify each of the five summands separately. In particular,

`F(delta_1)=P`, `F(delta_2)=P^2/2`, `F(delta_3)=Q`.

The accompanying exact exterior-algebra script checks these equalities using `Delta = product_i (b_i-a_i)` and `P_23=sum_i b_i y_i` with the packet's correspondence convention.

## 4. Proof of S: algebraic delta_1 implies an actual summand

Assume `[Z] = delta_1` integrally. Section 3 gives

`(ch_1(E_Z))_11 = P`,

`(ch_2(E_Z))_22 = 0`,

`(ch_3(E_Z))_33 = 0`.

All other terms have strictly larger first degree than second degree. Write `c_i=c_i(E_Z)`. The universal Chern-character identities are

`ch_2 = (c_1^2 - 2c_2)/2`,

`ch_3 = (c_1^3 - 3c_1 c_2 + 3c_3)/6`.

Since products of strictly positive degree differences cannot contribute to equal bidegrees,

`(c_2)_22 = P^2/2`,

`(c_3)_33 = 2(ch_3)_33 - (c_1^3)_33/3 + (c_1 c_2)_33`

`             = 0 - P^3/3 + P^3/2 = P^3/6 = Q`.

The class `C = c_3(E_Z) in CH^3(X)` is an integral curve cycle. Section 2 gives `M_C = id_A`. Normalizing its finitely many irreducible curve components and absorbing their integer multiplicities in the outgoing homomorphism therefore provides

`A -> product_i J(C_i) -> A`

with composite `id_A`. This is an actual direct summand statement, with no localization and no passage to the isogeny category.

One can obtain even the **entire** class Q algebraically. In degree six the only possible bidegrees with first degree at least second degree are `(3,3)` and `(4,2)`. Put

`C_0 = C - [0_A] x (p_Ahat)_* C`.

The second term removes the `(4,2)` component, so `[C_0]=Q` in integral cohomology. This refinement is not needed for the direct-summand conclusion.

### Independence of the granted bound

The proof above has not used `2 in I_J(A)`. For comparison, the alternate integral curve `P c_2(E_Z)` has mixed component `P^3/2=3Q`; this would give `3 in I_J(A)` and require the granted bound to conclude. The `c_3` construction is the reason that bound can be removed from S.

## 5. Proof of S: an actual summand implies algebraic delta_1

Suppose there are homomorphisms

`a:A -> J=product_i J(C_i)`, `b:J -> A`, `b a=id_A`.

Write `a_i` and `b_i` for the components, so `sum_i b_i a_i=id_A`. Fix basepoints and Abel–Jacobi maps `j_i:C_i -> J(C_i)`. The map

`j_i^*:H^1(J(C_i),Z) -> H^1(C_i,Z)`

is an integral isomorphism of Hodge structures. Via the unimodular pairing on `H^1(C_i,Z)`, its inverse determines an integral Hodge class of bidegree `(1,1)` on `J(C_i) x C_i`. By the integral Lefschetz (1,1) theorem it is the class of an integral divisor D_i. Choosing the inverse as specified fixes its sign. This is equivalently the suitable signed normalized Poincaré divisor.

Pull D_i back along `a_i x id_Ci` and push it forward along

`id_A x (b_i j_i): A x C_i -> A x A`.

The result Z_i is an integral codimension-two cycle. Its class has only bidegree `(1,3)`. On `H^1(A,Z)` its action is

`a_i^* (j_i^*)^{-1} (b_i j_i)^* = a_i^* b_i^* = (b_i a_i)^*`.

It acts trivially on every other degree. Thus `sum_i Z_i` has class `delta_1`. Addition of homomorphisms agrees with addition on first cohomology, so the sum of the displayed maps is the identity. This argument also works in every dimension. The implication is classical; [S1, Proposition 2.8(ii)] is a published locator.

Together Sections 4 and 5 prove S, including non-simple surfaces.

## 6. The integral lattice assertion in P

Now assume all the hypotheses in P: `NS(A)=Z ell`, ell primitive of type `(1,2)`, `End_HS H^1(A,Q)=Q`, and `End_HS T(A)_Q=Q`, with `T=ell^perp`.

An integral algebraic correspondence acts on `H^1(A,Q)` by a rational scalar t. It is an integral matrix, so its rational eigenvalue is an integer. Similarly its scalar s on T is an integer: it is a rational eigenvalue of an integral endomorphism of `H^2(A,Z)`. Its action on the primitive integral vector ell is `n ell`, so n is integral.

There are no rational Hodge maps between T and `Q ell`. A map from `Q ell` to T would give a rational `(1,1)` class in T, contradicting `NS(A)_Q=Q ell`. The opposite-direction vanishing follows by duality for polarized Hodge structures. Thus the action on all of `H^2(A,Q)` is

`Z^* = s id + (n-s) pr_ell`,

where

`pr_ell(v) = (v cup ell)/4 * ell`,

because `ell^2=4`. The lattice `H^2(A,Z)` is unimodular and ell is primitive, so there is an integral v with `v cup ell=1`. As `Z^*-s id` is integral, `(n-s)ell/4` is integral; primitivity implies

`4 divides n-s`.

There is also a coordinate verification. In a symplectic basis one has `ell=x_1x_2+2x_3x_4`; taking `v=x_3x_4` gives `v cup ell=1`. This checks the denominator 4 directly.

## 7. Exact construction and coefficient in P

Use the K-class E_Z from Section 3 and set

`Gamma_Z = P c_2(E_Z) in CH^3(X)`.

This is an integral curve cycle. Since `(c_1(E_Z))_11=tP`,

`(c_2(E_Z))_22 = t^2 P^2/2 - F(z_22)`.

The action computed in Section 6 identifies the whole `(2,2)` component as

`z_22 = s delta_2 + (n-s)/4 * (ell boxtimes ell)`.

No algebraicity of an individual Künneth component is being assumed here. This is a cohomological identity used to calculate the class of the already integral cycle Gamma_Z.

Using `F(delta_2)=P^2/2`, it follows that

`F(z_22) = s P^2/2 + (n-s)/4 * ell F_A(ell)`.

Here `F_A(ell) = integral_A ell exp(P)`. Its sign and the resulting coefficient can be checked directly. Choose the basis used above and Poincaré-dual y_i. Then

`ell = x_1x_2 + 2x_3x_4`,

`F_A(ell) = -2y_1y_2 - y_3y_4`,

`P ell F_A(ell) = 2Q`.

The last identity follows by expanding four nonzero exterior monomials, and is checked by the supplied exact script. Consequently,

`[Gamma_Z]_33 = t^2 P^3/2 - s P^3/2 - (n-s)/4 * 2Q`

`               = (3(t^2-s) - (n-s)/2) Q`.

Section 2 gives the exact mixed homomorphism

`M_Gamma_Z = [m_Z]_A`,

`m_Z = 3(t^2-s) - (n-s)/2`.

Because `4 | n-s`, the last summand is even. Since `t^2=t mod 2`,

`m_Z = t-s mod 2`.

This proves the precise formula and congruence requested in P. The higher Chern-character terms cannot change the mixed coefficient; their allowed bidegrees were listed in Section 3.1. As in Section 4, subtracting `[0_A] x (p_Ahat)_* Gamma_Z` even produces an integral cycle of full class `m_Z Q`.

## 8. The restrictive existence criterion

First, the factorization of 2 needed here follows internally from Section 7. Take the integral correspondence `Z_0 = ell boxtimes ell`, represented by the product of two divisors. Its actions are `(t,s,n)=(0,0,4)`, so the formula gives `m_Z0=-2`. Negating the outgoing homomorphism produces a factorization of 2. Thus the packet's more general granted bound is unnecessary in this restrictive scope.

If some integral correspondence has t-s odd, Section 7 gives an odd integer `m_Z in I_J(A)`. The set I_J(A) is an ideal of Z: integer multiples and sums of factorizations factor through the corresponding products. Hence `gcd(2,m_Z)=1` gives `1 in I_J(A)`. More concretely, the factorization for `m_Z` minus `(m_Z-1)/2` times the factorization for 2 factors the identity through a product of Jacobians.

Conversely, an actual summand has an algebraic delta_1 by Section 5. This correspondence has `t=1`, `s=0`, `n=0`, so t-s is odd.

This proves both directions of the existence assertion in P. It does not produce an opposite-parity correspondence on an undecided surface, and no such example is claimed.

## 9. Optional extension: the same first-projector argument in dimension g

This section records a consequential extension of the independently reconstructed proof. It is not used for S or P.

Let A be a complex abelian variety of dimension g and suppose its cohomological first Künneth projector has an integral cycle representative Z of codimension g on `A x A`. Let kappa be the sum of structure-sheaf classes of a representative of Z. Then `ch_j(kappa)=0` for `j<g` and `ch_g(kappa)=delta_1`. Form the partial K-theory Poincaré transform E on `A x Ahat`.

An input term in `ch_j(kappa)` of bidegree `(a,2j-a)` transforms to bidegree

`(a,a+2g-2j)`.

Every output has nonnegative difference between first and second degree, and only j=g has difference zero. The equal-degree part of `ch(E)` is therefore P alone. On the subring with nonnegative degree difference, projection to difference zero is a ring homomorphism. The total Chern-class identity

`c(E) = exp( sum_{r>=1} (-1)^(r-1) (r-1)! ch_r(E) )`

therefore shows that its equal-degree part is `exp(P)`. It follows that

`[c_{2g-1}(E)]_(2g-1,2g-1) = P^(2g-1)/(2g-1)!`.

In that total degree the only possible additional component has bidegree `(2g,2g-2)`. Subtracting the product of `0_A` with the pushforward to Ahat removes it integrally. Thus the full minimal Poincaré class is algebraic. Its mixed homomorphism is `(-1)^g id_A` in the compatible oriented basis; either sign gives an actual summand. The reverse direction is the construction of Section 5.

The extra scope is a deliberate audit flag. The published 2024 version of [S1] explicitly leaves the general reverse implication open on p. 2473. That historical fact is not a mathematical objection to the calculation, but it makes independent review particularly important. I found no counterexample or gap in the bidegree, K-theory, or Chern-class argument during this attempt. No priority or novelty assessment is made.

## 10. Primary-source locators and dependency boundaries

[S1] Claire Voisin, **Cycle classes on abelian varieties and the geometry of the Abel–Jacobi map**, *Pure and Applied Mathematics Quarterly* 20 (2024), no. 5, 2469–2496, arXiv:2212.03046. Definition 1.9 and the general open-question discussion: printed p. 2473. Proposition 2.8(ii), Lemma 2.9 and their proofs: Section 2.1, printed pp. 2479–2480. Author's published PDF: https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/PAMQ-20-5-a14-VOISIN.pdf . Earlier author PDF actually read: https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/abvaretcycles.pdf . Used as an external primary locator for the classical summand-to-projector direction and historical scope; Section 5 also reconstructs that direction.

[S2] Shigeru Mukai, **Duality between D(X) and D(Xhat) with its application to Picard sheaves**, *Nagoya Mathematical Journal* 81 (1981), 153–175, DOI: https://doi.org/10.1017/S002776300001922X . Section 1, formula (1.4), Proposition 1.4, and Section 2, Proposition 2.1, printed pp. 154–156, supply the integral derived-transform construction. Theorem 2.2 is stronger than what is needed. Publisher PDF actually read: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BDBEBAC584BE15236C2D62C383A34245/S002776300001922Xa.pdf/duality-between-dx-and-with-its-application-to-picard-sheaves.pdf .

[S3] William Fulton, **Intersection Theory**, second edition, Springer, 1998. Example 3.2.3: the Chern-character identities; Theorem 18.3(5): the leading term for a subvariety; Corollary 18.3.1(c): proper Riemann–Roch. The exact statements were checked in search-returned excerpts of the authored book, including the displayed leading-term assertion. No full local book was read. Search-returned textual mirrors were https://djvu.online/file/87GFN2nbfbdF7 and https://djvu.online/file/Pl4avuZzLcI6I . These are locators of the consulted excerpts, not a claim that those mirrors are publisher-controlled. The proof uses the textbook's stated theorems, not commentary from another author.

[S4] Thorsten Beckmann and Olivier de Gaay Fortman, **Integral Fourier transforms and the integral Hodge conjecture for one-cycles on abelian varieties**, *Compositio Mathematica* 159 (2023), no. 6, 1188–1213, arXiv:2202.05230. Propositions 3.11 and 3.12 were consulted for background: https://www.cambridge.org/core/journals/compositio-mathematica/article/integral-fourier-transforms-and-the-integral-hodge-conjecture-for-onecycles-on-abelian-varieties/AC12934E24BDAA5B2CD04372A3090416 . Their integral-Chow Fourier equivalence is **not** an input to Sections 3–9; using it to assume the desired integrality would be circular.

Granted input G2: `2 in I_J(A)` for every complex abelian surface, exactly as authorized in the statement packet. The final reconstruction does not use G2: Section 4 constructs the identity directly, and Section 8 constructs 2 in the restrictive scope from `ell boxtimes ell`. The general bound's proof and source validation remain outside this addition-only reconstruction.
