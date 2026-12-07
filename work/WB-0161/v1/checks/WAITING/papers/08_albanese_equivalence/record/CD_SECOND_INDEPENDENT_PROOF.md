# Protected independent re-proof: Theorem C existence and Theorem D

## 1. Result, scope, and exposure boundary

**Result:** The existence clause of Theorem C and every clause of Theorem D follow from the statement-packet definitions and the published inputs identified below. The proof detects a nontorsion class in the quotient by **every** generated projective Albanese-kernel relation. It does not merely detect a Chow class, a class modulo algebraic equivalence, or a class modulo a selected collection of relations.

This is a statement-only independent attempt by GPT-6 Astra Pro. The effort setting was inherited; its exact value is not exposed by the runtime. No different-model check, human check, or formal verification is asserted. The proofs of the imported literature theorems are not claimed to have been independently re-proved.

The only manuscript material read was:

`/workspace/scratch/8c71f5d0f6c2/audit_rebuilt/deliverables/WAITING/papers/08_albanese_equivalence/record/MAIN_STATEMENTS_ONLY.tex`

Its SHA-256, verified at first access, is:

`95bb5643c8b5eb52dc9f197707d5393fa5bf0e197efe2e15887b6284baaf3c16`.

The first-read clock observation was `2026-12-07 01:31:00 UTC`. No manuscript proof, manuscript bibliography, other audit report, existing source-download inventory, or other worker's mathematics was opened. No mathematical hints were requested. Only the parent received progress messages. Independent web searches and direct primary-source inspection supplied the literature inputs.

Some broad searches automatically displayed snippets for unrelated or apparently related recent projects, including a HexagonMath paper titled *Integral autoduality for Murre's incidence correspondence: a characteristic-five obstruction*, and recent Lawson-homology material. Those pages were not opened, and no assertion from those snippets is an input to this proof. The separate exposure record itemizes this limitation. Thus the independence claim is **statement-only manuscript exposure with disclosed incidental search-result snippets**, not a claim that web search returned no extraneous material.

The general projective-bundle isomorphism in Theorem C is outside this assignment. A split injection for a product with projective space is proved here because the existence statements need it. Neither Theorem A nor Theorem B is assumed. The coefficient field throughout the construction is \(\mathbb C\); the cycles and correspondence operations are integral.

## 2. Published inputs and exact locators

The specialized imports are the following.

**Friedlander input.** For a smooth complete-intersection sixfold whose middle algebraic homology has rank at least two, a smooth sufficiently high-degree hypersurface section \(Y\) can be chosen with an integral two-cycle \(\gamma\) such that

\[
\operatorname{cl}(\gamma)=0\quad\text{in }H_4(Y,\mathbb Z),
\qquad
s\gamma\ne0\quad\text{in }L_1H_4(Y,\mathbb Q).
\tag{F}
\]

This is Friedlander (2000), Conventions 1.2, p. 1075; Definition 3.1, p. 1081; and Theorem 3.4, p. 1082, specialized to \(r=2\). The filtration definition identifies \(S_2\) with the integral homological kernel and \(S_1\) with the kernel of the displayed \(s\)-map. The theorem asserts nonzero \((S_2/S_1)\otimes\mathbb Q\), exactly what (F) requires.

**Walker input.** Write \(L=L_rH_{2r+1}(M,\mathbb Z)\). Walker constructs

\[
\Phi_M:\mathrm{CH}_r(M)_{\mathrm{alg}}\longrightarrow
J(L)=L_{\mathbb C}/(F^0L_{\mathbb C}+\operatorname{im}L).
\tag{W1}
\]

Here \(L\) is a countable ind-mixed-Hodge structure with weights \(-1,0\); morphisms are strict. The map is natural for all Chow correspondences between smooth projective varieties and equals the Albanese map for zero-cycles. The Lawson pairing also gives, for \(S=Y\times E\),

\[
p_*\big((\gamma\times a)\cap q^*\eta\big)
=\langle\eta,a\rangle\,s\gamma.
\tag{W2}
\]

Locators: Walker (2007), Definition 3.1 and Proposition 3.3, pp. 915–917; Theorem 4.22, pp. 925–926; Example 5.5, p. 928; Theorem 5.7(2),(4), pp. 930–931; and the pairing calculation in the proof of Theorem 6.2, pp. 933–934. In (W2), \(p,q\) are the projections, \(a\in H_1(E,\mathbb Z)=L_0H_1(E)\), and \(\eta\in H^1(E,\mathbb Z)=L^1H^1(E)\).

**Chow-calculus input.** Correspondences compose, refined fibre pullback commutes with their action, divisor self-intersection is multiplication by the normal-bundle first Chern class, and a projective bundle's top relative hyperplane power pushes to one. The precise classical locators are Fulton (1998), Proposition 3.1(a), p. 48; Theorem 3.3, pp. 64–65; Theorem 6.2, pp. 97–99; Corollary 6.3, p. 103; and Propositions 16.1.1–16.1.2, pp. 305–308. These identities are applied explicitly below.

**Numbering correction:** Walker's Theorem 6.1 cites Friedlander as “[Fri00b, 4.5].” In the inspected published Friedlander article, the required existence theorem is **Theorem 3.4, p. 1082**. Proposition 4.5 concerns relative characteristic classes. The proof here uses the actual published Theorem 3.4.

## 3. Every defining relation is annihilated by the detector

Let \(M\) be a smooth projective complex \(d\)-fold, put \(r=d-i\ge0\), and use exactly the subgroup \(N^i(M)\) in the packet. Its parameters are all smooth connected projective varieties; their dimensions are unrestricted.

Take any generator \(W_*v\), where

\[
T\text{ is smooth connected projective},\quad
W\in\mathrm{CH}^i(T\times M),\quad
\deg(v)=0,\quad a_T(v)=0.
\]

The correspondence \(W\) has dimension \(\dim T+r\), so its action sends zero-cycles on \(T\) to \(r\)-cycles on \(M\). Apply (W1), including its naturality for **all Chow correspondences**, to obtain

\[
\Phi_M(W_*v)=J(W_*)\big(\Phi_T(v)\big)
=J(W_*)\big(a_T(v)\big)=0.
\tag{3.1}
\]

The point cycles in \(v\) first define a class in \(\mathrm{CH}_0(T)_{\mathrm{alg}}\); both the Albanese and correspondence actions descend to that class. Therefore use of refined fibres in the packet agrees with the correspondence action in (3.1).

Equation (3.1) holds for each generator, with no restriction on \(W\), \(T\), or the number of point terms. Additivity gives

\[
N^i(M)\subseteq\ker\Phi_M,
\qquad
\overline\Phi_M:P^i(M)\longrightarrow J_r^{\mathrm{mor}}(M).
\tag{3.2}
\]

This is the required bridge to the actual quotient. No equality of the two kernels is needed or asserted. In particular, if \(\Phi_M(z)\) has infinite order, then no nonzero multiple of \(z\) belongs to \(N^i(M)\), and \([z]\) has infinite order in \(P^i(M)\).

The distinction between Theorem 5.3 and Theorem 5.7(4) in Walker matters: naturality only for equidimensional families would not, by itself, justify (3.1) for the packet's arbitrary Chow classes. The import used here is the stronger published statement, Theorem 5.7(4). Its moving-to-equidimensional argument is part of the imported result, not an unproved assertion about the subgroup \(N\).

## 4. Correspondences preserve the full relation subgroup

We will need integral split injections on \(P\). Here is a direct proof that the usual Chow operations used below descend to it.

Let \(M,M'\) be smooth projective, \(n=\dim M\), and let

\[
\Gamma\in\mathrm{CH}^{n+b}(M\times M')
\]

induce \(\Gamma_*:\mathrm{CH}^i(M)\to\mathrm{CH}^{i+b}(M')\). For a generator \(W_*v\) as above, form

\[
W'=p_{TM'*}\big(p_{TM}^*W\cdot p_{MM'}^*\Gamma\big)
\in\mathrm{CH}^{i+b}(T\times M').
\tag{4.1}
\]

The product and projections are on \(T\times M\times M'\). Refined pullback to \(t\in T\), proper pushforward, and the intersection product give

\[
W'_t=\Gamma_*(W_t),\qquad
W'_*v=\Gamma_*(W_*v).
\tag{4.2}
\]

The same parameter \(T\) and the same zero-cycle \(v\) occur on the right and left; hence \(a_T(v)=0\) still applies. Thus

\[
\Gamma_*N^i(M)\subseteq N^{i+b}(M').
\tag{4.3}
\]

The corresponding assertion for algebraic equivalence follows by applying (4.2) to differences of fibres. Consequently \(\Gamma_*\) induces a map on \(P\). This argument applies also to the graphs and transpose graphs giving proper pushforward and pullback, to multiplication by a fixed Chow class, and to their compositions. A Chow-level identity between those operations therefore remains an identity on \(P\).

Unlike an argument checking only the displayed elliptic family, (4.1)–(4.3) establish preservation of every generator in every intermediate variety.

## 5. A six-dimensional ambient construction meeting Friedlander's hypotheses

Let

\[
Q=\left\{\sum_{j=0}^3x_jy_j=0\right\}\subset\mathbb P^7_{\mathbb C}.
\]

It is a smooth quadric sixfold. On the chart \(x_0\ne0\), set \(x_0=1\) and solve for \(y_0\); the six coordinates \(x_1,x_2,x_3,y_1,y_2,y_3\) are free. Thus \(Q\) has an open affine six-space and is rational.

For completeness, its middle algebraic homology has the requisite rank at least two. Let

\[
L_0=\mathbb P\langle e_0,e_1,e_2,e_3\rangle,
\qquad
L_1=\mathbb P\langle e_0,f_1,f_2,f_3\rangle,
\]

where \(e_j,f_j\) are the \(x_j,y_j\) coordinate vectors. Both are linear three-spaces in \(Q\). They meet only in \([e_0]\), and their tangent spaces are complementary in the six-dimensional tangent space of \(Q\) there. Therefore

\[
[L_0]\cdot[L_1]=1.
\]

For any linear \(L\simeq\mathbb P^3\) in \(Q\), its normal sequence is

\[
0\longrightarrow N_{L/Q}\longrightarrow
\mathcal O_L(1)^{\oplus4}\longrightarrow\mathcal O_L(2)
\longrightarrow0.
\]

With \(h=c_1\mathcal O_L(1)\), the degree-three component of

\[
c(N_{L/Q})=(1+h)^4/(1+2h)
\]

is \((-8+16-12+4)h^3=0\). Self-intersection consequently gives \([L_0]^2=[L_1]^2=0\). Pairing any rational linear relation between their homology classes with \([L_0]\) and \([L_1]\) shows that both coefficients vanish. Their classes are independent in \(H_6(Q,\mathbb Q)\).

Apply (F) to \(Q\). We obtain a smooth projective hypersurface section

\[
Y\subset Q,\qquad \dim Y=5,
\]

and an integral cycle \(\gamma\in\mathrm{CH}_2(Y)=\mathrm{CH}^3(Y)\) satisfying (F). A high-degree section may be chosen in the smooth integral locus of the section parameter space. No numerical degree bound or explicit defining polynomial for such a section is claimed; the existential choice is exactly the scope of the published theorem.

The integral homological vanishing here is not silently inferred from rational vanishing. It comes from \(\gamma\in S_2\) in Friedlander's integral filtration. The rational assertion is solely that \(s\gamma\) has infinite order.

## 6. An explicit elliptic family with zero singular class

Choose a smooth plane cubic \(E\subset\mathbb P^2\) with base point \(0\); for example, one can use

\[
y^2z=x^3-xz^2,\qquad 0=[0:1:0].
\]

Set \(S=Y\times E\), so \(\dim S=6\). On \(E\times S=E\times Y\times E\), put

\[
Z=p_{13}^*\big([\Delta_E]-[E\times\{0\}]\big)\cdot p_2^*\gamma
\in\mathrm{CH}^4(E\times S).
\tag{6.1}
\]

This is an integral family. Its refined fibres satisfy

\[
Z_e=\gamma\times([e]-[0]),\qquad Z_0=0.
\tag{6.2}
\]

Thus it is normalized, and each fibre is algebraically trivial. The class of \(\gamma\) in integral cohomology \(H^6(Y,\mathbb Z)\) is zero by Poincaré duality and (F). Multiplicativity of the cycle class therefore gives

\[
\operatorname{cl}(Z)=0\quad\text{in }H^8(E\times S,\mathbb Z).
\tag{6.3}
\]

In particular, its singular transpose \(H^5(S,\mathbb Z)\to H^1(E,\mathbb Z)\) is zero. Indeed, that map sends \(\alpha\) to the pushforward of \(\operatorname{cl}(Z)\cup\operatorname{pr}_S^*\alpha\). The homological cylinder is zero for the same reason. Total-class vanishing is stronger than the required vanishing of one Künneth component.

## 7. The specific elliptic family has nontorsion image in the actual quotient

Let

\[
H=H_1(E,\mathbb Z),\qquad
L=L_2H_5(S,\mathbb Z),\qquad
\mu:H\longrightarrow L,\quad a\longmapsto\gamma\times a.
\tag{7.1}
\]

The correspondence defining this map is the moving-point family of (6.1); its constant part has zero action on \(H_1(E)\). It is a morphism of ind-mixed-Hodge structures.

Choose \(a\in H_1(E,\mathbb Z)\) and \(\eta\in H^1(E,\mathbb Z)\) with \(\langle\eta,a\rangle=1\). Such a pair exists because the integral first homology of an elliptic curve is free and the evaluation pairing is perfect. Equation (W2) yields

\[
p_*\big(\mu(a)\cap q^*\eta\big)=s\gamma\ne0
\quad\text{in }L_1H_4(Y,\mathbb Q).
\tag{7.2}
\]

Consequently \(\mu_{\mathbb Q}\ne0\). This step uses a cap-product detector and does **not** presume a Künneth isomorphism for Lawson homology.

The rational Hodge structure \(H_{\mathbb Q}\) is simple: its only Hodge types are \((-1,0)\) and \((0,-1)\), each of dimension one. A rational Hodge substructure is stable under complex conjugation, so any nonzero such substructure has both types and is all of \(H_{\mathbb Q}\). The kernel of \(\mu_{\mathbb Q}\) is a Hodge substructure. Since the map is nonzero, its kernel is zero.

Strictness of the Hodge filtration now implies that the induced complex-linear map

\[
\bar\mu:V_E:=H_{\mathbb C}/F^0H_{\mathbb C}
\longrightarrow V_L:=L_{\mathbb C}/F^0L_{\mathbb C}
\tag{7.3}
\]

is injective. For example, if \(\mu(v)\in F^0L_{\mathbb C}\), strictness says that \(\mu(v)=\mu(w)\) for some \(w\in F^0H_{\mathbb C}\); injectivity then gives \(v=w\). Here \(V_E\) is a one-dimensional complex vector space.

Let \(\Lambda_E\subset V_E\) be the image of \(H\), and let \(\Lambda_L\subset V_L\) be the image of \(L\). Both are countable. The first is a lattice; the second need not be discrete or a lattice. We have

\[
E(\mathbb C)=V_E/\Lambda_E,\qquad
J_2^{\mathrm{mor}}(S)=V_L/\Lambda_L.
\tag{7.4}
\]

An element represented by \(v\in V_E\) has torsion image under \(J(\mu)\) only if

\[
n\bar\mu(v)\in\Lambda_L
\quad\text{for some }n\ge1.
\tag{7.5}
\]

For each fixed \(n\), injectivity of \(\bar\mu\) makes the set of solutions of (7.5) countable. Taking the union over \(n\) and then passing to \(V_E/\Lambda_E\) still gives a countable set. Therefore all but countably many \(e\in E(\mathbb C)\) have nontorsion image under \(J(\mu)\).

Naturality, applied to this family and the Albanese isomorphism for \(E\), gives

\[
\Phi_S(Z_e)=J(\mu)(e).
\tag{7.6}
\]

Choose one \(e\) outside the countable exceptional set. If \(m[Z_e]=0\) in \(P^4(S)\) for some nonzero integer \(m\), then \(mZ_e\in N^4(S)\). Equations (3.2) and (7.6) would imply \(mJ(\mu)(e)=0\), a contradiction. Thus

\[
[Z_e]\in P^4(S)\text{ has infinite order},
\qquad u_Z\otimes\mathbb Q\ne0.
\tag{7.7}
\]

This proves the base case \((i,d)=(4,6)\) of Theorem C. It also supplies the particular elliptic family needed later, rather than only an existential element of the kernel of a map between generalized Jacobians.

## 8. All dimensions and codimensions in Theorem C

Fix \(i\ge4\) and \(d\ge i+2\). Put

\[
m=d-6\ge0,\qquad a=i-4,
\qquad 0\le a\le m.
\]

Let \(M=S\times\mathbb P^m\), write \(p:M\to S\), and let \(h\) be the hyperplane class from \(\mathbb P^m\). Define

\[
F_a(x)=h^ap^*x,
\qquad
R_a(y)=p_*(h^{m-a}y).
\]

Both operations descend to \(P\) by §4, and the projection formula gives the integral identity

\[
R_aF_a(x)=p_*(h^mp^*x)=x.
\tag{8.1}
\]

Therefore \(F_a:P^4(S)\to P^i(M)\) is split injective. On \(E\times M\), define

\[
Z_{i,d}=h^a(\mathrm{id}_E\times p)^*Z.
\]

It is integral, normalized, and of codimension \(i\). Its total singular class is zero by (6.3), whereas its value at the chosen \(e\) has infinite order by (8.1). This proves the full existence clause of Theorem C, including both boundary cases \(i=4\) and \(d=i+2\). The case \(m=0\) means \(\mathbb P^0\) and causes no exception.

## 9. A rational eightfold and the integral exceptional-divisor injection

Embed the same sixfold \(S=Y\times E\) in

\[
R=Q\times\mathbb P^2
\]

using the hypersurface inclusion \(Y\subset Q\) and plane-cubic inclusion \(E\subset\mathbb P^2\). The ambient variety \(R\) is smooth projective, rational, and eight-dimensional. The center \(S\) is smooth of codimension two; locally its two equations come from different factors and form a regular sequence.

Let

\[
\pi:B=\operatorname{Bl}_S(R)\longrightarrow R
\]

be the blowup. It is smooth projective. The blowup is an isomorphism over \(R\setminus S\), so \(B\) is birational to \(R\), and hence is a rational eightfold. Let

\[
j:D\hookrightarrow B,\qquad q:D=\mathbb P(N_{S/R})\longrightarrow S
\]

be its exceptional divisor and projection. Define \(\xi=c_1\mathcal O_D(1)\) with the convention that \(N_{D/B}=\mathcal O_D(-1)\).

The maps

\[
F=j_*q^*:\mathrm{CH}^4(S)\longrightarrow\mathrm{CH}^5(B),
\qquad
R'=-q_*j^*:\mathrm{CH}^5(B)\longrightarrow\mathrm{CH}^4(S)
\]

preserve algebraic equivalence and the full \(N\)-subgroups by §4. The divisor self-intersection and projective-line-bundle formulas give

\[
\begin{aligned}
R'F(x)
&=-q_*\big(j^*j_*q^*x\big)\\
&=-q_*\big(c_1(N_{D/B})q^*x\big)\\
&=q_*(\xi q^*x)=x.
\end{aligned}
\tag{9.1}
\]

Thus \(F:P^4(S)\hookrightarrow P^5(B)\) is a split injection **with integral coefficients**. The minus sign is necessary. A blowup formula only for rational Chow groups would be insufficient; (9.1) supplies the exact integral retraction and checks its descent to the actual quotient.

Apply the construction to the whole family:

\[
Z_B=(\mathrm{id}_E\times j)_*
(\mathrm{id}_E\times q)^*Z
\in\mathrm{CH}^5(E\times B).
\tag{9.2}
\]

Refined fibre compatibility gives \((Z_B)_0=0\) and

\[
(Z_B)_e=j_*q^*Z_e.
\]

The latter has infinite order in \(P^5(B)\) by (9.1). Compatibility of the singular cycle class with pullback and proper pushforward gives \(\operatorname{cl}(Z_B)=0\). Its transpose \(H^7(B,\mathbb Z)\to H^1(E,\mathbb Z)\), and its singular cylinder, are therefore zero.

This establishes the dimension-eight assertion in Theorem D.

## 10. The full range and the birational distinction in Theorem D

For \(i\ge5\) and \(d-i\ge3\), set

\[
m=d-8\ge0,\qquad a=i-5,
\qquad 0\le a\le m,
\]

and take \(X=B\times\mathbb P^m\). It is a smooth projective rational \(d\)-fold. Applying the same maps \(F_a,R_a\) from §8, now to \(B\) and codimension five, gives a split injection

\[
P^5(B)\hookrightarrow P^i(X).
\]

The corresponding family

\[
Z^D_{i,d}=h^a(\mathrm{id}_E\times p)^*Z_B
\]

is normalized and integral, has zero total singular class, and has a nontorsion value in \(P^i(X)\). Hence its map \(u\otimes\mathbb Q\) is nonzero. This gives the entire numerical range in Theorem D.

Finally, \(\mathrm{CH}^5(\mathbb P^8)=\mathbb Z h^5\), and the singular class of \(h^5\) is nonzero of infinite order. Algebraic equivalence preserves the singular cycle class, so

\[
\mathrm{CH}^5(\mathbb P^8)_{\mathrm{alg}}=0,
\qquad P^5(\mathbb P^8)=0.
\]

By §9, \(P^5(B)\) contains a nontorsion element. Therefore these quotient groups distinguish the rational eightfold \(B\) from \(\mathbb P^8\), although they are birational. The same argument applies to the higher-dimensional examples in the asserted codimensions.

## 11. Adverse checks and import boundaries

1. **All generated relations:** Equation (3.1) is quantified over every projective \(T\) and every Chow correspondence \(W\), and is then extended by additivity. No restricted relation subgroup is substituted for \(N\).
2. **No saturation shortcut:** Infinite order is proved by excluding \(mZ_e\in N\) for every nonzero integer \(m\). There is no assumption that \(N\) is saturated or that \(P\) is torsion-free.
3. **The requested family, not just some cycle:** Equations (7.1)–(7.7) attach the nonzero detector to the explicit family (6.1). The aggregate kernel conclusion of Walker's Theorem 6.2 alone would not have supplied this identification.
4. **No Lawson Künneth assertion:** The pairing (W2) proves the necessary nonzero exterior product. A tensor product being nonzero before applying the exterior-product map would not have sufficed.
5. **No finite-dimensional representability:** \(J_2^{\mathrm{mor}}(S)\) is used as the displayed quotient group. Its period subgroup may be nondiscrete; it is not assumed to be an abelian variety. Countability, strictness, and a one-dimensional injected complex subspace are sufficient.
6. **Integral versus rational claims:** The cycles, normalization, total singular-class vanishing, preservation of \(N\), and split retractions are integral. Rational coefficients are used to detect \(s\gamma\ne0\) and to express the requested nonzero rationalized family map.
7. **Rationality is justified geometrically:** The center is embedded in the explicit rational eightfold \(Q\times\mathbb P^2\); no unsupported embedding of an arbitrary sixfold into \(\mathbb P^8\) is needed.
8. **Dimension and codimension checks:** The base family has \((d,i)=(6,4)\). The codimension-two blowup changes this to \((8,5)\). Multiplication by \(h^a\) is allowed precisely when \(0\le a\le m\), equivalent to the ranges stated in C and D.
9. **Insufficient routes discarded:** Ordinary Abel–Jacobi, the finite-dimensional coniveau/Walker isogeny, and mere Chow nonvanishing do not establish this quotient assertion. They were not used as substitutes for (3.2) and (7.6).
10. **Import boundary:** The specialized existence theorem, the morphic Abel–Jacobi construction with full Chow-correspondence naturality, its mixed-Hodge properties, and (W2) remain published imports. The proof above establishes the required statement-packet consequences of those inputs; it does not certify every proof in the cited literature.

No clause within the assigned scope remains unresolved in this attempt. This conclusion is relative to the identified published theorems, in the ordinary sense of a mathematical proof using the literature. It is not a formal-verification claim.

## References

Friedlander, E. M. (2000). Relative Chow correspondences and the Griffiths group. *Annales de l'Institut Fourier, 50*(4), 1073–1098. https://doi.org/10.5802/aif.1785

Fulton, W. (1998). *Intersection theory* (2nd ed.). Springer. https://doi.org/10.1007/978-1-4612-1700-8

Walker, M. E. (2007). The morphic Abel–Jacobi map. *Compositio Mathematica, 143*(4), 909–944. https://doi.org/10.1112/S0010437X07002278

Primary-source URLs, inspection details, download hashes, and the final freeze timestamp are recorded in the accompanying JSON files. No third-party PDF or extracted source text is included in these deliverables.
