# Paper 01: statement-led reconstruction of the surface reduction

## Metadata, scope, and independence boundary

- **Date:** 6 December 2026 (UTC).
- **Model:** GPT-6 Astra.
- **Mode:** ChatGPT Pro.
- **Reasoning effort:** inherited setting; the runtime does not expose its value, so no numerical or named effort level is asserted.
- **Role:** independent proof reconstruction for the parent audit, restricted to paper 01.
- **Target manuscript inspected:** none. No attached source of paper 01, no parent draft, and no later paper was opened.
- **External-source access:** exact published-source or author-source pages/PDFs were opened through web retrieval. No external PDF was downloaded into the local filesystem by this agent.

**Limited contamination must be disclosed.** The first broad literature search, combining Yuan's name with the theorem's keywords, unexpectedly returned search-result snippets for the target manuscript. The visible abstract named an abelian-model route and a Hilbert-square route. A second search for Yuan's title also returned target-manuscript bibliography snippets. I did not open those results. They are excluded as evidence. Consequently this is an independent reconstruction and verification of the actual arguments below, but it is **not a completely blind reconstruction of the choice of strategy**. The parent was informed promptly. I have not examined the proposed Hilbert-square proof and make no claim about it.

## 1. Assessment

The stated theorem admits a coherent proof over the **original finite field**, using Yuan's published abelian-variety reduction together with a finite-cover construction and standard Lefschetz/Bertini arguments. I found no structural obstruction to that proof.

The principal extra observation can be proved without assuming that every bad fiber of a regular abelian model is reduced, and without invoking a homotopy exact sequence for a morphism that is smooth only generically. If a proper model over a geometrically simply connected curve has a section, every connected finite étale cover of the total space has a geometrically connected generic fiber. Applied to Yuan's model over the projective line, its geometric fundamental group is an abelian quotient of an abelian variety's geometric fundamental group. Vanishing coherent irregularity then makes this quotient finite of order prime to the characteristic.

A rational point supplied by the section makes the geometric universal cover descend to the original finite field. Its generic fiber is an isogenous abelian variety. The prime-to-characteristic degree is precisely what preserves the Hodge vector bundle. A new regular model restores the desired coherent-cohomology vanishing, while birational invariance preserves geometric simple connectedness. Finally, one can work inside a fixed smooth threefold and obtain all numerical restrictions from high-degree smooth hypersurfaces.

This is a proof **relative to established external theorems**, not a new verification of all foundations used by Yuan. In particular, Yuan's Hodge-positivity theorem, his regular-model theorem, the Artin–Tate comparison, and the required finite-field pencil construction are accepted published inputs after checking their statements and how they are used. The detailed degeneration theory behind Yuan's Theorem 4.5 has not been independently re-proved here. The target manuscript itself has not received a line-by-line audit from this agent.

## 2. Statement and conventions

Fix a finite field \(k\) of characteristic \(p>0\), a prime \(\ell\ne p\), an integer \(N\geq 1\), and \(\varepsilon>0\). For a smooth projective geometrically integral \(k\)-variety \(Z\), write \(T^1_\ell(Z/k)\) for surjectivity of

\[
\operatorname{Pic}(Z)\otimes_{\mathbf Z}\mathbf Q_\ell
\longrightarrow
H^2_{\mathrm{ét}}(Z_{\bar k},\mathbf Q_\ell(1))^{G_k}.
\]

The claim is the equivalence between this conjecture for every smooth projective geometrically integral surface over \(k\), and its restriction to surfaces \(Y\) satisfying

\[
\pi_1^{\mathrm{ét}}(Y_{\bar k})=1,\qquad
H^1(Y,\mathcal O_Y)=0,\qquad
\omega_Y\text{ very ample},
\]
\[
K_Y^2\geq N,\qquad p_g(Y)\geq N,\qquad
c_2(Y)>0,\qquad
\left|\frac{K_Y^2}{c_2(Y)}-1\right|<\varepsilon.
\]

Here \(c_2(Y)\) means the degree of the second Chern class of the tangent bundle; \(p_g(Y)=h^0(Y,\omega_Y)\). Since the surface is smooth, projective, and geometrically integral, \(h^0(Y,\mathcal O_Y)=1\), so coherent irregularity zero gives \(p_g(Y)=\chi(Y,\mathcal O_Y)-1\).

The implication from all surfaces to the restricted class is immediate. The rest concerns the converse.

## 3. Published inputs actually required

The arithmetic input is the following package from Yuan (2021, Theorem 1.1; Lemmas 4.2 and 4.4; Theorems 4.3 and 4.5; §4.2, Steps 1–3). For any initial surface \(X/k\), there is an abelian variety \(A/k(t)\), with semi-abelian reduction over \(S=\mathbf P^1_k\) and ample Hodge bundle, such that \(\operatorname{BSD}(A)\Rightarrow T^1_\ell(X/k)\). If \(A=0\), the conclusion already holds. Otherwise there is a projective flat regular model \(f:P\to S\) of \(A^\vee\) with

\[
R^1f_*\mathcal O_P\simeq\operatorname{Lie}(\mathcal A/S)
=\Omega_{\mathcal A/S}^{\vee}.
\]

Here \(\mathcal A\) is the Néron model. Thus \(H^1(P,\mathcal O_P)=0\). The rank form of BSD is invariant under isogeny and passes to isogeny factors. The same regular-model theorem applies to any semi-abelian-reduction abelian variety that replaces \(A\).

The geometric inputs are:

1. Finite étale covers and the fundamental group; the arithmetic exact sequence and its splitting at a rational point (SGA 1, Exposé IX, Theorem 6.1 and Corollary 6.4).
2. The abelian nature of the geometric fundamental group of an abelian variety, and the description of pointed connected étale covers as isogenies (SGA 1, Exposé XI, §2, especially the discussion preceding Theorem 2.1).
3. Kummer and Artin–Schreier theory (SGA 1, Exposé XI, Proposition 6.4, Corollary 6.6, Propositions 6.7–6.8, and Corollary 6.10).
4. Birational invariance of the fundamental group for proper regular varieties, without a common-resolution hypothesis (SGA 1, Exposé X, Corollary 3.4).
5. Lefschetz for the fundamental group of a smooth ample divisor in a smooth projective variety of dimension at least three (SGA 2, Exposé XII, Corollary 3.5).
6. Finite-field Bertini with positive density (Poonen, 2004, Theorem 1.1).
7. Serre vanishing, eventual very ampleness, Serre duality, the conormal exact sequence, and the surface Noether formula. Exact consulted locators appear in the source log.

The geometry below does not depend on the choice of \(\ell\). The arithmetic comparison is the usual rational divisor Tate/BSD comparison; no integral Tate assertion is being used.

## 4. Fundamental group of the regular abelian model

### Lemma 4.1: a section forces geometric connectedness of covered generic fibers

Let \(F\) be algebraically closed, let \(C/F\) be a smooth projective geometrically simply connected curve, and let \(f:M\to C\) be a proper dominant morphism. Assume that \(M\) is smooth and connected over \(F\), that \(M_\eta\) is smooth and geometrically integral over \(F(C)\), and that \(f\) has a section \(e:C\to M\). Then

\[
\pi_1(M_{\bar\eta})\longrightarrow\pi_1(M)
\]

is surjective.

**Proof.** It is enough to show that every connected finite étale cover \(q:Z\to M\) remains connected after pullback to \(M_{\bar\eta}\). Since \(M\) is smooth and connected, it is integral. The connected finite étale scheme \(Z\) is smooth and connected, hence integral as well. The generic fiber \(Z_\eta\) is integral and is proper smooth over \(F(C)\).

The pullback \(Z\times_M C\to C\) is a nonempty finite étale cover of the simply connected curve \(C\). It is therefore a disjoint union of copies of \(C\). Any component gives an \(F(C)\)-rational point of \(Z_\eta\), lying over the zero-section point of \(M_\eta\).

For a connected proper smooth variety over a field \(L\), the algebra of global functions is a finite separable field extension of \(L\). An \(L\)-rational point gives an \(L\)-algebra map from that field to \(L\), forcing equality. Consequently \(H^0(Z_\eta,\mathcal O)=F(C)\). By proper cohomology base change in degree zero, \(Z_\eta\) is geometrically connected. This proves the covering criterion for the asserted surjection. ∎

**Why this formulation matters.** No statement about reducedness or multiplicities of special fibers occurs in the hypotheses. One must not replace this argument by the smooth-proper homotopy exact sequence for \(M\to C\), since that morphism need not be smooth everywhere.

### Application to Yuan's model

The zero point of \(A^\vee/k(t)\) extends to a section \(e:S\to P\): properness and the valuative criterion extend it at every point of the regular curve \(S\). Since \(k\) is perfect, regularity of \(P\) implies smoothness over \(k\). The generic fiber is geometrically integral, and the section also supplies a \(k\)-rational point. The model is geometrically integral: one can either use its constants and smoothness, or note that base change to \(\bar k\) remains flat over the curve, has no vertical irreducible components, and has geometrically integral generic fiber.

Apply Lemma 4.1 over \(\bar k\), with \(C=\mathbf P^1_{\bar k}\). It gives

\[
\pi_1(A^\vee_{\overline{k(t)}})
\twoheadrightarrow
G:=\pi_1(P_{\bar k}).
\]

The group on the left is abelian (SGA 1, XI, §2), so \(G\) is abelian.

### Lemma 4.2: irregularity zero makes this quotient finite and prime to \(p\)

Let \(M/F\) be smooth projective connected over an algebraically closed field \(F\) of characteristic \(p\), assume \(H^1(M,\mathcal O_M)=0\), and assume \(\pi_1(M)\) is abelian. Then \(\pi_1(M)\) is finite of order prime to \(p\).

**Proof.** The tangent space at the identity of the Picard scheme is \(H^1(M,\mathcal O_M)\). Therefore its identity component is trivial, and

\[
\operatorname{Pic}(M)=\operatorname{NS}(M)
\]

as groups of \(F\)-points. The Néron–Severi theorem makes this group finitely generated; in particular its torsion subgroup \(T\) is finite.

For every positive integer \(n\) prime to \(p\), Kummer theory identifies

\[
\operatorname{Hom}_{\mathrm{cont}}(\pi_1(M),\mathbf Z/n\mathbf Z)
\simeq\operatorname{Pic}(M)[n]
\]

after choosing roots of unity. The identifications need not be canonical for the argument. They show that the prime-to-\(p\) character group is finite, with support only at primes dividing \(T\), and with exponent bounded by the exponent of \(T\).

Artin–Schreier theory gives

\[
H^1_{\mathrm{ét}}(M,\mathbf Z/p\mathbf Z)
\simeq H^1(M,\mathcal O_M)^{F=1}=0.
\]

A nonzero abelian pro-\(p\) group has a nonzero finite abelian \(p\)-group quotient, hence a quotient \(\mathbf Z/p\mathbf Z\). Thus the pro-\(p\) part vanishes. Since finite-order characters separate points of an abelian profinite group, the remaining group is finite. ∎

Applying the lemma to \(P_{\bar k}\) yields a finite abelian group \(G\), with \(p\nmid|G|\). Coherent cohomology commutes with the field extension \(k\subset\bar k\), so the vanishing needed here follows from the vanishing over \(k\).

## 5. Killing the group without enlarging the finite field

Choose \(s_0\in S(k)\), and put \(x=e(s_0)\in P(k)\). The point \(x\) splits the arithmetic fundamental exact sequence:

\[
1\longrightarrow G\longrightarrow\pi_1(P,x)
\longrightarrow G_k\longrightarrow1,
\qquad
\pi_1(P,x)\simeq G\rtimes G_k.
\]

Let \(H\subset\pi_1(P,x)\) be the image of this section \(G_k\to\pi_1(P,x)\). It is a closed subgroup of finite index \(|G|\), hence open. Let

\[
q:Q\longrightarrow P
\]

be the corresponding connected finite étale cover.

The geometric subgroup \(G\) acts transitively on the cosets of \(H\), with trivial stabilizer. Hence \(Q_{\bar k}\) is connected and

\[
\pi_1(Q_{\bar k})=1,\qquad
\deg(q)=|G|,\qquad p\nmid\deg(q).
\]

The coset \(H\) is fixed by the point-section \(G_k\), so \(Q\) has a \(k\)-rational point above \(x\). More precisely, the entire section \(e:S\to P\) lifts to \(Q\): the based image of \(\pi_1(S,s_0)\simeq G_k\) equals \(H\). Thus the generic fiber \(Q_\eta\to A^\vee\) has a \(k(t)\)-rational point above zero.

This cover need **not** be Galois over \(k\), because the action of \(G_k\) on \(G\) need not be trivial. Galoisness over \(k\) is unnecessary. Geometrically it is the universal finite étale cover.

By Lemma 4.1, \(Q_\eta\) is geometrically connected. A geometrically connected pointed finite étale cover of an abelian variety has a unique abelian-variety structure making the covering an isogeny. Over an algebraic closure this is the result in SGA 1, XI, §2; uniqueness makes the structure descend to the original field. One can justify the possible purely inseparable part of that descent by invariance of the finite étale category under universal homeomorphisms: the multiplication and inverse are unique pointed lifts through a finite étale morphism. Write the resulting isogeny as

\[
\phi:B^\vee=Q_\eta\longrightarrow A^\vee,
\qquad\deg\phi=|G|.
\]

In particular \(B^\vee\), and therefore \(B\), is defined over \(K=k(t)\), with no extension of the constant field.

## 6. Rebuilding the model and recovering coherent irregularity zero

Taking a finite étale cover of an irregularity-zero variety does not by itself prove irregularity zero of the cover. The following reconstruction is the essential repair.

Dualizing \(\phi\) gives a prime-to-\(p\) isogeny \(u:A\to B\). Choose an integer \(m>0\), prime to \(p\), annihilating the kernel, and an isogeny \(v:B\to A\) with

\[
v\circ u=[m]_A,\qquad u\circ v=[m]_B.
\]

For example \(m=\deg(u)\) is sufficient. Extend \(u,v\) to morphisms between the Néron models over \(S\). The identities persist by uniqueness in the Néron mapping property. On Lie algebras their composites are multiplication by the unit \(m\in\mathcal O_S^\times\). Thus the Lie maps are inverse up to a unit, and

\[
\Omega_{\mathcal B/S}\simeq\Omega_{\mathcal A/S}.
\]

In particular the Hodge bundle for \(B\) is ample. Semi-abelian reduction is preserved by isogeny, so the regular-model input applies to \(B^\vee\). Obtain a projective flat regular model

\[
f':P'\longrightarrow S,\qquad P'_\eta=B^\vee,
\qquad R^1f'_*\mathcal O_{P'}\simeq\Omega_{\mathcal B/S}^{\vee}.
\]

Since a vector bundle on \(\mathbf P^1_k\) splits into line bundles, ampleness of its dual implies

\[
H^0(S,R^1f'_*\mathcal O_{P'})=0.
\]

Also \(f'_*\mathcal O_{P'}=\mathcal O_S\). The degree-one Leray exact sequence therefore gives

\[
H^1(P',\mathcal O_{P'})=0.
\]

The varieties (P') and \(Q\) are smooth and projective over \(k\) and have the same generic fiber over \(S\), hence are birational. SGA 1, X, Corollary 3.4 applies over \(\bar k\), so

\[
\pi_1(P'_{\bar k})\simeq\pi_1(Q_{\bar k})=1.
\]

No resolution of a rational map in high dimension is required. This is a genuine use of the birational-invariance theorem for proper regular schemes, whose proof uses purity and extension across codimension at least two.

## 7. A simultaneous Bertini lemma with all needed properties

Let \(M/k\) be smooth projective geometrically integral, of dimension \(d\geq3\), with a dominant morphism \(g:M\to S=\mathbf P^1_k\) whose generic fiber is smooth and geometrically integral. Fix a very ample line bundle \(L\) on \(M\). For arbitrarily large integers \(n\), there is a divisor \(D\in|L^n|\), defined over \(k\), such that:

\[
D/k\text{ is smooth and geometrically integral},\qquad
D_\eta/K\text{ is smooth and geometrically integral}.
\]

For all sufficiently large such \(n\), one additionally has

\[
H^1(M,\mathcal O_M)\xrightarrow{\sim}H^1(D,\mathcal O_D),
\]
\[
H^1(M_\eta,\mathcal O_{M_\eta})\hookrightarrow
H^1(D_\eta,\mathcal O_{D_\eta}),
\]
\[
\pi_1(D_{\bar k})\xrightarrow{\sim}\pi_1(M_{\bar k}).
\]

### 7.1 Simultaneous smoothness over the fixed field

Embed \(M\) by \(L\) into projective space over \(k\). By Poonen's Theorem 1.1, the asymptotic proportion of degree-\(n\) polynomials giving a smooth hypersurface section of \(M\) is

\[
\alpha=\zeta_M(d+1)^{-1}>0.
\]

Choose a closed point \(s\in S\) inside the smooth geometrically integral locus of the family. For the smooth \(k\)-scheme \(M_s\), of dimension \(d-1\), the analogous density is

\[
\beta_s=\zeta_{M_s}(d)^{-1}.
\]

As \([k(s):k]\to\infty\), one has \(\beta_s\to1\). This follows, for example, from the Weil bounds and the uniform Betti numbers in a proper smooth family over a sufficiently small open subset of \(S\). Equivalently, writing \(Q=|k(s)|\), a uniform bound \(#M_s(\mathbf F_{Q^r})\leq C Q^{r(d-1)}\) gives

\[
\log\zeta_{M_s}(d)
\leq C\sum_{r\geq1}\frac{Q^{-r}}r\longrightarrow0.
\]

Fix \(s\) with \(\alpha+\beta_s>1\). For all sufficiently large \(n\), the two sets of polynomials have proportions whose sum exceeds one. Their intersection is nonempty by the union bound. Thus the same polynomial gives a smooth \(D\) and a smooth \(D_s\). Openness of smoothness, together with properness, then gives smoothness of the generic fiber \(D_\eta\).

This argument changes the residue field of a **test fiber**, not the field of definition of the chosen hypersurface. All polynomials continue to have coefficients in \(k\).

### 7.2 Connectedness and coherent cohomology

Serre duality and Serre vanishing imply

\[
H^i(M,L^{-n})=0quad(1\leq i<d)
\]

for sufficiently large \(n\). The exact sequence

\[
0\longrightarrow L^{-n}\longrightarrow\mathcal O_M
\longrightarrow\mathcal O_D\longrightarrow0
\]

therefore gives both \(H^0(D,\mathcal O_D)=k\) and the displayed isomorphism on \(H^1\). These assertions remain valid after base change to \(\bar k\). Smoothness plus geometric connectedness gives geometric integrality.

On the smooth projective generic fiber, whose dimension is \(d-1\geq2\), the analogous vanishing of \(H^1(M_\eta,L_\eta^{-n})\) gives the displayed injection on \(H^1\) and connectedness of \(D_\eta\). The latter is geometric after base change. Only **asymptotic** Serre vanishing is used; Kodaira vanishing in positive characteristic is neither needed nor asserted.

The fundamental-group isomorphism is SGA 2, XII, Corollary 3.5: all relevant depth and purity hypotheses hold because \(M\) is smooth, and \(d\geq3\).

### 7.3 Minor technical conditions

The morphism \(D\to S\) is dominant once its generic fiber is nonempty. That fiber is a positive-dimensional ample divisor in \(M_\eta\), so it is nonempty. Because \(D\) is integral and \(S\) is regular of dimension one, dominance implies flatness. After shrinking the good locus in \(S\), the smooth generic fiber yields a proper smooth family with geometrically integral fibers. This permits iteration of the same construction.

## 8. Reduction to a fixed threefold, and retention of the arithmetic information

Let \(g=\dim A=\dim B\geq1\). If \(\dim P'=g+1\geq3\), begin with \(M=P'\). If \(g=1\), begin instead with

\[
M=P'\times_k\mathbf P^1_k.
\]

The second projection factor does not change \(H^1(\mathcal O)\) or geometric \(\pi_1\); its generic fiber contributes no \(H^1(\mathcal O)\). Hence in both cases \(M\) is smooth projective geometrically integral of dimension at least three, with

\[
H^1(M,\mathcal O_M)=0,\qquad\pi_1(M_{\bar k})=1,
\]

and the generic fiber has a natural pullback map from \(B^\vee\) inducing the initial identification of \(H^1\).

If necessary, apply the simultaneous Bertini lemma repeatedly until reaching a fixed smooth projective geometrically integral threefold \(V/k\). The resulting morphism \(V\to S\) has smooth geometrically integral generic fiber, and

\[
H^1(V,\mathcal O_V)=0,\qquad\pi_1(V_{\bar k})=1,
\]
\[
H^1(B^\vee,\mathcal O_{B^\vee})
\hookrightarrow H^1(V_\eta,\mathcal O_{V_\eta}).
\]

Choose a very ample divisor \(H\) on \(V\). Apply the lemma one more time to obtain surfaces

\[
Y_n\in|nH|
\]

for arbitrarily large \(n\). They are smooth projective geometrically integral over \(k\), geometrically simply connected, and have \(H^1(Y_n,\mathcal O_{Y_n})=0\). Their generic fibers \(C_n=(Y_n)_\eta\) are smooth projective geometrically integral curves over \(K=k(t)\).

The composite pullback to the generic curve gives a homomorphism of abelian varieties

\[
B=\operatorname{Pic}^0(B^\vee)
\longrightarrow J_n:=\operatorname{Pic}^0(C_n).
\]

Its tangent map at zero is the composite of the injective \(H^1(\mathcal O)\) maps constructed above. The kernel consequently has zero-dimensional tangent space, hence is finite. The image is an abelian subvariety, so Poincaré complete reducibility over \(K\) makes \(B\) an isogeny factor of \(J_n\).

Thus the precise arithmetic implication is

\[
T^1_\ell(Y_n/k)
\Longrightarrow\operatorname{BSD}(J_n)
\Longrightarrow\operatorname{BSD}(B)
\Longrightarrow\operatorname{BSD}(A)
\Longrightarrow T^1_\ell(X/k).
\]

The first implication is the Artin–Tate comparison for the flat surface fibration \(Y_n\to S\). The middle implications use the isogeny factor and the isogeny \(A\to B\). All statements are over \(k\) or \(k(t)\), as appropriate. No dominance map \(Y_n\to X\) is claimed or needed.

## 9. Canonical positivity and exact numerical formulas

Set

\[
d=H^3>0,\qquad a=K_V\cdot H^2,\qquad
b=K_V^2\cdot H,\qquad c=c_2(V)\cdot H.
\]

For a smooth \(Y_n\in|nH|\), adjunction gives

\[
K_{Y_n}=(K_V+nH)|_{Y_n},
\]

and hence

\[
K_{Y_n}^2=d n^3+2a n^2+b n. \tag{9.1}
\]

The tangent/normal exact sequence yields

\[
c(T_{Y_n})=\frac{c(T_V)|_{Y_n}}{1+nH|_{Y_n}}.
\]

Since \(c_1(T_V)=-K_V\), its degree-two part is

\[
c_2(Y_n)=\bigl(c_2(V)+nK_VH+n^2H^2\bigr)\cdot nH
=d n^3+a n^2+c n. \tag{9.2}
\]

In particular,

\[
\frac{K_{Y_n}^2}{c_2(Y_n)}-1
=\frac{a n^2+(b-c)n}{d n^3+a n^2+c n}
\longrightarrow0. \tag{9.3}
\]

Both \(K_{Y_n}^2\) and \(c_2(Y_n)\) are positive for sufficiently large \(n\), because their leading coefficient is the positive integer \(d\).

The algebraic Noether formula, valid in arbitrary characteristic, gives

\[
\chi(Y_n,\mathcal O_{Y_n})
=\frac{K_{Y_n}^2+c_2(Y_n)}{12}.
\]

Thus the coherent-cohomology vanishing already established implies

\[
p_g(Y_n)
=\frac{2d n^3+3a n^2+(b+c)n}{12}-1
\longrightarrow+\infty. \tag{9.4}
\]

Finally, \(\omega_V\otimes\mathcal O_V(nH)\) is very ample for sufficiently large \(n\) (EGA II, Corollary 4.5.11). Its restriction is \(\omega_{Y_n}\), so the latter is very ample too.

Because admissible \(n\) are unbounded, take one exceeding all the finitely many thresholds for smoothness/cohomology, very ampleness, \(K^2\geq N\), \(p_g\geq N\), positivity of \(c_2\), and (9.3) being smaller than \(\varepsilon\) in absolute value. This supplies a surface in the stipulated test class whose Tate conjecture implies that of the initial \(X\). The nontrivial implication, and therefore the equivalence, follows.

No characteristic-zero inequality or topological comparison is used in this numerical argument. In particular, it includes characteristic two.

## 10. Field-preservation ledger

| Step | Field used for the construction | Reason no constant extension is introduced |
|---|---|---|
| Arithmetic input | \(k\), \(K=k(t)\) | The fixed-field form of the input is used. |
| Regular model and zero section | \(k\), \(S=\mathbf P^1_k\) | Properness extends a \(K\)-point over the original curve. |
| Fundamental-group calculation | Geometric base change only for proof | It establishes a property of the original model. |
| Universal geometric cover | \(k\) | The \(k\)-rational point splits the arithmetic exact sequence. |
| Generic isogeny | \(K\) | The lifted zero section supplies a \(K\)-point; the pointed structure descends. |
| Replacement regular model | \(k\), \(S\) | The input applies to the isogenous abelian variety over \(K\). |
| Bertini sections | \(k\) | Polynomials are chosen from the \(k\)-vector spaces of sections. |
| High-degree closed fiber | \(k(s)\), only as a testing device | A residue-field choice does not change the coefficients of the divisor. |

The rational point used in the cover-descent argument is supplied by the auxiliary abelian model; it is not assumed to exist on the original surface \(X\).

## 11. Consequence over finitely generated fields of fixed characteristic

Fix \(p>0\) and \(\ell\ne p\), and keep \(N,\varepsilon\) fixed. Suppose the restricted surface assertion holds over **every finite field of characteristic \(p\)**. Applying the theorem separately over each such finite field gives divisor Tate for all smooth projective geometrically integral surfaces over every finite field of that characteristic.

This is sufficient for the surface hypothesis in Ambrosi's Corollary 1.2.3. Indeed one can treat connected components after finite extensions, and the hypothesis already covers all finite extensions. That corollary yields the rational \(\ell\)-adic Tate conjecture for divisors on every smooth proper variety over every field finitely generated over \(\mathbf F_p\). Its proof incorporates the de Jong–Morrow reduction from finite-field varieties to surfaces; Morrow's precise surface-reduction statement is Theorem 4.3 of the consulted version.

The converse follows immediately because finite fields and the designated surfaces are special cases. Thus the all-finitely-generated-fields assertion is equivalent to the restricted surface assertion with the all-finite-fields quantifier.

**Convention check.** Ambrosi's \(T(Z,i,\ell)\) uses classes invariant under an open subgroup of the absolute Galois group. His \(T(\mathbf F_p,i,\ell)\) further quantifies over finite extensions of \(\mathbf F_p\). The all-finite-fields hypothesis supplies exactly those assertions. Passage to the formulation using cycles over the field and the full Galois invariant space is harmless with rational coefficients: descend a representing cycle to a finite extension and apply its norm/trace, dividing by the extension degree.

**Scope not obtained merely by quoting these references.** Tests only over one fixed finite field do not directly meet Ambrosi's stated hypothesis. Likewise, Morrow's fixed-field theorem quantifies over connected surfaces, not just geometrically integral surfaces, so its notation must not silently erase the finite-extension issue. The parent has confirmed that the target corollary does include the all-finite-fields quantifier; with that scope, this concern is resolved.

## 12. Approaches rejected or not validated

1. **Trying to dominate every original surface by a simply connected surface.** For a dominant generically finite morphism between proper normal varieties, the fundamental-group image has finite index. A simply connected source would therefore force the target group to be finite. This cannot serve as an unrestricted general mechanism. The proof above transfers a BSD factor instead.
2. **Using purely inseparable covers to kill geometric \(\pi_1\).** Universal homeomorphisms preserve the finite étale category, so this cannot remove the group in question.
3. **Inferring simple connectedness from \(H^1(\mathcal O)=0\) alone.** The cohomology controls abelian characters, not an arbitrary nonabelian profinite group. The abelianness supplied by the abelian generic fiber is indispensable.
4. **Assuming the universal cover automatically has \(H^1(\mathcal O)=0\).** There is no general such implication for finite étale covers. The second regular model and unchanged Hodge bundle are required.
5. **Applying the smooth-proper homotopy exact sequence to a generically smooth model.** Its hypotheses have not thereby been checked. Lemma 4.1 supplies the needed surjectivity directly and allows arbitrary bad fibers.
6. **Intersecting two positive-density sets without an overlap argument.** Positive densities separately do not ensure common elements. The closed fiber is chosen so that the densities sum to more than one.
7. **Invoking Kodaira vanishing in characteristic \(p\).** It is unnecessary. All needed vanishings are asymptotic consequences of Serre vanishing and Serre duality.
8. **Taking all defining hypersurfaces to the same growing degree.** The ratio for a higher-codimension complete intersection need not have leading coefficient one. Keeping a threefold fixed and varying only its final divisor makes the desired limit transparent.
9. **Hilbert-square route.** Not audited. The search snippets mentioned it, but no argument or source for it has been inspected. In characteristic two, any use of exactness of finite-group invariants for an involution would need particular scrutiny; no conclusion about that route is drawn here.

## 13. Precise limits of this record

- The proof supplied here is complete at the level of its explicitly stated standard external inputs.
- The difficult new reduction steps—abelian finite fundamental group, descent over \(k\), prime-to-\(p\) Hodge preservation, reconstruction, simultaneous section choice, and Chern-number asymptotics—have each been reasoned through in detail.
- Yuan's Theorem 4.5 is used as a published theorem; its full derivation from Mumford–Faltings–Chai–Künnemann is not independently audited here. A search result for Künnemann's later correction was seen, but the inspected result distinguished the regular-model theorem from an after-extension semistable-model assertion. I did not use that search snippet to replace or modify Yuan's statement.
- Serre duality, the Picard-scheme tangent description, Néron–Severi finiteness, Poincaré complete reducibility, and the Artin–Tate comparison are accepted established theorems, not re-proved from foundations.
- No assertion is made that the target manuscript's wording implements all these arguments correctly. That requires comparison with the manuscript by the parent audit.
- There is no verified counterexample to the theorem in this record.

## 14. Bibliography and source log

### Bibliographic entries

Ambrosi, E. (2021). *A note on the behaviour of the Tate conjecture under finitely generated field extensions* (arXiv:1810.06480v3). arXiv. https://arxiv.org/abs/1810.06480 . Exact inspected PDF: https://arxiv.org/pdf/1810.06480 . The consulted file is dated 10 May 2021; this entry identifies the accessed version rather than asserting unverified final-publication pagination.

Grothendieck, A. (with Dieudonné, J.). (1961). *Éléments de géométrie algébrique II: Étude globale élémentaire de quelques classes de morphismes*. Publications Mathématiques de l'IHÉS, 8. Consulted supplied English source, Corollary 4.5.11.

Grothendieck, A. (with Dieudonné, J.). (1961). *Éléments de géométrie algébrique III, première partie: Étude cohomologique des faisceaux cohérents*. Publications Mathématiques de l'IHÉS, 11. Consulted supplied English source, Theorem 2.2.1.

Grothendieck, A. (Ed.). (2003). *Revêtements étales et groupe fondamental (SGA 1)* (Documents Mathématiques, 3; corrected edition). Société Mathématique de France. Consulted supplied English source at the locators listed below. Original seminar 1960–1961; first published as Lecture Notes in Mathematics, 224 (1971).

Grothendieck, A. (with Raynaud, M.). (1968). *Cohomologie locale des faisceaux cohérents et théorèmes de Lefschetz locaux et globaux (SGA 2)*. North-Holland. Consulted supplied English source, Exposé XII, Corollary 3.5.

Morrow, M. (2019). A variational Tate conjecture in crystalline cohomology. *Journal of the European Mathematical Society, 21*(11), 3467–3511. https://doi.org/10.4171/JEMS/907 . Publication metadata checked at https://ems.press/journals/jems/articles/16358 . Exact theorem text consulted in the author PDF: https://www.imo.universite-paris-saclay.fr/~matthew.morrow/Morrow,%20M.,%20Variational%20Tate.pdf . Also opened arXiv:1408.6783v2; both consulted versions label the surface-reduction theorem 4.3. Final published pagination of that theorem was not independently verified.

Piene, R. (1979). A proof of Noether's formula for the arithmetic genus of an algebraic surface. *Compositio Mathematica, 38*(1), 113–119. https://www.numdam.org/item/CM_1979__38_1_113_0/ . Exact PDF opened: https://www.numdam.org/item/CM_1979__38_1_113_0.pdf . Relevant locator: §1, equation (1), p. 113; the scanned page was also requested as an image because the formula itself is omitted from extracted text.

Poonen, B. (2004). Bertini theorems over finite fields. *Annals of Mathematics, 160*(3), 1099–1127. https://doi.org/10.4007/annals.2004.160.1099 . Exact opened PDF: https://annals.math.princeton.edu/wp-content/uploads/annals-v160-n3-p06.pdf . Relevant locator: Theorem 1.1 and the definition of density, p. 1100.

The Stacks Project Authors. (2026). *The Stacks Project*, Section 48.27, “Duality for proper schemes over fields,” tag 0FVU. https://stacks.math.columbia.edu/tag/0FVU . Relevant locators: Lemma 48.27.1(5), (7); Lemma 48.27.5; Remark 48.27.6. Accessed 6 December 2026.

Yuan, X. (2021). Positivity of Hodge bundles of abelian varieties over some function fields. *Compositio Mathematica, 157*(9), 1964–2000. https://doi.org/10.1112/S0010437X21007430 . Exact author PDF opened: https://faculty.bicmr.pku.edu.cn/~yxy/preprints/positivity_hodge_bundle.pdf . The author page labels linked files as potentially slightly different from published versions. The initial arXiv PDF https://arxiv.org/pdf/1808.03960 was also read, but the later author PDF was checked for the operative theorem statements.

### Exact source-use ledger

| Source | Locator opened/read | Use and status |
|---|---|---|
| Yuan, author PDF, 38 PDF pages | Theorem 1.1, numbered p. 2 | Hodge-positivity input; statement checked. |
| Yuan, author PDF | Theorem 1.6, numbered p. 5 | Fixed-finite-field formulation; statement checked. |
| Yuan, author PDF | Lemma 4.2, Theorem 4.3, Lemma 4.4, numbered p. 33 | BSD isogeny/product properties and Artin–Tate/birational surface comparison; statements checked. |
| Yuan, author PDF | Theorem 4.5, numbered pp. 33–34 | Regular model with \(R^1\mathcal O=\operatorname{Lie}\); statement and proof paragraph checked, underlying degeneration theory not re-proved. |
| Yuan, author PDF | §4.2, Steps 1–4, numbered pp. 34–36 | Arithmetic starting package and simultaneous finite-field section construction; exact passages checked. |
| SGA 1, supplied English source | IX, Theorem 6.1 and Corollary 6.4 | Arithmetic exact sequence and rational-point splitting; text checked. |
| SGA 1, supplied English source | XI, §2, discussion before Theorem 2.1 | Abelian geometric fundamental group and pointed covering isogenies; text checked. |
| SGA 1, supplied English source | XI, Proposition 6.4, Corollary 6.6, Propositions 6.7–6.8, Corollary 6.10 | Kummer/Artin–Schreier finiteness argument; text checked. |
| SGA 1, supplied English source | X, Corollaries 3.3–3.4 | Purity and birational invariance; text checked. |
| SGA 2, supplied English source | XII, Corollary 3.5 | Fundamental-group isomorphism for the ample sections; hypotheses checked in the smooth dimension-at-least-three case. |
| EGA II, supplied English source | Corollary 4.5.11 | Eventual very ampleness of a fixed line bundle tensored with a high ample power; text checked. |
| EGA III.1, supplied English source | Theorem 2.2.1(ii)–(iii) | Asymptotic vanishing and generation; text checked. |
| Poonen, journal PDF | Theorem 1.1, p. 1100 | Positive densities for total space and closed fiber; statement and density definition checked. |
| Stacks | Tag 0FVU, §48.27 | Serre duality in the required arbitrary-characteristic smooth proper setting; formulas checked. |
| Piene | §1, equation (1), p. 113 | Noether formula over an algebraically closed field of arbitrary characteristic; statement's hypotheses checked; equation is in the scanned page. |
| Ambrosi, arXiv v3/author PDF | §1.1, Theorem 1.2.1, Corollaries 1.2.2–1.2.3, pp. 1–2 | Open-subgroup convention and all-finite-fields quantifier; exact statements checked. |
| Morrow, author PDF | Proposition 4.1 and Theorem 4.3; especially numbered p. 27 | Divisor-theory convention and reduction to surfaces; exact theorem statement checked. |

### Local files and SHA-256 checksums

Only the following supplied-source files were read; no target-manuscript source was opened.

| Local source | SHA-256 |
|---|---|
| `AUDIT_WAITING_PAPERS_20261206/latex_sources/SGA1_EN/01_SGA1_EN_COMPLETE_PUBLISHED_SCOPE_READER.tex` | `e8db4d89cde7bf94bdcf30acc0297de1458c510843bcb29c18af643028972e9d` |
| `AUDIT_WAITING_PAPERS_20261206/latex_sources/SGA2_EN/02_SGA2_EN_COMPLETE_READER.tex` | `dd4c7483c1ed9cfbde1a614452cbbf6473fc09e9b530b22eaad1d1a01fb0a774` |
| `AUDIT_WAITING_PAPERS_20261206/latex_sources/EGA_EN/tex/ega2/ega2-4.tex` | `dd8cb330cb6ac66d868d3b36a93c0a557dd5161a50c24a2f2e1641de002957e1` |
| `AUDIT_WAITING_PAPERS_20261206/latex_sources/EGA_EN/tex/ega3/ega3-2.tex` | `2055dd64ec550edc4ed0f6b252660199d3060d6a57b2c6889757553861dce5ff` |

All paths in this table are relative to `/workspace/scratch/26bba572f9b0/`.

### Searches not used as proof sources

- Target-paper search-result snippets, as disclosed at the start; no target page or PDF opened.
- MathOverflow search hits about birational invariance and projective-space simple connectedness; replaced by reading the supplied SGA statements.
- Künnemann correction search snippets; not used as an operative theorem.
- Milne's *Abelian Varieties* notes were opened for a possible supplementary isogeny-cover reference, but the proof ultimately uses the checked SGA statement instead.
- A direct DOI lookup for Ambrosi's journal article failed; the exact arXiv v3 and author PDF were opened successfully. No journal-page locator is asserted from that failed lookup.

## 15. What the parent can compare against the manuscript

The following are independently reconstructed features to compare, rather than assertions that the manuscript contains or omits them:

1. The proof of generic-fiber fundamental-group surjectivity through connected covers, trivial pullback along the zero section, and constants of a proper smooth generic fiber.
2. The arithmetic subgroup \(G_k\subset G\rtimes G_k\) producing a cover over \(k\), with no unjustified requirement that the cover be Galois over \(k\).
3. The lifted section ensuring that the generic cover is an abelian variety over \(k(t)\), rather than merely a torsor or an object over a larger constant field.
4. Recovery of \(H^1(\mathcal O)=0\) by the unchanged Hodge vector bundle and a new model, not by an unsupported cover-invariance claim.
5. Use of birational invariance for proper regular varieties, which avoids high-dimensional resolution.
6. A fixed threefold followed by one varying divisor, giving the explicit formulas (9.1)–(9.4) and the ratio limit one.
7. The all-finite-fields quantifier in the finitely-generated-field consequence.

