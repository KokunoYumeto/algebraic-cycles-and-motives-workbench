# Paper 08: partial protected independent freeze — A, B, and the bundle clause

## 1. Provenance, exposure boundary, and verdict

**Checker:** GPT-6 Astra Pro. The effort setting was inherited; its exact value is not exposed by the runtime. **Date:** 2026-12-07 UTC. **First statement-packet access:** 00:54:27 UTC. This is a statement-only mathematical attempt, written before opening the paper's manuscript, its proofs, its run records, or another paper08 auditor's mathematical notes. It is not a review of the author's proof.

The sole manuscript input was `record/MAIN_STATEMENTS_ONLY.tex`, 3313 bytes, SHA256:

`95bb5643c8b5eb52dc9f197707d5393fa5bf0e197efe2e15887b6284baaf3c16`.

The packet was read twice, initially and when checking the final scope. Independent searches of published literature and author-hosted mathematical texts were allowed and were used. Search snippets from unrelated recent work were incidentally returned; no paper08 draft or identified paper08 proof was opened. No mathematical proof hint from the parent was received during this protected attempt. The parent was told which clauses remained unresolved, without receiving a request for a proof hint. The separate partial-freeze JSON records this document’s timestamp and hash. Only A, B, and the projective-bundle clause of C are completed in this partial freeze. The protected C/D existence attack continues separately.

| Target | Actual independent result | Check type |
|---|---|---|
| A: equality of parameter conventions, integrally in every characteristic | Proved below, using de Jong's alteration theorem and Weil extension as imported inputs. The integral descent step is supplied explicitly. | Independent literature-assisted proof, with an adverse check on alteration denominators. |
| B: Bloch's map kills the indicated torsion | Proved below by specialization to an algebraic closure of a finite field. | Independent proof using the cited functoriality, specialization, and prime-to-characteristic Roitman theorem. |
| B: zero quotient family implies zero integral étale transpose | Proved below; the torsion-free target is essential to the last step. | Independent correspondence and duality argument. |
| C: integral projective-bundle formula | Proved below, with an explicit triangular inverse. | Independent algebraic proof using the ordinary Chow projective-bundle formula. |
| C: zero-cylinder family with nonzero rational image in the quotient | **Not proved or disproved by this attempt.** A surviving seed in the quotient, rather than merely in the Chow group, was not established. | Literature search and adversarial construction checks; not an independent re-proof of this clause. |
| D: rational examples, including dimension eight | **Not proved or disproved by this attempt.** A conditional codimension-two blow-up construction and all numerical propagation are proved below, but the necessary seed was not established. | Independent conditional reduction and adverse controls; not an existence proof. |

There is no claim of a counterexample to A–D in this report. Conversely, the unresolved clauses are not being accepted on the strength of the author's statement. In particular, a source proving nonzero Chow classes, or failure of ordinary weak representability, cannot be silently promoted to a statement about the specified quotient by all generated Albanese-kernel relations.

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

## 6. Existence clauses: what was tested and what remains missing

### 6.1 A necessary distinction

Suppose \(Y\) is smooth projective, \(z\in\mathrm{CH}^q(Y)\), and \(E\) is an elliptic curve. On \(X=E\times Y\), the familiar family

\[
e\longmapsto([e]-[0])\times z                             \tag{6.1}
\]

has codimension \(q+1\). If the cohomology class of \(z\) is zero, its cohomological cylinder is zero by the Künneth formula. But proving some value of (6.1) nonzero in \(\mathrm{CH}^{q+1}(X)\) does not prove it nonzero in \(P^{q+1}(X)\). A witness surviving all relations generated from all projective parameters is still needed.

This is the obstruction that the independent attempt did not overcome. The following explicit controls show why several tempting shortcuts fail.

1. **Products of two algebraically trivial classes are killed.** If the two classes come from point differences in families over connected projective parameters \(T_1,T_2\), use the external-product family on \(T_1\times T_2\) and the rectangle
   \[
   [(t_1,t_2)]-[(t_1,t'_2)]-[(t'_1,t_2)]+[(t'_1,t'_2)].
   \]
   Its Albanese sum is zero in \(A_{T_1}\times A_{T_2}\), and its image is the desired product. Sums give the general assertion. Hence (6.1) cannot be a surviving example when \(z\) is algebraically trivial.

2. **A fixed torsion class also fails.** If \(nz=0\) in the Chow group and \(D\in\operatorname{Pic}^0(E)\), divisibility gives \(D=nD'\). Then \(D\times z=D'\times nz=0\) already in the Chow group. In particular, a torsion divisor on a surface cannot be used as the fixed factor to obtain the asserted elliptic family by this construction.

3. **Zero cylinder is weaker than a quotient calculation.** An Abel–Jacobi or étale cohomological vanishing provides no converse to B. The first clause of B says that the indicated torsion relations have zero Bloch class; it does not say that every class with zero Bloch class is a defining relation, or that every nonzero torsion Chow class survives the quotient.

4. **Torsion nonvanishing is not the rational conclusion.** A nonzero homomorphism from a divisible group can have divisible torsion image. For example, abstract group theory permits a nonzero image isomorphic to \(\mathbf Q/\mathbf Z\). Showing a torsion value is nonzero does not establish \(u_Z\otimes\mathbf Q\ne0\). A separate geometric argument would be required to rule out a wholly torsion image.

5. **The zero-cycle control is exact.** In top codimension \(P^d(X)=\operatorname{Alb}(X)(k)\): all parameter relations are in the Albanese kernel by functoriality, while the diagonal family on \(X\) generates that entire kernel. Thus a nonzero element of the Albanese kernel of a surface is not itself a surviving example in the present quotient.

I examined standard routes through non-representable Chow groups, Griffiths groups, exterior products, and regular homomorphisms. Schoen's exterior-product theorem gives a useful injection into a Chow group under a transcendence hypothesis on an elliptic curve; it does not, in its stated form, supply the further quotient assertion. Schoen's non-representability theorems likewise concern the Chow group rather than this quotient. Neither result was used as a substitute for the missing argument.

Kahn's discussion is an additional caution: the author-hosted version of his paper on universal regular homomorphisms ends with a conjecture, not a theorem, about nonexistence of a universal regular homomorphism for a particular fourfold built from a generic abelian threefold and an elliptic curve (Kahn, 2021, author PDF p. 4, “Some expectation” and Conjecture 1). I do not identify that conjecture with C, but it prevents treating general representability difficulties as automatically settled by familiar torsion examples.

### 6.2 All of C's numerical propagation follows from one seed

Assume, as an additional hypothesis not proved here, that there is a sixfold \(X_0\), a codimension-four normalized elliptic family \(Z_0\), zero cylinder, and \(u_{Z_0}\otimes\mathbf Q\ne0\). For integers \(i\ge4\), \(d\ge i+2\), put

\[
s=i-4,\qquad t=d-i-2,\qquad
X=X_0\times\mathbf P^{s+t},\qquad Z=Z_0\boxtimes h^s.
\]

The dimensions and codimensions are \(d\) and \(i\). The projective-bundle formula proved in §5 places \(P^4(X_0)\) as the \(h^s\)-summand in \(P^i(X)\), so the image still has a nontorsion element. The cylinder remains zero by functoriality and the Künneth decomposition, and normalization is unchanged. Thus the numerical range in C adds no further difficulty once that precise seed is established.

### 6.3 A codimension-two blow-up transfers a seed to a rational variety

Let \(Y\hookrightarrow M\) be a smooth codimension-two center in a smooth projective variety, and let \(b:B=\operatorname{Bl}_Y M\to M\). Write \(j:D\hookrightarrow B\) for the exceptional divisor and \(q:D\to Y\) for its projective-line bundle. The standard integral Chow decomposition is

\[
\mathrm{CH}^i(B)=b^*\mathrm{CH}^i(M)
 \oplus j_*q^*\mathrm{CH}^{i-1}(Y).                      \tag{6.2}
\]

For this codimension-two case an inverse is especially transparent:

\[
z\longmapsto(b_*z,-q_*j^*z).
\]

The identities are \(b_*b^*=1\), \(b_*j_*q^*=0\), \(q_*j^*b^*=0\), and \(q_*j^*j_*q^*=-1\); the last follows from the exceptional normal bundle \(\mathcal O_D(-1)\). The ordinary decomposition follows from localization, the projective-bundle formula, and the excess-intersection relation. All displayed operators preserve algebraic triviality and \(N\), so

\[
P^i(B)\simeq P^i(M)\oplus P^{i-1}(Y)                    \tag{6.3}
\]

integrally. A normalized family on \(Y\) is transferred by \(j_*q^*\). It keeps a nonzero rational quotient image by (6.3), and its cylinder remains zero if the original cylinder was zero.

For example, **conditionally** suppose the sixfold seed can be taken to be \(Y=E\times W\), where \(W\subset\mathbf P^6\) is a smooth projective fivefold, and a codimension-four elliptic family on \(Y\) has the required survival property. Embed \(E\) as a smooth plane cubic. Then

\[
E\times W\subset\mathbf P^2\times\mathbf P^6
\]

has codimension two. The blow-up is a smooth projective rational eightfold, and (6.3) puts \(P^4(Y)\) inside \(P^5(B)\). This proves the proposed geometric amplification if such a seed is supplied; it does not construct or verify that seed.

Once an eight-dimensional rational seed in codimension five is established, every numerical pair in D follows by the same projective-space propagation: set \(s=i-5\), \(t=d-i-3\), and take the product with \(\mathbf P^{s+t}\), multiplying the family by \(h^s\). Rationality is preserved. Finally \(P^i(\mathbf P^d)=0\), because projective space has no nonzero algebraically trivial Chow classes. A rational example with nonzero \(P^5\) would therefore give exactly the asserted failure of birational invariance. There is no formal contradiction between rationality and (6.3); higher-codimension Chow groups can acquire summands from blow-up centers.

## 7. Source audit and actual use

The following list distinguishes imported mathematics from independent reasoning and unsuccessful leads. URLs identify the texts actually accessed or the indexed primary theorem statements. A PDF page number below is stated separately from the printed page number when they differ.

1. **Bloch, S. (1979).** Torsion algebraic cycles and a theorem of Roitman. *Compositio Mathematica, 39*(1), 107–127. <https://www.numdam.org/article/CM_1979__39_1_107_0.pdf>. Actually opened and read the relevant §3 and §4 passages. Proposition 3.5: printed p. 115, PDF page 10; Proposition 3.8: printed pp. 117–118, PDF pages 12–13; Proposition 3.9: printed pp. 118–119, PDF pages 13–14; Theorem 4.2: printed p. 119 and subsequent proof, PDF page 14 onward. Imported for correspondence compatibility, specialization, and the prime-to-characteristic torsion theorem, not independently re-proved. Proposition 3.7 was also checked as background; the argument above does not need its complex comparison.

2. **de Jong, A. J. (1996).** Smoothness, semi-stability and alterations. *Publications Mathématiques de l'IHÉS, 83*, 51–93. <https://www.numdam.org/item/PMIHES_1996__83__51_0.pdf>. Theorem 4.1 and Remark 4.2, printed p. 66, PDF page 17, were directly checked. This is the source of a generically étale alteration with a regular projective compactification over a perfect field. The independent proof in §3 begins after importing this theorem; it does not claim to re-prove alterations.

3. **Milne, J. S. (1998).** *Abelian varieties* (v1.1, author course notes, July 27). <https://www.jmilne.org/math/CourseNotes/AV110.pdf>. Author-hosted proof checked: Theorem 3.2 and Lemma 3.3, printed pp. 16–17, PDF pages 18–19, for Weil extension; Lemma 3.9 and Proposition 3.10, printed pp. 18–19, PDF pages 19–20, for constancy of maps from affine space to an abelian variety. These are standard background inputs, not claims of new independent proofs.

4. **The Stacks Project Authors. (2026, accessed December 7).** Projective space bundle formula, Lemma 42.36.2, tag `02TX`. <https://stacks.math.columbia.edu/tag/02TX>. Actual statement and proof read. The integral triangular descent to \(P\) is supplied independently in §5. Also inspected tag `0FVA`, <https://stacks.math.columbia.edu/tag/0FVA>, for the excess-intersection blow-up relation; that tag alone is not being misidentified as the entire direct-sum Chow decomposition.

5. **Achter, J. D., Casalaina-Martin, S., & Vial, C. (2023).** A functorial approach to regular homomorphisms. *Algebraic Geometry, 10*(1), 87–129. Author PDF: <https://www.math.colostate.edu/~achter/math/algrep1022.pdf>. Introduction and targeted §§7.2, 8.1–8.2 were read for definitions, refined fibers, and the relation between torsion, Bloch maps, and Tate modules. This was a terminology and consistency check. No assertion identifying the quotient \(P\) with an algebraic representative was imported.

6. **Saito, H. (1979).** Abelian varieties attached to cycles of intermediate dimension. *Nagoya Mathematical Journal, 75*, 95–119. <https://doi.org/10.1017/S0027763000024855>. The primary Cambridge PDF introduction and first part of §1, printed pp. 95–100, were read. Used as a search lead concerning regular homomorphisms and miniversal cycles, not as a proof of C or D.

7. **Schoen, C. (1993).** On Hodge structures and non-representability of Chow groups. *Compositio Mathematica, 88*(3), 285–316. <https://www.numdam.org/article/CM_1993__88_3_285_0.pdf>. Introduction, Theorems 0.3–0.8, and §1 through the early proofs were read, printed pp. 285–294. No theorem about the quotient by the present \(N\) was found in the passages read, and no such theorem is claimed here.

8. **Schoen, C. (2000).** On certain exterior product maps of Chow groups. *Mathematical Research Letters, 7*(2–3), 177–194. <https://doi.org/10.4310/MRL.2000.v7.n2.a4>. Theorem 0.2 and its hypotheses on the primary publisher's indexed first page were read. Attempts to open the full publisher PDF failed; its proof was not read. It was considered and rejected as a sufficient standalone justification for survival modulo \(N\). This is a source-statement read, not a reproduced calculation or a proof check of the theorem.

9. **Kahn, B. (2021).** On the universal regular homomorphism in codimension 2. *Annales de l'Institut Fourier, 71*(2), 843–848. <https://doi.org/10.5802/aif.3408>. The five-page author PDF <https://webusers.imj-prg.fr/~bruno.kahn/preprints/Murre-regular3.pdf> was opened and read, particularly p. 4, Remarks 2–3 and “Some expectation”/Conjecture 1. Used as a warning against overclaiming what the exterior-product torsion constructions prove, not as an input needed for A, B, or the bundle formula.

Other search results on incidence equivalence, higher cycle maps, and Albanese kernels were leads only. A 1970 ICM indexed excerpt on abelian equivalence was considered as terminology background, but no assertion identifying that convention with the packet's generated subgroup was used. None of these searches gives a completed proof of the existence clauses.

## 8. What may be compared after this freeze

The independent mathematical claims to compare with the manuscript are the exact descent lemma and its use in A; the finite-field specialization proof of B, including the treatment of the specialized Albanese; the integral duality argument; and the correspondence-stable bundle/blow-up reductions. The unresolved point to demand from an author proof is an actual detector or argument showing that a zero-cylinder elliptic family has a nontorsion class **after quotienting by the full specified \(N\)**. Neither ordinary Chow nonvanishing nor a statement about an Abel–Jacobi kernel supplies that step by itself.

This document is to remain immutable after its timestamp/hash freeze. Any later manuscript exposure, source-specific challenge, successful completion of the missing seed argument, or correction to this independent attempt belongs in a separate addendum.
