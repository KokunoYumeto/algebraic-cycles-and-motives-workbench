# Independent reconstruction: Jacobian indices and integral inverse correspondences

## Status and independence boundary

Prepared 30 November 2026 by **GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; numerical effort not exposed**. This is a same-model independent reconstruction, not human verification, model-diverse verification, or formal verification.

The sole project input was `records/jacobian_handoff/STATEMENT_ONLY_CORE.md`, with SHA256 `ad9d36d765b08e0254906d53bcc564b7497d577e6378e9fd8b57f98eb69945a6`. No local source proof, previous check, other worker's record, or full project-authored public paper was read before this record was frozen. A broad web search accidentally returned project-related title/abstract snippets repeating statements already in the packet. That incidental exposure is disclosed in `EXPOSURE_AND_SOURCES.md`; it prevents describing this as literally zero public-project exposure. Those hits were not opened or used as evidence.

**Conclusion.** Assertions A–D and Q follow from the proofs below and the explicitly identified external results. No substantive counterexample was found. The curve-class clause of A must be read for positive dimension; for dimension zero the scalar statement is true, but the expression with `(g-1)!` is undefined. The arbitrary-characteristic proof uses the full polarization-quotient theorem, not a prime-to-characteristic-only version. The very-general assertions in C import the specified 2025–2026 primary preprints.

Throughout, algebraic cycles have ordinary integer coefficients. We never infer integral algebraicity merely from rational algebraicity. We use standard functorial Poincaré duality, the Abel–Jacobi principal polarization, and the exterior-algebra description of the integral cohomology of abelian varieties. In positive characteristic, all cohomological statements use a prime different from the characteristic.

## 1. Elementary structure of the scalar ideal

Write `J = product_i J(C_i)`. If maps `a:A -> J` and `b:J -> A` have composite `[n]`, replacing `b` by `[r]b` realizes `rn`. Given realizations of `n` and `n'`, use the product of the two intermediate products, the product of the first maps, and the sum of the second maps to realize `n+n'`. Thus the set in the packet really is an ideal of the integers; there is no distinction here between “integers individually realized” and the ideal they generate.

If `A` is a retract of `X`, then `I_J(X) subset I_J(A)`: insert the inclusion and retraction on the two sides of a factorization for `X`. Consequently `s_J(A)` divides `s_J(X)`.

The ideal is nonzero. For example, choose an ample line bundle `L`, replace it by a sufficiently high power, and take a smooth complete-intersection curve representing `c_1(L)^(g-1)`. The curve calculation in §2 gives a factorization of `[(g-1)! chi(L)]`. For dimension one, the variety itself is a curve and its Jacobian. Dimension zero is harmless for the scalar ideal.

Finally, `[1]` factoring through `J` is exactly an actual direct-summand decomposition in the category of abelian varieties: if `ba=1`, then `a` is a closed immersion, `b` is split, and `J` is isomorphic to `A x ker(b)`. In particular the kernel is an abelian variety in this split situation. This is stronger than an isogeny decomposition.

## 2. The curve-to-homomorphism calculation

Let `f:C -> A` be a map from a smooth projective connected curve with a chosen basepoint, and let `u:J(C) -> A` be its induced homomorphism after translating the image so that the basepoint maps to zero. Translation does not affect its cohomology class. Denote the Jacobian principal polarization by `lambda_C`.

The integral curve class `f_*[C]` determines an alternating bilinear form on `H^1(A)` by

\[
  (x,y)\longmapsto \int_A f_*[C]\cup x\cup y
                 =\int_C f^*x\cup f^*y.
\]

Under duality this is the alternating tensor of the homomorphism

\[
  u\lambda_C^{-1}\widehat u:\widehat A\longrightarrow A.       \tag{2.1}
\]

This assertion is integral: the cup-product pairing on a curve is unimodular and is the pairing defining its canonical principal polarization. It follows first for one curve by the displayed projection formula and then for an integral linear combination of curves by additivity.

For a principal polarization `theta` on `A`, the class

\[
 \gamma_\theta=\theta^{g-1}/(g-1)!
\]

corresponds in (2.1) to `lambda_theta^{-1}`. To check the coefficient, choose a symplectic basis in which `theta=sum_i x_i wedge y_i`. Its divided power is the sum of the products omitting one pair. Pairing it with `x_i wedge y_i` gives one, and its pairings with the other basis pairs give the standard inverse alternating matrix. There is no extra factor of `g`, `g-1`, or two.

Thus, if an integral cycle `sum_i epsilon_i f_i*[C_i]` has class `n gamma_theta`, then

\[
 \sum_i\epsilon_i u_i\lambda_{C_i}^{-1}\widehat u_i
       = n\lambda_\theta^{-1},
\]

and hence

\[
 \sum_i\epsilon_i u_i\lambda_{C_i}^{-1}\widehat u_i\lambda_\theta
       =[n]_A.                                                  \tag{2.2}
\]

This realizes `n` through the product of the `J(C_i)`. In arbitrary characteristic, equality of the maps follows from equality on the Tate module at one allowed prime, since the Tate-module realization is faithful on algebraic homomorphisms. No surjectivity assertion in Tate's isogeny theorem is being used.

For clarity, faithfulness is elementary here. A nonzero homomorphism has a positive-dimensional abelian image, and the induced map of rational Tate modules has that positive-dimensional image. Equivalently, a homomorphism zero on all prime-to-characteristic torsion of one prime is divisible by arbitrarily high powers of that prime in the finitely generated torsion-free Hom group, so is zero.

The same calculation for a nondegenerate line bundle `L` gives the adjugate identity

\[
 \gamma_L \longleftrightarrow \chi(L)\lambda_L^{-1}.
                                                               \tag{2.3}
\]

One can verify it in an alternating basis of type `(d_1,...,d_g)`: the coefficients of `gamma_L` are the products of all `d_j` except one. Multiplying the associated tensor by `lambda_L` gives `product_j d_j = chi(L)`. Formula (2.3) is an identity over the rational Tate module and both resulting homomorphisms are integral, so faithfulness gives the asserted equality of homomorphisms even at primes dividing `chi(L)`.

An integral curve on a smooth variety may be singular. Over the algebraically closed base, its normalization is a smooth projective curve, and its pushforward gives the original cycle with multiplicity one. Therefore this calculation applies to all ordinary integral algebraic one-cycles in the packet. Rational components contribute zero to the homomorphisms.

## 3. Proof of D: exact integral inverse correspondences

This proof does not require a polarization on `A`.

Let an integral curve in `widehat A x A` have normalization `C`, with projections

\[
  x:C\to\widehat A,\qquad y:C\to A.
\]

Choose a basepoint, translate the maps, and write `x_J:J(C)->widehat A` and `y_J:J(C)->A` for the associated homomorphisms. The correspondence action of this curve is `y_*x^*`. Under the canonical identifications in the definition of `psi_A`, this action corresponds to the Tate-module realization of

\[
  h_C=y_J\lambda_C^{-1}\widehat{x_J}: A\longrightarrow A.       \tag{3.1}
\]

Here is the functorial check. The domain `H^1(widehat A)` is `T_ell A(-1)`. Pullback along `x` is, after the curve duality identification, the Tate map of `lambda_C^{-1} widehat{x_J}`. Pushforward along `y` is the Tate map of `y_J`, by Poincaré duality and functoriality. Therefore

\[
  \psi_A\circ (y_*x^*)=T_\ell(h_C)(-1).                         \tag{3.2}
\]

The identical argument uses integral homology in the Betti setting. The two possible universal sign conventions change both displayed identifications by one global sign; they do not alter the scalar ideal or the equivalence.

Suppose `Z=sum_i epsilon_i Z_i` satisfies `Z_*=n psi_A^{-1}`. Apply (3.2) to the normalizations. The homomorphism

\[
 h=\sum_i\epsilon_i y_{J,i}\lambda_{C_i}^{-1}\widehat{x_{J,i}}
\]

has Tate realization `[n]`. Faithfulness at this one prime gives `h=[n]` as an algebraic homomorphism. The first map to the product of Jacobians has components `lambda_{C_i}^{-1} widehat{x_{J,i}}`, and the second map is the sum of `epsilon_i y_{J,i}`. Hence `n in I_J(A)`.

Conversely, suppose

\[
 A\xrightarrow{a=(a_i)}\prod_i J(C_i)
   \xrightarrow{b=\sum_i b_i} A,
 \qquad \sum_i b_i a_i=[n].
\]

Let `iota_i:C_i -> J(C_i)` be Abel–Jacobi maps and define

\[
 x_i=\widehat{a_i}\lambda_{C_i}\iota_i:C_i\to\widehat A,
 \qquad y_i=b_i\iota_i:C_i\to A.
\]

Since `lambda_C` is symmetric under biduality,

\[
 \lambda_{C_i}^{-1}\widehat{x_{J,i}}=a_i.
\]

The ordinary integral cycle `sum_i (x_i,y_i)_*[C_i]` therefore induces `n psi_A^{-1}` by (3.2). A global sign may be inserted if the other permitted convention is chosen. Constant image components have zero pushforward in dimension one and zero contribution to the relevant map. The construction also covers `n=0` and negative integers.

This proves both directions of D over any algebraically closed field and over integral Betti cohomology. In particular, the proof produces actual integral algebraic homomorphisms, not rational quasi-homomorphisms.

## 4. Specializing fixed minimal curve multiples

We need the following standard specialization observation in a precise form.

Let a smooth projective family of polarized abelian varieties over an integral base carry an integral cycle on its geometric generic fiber of class `n theta^(g-1)/(g-1)!`. After a finite extension of the generic field the cycle is defined. Take closures over a valuation ring through the desired special point and specialize the cycle. The resulting one-cycle has integer multiplicities, and compatibility of cycle classes with smooth proper base change preserves the displayed equality in every prime-to-residue-characteristic integral cohomology group.

In equal characteristic zero one may use a relative Chow space or a relative Hilbert scheme. In the applications below the generic cycles are effective with fixed polarization degree. The appropriate relative cycle parameter space is proper, and a component dominating the moduli space has image the whole moduli space. The cohomological equality is constant in a connected smooth family and is preserved under specialization. Thus a generic geometric construction with this fixed coefficient yields the same coefficient on every complex ppav, including decomposable ones. No averaging or field trace multiplies the coefficient: the specialization is taken after extension of a valuation ring, rather than pushed down by the field degree.

Every principally polarized abelian variety in characteristic `p` lifts with its polarization to characteristic zero. We use Grothendieck's polarized deformation theorem as stated by Oort [S3, Theorem 2.4.1 and Corollary 2.4.2, pp. 286–287]. The polarization is separable because it is principal; this remains true when `p=2`. Formal lifting over a Witt ring and algebraization give an abelian scheme. The preceding specialization argument then applies to the geometric generic fiber.

To avoid cardinality assumptions, first descend the given ppav to an algebraic closure of a finitely generated field of the appropriate characteristic. In characteristic zero, existence of a cycle over a complex extension descends to a point of its finite-type cycle parameter space over an algebraic closure of a field of definition. Thus the complex existence statements used below hold over arbitrary algebraically closed characteristic-zero fields, and the mixed-characteristic specialization is legitimate. The single specialized integer cycle works simultaneously for all primes different from `p`.

## 5. Proof of A

### 5.1 The principally polarized input in dimensions at most three

A general complex ppav of dimension at most three is a Jacobian. This can be seen directly from the differential of the Torelli map. In genus two, multiplication `Sym^2 H^0(K_C) -> H^0(2K_C)` is an isomorphism. In genus three, take a nonhyperelliptic curve; its canonical model is a plane quartic and lies on no quadric, so the same multiplication map is an isomorphism. The source and target moduli spaces have equal dimensions in these cases, and the Torelli differential is dual to this multiplication map, giving a dominant map. Dimension one is immediate.

Poincaré's formula for the Abel–Jacobi curve gives its class `gamma_theta`. Section 4 extends the class to every complex ppav in these dimensions and then to every characteristic. Formula (2.2) gives

\[
  1\in I_J(B)\qquad (\dim B\leq3).                              \tag{5.1}
\]

This argument imports the classical Torelli differential and Abel–Jacobi class formula, and explains the low-genus dominance rather than requiring an unverified characteristic-two Torelli statement.

### 5.2 Dimensions four and five

Beauville [S1, §6, especially Proposition 6.4 and Theorem 6.5] supplies dominance of the ordinary Prym construction in these dimensions over the complex numbers. Its characteristic-not-two extension is not used to cover characteristic two.

For an ordinary Prym `B` of an étale double cover, let `i:B -> J(C)` be its inclusion, with principal polarization `theta` on `B`. The restricted Jacobian polarization is `2 theta`. Define the integral adjoint

\[
 q=\lambda_\theta^{-1}\widehat i\lambda_C:J(C)\to B.
\]

Then `qi=[2]`. Moreover the Abel–Jacobi curve pushed forward by `q` has class `2 gamma_theta`: by (2.1) its tensor is

\[
 q\lambda_C^{-1}\widehat q=2\lambda_\theta^{-1}.
\]

The tensor/class correspondence is injective, since `H^2` is the exterior square of `H^1`. Thus the coefficient is exactly two. In particular this is the pushforward under the natural homomorphism to the Prym; no incompatible convention for a different Prym-associated curve is substituted.

Specialization as in §4 proves that `2 gamma_theta` is an integral algebraic curve class for every ppav of dimensions four and five over every algebraically closed field, including characteristic two. Together with (5.1) and (2.2), this proves the dimension-at-most-five part of A.

### 5.3 Dimension six

Alexeev–Donagi–Farkas–Izadi–Ortega [S2, Theorem 0.1] prove that the general complex ppav of dimension six is a Prym–Tyurin variety of exponent six inside a Jacobian. If `i:B -> J(C)` is that inclusion, then `i^*Theta_C=6 theta`. The preceding adjoint calculation with six in place of two gives a curve class `6 gamma_theta` and a scalar factorization `[6]`.

Their Corollary 0.2 already states the effective curve-class conclusion for every complex ppav of dimension six. Section 4 extends it to all characteristics, without asserting that the Prym–Tyurin construction itself is available in bad characteristic. Formula (2.2) gives `6 in I_J(B)` there as well.

### 5.4 Transfer across a polarization quotient

We use the full classical polarization-quotient theorem: over an algebraically closed field, for every ample line bundle `L` on an abelian variety `X`, there exist an isogeny `q:X -> B` and a principal polarization `Theta` on `B` with `lambda_L=widehat q lambda_Theta q`. Its exact source is Mumford [S4, Corollary 1, p. 234], explicitly restated without a separability restriction by Oort [S3, §2.4 remark, p. 286]. This is a theorem about finite subgroup schemes; replacing it with a statement about geometric torsion points would lose inseparable cases.

Write `d=chi(L)>0`. The degree formula for polarizations gives

\[
  (\deg q)^2=\deg\lambda_L=d^2,
 \quad\text{hence }\deg q=d.
\]

The finite commutative group scheme `ker(q)` is killed by its order `d`. For example, over an algebraically closed field a composition series of a finite commutative group scheme has prime-order factors, and multiplying the annihilators in the series gives this assertion. Therefore `[d]_X` descends through `q`, giving a homomorphism `r:B -> X` with `rq=[d]_X`.

If `N in I_J(B)`, composing its factorization with `q` and `r` yields

\[
  Nd\in I_J(X).                                                \tag{5.2}
\]

This does not require `q` to be étale.

### 5.5 Ample Euler-characteristic gcds

For any abelian variety `X`, the gcd of `chi(L)` over ample line bundles equals the gcd over all line bundles. One inclusion is immediate. For the reverse, fix an ample `H` and an arbitrary `L`. The function

\[
  P(t)=\chi(L\otimes H^{\otimes t})
\]

is an integer-valued polynomial of degree at most `dim X`, and its line bundles are ample for all sufficiently large integers `t`. The relation `Delta^(dim X+1) P=0` expresses each preceding value as an integer linear combination of later consecutive values. A common divisor of all sufficiently large values therefore divides `P(0)=chi(L)`. This proves the gcd equality without introducing a factorial.

Consequently, if all ppav of dimension `h` have `N in I_J`, equation (5.2) gives

\[
  s_J(X)\mid N\delta(X)\qquad (\dim X=h).                       \tag{5.3}
\]

Applying (5.1) and (5.3) in dimensions two and three gives `s_J(A) | delta(A)`.

Now set `X=A x widehat A`. The homomorphism of the normalized Poincaré line bundle is the factor-interchange isomorphism `X -> widehat X`. Hence the Riemann–Roch degree identity gives `chi(P)^2=1`, so `delta(X)=1`. We do not claim that `P` is ample or that `X` is principally polarizable.

For an abelian surface, `dim X=4`; (5.3) and the already proved principal bound give `s_J(X)|2`. For an abelian threefold, `dim X=6`, and the same argument gives `s_J(X)|6`. Since `A` is a retract of `X`, we obtain

\[
 s_J(A)\mid\gcd(2,\delta(A))\quad (\dim A=2),
 \qquad
 s_J(A)\mid\gcd(6,\delta(A))\quad (\dim A=3).
\]

If the displayed gcd is one, the ideal property in §1 gives a factorization of `[1]` through a finite product of Jacobians. This completes A, including characteristic two.

## 6. Proof of B

The ideal `M(A)` is nonzero because `theta^(g-1)` is an algebraic intersection class, so `(g-1)! in M(A)`. If `n in M(A)`, equation (2.2) shows `n in I_J(A)`. Therefore

\[
  s_J(A)\mid m(A).                                             \tag{6.1}
\]

For the reverse divisibility up to a square, take a factorization

\[
 A\xrightarrow{a}J\xrightarrow{b}A,
 \qquad ba=[s_J(A)],
\]

with `J` a product of curve Jacobians. The class `a_* gamma_A` is an **integral** Hodge class of curve degree on `J`; pushforward preserves the integral lattice. Beckmann–de Gaay Fortman [S5, Theorem 1.2] prove the integral Hodge conjecture for one-cycles on any such product. Choose an integral algebraic cycle `W` on `J` with `[W]=a_*gamma_A`.

Then

\[
 [b_*W]=(ba)_*\gamma_A=[s_J(A)]_*\gamma_A
                   =s_J(A)^2\gamma_A.                         \tag{6.2}
\]

The last equality uses homological degree two: multiplication by `s` acts by `s^2` on `H_2`. It is not the degree `s^(2g)` of the isogeny, nor the action `s^(2g-2)` on the contravariant cohomology group. This distinction is essential.

Equation (6.2) proves `m(A)|s_J(A)^2`. Combining with (6.1), the two indices have the same set of prime divisors. If `m(A)` is squarefree, every prime factor of `m(A)` divides `s_J(A)`, so `m(A)|s_J(A)`; with (6.1), equality follows.

Only the integral Hodge theorem for products of Jacobians is imported here. No integral Fourier transform for arbitrary abelian varieties, and no equality of the two indices in general, has been assumed.

## 7. Proof of C and exact contemporary inputs

We use the following pinned primary statements:

* Engel–de Gaay Fortman–Schreieder [S6], `arXiv:2507.15704v3`, Theorem 1.1 and Corollary 1.2: in dimensions four and five the integral algebraic curve classes on a very general ppav are exactly the even multiples of its minimal class. Thus `m(A)=2`.
* Engel–de Gaay Fortman–Schreieder [S7], `arXiv:2512.04902v1`, Theorem 1.2: in dimension six the smallest positive algebraic multiple is six. Thus `m(A)=6`.
* Engel–Schreieder [S8], `arXiv:2606.31894v1`, Theorem 1.1 and Corollary 1.2: for a very general ppav and codimension `k<g`, every algebraic multiple of `theta^k/k!` is divisible by every prime `p<=(k+1)/2`.

Apply the squarefree conclusion of B to the first two results. It gives `s_J(A)=2` for dimensions four and five and `s_J(A)=6` for dimension six.

For arbitrary `g>=4`, apply the third result with `k=g-1`. By linearity its divisibility statement holds for cycles with negative integer coefficients as well as for integral subvarieties. It follows that every prime `p<=g/2` divides `m(A)`. By B it divides `s_J(A)` too.

Finally, (6.1) and the algebraic intersection class `theta^(g-1)` give

\[
  s_J(A)\mid m(A)\mid(g-1)!.
\]

The relevant very-general conditions may be imposed simultaneously: for each fixed dimension the union of the countable exceptional sets of these finitely many statements is still a countable union of proper closed subsets. The argument concerns the usual complex moduli space, not a claim about every ppav or a characteristic-positive very-general locus.

This is a deduction from the imported primary theorems, not an independent verification of their matroid computations or their long degeneration arguments. The distinction is recorded in the self-audit.

## 8. A low-dimensional integral Hodge lemma for Q

We first justify that every complex abelian variety `B` of dimension at most three satisfies the integral Hodge conjecture for one-cycles.

The cohomological Fourier transform is an integral Hodge isomorphism from curve classes on `B` to divisor classes on `widehat B`, with a fixed global sign. Let `alpha` be an integral Hodge curve class. Its Fourier transform is an integral `(1,1)` class, hence the first Chern class of a line bundle by the Lefschetz `(1,1)` theorem.

Every line-bundle class is a difference of ample line-bundle classes: for an ample `H`, both `L+tH` and `tH` are ample when `t` is sufficiently large. It therefore suffices to consider an ample line bundle `M` on `widehat B`.

By the polarization-quotient theorem, choose `q:widehat B -> P` to a ppav with `lambda_M=widehat q lambda_Theta q`. The dual ppav `widehat P` has principal polarization homomorphism `lambda_Theta^{-1}`. Since its dimension is at most three, §5.1 gives an algebraic minimal curve class on `widehat P`. Its pushforward under `widehat q:widehat P -> B` has associated tensor

\[
 \widehat q\,\lambda_\Theta\,q=\lambda_M.
\]

By the integral Fourier/tensor identification, this pushforward is the Fourier inverse of `c_1(M)`, up to the consistent sign. Taking differences proves the lemma for all `alpha`. This proof supplies the integral statement needed below and does not infer it just from isogeny invariance of rational cohomology.

## 9. Proof of Q

### 9.1 The Néron–Severi lattice and its rank-one equation

Put `lambda=lambda_theta` and `mu=e lambda^{-1}`. The assumptions `End(A)=Z` and `NS(A)=Z theta` imply

\[
 \operatorname{Hom}(A,\widehat A)=\mathbb Z\lambda,
 \qquad
 \operatorname{Hom}(\widehat A,A)=\mathbb Z\mu.                   \tag{9.1}
\]

Indeed, after tensoring with the rationals every such homomorphism is a rational scalar times the indicated polarization or its inverse. Symmetry and the Lefschetz `(1,1)` identification give the first integral generator. For the second, the least positive integer `r` for which `r lambda^{-1}` is integral is exactly the exponent `e` of `ker(lambda)`. In type `(1,d_2,...,d_g)`, this is `d_g`. The dual polarization thus is primitive; its type is obtained by reversing the integers `e/d_i` and begins with one.

The product formula for the Picard group, or its integral alternating-form description, gives

\[
 \operatorname{NS}(X)=\mathbb ZD\oplus\mathbb ZP\oplus\mathbb Z\widehat D.
                                                               \tag{9.2}
\]

For `L=aD+bP+c Dhat`, its symmetric homomorphism `X -> widehat X` is

\[
 \lambda_L=
 \begin{pmatrix}
   a\lambda & b\operatorname{id}_{\widehat A}\\
   b\operatorname{id}_A & c\mu
 \end{pmatrix}.                                                \tag{9.3}
\]

Identify the two isogenous factors rationally using `lambda`. Then (9.3) becomes the scalar matrix

\[
 \begin{pmatrix}a&b\\ b&ce\end{pmatrix}.
\]

A nonzero class therefore has image dimension `g`, rather than `2g`, exactly when

\[
                 eac=b^2.                                    \tag{9.4}
\]

All proper positive-dimensional abelian subvarieties of `X` have dimension `g`: `X` is isogenous to the square of the simple variety `A`, and a subvariety has simple multiplicity zero, one, or two. A proper subvariety cannot have multiplicity two.

### 9.2 Fourier images of curves supported on a proper abelian subvariety

Translations act trivially on cohomology, so their presence in the definition of `C_prop` changes none of the following groups.

Let `i:B -> X` be a proper positive-dimensional abelian subvariety. Fourier functoriality gives

\[
 \mathcal F_X(i_*\beta)=\widehat i^{\,*}\mathcal F_B(\beta),     \tag{9.5}
\]

before the factor-interchange identification in the question. If `beta` is a curve class on `B`, its Fourier transform is an integral Hodge divisor class on `widehat B`. The right side of (9.5) factors through a quotient of dimension `g`. After the prescribed factor interchange it is therefore an element of (9.2) whose associated homomorphism has rank at most `g`.

If the class is nonzero, it satisfies (9.4). To justify this even when the curve class is not positive after Fourier transform, note that `B` is simple, isogenous to `A`; a nonzero symmetric homomorphism on `widehat B` is an isogeny. Thus its pullback has rank exactly `g`. Sums of such images need not themselves satisfy (9.4), but the subgroup is generated by classes that do.

Conversely, take a nonzero integral triple satisfying (9.4). Its line-bundle class has a rational radical of dimension `g`. After changing its sign if necessary, its Hermitian form is positive semidefinite: if `b!=0`, the two diagonal coefficients have the same sign by (9.4); if `b=0`, precisely one diagonal entry may be nonzero. Let `K` be the connected kernel and let `q:X -> Y=X/K` be the quotient.

The integral alternating form descends **integrally** to the quotient lattice. Indeed, the radical lattice is `Lambda_X intersect ker(E_L)`, which is saturated, and the form vanishes on it. Therefore there is an ample class `M` on the dimension-`g` quotient `Y` such that

\[
                      c_1(L)=q^*c_1(M).                       \tag{9.6}
\]

This argument rules out an unrecorded finite-index denominator in descending the divisor. It is the cohomological class that is required; a possible `Pic^0` adjustment of a representing line bundle is immaterial.

The dual inclusion `widehat q:widehat Y -> widehat X`, followed by the inverse of the factor-interchange isomorphism, is a proper abelian subvariety of `X`. The inverse Fourier transform of `c_1(M)` is an integral Hodge curve class on `widehat Y`. By §8, since `g` is two or three, it is represented by an ordinary integral algebraic one-cycle. Push this cycle forward along the inclusion and apply (9.5). Equation (9.6) shows that the resulting Fourier image is exactly `L`, with the sign adjusted if necessary.

It follows that `F(C_prop(X))` is **exactly** the subgroup of (9.2) generated by the integer triples satisfying (9.4). Both containments are now established; rational rank-one generation alone would not suffice.

### 9.3 Arithmetic of the generated lattice

The triples `(1,0,0)` and `(0,0,1)` satisfy (9.4), so the group contains `D` and `Dhat`.

For every triple in (9.4), `e` divides `b^2`. Therefore for each prime `ell`,

\[
 v_\ell(b)\geq\left\lceil\frac{v_\ell(e)}2\right\rceil.
\]

Every mixed coefficient is divisible by

\[
 \kappa(e)=\prod_\ell\ell^{\lceil v_\ell(e)/2\rceil}.
\]

For the converse, write `e=u v^2` with `u` squarefree. Then `kappa=uv` and the triple

\[
                  (1,\kappa,u)
\]

satisfies (9.4), because `eu=u^2v^2=kappa^2`. Subtracting `(1,0,0)` and `u(0,0,1)` yields `(0,kappa,0)`. Hence

\[
 F(C_{\rm prop}(X))=
 \mathbb ZD+\kappa(e)\mathbb ZP+\mathbb Z\widehat D,
\]

as claimed.

### 9.4 The formulation using `R_A`

The Poincaré class on `X=A x widehat A` is unimodular and has associated homomorphism the factor interchange. The exterior-algebra Fourier formula for a unimodular alternating form gives

\[
 F\left(\frac{P^{2g-1}}{(2g-1)!}\right)=\pm P.                 \tag{9.7}
\]

For example, this follows by expanding the identity for the Fourier transform of `exp(P)`: its determinant is a unit, and its inverse symmetric homomorphism is again factor interchange. The degree-two component on the transformed side is therefore the same primitive Poincaré class up to the universal sign. In particular there is no factor of `e` in (9.7), because this Poincaré bundle is the canonical one on `A x widehat A`, not the pullback of it under a polarization isogeny.

Since `F` is an integral lattice isomorphism, (9.7) and the preceding lattice equality show

\[
 nR_A\in C_{\rm prop}(X)\quad\Longleftrightarrow\quad
 \kappa(e)\mid n.
\]

The positive generator and the gcd in the packet are therefore `kappa(e)`.

This conclusion is restricted to the subgroup generated by curves on translates of proper abelian subvarieties. It provides no obstruction to an algebraic curve class whose support generates all of `X`, and does not establish nonalgebraicity of `R_A` or failure of the Jacobian direct-summand property.

## 10. Strongest form established here

With the cited external inputs, the full positive-dimensional statements A–D and Q are established as written. The proof also supplies the following useful intermediate statements:

1. For a fixed integer `N`, a bound `N in I_J` for every ppav of dimension `h` implies `s_J(X) | N delta(X)` for every abelian variety of that dimension over the same algebraically closed field.
2. The coefficient in the inverse-correspondence criterion of D is exact and can be tested at one prime different from the characteristic.
3. For the varieties in Q, Fourier images of the proper-support subgroup are generated integrally by the rank-one divisor classes `eac=b^2`; the square-root exponent in `kappa(e)` comes from this equation.

The only literal wording correction needed is to specify `1<=g<=5` in the stronger curve-class part of A if dimension-zero abelian varieties are admitted in the preceding scalar sentence.
