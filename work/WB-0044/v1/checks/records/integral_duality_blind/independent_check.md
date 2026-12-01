# Independent statement-only check: integral incidence autoduality

## 0. Identity, exposure, and result

Date: 2026-11-30 (UTC). Checker: GPT-6 Astra Pro (OpenAI), with the parent-supplied mode label “ChatGPT Pro”; a numerical effort setting is not exposed. Check type: independent reproof from the candidate statement, with primary-source verification. No attached proof, root proof, or other worker's proof/source report was opened. The received statement is preserved in statement_exposure.md. External PDFs were downloaded only under /tmp/integral_duality_blind_sources; source locators and byte hashes are recorded separately.

**Proof verdict: the exact nonexistence statement is correct.** An independent proof is given below. It uses the hypothetical compatibility to obtain the cohomological control it needs. In particular, it does not assume the generally unproved positive-characteristic assertion that the codimension-two algebraic representative map is an isomorphism on all prime-to-characteristic torsion.

**Remaining input gaps:** none identified. The known inputs and their exact uses are listed in Section 10 and in sources.json. The scope of source verification is recorded explicitly rather than treating the argument as machine-checked.

The proof has four essential parts:

1. Translating the Abel curve gives an integral normalized family whose incidence homomorphism is exactly −2 times the canonical principal polarization.
2. Under the hypothetical compatible isomorphism, an integral miniversal family on B gives an injection of H¹(B) into H³(A)(1).
3. Generic symplectic monodromy and an ordinary specialization force the image of that injection to have dimension at most six; thus dim B=3.
4. The translation family map A→B would then have degree 8, with a three-dimensional Galois-stable F2 kernel inside A[2]. The generic S7 action on A[2] is irreducible, so this is impossible.

**Novelty verdict, separate:** I did not locate a primary theorem that explicitly states this exact positive-characteristic counterexample. The factor-2 phenomenon and the surrounding rational incidence-duality theory are classical. The combination below is a modest obstruction argument using standard inputs; it could support a short note, but this check does not certify priority or sufficient research significance.

## 1. The objects and the meaning of the hypothesis

Put

\[
F=\mathbb F_5(a_0,\ldots,a_6),\qquad K=F^{\mathrm{perf}},
\]

and let k be an algebraic closure of K. The generic monic polynomial

\[
f(x)=x^7+a_6x^6+\cdots+a_0
\]

is separable, and its smooth hyperelliptic compactification C has genus 3. The unique point at infinity is K-rational. Write

\[
j:C\longrightarrow A=\operatorname{Jac}(C),\qquad
P\longmapsto[P-\infty].
\]

The hyperelliptic involution sends j(P) to −j(P), so the image curve D=j(C) satisfies −D=D.

The algebraic representative exists in codimension two. Its base change to k is the algebraic representative of A_k, and the universal regular map is Galois equivariant. These assertions are supplied by Murre's existence theorem and the field-extension results of Achter–Casalaina-Martin–Vial; the latter give an actual base-change isomorphism for separable extensions, not merely an isogeny. Since K is perfect, k/K is separable. Here B is exactly the representative specified in the candidate.

For a normalized integral family Z on T×A_k, its induced map u_Z:T→B_k sends 0 to 0 and is a morphism, hence a homomorphism of abelian varieties. The incidence divisor class is trivial on the two coordinate axes and determines a homomorphism T→T^vee. Components pulled back from an individual factor do not affect that homomorphism.

Throughout, “isomorphism B→B^vee” means an isomorphism of abelian varieties, preserving their origins. This is the usual meaning relevant to the displayed homomorphism identity.

Suppose for contradiction that rho is such an isomorphism, compatible with every normalized integral family as in the statement.

## 2. An integral family with exactly doubled incidence

Define a codimension-two cycle on A×A by

\[
Z_D=[\mathcal D]-p_2^*[D],
\qquad
\mathcal D=\{(t,x):x-t\in D\}.
\]

The fiber over t is [D+t]−[D]. Thus Z_D is integral, algebraically trivial in every fiber, normalized by (Z_D)_0=0 in CH²(A), and defined over K. Let

\[
u=u_{Z_D}:A\longrightarrow B
\]

be its universal regular family map. In particular, u is defined over K; this arithmetic fact is later essential.

Let Theta=W_2 be the image of C^(2) in A under P+Q↦[P+Q−2∞]. It is the symmetric canonical theta divisor. Let lambda:A→A^vee be the principal polarization determined by O(Theta), with the convention

\[
\lambda(t)=t_t^*\mathcal O(\Theta)\otimes\mathcal O(\Theta)^{-1}.
\]

The addition map C×C→W_2 has generic degree 2: the map C^(2)→W_2 is birational, while ordering two distinct points has degree 2. These degrees remain separable in characteristic 5. Because −D=D,

\[
[D]*[-D]=[D]*[D]=2[\Theta].
\tag{2.1}
\]

One may obtain the same formula by observing that a generic effective divisor of degree two on C has only one section, so its unordered pair is determined by its Abel image. The exceptional hyperelliptic pencil does not affect the generic degree.

Put d(t,t')=t'−t. The unnormalized incidence of the two translating-curve families is d^*([D]*[-D]). This follows by writing their fiber product as the locus

\[
t+P=t'+Q,\quad P,Q\in D,
\]

and pushing to (t,t'); it is the flat pullback under d of the difference-map pushforward from D×D. Formula (2.1) therefore gives 2d^*Theta.

Subtracting the constant curve in each factor removes the two axis restrictions. Consequently, at the level of divisor correspondences and hence of induced homomorphisms,

\[
I_{Z_D}
=
2\bigl(d^*\Theta-p_1^*\Theta-p_2^*\Theta\bigr).
\tag{2.2}
\]

Restricting (2.2) to {t}×A yields the algebraically trivial line bundle
t_(−t)^*O(Theta)^2⊗O(Theta)^(−2). Thus its homomorphism is

\[
\lambda_{I_{Z_D}}=-2\lambda.
\tag{2.3}
\]

A simultaneous opposite convention for the polarization homomorphism changes the sign, not the factor 2 or any degree argument below. With the convention stated here, the sign in (2.3) is fixed.

The hypothesized compatibility implies

\[
u^\vee\rho u=-2\lambda.
\tag{2.4}
\]

In particular u has finite kernel, since the right-hand side is an isogeny. It follows already that dim B≥3. It does not yet follow that u is surjective: proving the needed upper bound on dim B is a separate step.

## 3. A miniversal family and the role of “every family”

An algebraic representative is a surjective regular homomorphism. The integral miniversal-cycle theorem gives an integral cycle

\[
\Gamma\in\operatorname{CH}^2(B_k\times A_k)
\]

whose family map is multiplication by a nonzero integer r on B_k. Subtracting the constant fiber Gamma_0 gives a normalized cycle without changing this family homomorphism. We continue to denote it by Gamma. This is precisely the kind of family included in the candidate's quantifier; no universal cycle of degree one is being assumed.

The source for this input is Achter–Casalaina-Martin–Vial, A functorial approach to regular homomorphisms, Lemma 4.7 and Corollary 4.8. The assertion is integral.

Applying the hypothesis to Gamma gives

\[
\lambda_{I_\Gamma}=[r]^\vee\rho[r]=r^2\rho.
\tag{3.1}
\]

This homomorphism is an isogeny. Fix an odd prime ell different from 5, for example ell=3. The H¹(B)⊗H³(A) Künneth component of the cycle class of Gamma defines the cylinder map

\[
c_\Gamma:V_\ell B\longrightarrow H^3(A_k,\mathbb Q_\ell(2)).
\tag{3.2}
\]

By the projection formula and compatibility of the cycle class map with intersection and pushforward, the bilinear form induced by I_Gamma is the pullback under (3.2) of the cup-product pairing on H³(A)(2). Its target is Q_ell(1), as is the Weil pairing attached to B→B^vee.

Equation (3.1) makes this form nondegenerate. Therefore c_Gamma is injective. Choosing a polarization of B identifies V_ell B(−1) with H¹(B,Q_ell); after a twist we obtain an injection

\[
H^1(B_k,\mathbb Q_\ell)
\hookrightarrow
H^3(A_k,\mathbb Q_\ell(1)).
\tag{3.3}
\]

Only rational ell-adic cohomology is being used to analyze these integral cycles. No division has been introduced into the cycles or the incidence normalization.

All data needed in (3.3)—B, Gamma, a polarization, and the relevant morphisms—are defined over a finite extension of F after a finite purely inseparable step. Indeed, they have finitely many coefficients in k, and k is algebraic over F. We may therefore regard (3.3) as Galois equivariant over a finite extension E/F. Purely inseparable extensions do not change the absolute Galois group or prime-to-5 etale cohomology; finite separable extensions do not change a connected algebraic monodromy group.

This proves the injection needed for the dimension argument directly from the proposed compatibility. It is not an invocation of the positive-characteristic “standard assumption” concerning the torsion of the universal regular map.

## 4. The generic monodromy calculation

For the generic hyperelliptic genus-three curve in characteristic 5, the connected geometric ell-adic monodromy on H¹ is Sp6, for an odd ell different from 5. Achter–Pries, The integral monodromy of hyperelliptic and trielliptic curves, Theorem 3.4 and Corollary 3.5, establish the stronger integral monodromy assertion for the hyperelliptic moduli spaces.

Here is why the particular coefficient field in the statement has the required connected monodromy. After a finite extension one can order the seven finite roots r_1,...,r_7 and use

\[
x'=(x-r_1)/(r_2-r_1)
\]

to place two roots at 0 and 1 while retaining the distinguished branch point at infinity. After also adjoining a square root needed for the y-coordinate scaling, the curve is the pullback of the universal ordered-branch family, with the two additional variables recording the affine coordinate. Its function field is a purely transcendental extension in those two variables of the ordered-branch moduli function field. Ordering branch points is a finite cover of hyperelliptic moduli; a finite cover can shrink the integral image but leaves the connected Zariski closure Sp6 unchanged. A purely transcendental extension does not shrink the geometric generic Galois image. Consequently the coefficient family, its perfection, and every finite extension used above have the same connected geometric monodromy Sp6.

Write H=H¹(A_k,Q_ell), a six-dimensional symplectic space. The cohomology algebra of an abelian variety is its exterior algebra, so H³(A)=Lambda³H. The elementary symplectic decomposition is

\[
H^3(A_k,\mathbb Q_\ell(1))
=
L H\ \oplus\ P(1),
\tag{4.1}
\]

where L is cup product with the theta class, dim LH=6, and the primitive part P has dimension 14. Both summands are irreducible and nonisomorphic as Sp6 representations.

For clarity, this is the standard characteristic-zero representation calculation, being used over Q_ell, not over F_ell. Contraction Lambda³H→H splits the map v↦omega∧v because their composition is multiplication by g−1=2. Its kernel has dimension 20−6=14 and is the irreducible highest-weight representation with highest weight omega_3. The other summand has highest weight omega_1.

Let R be the image of (3.3). It is invariant under the Galois group of E and hence under its connected geometric monodromy group Sp6. Complete reducibility and multiplicity one in (4.1) imply that R is one of

\[
0,\quad LH,\quad P(1),\quad LH\oplus P(1).
\tag{4.2}
\]

In particular, either dim R≤6, or R contains the entire primitive summand. The latter possibility is ruled out by an ordinary specialization.

## 5. An explicit ordinary point and the integrality obstruction

The generic coefficient family is ordinary on a nonempty open subset. This may be checked without any generic-ordinariness theorem. Over F5 take

\[
C_0:y^2=x^7+x+1.
\]

It is smooth. In fact f'_0=2x^6+1. A common root with f_0 would have x^6=2 and hence 3x+1=0, so x=3; but 3^6=4 in F5, contradicting x^6=2.

For p=5,

\[
f_0^{(p-1)/2}=f_0^2
=x^{14}+2x^8+2x^7+x^2+2x+1.
\]

The Hasse–Witt matrix (c_(5i−j))_(1≤i,j≤3) is

\[
\begin{pmatrix}
0&0&1\\
0&2&2\\
1&0&0
\end{pmatrix},
\]

whose determinant is −2=3 in F5. Thus C_0 and its Jacobian are ordinary. The determinant of the generic Hasse–Witt matrix is consequently a nonzero polynomial in the coefficients, so the ordinary locus is dense and open. Harvey–Sutherland, §1, records the coefficient formula used here.

Spread E, B, Gamma, the polarization, and (3.3) over a nonempty open of an integral finite-type scheme S over F5 dominating the coefficient space. One can do this after taking a normalization in the finite extension and shrinking. The ordinary locus of A meets every such nonempty open. Choose a closed point s in that locus where all these data have good reduction. Its residue field is F_q for a power q of 5.

The fiber R_s of R is isomorphic to H¹(B_s,Q_ell). Hence every Frobenius eigenvalue of R_s is an algebraic integer, because Frobenius on an abelian variety has a monic characteristic polynomial with integer coefficients.

On the other hand, ordinary A_s has three slope-zero Frobenius eigenvalues alpha_1,alpha_2,alpha_3 in H¹(A_s). With respect to a fixed 5-adic valuation they are units; the remaining three have valuation v(q). The slope-zero subspace is isotropic for the symplectic form: two slope-zero eigenvectors cannot pair nontrivially into a line of slope one. Its top exterior power is therefore contained in the primitive part P of Lambda³H¹(A_s).

Consequently P(1) has the Frobenius eigenvalue

\[
\frac{\alpha_1\alpha_2\alpha_3}{q},
\]

whose 5-adic valuation is −v(q). It is not an algebraic integer. Thus P(1) cannot be contained in R_s. Since the decomposition and inclusion spread as maps of lisse sheaves, it cannot have been contained in R at the generic point either.

It follows from (4.2) that

\[
2\dim B=\dim R\le6.
\]

Together with the lower bound from (2.4), this gives

\[
\dim B=3.
\tag{5.1}
\]

This dimension conclusion is derived under the hypothetical compatible isomorphism. The proof does not assert an unconditional identification B=A or an unconditional description of the whole algebraic representative of an arbitrary characteristic-5 abelian threefold.

The argument uses the familiar description of ordinariness in terms of the unit-root part of Frobenius. Equivalently one can phrase the contradiction using Newton slopes: H¹ of an abelian variety has slopes in [0,1], while the primitive part H³(A)(1) of an ordinary threefold contains slope −1.

## 6. The forced degree and the forbidden kernel

By (2.4) and (5.1), u:A→B is an isogeny. Taking degrees in (2.4),

\[
(\deg u)^2\deg\rho
=
\deg(-2\lambda)
=
2^{2\dim A}
=
2^6.
\]

Because rho and lambda are isomorphisms,

\[
\deg u=8.
\tag{6.1}
\]

Furthermore (2.4) implies, as a group-scheme inclusion over k,

\[
\ker u\subseteq A[2].
\tag{6.2}
\]

The isogeny u is defined over K. Its kernel is therefore a K-subgroup scheme. Since 5 does not divide 8, it is etale; over k it is a three-dimensional F2 subspace of A[2](k). The inclusion (6.2) is Galois stable even though the originally proposed rho was allowed to be defined only over k.

The generic polynomial f has Galois group S7 over F. One elementary verification is to start with independent roots r_1,...,r_7: the rational function field in the elementary symmetric functions is the S7-invariant subfield of F5(r_1,...,r_7), and the roots give the splitting field. This remains a Galois extension with group S7 even though the characteristic divides 7!; the permutation action is faithful and the roots are generically distinct.

Passing to K=F^perf does not change this finite separable Galois group: a finite separable extension and a purely inseparable extension are linearly disjoint.

For the odd-degree hyperelliptic model, the seven classes

\[
[(r_i,0)-\infty]\in A[2](k)
\]

generate A[2], with their single relation being the sum of all seven classes. Thus, as an S7-module,

\[
A[2](k)\cong
\mathbb F_2^7/\langle(1,\ldots,1)\rangle
\cong
W:=\{(x_1,\ldots,x_7):\sum x_i=0\}.
\tag{6.3}
\]

The last identification uses that 7 is odd.

The S7-module W is irreducible. Indeed, let V be a nonzero invariant subspace and choose 0≠w∈V. Its support is a nonempty proper even subset of {1,...,7}. Choose i in that support and j outside it. Then

\[
w+(ij)w=e_i+e_j\in V.
\]

The S7 orbit of this vector consists of all e_r+e_s, which span W. Hence V=W.

The three-dimensional subspace ker u required by (6.1)–(6.2) is nonzero, proper, and Galois stable. This contradicts (6.3) and irreducibility. The contradiction proves the candidate statement.

## 7. Optional descent check for rho

The proof above did not need rho itself to descend to K; only the translation family map u had to descend. Nevertheless the “every family” hypothesis would also force rho to be unique and to descend.

If rho_1 and rho_2 both satisfy the hypothesis, apply it to the integral miniversal family Gamma. Since u_Gamma=[r],

\[
[r]^\vee(\rho_1-\rho_2)[r]=0.
\]

The group of homomorphisms of abelian varieties is torsion free, so rho_1=rho_2.

For sigma in Gal(k/K), Galois equivariance of the universal regular map identifies the compatibility condition for sigma(rho) with the condition for rho applied to sigma^(-1)(Z). The class of normalized integral families is stable under this operation. Thus sigma(rho) satisfies the same condition and equals rho. Since K is perfect and k/K is algebraic, the invariant morphism descends to K.

This is an additional check on the field quantifiers, not an extra assumption needed in the contradiction.

## 8. Exact scope and the main pitfalls avoided

### 8.1. No unconditional positive-characteristic torsion theorem was used

A tempting short argument would identify T_2 B with an integral coniveau lattice in H³(A,Z_2(2)), then use its discriminant. That identification is not a general unconditional theorem for arbitrary smooth projective varieties in positive characteristic.

Achter–Casalaina-Martin–Vial explicitly call the prime-primary torsion-isomorphism assertion the “standard assumption.” In Astérisque 455, Definition 10.5 and Remark 10.6, they state the cases where it is known and their expectation in general. This independent proof instead obtains an injection from (3.1), under the contradictory hypothesis itself. It uses ell=3 for the dimension bound and elementary Galois theory on A[2] for the integral contradiction.

### 8.2. End(A_k)=Z is not needed

Zarhin's theorem would prove End(A_k)=Z for the generic degree-seven polynomial, and the applicable positive-characteristic theorem was checked. But the proof above does not use it. The irreducibility of the specific S7 module A[2] is the exact arithmetic statement needed. Knowing only End(A_k)=Z would not, by itself, rule out an isogeny A→B of degree 8 when B has not been identified with A.

### 8.3. The dimension bound cannot be skipped

The relation u^vee rho u=−2lambda does not contradict an isomorphism rho when u merely embeds A into a larger abelian variety. A doubled restriction can occur inside a principally polarized larger variety. The monodromy and ordinary-specialization argument supplies the necessary dim B=3.

### 8.4. Geometric isomorphism versus arithmetic family map

The candidate allows rho over k, not merely over K. The contradiction still works because u is induced by a K-defined family and the K-defined algebraic representative. Its kernel is K-defined. One must not silently extend K until the three-dimensional subgroup of A[2] becomes rational: that would discard the Galois restriction actually forced on u.

Finite field extensions used temporarily to spread Gamma and rho do not alter the connected monodromy argument. They are not used when evaluating the Galois stability of ker u over the original K.

### 8.5. Perfection and finite-type spreading

K is not finitely generated over F5, but every finite collection of its elements lies in a finite purely inseparable extension of F. Every finite collection of elements of k is algebraic of finite degree over such a field. Thus the finite-type spreading in Section 5 is legitimate. Purely inseparable extension leaves the separable Galois group and prime-to-5 etale cohomology unchanged.

### 8.6. The all-families premise is sufficiently strong

The contradiction uses only the translating-Abel-curve family and a normalized integral miniversal family on B. Both are abelian-parameter families and both satisfy Z_0=0 exactly in the Chow group. Thus no family outside the stated quantifier has been used.

The optional uniqueness/descent argument also uses stability of the full class of families under Galois conjugation. No assumption about a rationally universal family or a family of degree one has entered.

### 8.7. Exact integral normalization matters

The translating-curve family has coefficient 1. Its incidence has the coefficient 2 because the ordered-pair map C×C→W_2 has degree 2. It would be incorrect to replace this incidence by half its divisor while claiming to preserve the candidate's normalization.

Multiplying a family by an integer m multiplies its incidence by m² and its universal map by m, so the stated compatibility is internally consistent under integral rescaling. The obstruction is specifically to degree-one integral autoduality with the exact intersection normalization.

### 8.8. Abstract self-duality and rational duality are not excluded

The argument excludes rho with the stated universal compatibility. It does not show that B_k has no abstract isomorphism to its dual. It also does not assert that a rational incidence duality fails. Conversely, this proof does not construct such a rational duality; the phrase “rational incidence duality is allowed” is interpreted as a limitation on the claimed exclusion, not an additional existence theorem.

### 8.9. The sign is harmless, the integer factor is not

The sign in the homomorphism associated with a divisor correspondence depends on the chosen convention for lambda. The proof fixes the translation convention and obtains −2lambda. Reversing that convention retains degree 64 and kernel A[2]. No sign convention can remove the factor 2.

## 9. Separate novelty and publication assessment

The statement is not an assertion that algebraic representatives never have autoduality. General rational incidence constructions, special cases of integral autoduality, and their relation to cohomology have a substantial existing literature. In particular, the 2025 Achter–Casalaina-Martin–Vial monograph develops distinguished homomorphisms from algebraic representatives to their duals, miniversal-cycle constructions, and positive results under decomposition-of-the-diagonal or rational-connectedness hypotheses. Those hypotheses do not apply to the abelian threefold in this candidate.

The doubled incidence of translations of an Abel curve is classical geometry. In characteristic zero, the generic algebraic intermediate-Jacobian situation already makes nonprincipality of the unrescaled intersection form unsurprising. Therefore the factor 2 itself should not be advertised as a new phenomenon.

What requires care in this positive-characteristic example is proving the relevant dimension bound without silently imposing an unproved torsion identification, and enforcing the original field of definition when the hypothetical rho is only geometric. The proof above handles those two points using the proposed compatibility, standard symplectic monodromy, an ordinary point, and the irreducibility of generic 2-torsion.

The searches and primary sources inspected did not reveal a theorem explicitly containing the exact characteristic-5, generic-hyperelliptic, all-integral-families counterexample. That is not an exhaustive priority determination. My editorial recommendation is to treat it as a possible short, carefully positioned obstruction note, with modest claims and explicit acknowledgment of the classical normalization phenomenon. I would not call it a major new duality theorem, nor claim that this check establishes standalone publication merit.

## 10. Verified source dependencies

The source ledger gives full URLs, retrieval identifiers, locators, and hashes. The decisive known inputs are:

- Achter–Casalaina-Martin–Vial, A functorial approach to regular homomorphisms: Theorem 1 / Theorem 5.10 for base change and equivariance; Lemma 4.7 and Corollary 4.8 for integral miniversal cycles.
- Achter–Pries, The integral monodromy of hyperelliptic and trielliptic curves: Theorem 3.4 and Corollary 3.5 for full odd-prime symplectic monodromy.
- Achter–Casalaina-Martin–Vial, Astérisque 455 (2025), §12.3.1, diagram (12.3): the incidence divisor's cohomological action is the cup-product composition of the cylinder map and its transpose. This is also a direct projection-formula calculation.
- Harvey–Sutherland, Computing Hasse–Witt matrices of hyperelliptic curves in average polynomial time, II, §1: coefficient formula for the Hasse–Witt matrix.
- Milne, Abelian Varieties, Chapters I–III: exterior-algebra cohomology, the Jacobian's theta principal polarization, and integrality of Frobenius characteristic polynomials.

Zarhin's nontrivial-endomorphism theorem, the general Bloch-map papers, the older descending-cohomology paper, the p-rank-monodromy paper, and Peters's incidence-equivalence survey were also opened for verification or literature context. None is used to sneak an additional unproved identification into the argument.

