# Paper 08: protected independent re-proof attempt

## 1. Provenance, exposure boundary, and verdict

**Checker:** GPT-6 Astra Pro. The effort setting was inherited; its exact value is not exposed by the runtime. **Date:** 2026-12-07 UTC. **First statement-packet access:** 00:54:27 UTC. This is a statement-only mathematical attempt, written before opening the paper's manuscript, its proofs, its run records, or another paper08 auditor's mathematical notes. It is not a review of the author's proof.

The sole manuscript input was `record/MAIN_STATEMENTS_ONLY.tex`, 3313 bytes, SHA256:

`95bb5643c8b5eb52dc9f197707d5393fa5bf0e197efe2e15887b6284baaf3c16`.

The packet was read initially and re-read when checking the exact scope. Independent searches of published literature and author-hosted mathematical texts were allowed and were used. Search snippets from unrelated recent work were incidentally returned; no paper08 draft or identified paper08 proof was opened. No mathematical proof hint from the parent was received during this protected attempt. The parent was told which clauses remained unresolved, without receiving a request for a proof hint. The freeze JSON records the final timestamp and report hash.

| Target | Actual independent result | Check type |
|---|---|---|
| A: equality of parameter conventions, integrally in every characteristic | Proved below, using de Jong's alteration theorem and Weil extension as imported inputs. The integral descent step is supplied explicitly. | Independent literature-assisted proof, with an adverse check on alteration denominators. |
| B: Bloch's map kills the indicated torsion | Proved below by specialization to an algebraic closure of a finite field. | Independent proof using the cited functoriality, specialization, and prime-to-characteristic Roitman theorem. |
| B: zero quotient family implies zero integral étale transpose | Proved below; the torsion-free target is essential to the last step. | Independent correspondence and duality argument. |
| C: integral projective-bundle formula | Proved below, with an explicit triangular inverse. | Independent algebraic proof using the ordinary Chow projective-bundle formula. |
| C: zero-cylinder family with nonzero rational image in the quotient | Proved in §6. The decisive new step is a generic-point quotient-survival lemma; the seed uses published theorems of Totaro, Merkurjev–Suslin, and Schoen. | Independent literature-assisted construction, including an independently supplied proof of survival modulo the full N. |
| D: rational examples, including dimension eight | Proved in §7 by generic projection, point blow-ups, and a codimension-four blow-up with an explicit integral left inverse. | Independent construction using the classical generic-projection theorem as a published input. |

The result of this attempt is acceptance of all four statements, with the imported theorems and independent steps distinguished below. In particular, nonzero Chow classes are not silently promoted to classes surviving the quotient: §6.2 proves that missing implication for the elliptic families used here. No identification of P with an algebraic representative is assumed.

**Historical partial freeze.** At 01:23:23.924765 UTC, the completed A/B/projective-bundle portion and the then-unresolved C/D gate were frozen separately in `INDEPENDENT_AB_BUNDLE_REPROOF.md` (SHA256 `28cb564cdf9504cbb015dea7167fb071015f01ba571c739021c04d3bc643a969`) and `record/INDEPENDENT_AB_BUNDLE_FREEZE.json` (SHA256 `1073a7fd326753bc2f26e9992e5ff67150e36fa26ae79cf1e31245e85a4f5f25`). Those files remain unchanged. The protected attempt continued. The quotient-survival argument and the rational construction were completed before any manuscript exposure. The present report supersedes the partial report's unresolved verdict, not its historical record.

No numerical experiment, symbolic computation, theorem prover, or mathematical verification program was used. The file hash and timestamp operations are provenance operations, not mathematical tests. No code deliverable or isolated mathematical-code replay arises from this attempt.

## 2. Notation and preliminary observations

Write \(N(X)=N^i(X)\) and \(P(X)=\mathrm{CH}^i(X)_{\mathrm{alg}}/N(X)\) when the codimension is fixed. All Chow groups and relations in §§3–5 are integral. The ordinary Albanese is the universal pointed map to an abelian variety. Smooth connected schemes over the algebraically closed field are integral. In dimension zero the connected parameter is a point and contributes no relation.

For a smooth projective parameter \(S\), a family \(W\in\mathrm{CH}^i(S\times X)\) defines a homomorphism

\[
h_W:A_S(k)\longrightarrow P(X),\qquad
h_W(a_S(v))=[W_*v].                                      \tag{2.1}
\]

This is well-defined: the Albanese map from degree-zero point cycles is surjective, and two choices differ by exactly a defining projective-parameter relation. Surjectivity on points can also be seen by the constructible-generation argument in §3.1 applied to the image of the pointed Albanese map. This observation does not assert that \(P(X)\) is the group of points of an algebraic group.

Refined fiber classes are important. For any morphism \(f:Y\to T\) between smooth schemes, pullback in the Chow rings satisfies

\[
((f\times1_X)^*W)_y=W_{f(y)}.                            \tag{2.2}
\]

This uses functorial refined pullback, not a tacit flatness assumption on \(W\) or on \(f\). Restriction from a smooth compactification of \(Y\) to \(Y\) is surjective on Chow groups by localization. These standard intersection-theoretic facts are the only extension of cycle families used below.

## 3. Theorem A: an integral proof in every characteristic

### 3.1 An exact descent lemma for Albanese point groups

Let \(T\) be smooth connected separated of finite type over \(k\). Let

\[
f:Y\longrightarrow T
\]

be a proper surjective generically étale morphism, where \(Y\) is a dense open in a smooth projective connected variety \(\overline Y\). Choose \(y_0\in Y(k)\), put \(t_0=f(y_0)\), and let \(B=A_{\overline Y}\), with pointed map \(\alpha:Y\to B\).

Weil extension identifies the ordinary Albanese of \(Y\) with \(B\): every map \(Y\to C\) to an abelian variety extends to \(\overline Y\). The map \(a_T\circ f\) therefore induces a homomorphism

\[
\phi:B\longrightarrow A_T.
\]

It is surjective, because its image contains \(a_T(T(k))\), which generates \(A_T\). Define the abstract subgroup

\[
L=\left\langle\alpha(y_1)-\alpha(y_2):
              y_1,y_2\in Y(k),\ f(y_1)=f(y_2)\right\rangle
\subset B(k).
\]

**Claim.** \(L=\ker(\phi:B(k)\to A_T(k))\), with equality of actual point subgroups, not just equality of their closures or equality after tensoring with \(\mathbb Q\).

Here is a proof of that exact claim.

Let \(R=(Y\times_TY)_{\mathrm{red}}\), with finitely many irreducible components \(R_1,\ldots,R_s\). On each component take the difference morphism

\[
\gamma_j:R_j\to B,
\qquad (y_1,y_2)\mapsto\alpha(y_1)-\alpha(y_2),
\]

and choose \(r_j\in R_j(k)\). Let \(B_j\) be the abelian subvariety generated by \(\gamma_j(R_j)-\gamma_j(r_j)\).

The abstract subgroup generated by these differences is precisely \(B_j(k)\). To justify this point, for an irreducible constructible subset containing zero in an abelian variety, form successive sums of the subset and its negative. Their closures are irreducible and their dimensions eventually stabilize. At stabilization the closure is the connected algebraic subgroup generated by the subset. A finite sum is constructible and dense in that subgroup, hence contains a nonempty open subset \(U\). Every point of the subgroup is a difference of two points of \(U\): the two nonempty open subsets \(U\) and a translate of \(U\) intersect. Thus a finite sum of differences already generates every point of the subgroup. This reasoning works over every algebraically closed field, including algebraic closures of finite fields.

Put \(B_0=\sum_jB_j\). Then \(B_0(k)\subset L\). Write \(Q=B/B_0\), and let \(\beta:Y\to Q\) be the quotient of \(\alpha\). Each difference morphism on \(R_j\) becomes a constant \(c_j\in Q(k)\). Consequently all differences of \(\beta\)-values in a fiber of \(f\) belong to a fixed finite set \(C=\{c_1,\ldots,c_s\}\).

There is a dense open \(U\subset T\) over which \(f\) is finite étale of degree \(e>0\). The fiberwise sum defines a morphism

\[
\tau:U\to Q,
\qquad t\mapsto\sum_{y\in f^{-1}(t)}\beta(y).
\]

For existence of this morphism, pass to an étale cover trivializing the finite étale scheme, add the resulting \(e\) morphisms to \(Q\), and descend the permutation-invariant sum. There is no inseparable trace assertion here.

For \(y\in f^{-1}(U)(k)\),

\[
e\beta(y)-\tau(f(y))
   =\sum_{z\in f^{-1}(f(y))}(\beta(y)-\beta(z)).             \tag{3.1}
\]

The right side belongs to the finite set of sums of \(e\) elements of \(C\). The left side is a morphism from the irreducible variety \(f^{-1}(U)\) to \(Q\); it must therefore be constant. Extend \(\tau\) to \(T\) by Weil extension. The equality with that constant then holds on all of \(Y\). Taking differences between any two points in any fiber, including an exceptional fiber, gives

\[
e c_j=0\quad\text{for every }j.                            \tag{3.2}
\]

Thus \(H=\langle c_1,\ldots,c_s\rangle\) is a finite subgroup of \(Q(k)\). This remains true when the characteristic divides \(e\), since \(Q[e]\) is a finite group scheme and its group of \(k\)-points is finite. We have proved that \(L\) is exactly the group of points of the closed reduced subgroup

\[
B'=\pi_0^{-1}(H)\subset B,
\qquad\pi_0:B\to Q.
\]

Indeed \(L\) contains \(B_0(k)\), and its image in \(Q(k)\) is exactly \(H\). Set \(D=B/B'\). This is an abelian variety. Since \(L\subset\ker\phi(k)\), \(\phi\) factors through a surjective homomorphism \(\psi:D\to A_T\).

The pointed map \(\beta_D:Y\to D\) has equal values on both projections of every reduced fiber product. Over \(U\), the fiber product is reduced because \(f\) is étale and \(U\) is smooth. Thus finite étale descent gives a morphism \(\delta_U:U\to D\) with \(\delta_Uf=\beta_D\) on \(f^{-1}(U)\). Weil extension extends it to \(\delta:T\to D\). Equality on the dense open extends to \(Y\), so \(\delta f=\beta_D\) everywhere. Because the maps are pointed, universality gives \(\rho:A_T\to D\). On \(B\) we have

\[
\rho\phi=\pi:B\to D.
\]

Since \(\phi=\psi\pi\) and both \(\phi\) and \(\pi\) are surjective, these equalities give \(\rho\psi=1_D\) and \(\psi\rho=1_{A_T}\). Hence \(D\simeq A_T\), and the claim follows.

This proof deals with all exceptional fibers through (3.1)–(3.2). It does not divide by \(e\), does not discard its characteristic-primary part, and does not replace \(L\) by its closure without proof.

### 3.2 Reduction of all smooth separated parameters to projective parameters

Apply de Jong's theorem to \(T\), with empty prescribed closed subset. Since \(k\) is algebraically closed, it is perfect. The theorem supplies exactly a proper surjective generically étale \(f:Y\to T\), with \(Y\) open in a smooth projective \(\overline Y\), as used above (de Jong, 1996, Theorem 4.1 and Remark 4.2, printed p. 66).

Given \(W\in\mathrm{CH}^i(T\times X)\), pull it back to \(Y\times X\) and extend the resulting class to \(\overline W\in\mathrm{CH}^i(\overline Y\times X)\). By (2.1), this gives \(h_{\overline W}:B(k)\to P(X)\). For a same-fiber pair,

\[
h_{\overline W}(\alpha(y_1)-\alpha(y_2))
 =[W_{f(y_1)}-W_{f(y_2)}]=0.
\]

Therefore \(h_{\overline W}\) kills \(L=\ker\phi(k)\) and factors through \(A_T(k)\).

For a finite degree-zero point sum \(v=\sum m_t[t]\) with \(a_T(v)=0\), choose one \(k\)-point \(y_t\) above each support point and put \(\widetilde v=\sum m_t[y_t]\). Then

\[
\phi(a_{\overline Y}(\widetilde v))=a_T(v)=0,
\qquad
[W_*v]=h_{\overline W}(a_{\overline Y}(\widetilde v))=0.
\]

Thus

\[
N^{i,\mathrm{ab}}_{\mathrm{sep}}(X)\subseteq N^i(X).       \tag{3.3}
\]

For the semiabelian convention, the natural homomorphism \(G_T\to A_T\) takes the generalized Albanese point sum to the ordinary one, so its zero relations are a subset of the ordinary zero relations. This already proves the required inclusion for both conventions on every stated parameter class.

### 3.3 Realizing projective relations with smooth affine parameters

Let \(T\) now be smooth projective and embed it in \(\mathbf P^n\). Define

\[
E=\{(t,H)\in T\times(\mathbf P^n)^\vee:t\notin H\}.
\]

The incidence divisor has ample line bundle \(\mathcal O_T(1)\boxtimes\mathcal O(1)\); its complement \(E\) is affine. The projection \(q:E\to T\) is a Zariski locally trivial \(\mathbf A^n\)-bundle, hence \(E\) is smooth and connected.

Every morphism \(\mathbf A^n\to G\) to a semiabelian variety is constant. Its composite to the abelian quotient is constant, since abelian varieties admit no nonconstant maps from affine space; the residual map goes into a torus, and the only units of a polynomial ring over a field are constants. Therefore every morphism \(E\to G\) is constant on the fibers of \(q\), and local sections of this affine bundle show that it descends to a morphism \(T\to G\). It follows from the universal properties that

\[
G_E\simeq G_T=A_T.
\]

Lift the finitely many support points of any projective-parameter relation \(v\) to \(E(k)\). Its lift \(v_E\) has generalized Albanese sum zero, and

\[
((q\times1_X)^*W)_*(v_E)=W_*v.
\]

Hence \(N^i(X)\subseteq N^{i,\mathrm{sa}}_{\mathrm{aff}}(X)\). Combining this with (3.3) and the inclusions of parameter classes proves every equality in A, integrally and in every characteristic.

**Adverse control:** the shorter argument “pull back to an alteration and divide its degree” would prove only a rational statement or a bounded-torsion statement. The exact subgroup argument in §3.1 is what makes this proof integral. The generically étale choice also avoids an unjustified assertion that a map constant on geometric fibers automatically descends across an inseparable cover.

## 4. Theorem B: specialization and integral cohomology

### 4.1 The torsion assertion

Fix \(\ell\ne\operatorname{char}k\) and \(z\in N^i(X)\) with \(\ell^az=0\). Write

\[
z=\sum_{j=1}^s(W_j)_*v_j,
\qquad a_{T_j}(v_j)=0,
\]

with smooth projective connected \(T_j\). All data in this finite expression can be spread out: the varieties, correspondences, support points and their coefficients, the pointed Albanese morphisms \(a_j:T_j\to A_j\), the equalities of point sums in \(A_j\), and rational-equivalence data witnessing \(\ell^az=0\). Choose a finitely generated base with \(\ell\) invertible and shrink it so the varieties are smooth projective, the \(A_j\) are abelian schemes, and the listed morphisms and equalities exist. Take a closed point with finite residue field and pass to its algebraic closure. Equivalently, one can use a valuation specialization with algebraically closed fraction and residue fields, as in Bloch's specialization argument. Base change to the original algebraically closed \(k\) causes no difficulty for the cohomological conclusion.

Denote the geometric special fibers by a subscript \(s\). The map

\[
H^1_{\mathrm{et}}(A_j,\mathbf Z_\ell)
  \longrightarrow H^1_{\mathrm{et}}(T_j,\mathbf Z_\ell)
\]

is an isomorphism on the original geometric fiber and remains so on the special fiber by smooth proper base change. Thus the homomorphism

\[
\operatorname{Alb}(T_{j,s})\longrightarrow A_{j,s}
\]

induced by the specialized pointed map is an isogeny whose kernel has no nonzero \(\ell\)-primary geometric points. This formulation avoids assuming, without justification, that a selected model of the Albanese represents the entire relative Albanese on every fiber; the \(H^1\) isomorphism is sufficient.

Every degree-zero zero-cycle on a smooth projective connected variety over \(\overline{\mathbf F}_q\) is torsion. Indeed, put its finite support on a smooth projective connected curve by Bertini (the dimension-one case is immediate), and push forward its degree-zero divisor class. The curve, the points, and the class are defined over a finite extension of \(\mathbf F_q\); its Jacobian point has finite order.

Consequently \(v_{j,s}\) is torsion. Its \(\ell\)-primary part maps to zero in \(A_{j,s}\), because the complete point sum does and primary decompositions are respected by homomorphisms. The preceding isogeny is injective on \(\ell\)-primary points. The prime-to-characteristic Roitman theorem is injective on the corresponding torsion of \(\mathrm{CH}_0(T_{j,s})\). Hence the \(\ell\)-primary part of \(v_{j,s}\) is zero. Each \((W_{j,s})_*v_{j,s}\) therefore has finite order prime to \(\ell\).

Their sum \(z_s\) has order prime to \(\ell\), while the spread rational equivalence gives \(\ell^az_s=0\). Thus \(z_s=0\). Bloch's map commutes with specialization, and smooth proper specialization is an isomorphism on the relevant geometric étale cohomology. It follows that

\[
\lambda_X^i(z)=0\in
H^{2i-1}_{\mathrm{et}}(X,\mathbf Q_\ell/\mathbf Z_\ell(i)).
\]

The imported results here are precisely Bloch (1979), Proposition 3.8, printed pp. 117–118, and the prime-to-characteristic statement proved in Theorem 4.2, printed p. 119 onward. I use Theorem 4.2, not the stronger theorem merely announced as Theorem 4.1 in that paper.

### 4.2 From \(u_Z=0\) to the zero transpose

Let \(g=\dim A\). For each \(a\in A(k)[\ell^\infty]\), the prime-to-characteristic Roitman theorem provides a unique

\[
\tau_a\in\mathrm{CH}_0(A)[\ell^\infty]
\quad\text{with}\quad a_A(\tau_a)=a.
\]

There is no need to identify the actual point difference \([a]-[0]\) with this torsion lift. Their difference has Albanese sum zero, and therefore

\[
[Z_*\tau_a]=[Z_a-Z_0]=u_Z(a)=0\quad\text{in }P^i(X).
\]

The class \(Z_*\tau_a\) is torsion and belongs to \(N^i(X)\), so §4.1 kills its Bloch class. Compatibility of the Bloch map with correspondences and with the top-degree Albanese map now gives zero for the map

\[
Z_*:H^{2g-1}_{\mathrm{et}}
       (A,\mathbf Q_\ell/\mathbf Z_\ell(g))
\longrightarrow
H^{2i-1}_{\mathrm{et}}
       (X,\mathbf Q_\ell/\mathbf Z_\ell(i)).                \tag{4.1}
\]

Here the full source is obtained from \(A[\ell^\infty]\); for an abelian variety the relevant integral cohomology is torsion-free. The exact cited compatibilities are Bloch (1979), Propositions 3.5 and 3.9, printed pp. 115 and 118–119.

Equation (4.1) implies that the induced integral map

\[
H^{2g-1}_{\mathrm{et}}(A,\mathbf Z_\ell(g))
\longrightarrow
H^{2i-1}_{\mathrm{et}}(X,\mathbf Z_\ell(i))/\mathrm{tors}
\]

is zero. To see the integral point, a nonzero matrix between finite free \(\mathbf Z_\ell\)-modules remains nonzero after tensoring its source and target with \(\mathbf Q_\ell/\mathbf Z_\ell\). Thus the original integral pushforward can have only torsion image.

For \(b\in H^{2(d-i)+1}_{\mathrm{et}}(X,\mathbf Z_\ell(d-i))\) and \(a\in H^{2g-1}_{\mathrm{et}}(A,\mathbf Z_\ell(g))\), the projection formula gives

\[
\langle {}^tZ_*b,a\rangle_A=\langle b,Z_*a\rangle_X=0.
\]

The last equality holds because a torsion class cups into the torsion-free top cohomology group. The pairing on \(A\) between its degree-one and degree-\(2g-1\) integral cohomology is perfect. Hence \({}^tZ_*b=0\) for every \(b\), proving the integral assertion. It would be insufficient merely to announce a rational vanishing without explaining the torsion-free target or this pairing argument.

If \(g=0\), the degree-one target is zero. Codimensions outside \(1\le i\le d\) contribute zero Chow groups or zero cohomological source and give no exceptional case.

## 5. Theorem C, projective-bundle clause

### 5.1 Stability under integral correspondences

If \(\Gamma\) is an integral Chow correspondence from smooth projective \(X\) to smooth projective \(Y\), its composition with a projective-parameter family \(W\) is another family on the same parameter. Refined pullback, intersection, and proper pushforward give

\[
\Gamma_*(W_*v)=(\Gamma\circ W)_*v.
\]

The condition \(a_T(v)=0\) is unchanged. Therefore correspondences preserve the specified subgroups \(N\), with the appropriate codimension shift. They also preserve algebraic triviality. This applies in particular to proper pushforward, pullback between smooth projective varieties, and multiplication by any fixed Chow class, including Chern classes.

### 5.2 The inverse uses no denominators

For a rank-\(r\) bundle, the ordinary integral Chow formula is

\[
\Phi:\bigoplus_{j=0}^{r-1}\mathrm{CH}^{i-j}(X)
  \stackrel\sim\longrightarrow\mathrm{CH}^i(\mathbf P(V)),
\qquad(x_j)\mapsto\sum_j\xi^jp^*x_j.
\]

One can recover its coefficients successively. Starting from \(z\in\mathrm{CH}^i(\mathbf P(V))\), for \(j=r-1,r-2,\ldots,0\), put

\[
x_j=p_*\left(\xi^{r-1-j}
  \left(z-\sum_{k>j}\xi^kp^*x_k\right)\right).            \tag{5.1}
\]

This is the triangular inverse because \(p_*\xi^{r-1}=1\) and \(p_*\xi^a=0\) for \(a<r-1\). Every operation in \(\Phi\) and (5.1) is one of the integral correspondences of §5.1. Thus both maps preserve algebraically trivial subgroups and their \(N\)-subgroups, and they induce inverse isomorphisms on the quotients. In particular,

\[
N^i(\mathbf P(V))=\sum_{j=0}^{r-1}\xi^jp^*N^{i-j}(X).
\]

This proves the formula in the packet, including rank one. The ordinary formula was checked against the Stacks Project, Lemma 42.36.2, tag `02TX`; descending it through this particular equivalence subgroup is the independent step above.

## 6. Theorem C, existence: a quotient-survival lemma and a fourfold seed

### 6.1 Adverse controls and the issue that had to be resolved

For an elliptic curve E, a smooth projective Y, and z in CH^q(Y), the family

\[
 e\longmapsto([e]-[0])\times z                            \tag{6.1}
\]

on E × Y has codimension q + 1. Its cylinder is zero if cl(z) = 0. Nonvanishing of (6.1) in the Chow group alone, however, says nothing immediate about its image after quotienting by the full N. These controls were checked before the successful construction.

1. **Products of two algebraically trivial classes are killed by N.** For families over T₁ and T₂, apply their product family to the four-point rectangle on T₁ × T₂. Its Albanese sum is zero, and its image is the product of the two differences. This rules out using an algebraically trivial fixed factor z.
2. **A fixed torsion factor gives zero already in the Chow group.** If nz = 0 and D belongs to Pic⁰(E), write D = nD′ by divisibility. Then D × z = D′ × nz = 0.
3. **A zero cylinder is not a quotient detector.** No converse to B is available merely from a cohomological or Abel–Jacobi vanishing.
4. **Torsion nonvanishing alone is not the rational conclusion.** An abstract homomorphism from a divisible group can have nonzero divisible torsion image. Geometry is needed to deduce a nontorsion quotient value from a nonzero torsion Chow value.
5. **Top codimension is a control.** The diagonal family and Albanese functoriality give P^d(X) = Alb(X)(C). A zero-cycle in the Albanese kernel is therefore not a seed for this quotient.

The next lemma supplies the required geometric step. It was obtained independently during this protected attempt, after the partial freeze. It is not being attributed to a theorem about ordinary Chow non-representability.

### 6.2 Generic-point quotient-survival lemma

**Lemma.** Let X be smooth projective over C, let E be an elliptic curve, and let Z belong to CH^i(E × X). Set

\[
 w:E(\mathbf C)=\mathrm{CH}_0(E)^0\longrightarrow
       \mathrm{CH}^i(X),\qquad w(e)=Z_e-Z_0.
\]

This is an actual Chow-group homomorphism: on an elliptic curve the map e ↦ [e] − [0] identifies E(C) with CH₀(E)⁰. Choose a countable algebraically closed subfield k₀ of C over which X, E, and Z are defined. If e is generic over k₀ and

\[
 n\,w(e)\in N^i(X)\quad\text{for some integer }n>0,       \tag{6.2}
\]

then w vanishes on E(C)[ℓ^∞] for every prime ℓ. Consequently, if w is nonzero at even one torsion point, the class of w(e) has infinite order in P^i(X) for every such generic e, and u_Z ⊗ Q is nonzero.

**Proof.** Write the finite relation (6.2) as

\[
 n\,w(e)=\sum_{j=1}^s(W_j)_*v_j,\qquad
 v_j=\sum_\nu m_{j\nu}[t_{j\nu}],\quad
 \sum_\nu m_{j\nu}=0,\quad a_{T_j}(v_j)=0,              \tag{6.3}
\]

where T_j is smooth connected projective. We must spread the relation itself, including its rational-equivalence witness; merely spreading the cycle representatives would not suffice.

Take a finitely generated field extension K/k₀ inside C containing the coordinates of e, all T_j and W_j, their support points, pointed Albanese varieties and maps, and the finitely many rational functions and subvarieties witnessing (6.3). Because e is generic, K contains k₀(E). Choose a smooth integral k₀-model B of K. After shrinking B, the point e extends to a dominant morphism f:B → E; each T_j extends to a smooth projective family \(\mathcal T_j\to B\) with geometrically connected fibers; the support points and chosen base points extend to sections; W_j extends to a class on \(\mathcal T_j\times X\); and the Albanese varieties and pointed maps extend to abelian schemes \(\mathcal A_j\to B\) and morphisms to them. The zero-sum equations extend after shrinking. Continuity of Chow groups over the generic point and localization permit a further shrink on which (6.3) is an equality of the resulting classes on B × X. Refined pullback then gives that equality on every fiber used below.

For clarity, the specialized maps to \(\mathcal A_j\) really have the required Albanese-kernel property. Over the original C-valued point of B they are Albanese maps. For every prime ℓ, the induced map of smooth proper cohomology local systems

\[
 R^1(\mathcal A_j/B)_*\mathbf Z_\ell
   \longrightarrow R^1(\mathcal T_j/B)_*\mathbf Z_\ell
\]

is therefore an isomorphism at that point and hence on the connected base. On any geometric fiber, the induced homomorphism from its Albanese to the corresponding \(\mathcal A_j\)-fiber is consequently an isogeny with no ℓ-primary kernel points. This holds for every ℓ. In characteristic zero its finite kernel must be trivial. Thus each fiber's support sum is zero in its actual Albanese. Equivalently, one could use the relative Picard/Albanese construction after shrinking; the local-system argument records why specialization does not introduce an unnoticed finite kernel.

Choose a curve multisection C⁰ → B for which f remains nonconstant. One concrete construction is to take a closed point of the nonempty generic fiber B_{k₀(E)}; its residue field is finite over k₀(E), and the normalization of its closure gives such a curve after removing finitely many points. Let C be its smooth projective completion. The composite extends to a finite nonconstant morphism

\[
 f_C:C\longrightarrow E.
\]

After base change to C, we use the same symbols for the complex varieties. Pull back each \(\mathcal T_j\) to C⁰. Its total space is smooth and quasiprojective, projective over C⁰. Compactify it projectively over C and resolve only the boundary. Characteristic-zero resolution supplies a smooth projective S_j containing the entire original smooth total space as an open subset. Extend the cycle family to \(\overline W_j\in\mathrm{CH}^i(S_j\times X)\) by localization. Each support section

\[
 \sigma_{j\nu}:C^0\longrightarrow S_j
\]

extends to C, because C is a smooth curve and S_j is proper. No assertion about a smooth fiber at a missing point of C is needed.

Define a correspondence, or equivalently a sum of proper pushforwards,

\[
 V_{j,*}:\mathrm{CH}_0(C)\longrightarrow\mathrm{CH}_0(S_j),
 \qquad V_{j,*}=\sum_\nu m_{j\nu}(\sigma_{j\nu})_*.
\]

For t in C⁰, the zero-cycle \(\sum m_{j\nu}[\sigma_{j\nu}(t)]\) lies on the smooth fiber \(\mathcal T_{j,t}\) and has Albanese sum zero there. Its image in S_j therefore has Albanese sum zero by functoriality. The map

\[
 C\longrightarrow\operatorname{Alb}(S_j),\qquad
 t\longmapsto\sum_\nu m_{j\nu}\alpha_{S_j}(\sigma_{j\nu}(t))
\]

is a morphism and vanishes on the dense open C⁰, so it vanishes everywhere. It follows that V_{j,*} sends CH₀(C)⁰ into the Albanese kernel of S_j.

If τ belongs to J(C)[ℓ^∞], then V_{j,*}τ is both ℓ-primary torsion and in that Albanese kernel. Roitman's theorem gives

\[
 V_{j,*}\tau=0\quad\text{in }\mathrm{CH}_0(S_j).         \tag{6.4}
\]

On the other hand, the spread identity on C⁰ gives an identity of homomorphisms on CH₀(C)⁰:

\[
 n\,w\circ f_{C,*}
    =\sum_j\overline W_{j,*}\circ V_{j,*}.               \tag{6.5}
\]

Indeed every degree-zero divisor class on C has a representative supported in C⁰, by the moving lemma for divisors on a smooth curve (or Riemann–Roch). Apply the fiber equality to such a representative. The constant Z₀ term cancels because the divisor has degree zero. Thus possible boundary terms in an extension of the correspondence cannot affect (6.5).

The map

\[
 f_{C,*}:J(C)[\ell^\infty]\longrightarrow E[\ell^\infty]
\]

is surjective. To verify this without a primeness assumption on deg(f_C), use \(f_{C,*}f_C^*=[\deg f_C]\) and the divisibility of E[ℓ^∞]. Equations (6.4)–(6.5) give n w(a) = 0 for every a in E[ℓ^∞]. Divisibility once more gives w(a) = 0: write a = nb with b in E[ℓ^∞], and use w(a) = n w(b). This proves the lemma. ∎

**Scope checks.** The argument uses a relation at a generic point, not just a relation at a fixed torsion point. It neither claims that N itself is torsion-free nor identifies P with an algebraic group. All varying projective parameters in a finite relation are included in the spreading field. The characteristic-zero assumption in this lemma is used for the compactification step and for the simple all-primes Albanese specialization argument. The claimed complex examples require no broader scope.

### 6.3 Extracting a homologically zero class with a nonzero torsion tensor

Fix a prime ℓ (ℓ = 2 suffices). Totaro's theorem gives a principally polarized abelian threefold A over a countable algebraically closed field k ⊂ C for which

\[
 G/\ell G\text{ is infinite},\qquad G=\mathrm{CH}^2(A).
                                                               \tag{6.6}
\]

Precisely, take k to be an algebraic closure of the function field over Q of the appropriate level moduli space. Totaro (2016), §1 and the proof of Theorem 3.1, explicitly establish the result over that algebraic closure; using an unspecified uncountable field of definition is unnecessary. Merkurjev–Suslin (1983), Corollary 18.1, gives finiteness of G[ℓ].

Let K be the kernel of the integral singular cycle map

\[
 \mathrm{cl}:G\longrightarrow H^4(A_{\mathbf C},\mathbf Z).
\]

The cohomology of a complex abelian variety is torsion-free. The image L of this map is therefore a finite-rank free abelian group. The sequence 0 → K → G → L → 0 splits as a sequence of abelian groups. Consequently K/ℓK is infinite, while K[ℓ] is finite.

Here is the elementary group-theoretic point needed to avoid confusing nondivisibility modulo ℓ with survival in a tensor product. Let T = K[ℓ^∞]. Consider

\[
 \theta:K/\ell K\longrightarrow K\otimes\mathbf Q_\ell/\mathbf Z_\ell,
 \qquad \overline z\longmapsto z\otimes(1/\ell\bmod\mathbf Z_\ell).
\]

In the direct-limit description of the tensor product, θ(z) is zero exactly when \(\ell^{r-1}z\in\ell^rK\) for some r ≥ 1. Equivalently, z belongs to ℓK + T. Hence

\[
 \ker\theta=(\ell K+T)/\ell K,
\]

a quotient of T/ℓT. The latter is finite: any collection of independent classes in T/ℓT has representatives in a finite ℓ-group T₀ ⊂ T, and its size is bounded by the ℓ-rank of T₀[ℓ], which is at most that of the finite group T[ℓ] ⊂ K[ℓ]. Thus θ has finite kernel and infinite domain. Choose z in K with θ(z) nonzero. Since K is a direct summand of G,

\[
 z\otimes(1/\ell)\ne0
       \quad\text{in }G\otimes\mathbf Q_\ell/\mathbf Z_\ell,
 \qquad \mathrm{cl}(z)=0.                               \tag{6.7}
\]

This proof also excludes the two failed fixed factors from §6.1: a torsion or infinitely ℓ-divisible z would have zero tensor.

### 6.4 Schoen's product and the elliptic family

Choose an elliptic curve E over C whose j-invariant is transcendental over k. Schoen (2000), Theorem 0.2, applies to A/k and E/C and makes

\[
 \mathrm{CH}(A)\otimes\mathrm{CH}(E)_{\mathrm{tors}}
     \longrightarrow\mathrm{CH}(A\times_k E)             \tag{6.8}
\]

injective. Identify a direct summand Q_ℓ/Z_ℓ of E[ℓ^∞], and let a in E[ℓ] correspond to 1/ℓ. From (6.7)–(6.8),

\[
 ([a]-[0])\times z\ne0
       \quad\text{in }\mathrm{CH}^3(E\times A_{\mathbf C}).
                                                               \tag{6.9}
\]

Set Y = E × A_C, a smooth projective fourfold. On E_param × E_target × A_C take the integral family

\[
 Z^{(0)}=(\Delta_E-E_{\rm param}\times\{0\})\times z
          \in\mathrm{CH}^3(E_{\rm param}\times Y).       \tag{6.10}
\]

Its fiber at e is ([e] − [0]) × z; its fiber at zero is exactly zero in the Chow group. Its entire integral singular cohomology class is zero because cl(z) = 0. In particular its cylinder and transpose vanish.

The actual Chow homomorphism attached to (6.10) is nonzero at a by (6.9). Choose a countable algebraically closed field of definition for Y, E_param, and Z^(0) and apply §6.2. A generic parameter value has infinite order in P³(Y). Thus

\[
 u_{Z^{(0)}}\otimes\mathbf Q\ne0.                        \tag{6.11}
\]

This is the promised passage from published Chow nonvanishing to survival modulo every generated Albanese-kernel relation. Schoen's theorem alone was not used to assert (6.11).

For the range in the packet, take

\[
 X=Y\times\mathbf P^{d-4},\qquad
 Z=Z^{(0)}\boxtimes h^{i-3}.
\]

If i ≥ 4 and d ≥ i + 2, the exponent i − 3 lies between zero and d − 4. The integral bundle formula places P³(Y) as the corresponding direct summand of P^i(X). Therefore (6.11), normalization, and zero cohomology class all persist. This proves the existence clause of C. The construction in fact gives i ≥ 3 and d ≥ i + 1, but only the packet's stated range is needed for the verdict.

## 7. Theorem D: the rational eightfold

### 7.1 Putting a point blow-up of the seed inside a rational eightfold

We use the classical generic-projection statement: a smooth projective complex n-fold embedded in P^{2n+1} has a general projection to P^{2n} that is an immersion, birational onto its image, with only finitely many ordinary double points, each consisting of two transverse smooth branches. The exact statement about the singularities was checked in Peskine's joint-work report with Gruson (2010), printed p. 1593. It is a standard geometric input, not a theorem re-proved in full here.

For completeness, its dimensional scope has a direct check. Any smooth projective n-fold embeds in P^{2n+1} after a general projection from a sufficiently high embedding: a general center avoids the closure of the secant and tangent lines, whose dimension is at most 2n + 1. For a sufficiently positive original embedding one may also check the final projection by incidence: tangent identification has codimension 2n against a (2n − 1)-dimensional parameter space; ordered double pairs have expected dimension zero; ordered triple identifications have codimension 4n against dimension 3n. Generic smoothness of the double-pair incidence in characteristic zero gives transversality. The ordinary-double-point theorem cited above supplies the full assertion, including exclusion of limiting degeneracies.

Apply this with n = 4 to Y from §6.4. Let S ⊂ P⁸ be its projected image, and let B be the finite set of double-image points. Blow up B:

\[
 M=\operatorname{Bl}_{B}\mathbf P^8.
\]

This is a smooth projective rational eightfold. Let Y′ be the strict transform of S. Then Y′ is smooth, is a closed subvariety of M of codimension four, and

\[
 a:Y'\longrightarrow Y
\]

identifies Y′ with the blow-up of Y at the finite set of paired preimages of B.

Here is the local justification of that last assertion. At an ordinary double point the two normalization branches are smooth and have complementary four-dimensional tangent spaces in the eight-dimensional ambient tangent space. Blowing up the ambient point replaces the branches by their point blow-ups. Their exceptional P³'s are the projectivized tangent spaces inside P⁷ and are disjoint because the two tangent spaces intersect only at zero. Thus the blow-up separates the branches, and each transformed branch is smooth. Away from the finite double set the projection is already an embedding. These descriptions glue to the asserted closed embedding of the point blow-up of Y. No unsupported embedding of an abelian threefold into P⁶ is being used.

Pull back the family:

\[
 Z'=(1_E\times a)^*Z^{(0)}\in\mathrm{CH}^3(E\times Y').
\]

Pullback between smooth projective varieties is an integral correspondence. The projection formula gives a_*a^* = 1 on CH(Y), since a is birational of degree one. Both maps preserve N by §5.1, so a^* is also split injective on P. Therefore u_{Z′} has a nontorsion value. Normalization and the zero entire cohomology class are preserved.

### 7.2 A codimension-four blow-up with an explicit left inverse

Blow up the smooth center Y′ in M:

\[
 X=\operatorname{Bl}_{Y'}M.
\]

Again X is a smooth projective rational eightfold. Write j:D ↪ X for the exceptional divisor, q:D → Y′ for its P³-bundle, and η = c₁(O_D(1)). The normal bundle of D in X is O_D(−1). Define

\[
 \Phi:\mathrm{CH}^3(Y')\longrightarrow\mathrm{CH}^5(X),
 \qquad \Phi(\beta)=j_*(\eta\,q^*\beta),                 \tag{7.1}
\]

and

\[
 R:\mathrm{CH}^5(X)\longrightarrow\mathrm{CH}^3(Y'),
 \qquad R(\gamma)=-q_*(\eta\,j^*\gamma).                 \tag{7.2}
\]

These are integral correspondences. The self-intersection formula and the projective-bundle pushforward give, with the sign written explicitly,

\[
 \begin{aligned}
 R\Phi(\beta)
   &=-q_*\bigl(\eta\,j^*j_*(\eta q^*\beta)\bigr)\\
   &=-q_*\bigl(\eta(-\eta)(\eta q^*\beta)\bigr)\\
   &=q_*(\eta^3q^*\beta)=\beta.
 \end{aligned}                                         \tag{7.3}
\]

Thus Φ induces a split injection P³(Y′) → P⁵(X), without needing to identify every summand of the blow-up formula.

On E × X use the corresponding family

\[
 F=(1_E\times j)_*
        \bigl(\operatorname{pr}_D^*\eta\cdot
              (1_E\times q)^*Z'\bigr)
       \in\mathrm{CH}^5(E\times X).                     \tag{7.4}
\]

Its codimension is 3 + 1 + 1 = 5. It is normalized; its cohomology class is zero; and its quotient-valued map is Φ ∘ u_{Z′}. Equation (7.3) proves that the nontorsion value survives. This is the required rational eightfold seed, with zero singular cylinder and nonzero rational image in P⁵(X).

For general i ≥ 5 and d − i ≥ 3, take

\[
 X_d=X\times\mathbf P^{d-8},\qquad
 F_{i,d}=F\boxtimes h^{i-5}.
\]

Here 0 ≤ i − 5 ≤ d − 8. The bundle formula again gives a split injection of the seed summand, and a product with projective space preserves rationality. This proves all of D. Finally CH^i(P^d)_alg = 0, so P^i(P^d) = 0. The rational eightfold has nonzero P⁵ whereas its birational projective space has zero P⁵, giving the asserted failure of birational invariance.

### 7.3 Earlier routes, now explicitly superseded

The partial frozen report contained a correct conditional codimension-two blow-up reduction but did not construct its proposed sixfold center. That conditional route was not promoted to an existence proof. The completed proof instead uses the fourfold seed and the codimension-four construction (7.1)–(7.4). Searches through Schoen's non-representability results and general regular-homomorphism theory were useful controls, but none was silently identified with a theorem about P. Kahn's conjectural discussion of universal regular homomorphisms remains a conjectural discussion; the proof above does not assume or settle it.

## 8. Source audit and actual use

The following list distinguishes imported mathematics from independent reasoning and unsuccessful leads. URLs identify the texts actually accessed or the indexed primary theorem statements. A PDF page number below is stated separately from the printed page number when they differ.

1. **Bloch, S. (1979).** Torsion algebraic cycles and a theorem of Roitman. *Compositio Mathematica, 39*(1), 107–127. <https://www.numdam.org/article/CM_1979__39_1_107_0.pdf>. Actually opened and read the relevant §3 and §4 passages. Proposition 3.5: printed p. 115, PDF page 10; Proposition 3.8: printed pp. 117–118, PDF pages 12–13; Proposition 3.9: printed pp. 118–119, PDF pages 13–14; Theorem 4.2: printed p. 119 and subsequent proof, PDF page 14 onward. Imported for correspondence compatibility, specialization, and the prime-to-characteristic torsion theorem, not independently re-proved. Proposition 3.7 was also checked as background; the argument above does not need its complex comparison.

2. **de Jong, A. J. (1996).** Smoothness, semi-stability and alterations. *Publications Mathématiques de l'IHÉS, 83*, 51–93. <https://www.numdam.org/item/PMIHES_1996__83__51_0.pdf>. Theorem 4.1 and Remark 4.2, printed p. 66, PDF page 17, were directly checked. This is the source of a generically étale alteration with a regular projective compactification over a perfect field. The independent proof in §3 begins after importing this theorem; it does not claim to re-prove alterations.

3. **Milne, J. S. (1998).** *Abelian varieties* (v1.1, author course notes, July 27). <https://www.jmilne.org/math/CourseNotes/AV110.pdf>. Author-hosted proof checked: Theorem 3.2 and Lemma 3.3, printed pp. 16–17, PDF pages 18–19, for Weil extension; Lemma 3.9 and Proposition 3.10, printed pp. 18–19, PDF pages 19–20, for constancy of maps from affine space to an abelian variety. These are standard background inputs, not claims of new independent proofs.

4. **The Stacks Project Authors. (2026, accessed December 7).** Projective space bundle formula, Lemma 42.36.2, tag `02TX`. <https://stacks.math.columbia.edu/tag/02TX>. Actual statement and proof read. The integral triangular descent to \(P\) is supplied independently in §5. Also inspected tag `0FVA`, <https://stacks.math.columbia.edu/tag/0FVA>, for the excess-intersection blow-up relation; that tag alone is not being misidentified as the entire direct-sum Chow decomposition.

5. **Achter, J. D., Casalaina-Martin, S., & Vial, C. (2023).** A functorial approach to regular homomorphisms. *Algebraic Geometry, 10*(1), 87–129. Author PDF: <https://www.math.colostate.edu/~achter/math/algrep1022.pdf>. Introduction and targeted §§7.2, 8.1–8.2 were read for definitions, refined fibers, and the relation between torsion, Bloch maps, and Tate modules. This was a terminology and consistency check. No assertion identifying the quotient \(P\) with an algebraic representative was imported.

6. **Saito, H. (1979).** Abelian varieties attached to cycles of intermediate dimension. *Nagoya Mathematical Journal, 75*, 95–119. <https://doi.org/10.1017/S0027763000024855>. The primary Cambridge PDF introduction and first part of §1, printed pp. 95–100, were read. Used as a search lead concerning regular homomorphisms and miniversal cycles, not as a proof of C or D.

7. **Schoen, C. (1993).** On Hodge structures and non-representability of Chow groups. *Compositio Mathematica, 88*(3), 285–316. <https://www.numdam.org/article/CM_1993__88_3_285_0.pdf>. Introduction, Theorems 0.3–0.8, and §1 through the early proofs were read, printed pp. 285–294. No theorem about the quotient by the present \(N\) was found in the passages read, and no such theorem is claimed here.

8. **Schoen, C. (2000).** On certain exterior product maps of Chow groups. *Mathematical Research Letters, 7*(2–3), 177–194. <https://doi.org/10.4310/MRL.2000.v7.n2.a4>. Theorem 0.2 and all its hypotheses on the publisher’s indexed first page were read. The publisher-indexed p. 181 also exposed Proposition 2.1 and the beginning of its proof; those passages were read. Direct full-PDF opens repeatedly failed, so no complete proof check of Schoen’s theorem is claimed. The theorem is imported for (6.8), while survival modulo N is proved separately in §6.2. Actual accessible publisher URL: <https://intlpress.com/site/pub/files/_fulltext/journals/mrl/2000/0007/0002/MRL-2000-0007-0002-a004.pdf>.

9. **Kahn, B. (2021).** On the universal regular homomorphism in codimension 2. *Annales de l'Institut Fourier, 71*(2), 843–848. <https://doi.org/10.5802/aif.3408>. The five-page author PDF <https://webusers.imj-prg.fr/~bruno.kahn/preprints/Murre-regular3.pdf> was opened and read, particularly p. 4, Remarks 2–3 and “Some expectation”/Conjecture 1. Used as a warning against overclaiming what the exterior-product torsion constructions prove, not as an input needed for A, B, or the bundle formula.



10. **Totaro, B. (2016).** Complex varieties with infinite Chow groups modulo 2. *Annals of Mathematics, 183*(1), 363–375. <https://doi.org/10.4007/annals.2016.183.1.7>. Published PDF: <https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n1-p07-p.pdf>. Directly checked §1, printed p. 365 (PDF page 3), and Theorem 3.1 plus its opening proof reduction, printed pp. 371–372 (PDF pages 9–10). These explicitly give the result over the algebraic closure of the function field of the level moduli space. The theorem is imported, not re-proved here. The finite-torsion discussion on printed p. 364 was also checked.

11. **Merkurjev, A. S., & Suslin, A. A. (1983).** K-cohomology of Severi–Brauer varieties and the norm residue homomorphism. *Mathematics of the USSR-Izvestiya, 21*(2), 307–340. <https://doi.org/10.1070/IM1983v021n02ABEH001793>. Original Russian publication: 1982. The primary MathNet landing page <https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=1657&wshow=paper> and its current English-PDF link were opened successfully. Read §18, especially **Corollary 18.1, printed p. 338, PDF page 32**, which states finiteness of the n-torsion in CH² over an algebraically closed or finite field when n is invertible. Section 18.4 on printed pp. 338–339 was also checked. Earlier stale-PDF-link failures were superseded by this successful primary access. The norm-residue theorem itself is an imported theorem, not independently re-proved.

12. **Peskine, C. (joint work with Gruson, L.). (2010).** The k-secant lemma. In *Classical Algebraic Geometry*, Oberwolfach Report 27/2010, beginning p. 1593. <https://doi.org/10.4171/OWR/2010/27>. Primary PDF: <https://publications.mfo.de/bitstream/handle/mfo/3185/OWR_2010_27.pdf?isAllowed=y&sequence=1>. The paragraph on printed p. 1593 (PDF page 21) was directly read: a general projection of a smooth n-fold from P^{2n+1} to P^{2n} has finitely many ordinary double points, explicitly defined there as two transverse branches. This is the exact generic-projection input in §7.1. The source is a published research report; it states this classical fact rather than supplying a full proof of it.

13. **Włodarczyk, J. (2010, January 27, version date).** *Simple Hironaka resolution in characteristic zero* (author-hosted version). <https://www.math.purdue.edu/~wlodarcz/Hiron-Complexity/complexity.pdf>. Theorems 1.0.2 and 1.0.3, PDF/printed pp. 2–3, were directly read. The embedded theorem provides blow-ups in smooth centers away from the original smooth locus, and the resolution is an isomorphism over that locus. Applied to a projective closure, it supplies the smooth projective compactification used in §6.2 while preserving the original smooth open. The resolution algorithm was not re-proved or fully audited. Also checked the statement of strong resolution in Encinas–Hauser, arXiv:math/0211423v1, pp. 1–2, as an independent primary formulation; no extra assertion from it is needed.

Other search results on incidence equivalence, higher cycle maps, and Albanese kernels were leads only. A 1970 ICM indexed excerpt on abelian equivalence was considered as terminology background, but no identification of that convention with the packet's generated subgroup was imported. A search result concerning Voisin's finite-dimensional-image theorem was a lead only and is not an input. Primary-indexed passages from Scavia–Suzuki's work on continuous ℓ-adic cycle maps independently confirmed their use of Schoen's theorem; no result from that paper is required by this proof.

## 9. Final scope, checks, and post-freeze rule

**Independent proof achieved:** A, both clauses of B, both clauses of C, and D, in the exact scopes of the statement packet. The existence proof additionally exhibits the fourfold/codimension-three seed described in §6.4. The argument is literature-assisted: alterations, Weil extension, Roitman, Bloch's compatibilities, Totaro's Chow theorem, Merkurjev–Suslin finiteness, Schoen's product injection, characteristic-zero resolution, and the classical generic-projection theorem are imported with the actual source checks recorded above.

**Independently supplied connecting arguments:** exact integral Albanese descent; specialization of the finite relation in B; the integral transpose argument; descent of the projective-bundle formula; the generic-point quotient-survival lemma with all variable parameters; the elementary tensor lemma; and the rational eightfold construction with its explicit integral left inverse. These are mathematical proofs, not source reads being relabeled as proofs.

**Controls actually performed:** alteration-degree denominators; inseparable-descent risk; finite kernels on specialized Albanese maps; zero versus torsion integral cohomology; algebraically trivial and torsion fixed product factors; Chow nonvanishing versus quotient nonvanishing; wholly torsion versus rational image; exceptional and boundary points in the spreading lemma; all factors in the blow-up sign and codimension; and the numerical endpoints in C and D. No machine computation was necessary or performed.

The manuscript may be read only after the full report and its freeze JSON are written and hashed. This document and both partial-freeze files must then remain immutable. A later source-specific challenge, manuscript comparison, or correction belongs in a separate addendum. The freeze JSON records the final report's exact bytes, timestamp, statement-packet hash, model identity, and exposure boundary.
