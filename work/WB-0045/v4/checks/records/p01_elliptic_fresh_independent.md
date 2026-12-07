# Paper 01 — elliptic classification: independent reconstruction

## Status and audit boundary

**Mathematical result: complete independent proof reconstruction of the supplied statement. No counterexample was found and no mathematical step is left as an unproved gate.**

**Persistence status at logical freeze:** the workspace filesystem is offline. The complete text is retained in tool state and transmitted to the parent in numbered messages. The requested saved file, its on-disk SHA256 receipt, and read-only filesystem freeze remain pending until the workspace reconnects. A logical freeze of this exact text is recorded separately; this does not assert that a file has already been saved.

- Agent: /root/p01_elliptic_fresh.
- Model identity supplied by the parent: GPT-6 Astra, ChatGPT Pro mode. The runtime does not expose a reasoning-effort setting; none is invented here.
- Sole manuscript input: /workspace/scratch/26bba572f9b0/tmp/p01_elliptic_classification_statement_only.tex.
- SHA256 of that input, checked while the workspace was available: e690971758ea9ed79cd45567eabce135ce4e459d7d063b6f26bcd90674139a28.
- No other manuscript, draft, audit proof, or other agent's reconstruction was opened before this logical freeze. No manuscript file was edited.
- The initial independent attempt proved the constant-\(j\) case and the Frobenius/low-Ulm reductions but explicitly left two height-zero assertions open. Continued independent work closed both assertions by the ramification, Witt-symbol, corestriction, and dilation arguments below. The earlier unclosed stage is not being relabelled as having been complete at the time.
- The parent supplied a public literature lead to Zou, which was inspected but not used. Later parent feedback checked this agent's new arguments and public source locators, with no manuscript proof material. A separate reader received only the residual lemma statement; that reader's proof was withheld from this agent, and only its status notice was received before freeze.
- A draft record and finite controls had been written locally before the outage. That draft still has the earlier incomplete status and is not the final frozen deliverable. This complete reconstruction supersedes it only when the exact text below is saved and its receipt produced.

## 1. Statement and notation

Let \(U\) be a smooth integral affine scheme of finite type over a finite field of characteristic \(p\). Let \(E/U\) be an elliptic scheme and \(K=k(U)\). For \(r\ge1\), put
\[
X_r=U\times\mathbb A^r,\qquad
M_r(U,E)=\ker\left(H^1(X_r,E)\xrightarrow{0^*}H^1(U,E)\right).
\]
Cohomology of \(E\) may be taken in the étale or fppf topology. For finite flat coefficient groups we use fppf cohomology. Write \(N_rH^i(G)\) for the corresponding zero-section kernel.

The assertion is:
\[
M_r(U,E)\cong
\begin{cases}
(\mathbb Q_p/\mathbb Z_p)^{(\aleph_0)},&j(E)\text{ constant},\\[4pt]
\displaystyle\bigoplus_{h\ge\max(1,s)}
(\mathbb Z/p^h)^{(\aleph_0)},
&j(E)\text{ nonconstant and }E\text{ ordinary everywhere},\\[6pt]
\displaystyle\bigoplus_{h\ge1}
(\mathbb Z/p^h)^{(\aleph_0)},
&j(E)\text{ nonconstant and }E\text{ has a supersingular fibre},
\end{cases}
\]
where \(s=\max\{a\ge0:j(E)\in K^{p^a}\}\) in the nonconstant case. In particular the group is countable and \(p\)-primary, and its quotient by its maximal divisible subgroup is bounded precisely in the constant-\(j\) case, where that quotient is zero.

All direct sums here are abstract group decompositions. For a \(p\)-group \(G\), our finite Ulm convention is
\[
u_n(G)=\dim_{\mathbb F_p}\frac{(p^nG)[p]}{(p^{n+1}G)[p]}.
\]
Thus \(u_{h-1}\), not \(u_h\), counts the cyclic factors of order \(p^h\).

We first work with one coordinate unless stated otherwise. The zero section splits pullback, so normalization is the image of the idempotent \(1-\pi^*0^*\). Applied to a compatible cohomology long exact sequence, it is exact: the entire sequence decomposes into its constant and normalized summands.

## 2. Preliminary geometric and cohomological facts

### 2.1 Sections and normalized Kummer cohomology

For every elliptic scheme \(A/U\),
\[
A(X_r)=A(U). \tag{2.1}
\]
Over the generic field, a morphism \(\mathbb A^1\to A_K\) extends to \(\mathbb P^1\) by properness. It is constant because a genus-one curve admits no nonconstant morphism from \(\mathbb P^1\); the inseparable case is reduced by the Frobenius factorization to the separable genus formula. Varying the affine coordinates one at a time proves generic constancy for \(r\) variables. The zero-section value provides the constant extension, and separatedness gives equality on \(X_r\).

The Kummer exact sequence for every integer \(n>0\), followed by normalization and (2.1), consequently gives
\[
M_r(U,A)[n]\simeq N_rH^1(A[n]). \tag{2.2}
\]
There is no surviving normalized group of sections modulo \(n\).

We use two generic-injectivity facts with different hypotheses. First, if \(Y\) is normal integral and \(G/Y\) finite locally free, then a \(G\)-torsor trivial at the generic point is trivial on \(Y\). A generic section is an algebra map from a finite algebra to \(k(Y)\); its values are integral over the local normal rings and therefore lie in those rings. The resulting section extends uniquely.

Second, for an elliptic scheme over a noetherian regular integral base, generic restriction on \(H^1\) is injective. The exact all-dimensional statement is Stacks, Remark 110.74.2, Tag 0H8E. The elliptic Picard proof is spelled out in C0 below. Only this regular-base assertion is used for elliptic torsors.

An elliptic torsor over a field has a point over a finite separable extension because it is smooth. The contracted product of the conjugate points, or restriction/corestriction, kills its class by the extension degree. Applying regular-base generic injectivity to \(X_r\) proves that \(M_r\) is torsion. This field argument is also written out in Stacks, Lemma 110.74.3.

The group is countable. The finite-field algebra \(R=\Gamma(U,\mathcal O_U)\) is countable, and a torsor of finite presentation admits finite presentation and finite descent data over countable algebras. There are only countably many such data. Alternatively, once torsion is known, (2.2) reduces this to finite flat torsors of finite presentation.

### 2.2 The prime-to-\(p\) part vanishes

Let \(n\) be prime to \(p\). Over \(k=K^{\mathrm{sep}}\), the finite étale group \(A[n]\) is constant. The geometric affine line has no nontrivial abelian cover of order prime to \(p\): compactifying a connected cyclic such cover would produce a tame cover of \(\mathbb P^1\) branched only at infinity, which contradicts Riemann–Hurwitz. Purely inseparable extension from \(k\) to its algebraic closure does not change the étale site. Thus \(H^1(k[t],A[n])=0\).

Hochschild–Serre over \(K\), together with constant sections of \(A[n]\), then shows \(N H^1(K[t],A[n])=0\). A normalized torsor on \(U[t]\) is consequently trivial generically, and the finite-flat normality argument extends its section. By (2.2), \(M_1(U,A)[n]=0\). Iteration in the coordinates proves the same for \(r>1\). Hence \(M_r(U,A)\) is \(p\)-primary.

This elementary argument avoids relying on an unchecked all-degree formulation of an affine-space invariance theorem.

### 2.3 Several affine coordinates

Successive evaluation at the last coordinate gives a split decomposition
\[
M_r(U,E)\simeq
\bigoplus_{i=0}^{r-1}M_1(U\times\mathbb A^i,E). \tag{2.3}
\]
Every intermediate base remains smooth integral affine over the same finite field. The geometric fibre types are unchanged. The Frobenius height of \(j\) is unchanged because \(K\) is relatively algebraically closed in \(K(t_1,\ldots,t_i)\): a \(p^a\)th root there of an element of \(K\) is algebraic over \(K\), hence lies in \(K\). Thus the one-coordinate classification implies the stated classification for each finite \(r>0\), since a finite positive sum of countably infinite multiplicities is still countably infinite.

## 3. The rank-\(p\) additive resolution

We use Tate–Oort's classification of group schemes of prime order in characteristic \(p\). If a finite locally free group \(H\) of order \(p\) has Cartier dual with zero Frobenius, there are a line bundle \(L\) and a homomorphism
\[
a:L\longrightarrow L^{\otimes p}
\]
such that
\[
0\longrightarrow H\longrightarrow\mathbb V(L)
 \xrightarrow{F-a}\mathbb V(L^{\otimes p})
 \longrightarrow0. \tag{3.1}
\]
The right map is finite faithfully flat: locally its equation is the monic additive polynomial \(x^p-a x\). Tate and Oort, Theorem 2 and the characteristic-\(p\) remarks on printed pp. 14–15, give this description, including \(p=2\). The dual-Frobenius condition sets the other Tate–Oort parameter to zero.

Because vector bundles have no positive fppf cohomology on an affine scheme,
\[
H^i(U,H)=H^i(X_r,H)=0\quad(i\ge2). \tag{3.2}
\]
Let \(I_r=(t_1,\ldots,t_r)R[\mathbf t]\). Then
\[
N_rH^1(H)=
\frac{\Gamma(U,L^{\otimes p})I_r}
 {(F-a)(\Gamma(U,L)I_r)}. \tag{3.3}
\]
It is an \(\mathbb F_p\)-vector space of dimension \(\aleph_0\). To see the lower bound, choose a nonzero global section \(b\) of the target line bundle. The classes \(b t_1^m\) with \(m>0\) prime to \(p\) are independent. In a nonzero \(F-a\) image of a polynomial with zero constant term, the leading total degree is divisible by \(p\); the leading coefficient cannot vanish because \(R\) is a domain. A nonzero combination of the chosen monomials has leading degree prime to \(p\). Countability supplies the upper bound.

For an elliptic scheme \(A/U\), put \(H_A=\ker(V_A:A^{(p)}\to A)\). Its Cartier dual is \(\ker F\), on which Frobenius is zero. Applying (3.1)–(3.2) to \(H_A\), and using normalization and (2.1), gives an exact sequence of full groups
\[
0\longrightarrow C_r(A)\longrightarrow
 M_r(U,A^{(p)})\xrightarrow{V_A}M_r(U,A)\longrightarrow0,
\qquad C_r(A)=N_rH^1(H_A)\cong(\mathbb Z/p)^{(\aleph_0)}. \tag{3.4}
\]

If \(A\) is generically ordinary, then
\[
F_A:M_r(U,A)\hookrightarrow M_r(U,A^{(p)}) \tag{3.5}
\]
is injective, even if some fibres are supersingular. Indeed, \(A[F]\) is generically a multiplicative-type group, split as \(\mu_p\) after a finite separable extension. Its normalized \(H^1\) over that polynomial field ring is zero by units and Picard invariance. Descent preserves this zero result: a torsor under this connected group has at most one trivialization over a reduced ring, since its group of sections is trivial. The finite-flat normality argument then gives \(N_rH^1(A[F])=0\) over \(U\). The same proof applies to \(A[F^n]\) for any \(n\).

## 4. Frobenius antecedents over all of \(U\)

### 4.1 The ordinary field criterion

For an ordinary elliptic curve over a field of characteristic \(p\), the following are equivalent:
\[
j\in K^p,\qquad
E\simeq B^{(p)}\text{ for an elliptic }B/K,\qquad
0\to E[F]\to E[p]\to E^{(p)}[V]\to0
\text{ splits}. \tag{4.1}
\]
The exact primary reference is Liedtke and Schröer, Proposition 3.3, printed p. 13. Their Theorem 3.4, printed p. 14, describes the corresponding nontrivial extension parameter after the two rank-\(p\) pieces have been split. These results have no exclusion of characteristics two or three.

### 4.2 Extending a generic antecedent

A generic Frobenius antecedent extends globally over our normal base. Here is a moduli proof that does not assume the base is a curve.

The stack \(\mathcal M_{1,1,\mathbb F_p}\) is a smooth Deligne–Mumford stack of finite type, in every characteristic. The usual discriminant-open Weierstrass atlas is smooth and surjective (Stacks, Lemma 105.6.1, Tag 072T); the tangent space to an automorphism fixing the origin is \(H^0(E,T_E(-0))=0\), which gives the unramified diagonal, including \(p=2,3\).

Absolute Frobenius
\[
F_{\mathcal M}:\mathcal M_{1,1,\mathbb F_p}\to
\mathcal M_{1,1,\mathbb F_p}
\]
is representable and finite. To check this, choose a finite-type étale scheme atlas \(Y\to\mathcal M\). The Frobenius square for this atlas is cartesian because relative Frobenius for an étale morphism is an isomorphism (Stacks, Lemma 41.14.3, Tag 0EBS). The base-changed map is \(F_Y\), finite for a finite-type \(\mathbb F_p\)-scheme. Representability and finiteness descend along the atlas.

Pull back \(F_{\mathcal M}\) along the classifying map of \(E/U\). This is a finite algebraic space over \(U\), hence a finite scheme. A generic antecedent and its Frobenius isomorphism give a rational section of that finite morphism. Normality extends the section by the integral-element argument. The resulting section supplies an elliptic antecedent over all of \(U\).

If \(j(E)\) is nonconstant, its Frobenius height
\[
s=\max\{a:j(E)\in K^{p^a}\}
\]
is finite. On a normal projective model of \(K\), a nonconstant rational function has a nonzero divisorial valuation; \(p^a\) must divide this fixed nonzero valuation whenever \(j\in K^{p^a}\). Repeated application of (4.1) and global extension gives
\[
E\simeq A_s=A_0^{(p^s)},\qquad j(A_0)\notin K^p. \tag{4.2}
\]
The ordinary or supersingular condition at a geometric point is preserved by these Frobenius twists.

If \(j\) is constant and ordinary, it belongs to a finite constant field inside \(K\), so it has \(p^n\)th roots in \(K\) for every \(n\). The same argument supplies global antecedents of every depth.

## 5. The constant-\(j\) case as a full-group assertion

Suppose first that the constant \(j\) is ordinary. For each \(n\), choose a global depth-\(n\) antecedent \(B_n\), so \(E\simeq B_n^{(p^n)}\). Then
\[
D_n=\ker(V^n:B_n^{(p^n)}\to B_n)
\]
is an étale subgroup of \(E[p^n]\). It is complementary to the multiplicative connected subgroup \(C_n=E[F^n]\): this is a product decomposition on every geometric fibre and therefore globally. The étale complement is unique, since after an étale splitting there are no nonzero maps from the constant étale cyclic group to a multiplicative connected group over the reduced base. Thus the \(D_n\) are compatible under multiplication by \(p\).

By the multiplicative argument used for (3.5), \(N_rH^1(C_n)=0\). Consequently
\[
M_r(U,E)[p^n]\simeq N_rH^1(D_n).
\]
The sequence \(0\to D_1\to D_{n+1}\xrightarrow{p}D_n\to0\) and \(H^2(X_r,D_1)=0\) imply that multiplication by \(p\) from \(M_r[p^{n+1}]\) to \(M_r[p^n]\) is surjective. Here \(D_1\), a form of \(\mathbb Z/p\), has the additive resolution (3.1). Thus \(M_r\) is divisible, and (3.3) shows that its \(p\)-torsion has dimension \(\aleph_0\).

If the constant \(j\) is supersingular, every fibre is supersingular. The two order-\(p\) kernels \(\ker F\) and \(\ker V\) are forms of \(\alpha_p\) on line bundles: both Tate–Oort parameters vanish fibrewise, hence vanish on the reduced base. Each therefore has zero \(H^2\) on \(U\) and \(X_r\). The normalized \(F\) and \(V\) maps on \(H^1\) are surjective, so their product \(p\) is surjective. In addition, \(N_rH^1(\ker F)\) injects into \(M_r[p]\), giving infinite \(p\)-rank by (3.3).

In either case, classification of divisible primary groups gives
\[
M_r(U,E)\simeq(\mathbb Q_p/\mathbb Z_p)^{(\aleph_0)}. \tag{5.1}
\]
The direct-sum classification of divisible primary groups is stated, for example, in the primary source Kulikov (1941), §1, assertion III, printed p. 166. Its multiplicity is the dimension of the \(p\)-torsion. Thus this argument determines the entire group and its divisible quotient, not just its order-\(p\) subgroup.

## 6. Full-group Frobenius recursion in the nonconstant case

Take the sequence \(A_i=A_0^{(p^i)}\) from (4.2), and abbreviate \(M_i=M_r(U,A_i)\) and \(C_i=N_rH^1(\ker V_i)\). By (3.4)–(3.5), \(V_i\) is surjective and \(F_i\) is injective. Since \(F_iV_i=p\) on \(M_{i+1}\) and \(V_iF_i=p\) on \(M_i\),
\[
M_{i+1}[p]=\ker V_i=C_i,\qquad
pM_{i+1}=F_iM_i. \tag{6.1}
\]
These equalities hold across supersingular fibres as well. They imply
\[
u_n(M_{i+1})=u_{n-1}(M_i)\quad(n\ge1), \tag{6.2}
\]
and
\[
p^\omega M_s=F^s(p^\omega M_0). \tag{6.3}
\]
For (6.3), intersect the equalities \(p^{s+n}M_s=F^s p^nM_0\); an injective homomorphism commutes with the intersection of subgroups of its domain.

### 6.1 The initial invariants after the first twist

For the order-\(p\) groups \(H_i=\ker V_i=H_0^{(p^i)}\), choose the compatible additive resolutions (3.1). Write \(L_i=F_U^{i*}L_0\), \(a_i:L_i\to L_{i+1}\), and \(B_i=\Gamma(U,L_i)I_r\). Then
\[
C_i=B_{i+1}/(F-a_i)B_i.
\]
The relative Frobenius on these cohomology classes sends the representing polynomial to its \(p\)th power, including both its coefficients and the affine variables.

For \(i\ge1\), equations (6.1) and the previous description give
\[
u_0(M_{i+1})
=\dim_{\mathbb F_p}
\frac{B_{i+1}}{F(B_i)+a_i B_i}. \tag{6.4}
\]
If all fibres are ordinary, \(a_i\) is an isomorphism of line bundles, and (6.4) is zero.

If there is a supersingular fibre, the coherent cokernel of \(a_i\) is nonzero. Since \(U\) is affine, choose a global target section \(b\) whose image in that cokernel is nonzero. The classes \(b t_1^m\), \(p\nmid m\), are independent in (6.4). The image \(F(B_i)\) has only monomials whose exponent in every coordinate is divisible by \(p\); the other summand has every coefficient in the image of \(a_i\). Looking at the coefficients of the selected monomials proves independence. Hence (6.4) has dimension \(\aleph_0\).

### 6.2 The first twist

One also has
\[
u_0(M_1)=\aleph_0 \quad\text{when }j(A_0)\notin K^p. \tag{6.5}
\]
The exact sequence
\[
0\to A_0[F]\to A_0[p]\xrightarrow{F}H_0\to0
\]
shows that \(C_0/F M_0[p]\), which equals the quotient defining \(u_0(M_1)\), is the image of the boundary
\[
\delta:C_0\to N_rH^2(A_0[F]).
\]

Choose a nonzero target section \(b\) in the additive resolution for \(H_0\), and use the classes \(b t_1^m\), \(p\nmid m\). Over a finite separable extension \(L/K\) splitting the two rank-\(p\) pieces, these are Artin–Schreier classes \(c t_1^m\) with fixed \(c\ne0\). The extension \(A_0[p]\) has a nontrivial parameter \(q\in L^\times/L^{\times p}\) by (4.1), so the image under \(\delta\) is the cyclic symbol \([c t_1^m,q)_p\).

A nonzero \(\mathbb F_p\)-linear combination has leading degree \(m\) prime to \(p\). At \(t_1=\infty\), the corresponding degree-\(p\) Artin–Schreier extension is totally ramified, since a root has valuation \(-m/p\); its residue field is \(L\). If the symbol were zero, \(q\) would be a norm. A norm giving the constant unit \(q\) must come from a unit, whose norm residue is a \(p\)th power in \(L\). This contradicts \(q\notin L^p\). Thus the boundary classes are independent. For several coordinates, set all others equal to zero.

Combining (6.2), (6.4), and (6.5), all finite invariants below index \(s\) are now determined: in the everywhere ordinary case they vanish for \(n<s-1\) and equal \(\aleph_0\) at \(n=s-1\); in the case with a supersingular fibre they equal \(\aleph_0\) for \(0\le n<s\). All remaining invariants and the absence of infinite-height elements reduce to the case \(j(A_0)\notin K^p\). The next section proves that case.

## 7. Height-zero proof

Throughout this section, \(R\) is the coordinate ring of \(U\), \(K=\operatorname{Frac}(R)\), and \(A/U\) is an elliptic scheme with \(j(A)\notin K^p\). Write
\[
M=M_1(U,A),\qquad M_F=\ker\bigl(H^1(F[t],A)\longrightarrow H^1(F,A)\bigr)
\]
for a field extension \(F/K\). The elliptic curve over \(K\) is ordinary: supersingular \(j\)-values are algebraic over the prime field and therefore cannot be non-\(p\)th-powers in this finitely generated field over a finite field.

### C0. Generic injectivity in precisely the required regular setting

Let \(S\) be noetherian, regular and integral with function field \(F\), and let \(B/S\) be an elliptic scheme. Then every rational section of a \(B\)-torsor extends uniquely, and \(H^1(S,B)\to H^1(F,B)\) is injective. This is the content of Stacks, Remark 110.74.2, Tag 0H8E (also in Section Tag 0AF8), incorporated from Moret-Bailly's comment #9904 on Tag 0AF9.

Here is the elliptic Picard argument. Uniqueness follows from separatedness. Étale-locally on \(S\) the torsor is \(B\), and regularity persists under that base change. A point of \(B(F)\), using the principal polarization, is a degree-zero line bundle on the generic elliptic fibre. Represent it by a divisor and close the divisor in the total space \(B\). The latter is regular, so its Weil divisor is Cartier. The resulting line bundle has degree zero on every fibre: the degree, equivalently its Euler characteristic on these genus-one fibres, is locally constant in this proper flat family and is zero generically. It therefore defines a section of \(\operatorname{Pic}^0_{B/S}=B\), extending the rational point. These locally extended sections glue by uniqueness. A generically trivial torsor consequently has a section.

Apply this to \(S=U[t]\), which is regular, and to \(S=U\). In particular \(M\to M_K\) is injective. No assertion for a merely normal base or for an arbitrary notion of a rational map is used.

### C1. The finite-group extension and its obstruction

Put \(k=K^{\mathrm{sep}}\). Choose compatible trivializations over \(k\) of the connected and étale terms of the ordinary torsion sequences:
\[
0\longrightarrow\mu_{p^n}\longrightarrow A[p^n]
 \longrightarrow\mathbb Z/p^n\longrightarrow0. \tag{C1}
\]
The étale quotient is \(A^{(p^n)}[V^n]\), and Cartier duality identifies the connected term with its dual. The transition induced by multiplication by \(p\) is reduction on the cyclic quotient and the \(p\)th-power map on the connected term.

The extension (C1) has a class
\[
q_n\in k^\times/k^{\times p^n}.
\]
One way to verify this classification is to apply \(\operatorname{Ext}(-,\mu_{p^n})\) to \(0\to\mathbb Z\xrightarrow{p^n}\mathbb Z\to\mathbb Z/p^n\to0\) in the fppf topos. Since \(\mu_{p^n}(k)=\{1\}\), its \(\operatorname{Ext}^1\) is \(H^1(k,\mu_{p^n})=k^\times/k^{\times p^n}\). Equivalently, the inverse image of \(1\in\mathbb Z/p^n\) is the Kummer torsor of \(q_n\). The compatibility of (C1) shows that the image of \(q_n\) in \(k^\times/k^{\times p}\) is \(q_1\).

By the ordinary field criterion of Liedtke and Schröer, Proposition 3.3, the extension \(A[p]\) does not split because \(j(A)\notin K^p\). A separable extension does not make an element of \(K\setminus K^p\) a \(p\)th power; hence \(j(A)\notin k^p\) and \(q_1\ne0\). In particular, every representative \(q_n\in k^\times\) is not in \(k^{\times p}\). The same statements hold over any finite separable field over which the two terms in (C1) have been trivialized.

The boundary of (C1), followed by \(H^2(\mu_{p^n})\to H^2(\mathbb G_m)\), is the cyclic cup product
\[
\chi\longmapsto(\chi,q_n)_{p^n}, \tag{C2}
\]
up to a harmless overall sign. This follows directly by pushing out (C1) along \(\mu_{p^n}\to\mathbb G_m\): the resulting extension of the cyclic constant sheaf has the usual carry cocycle of \(q_n\), whose boundary on a cyclic torsor is the crossed-product algebra. The vanishing criterion is precisely that \(q_n\) be a norm from the cyclic field extension determined by \(\chi\). Beli, Proposition 1.1, supplies an explicit primary-source statement of the cup-product and norm descriptions for the Artin–Schreier–Witt symbol.

Since \(F[t]^\times=F^\times\) and \(\operatorname{Pic}(F[t])=0\),
\[
N H^1(F[t],\mu_{p^n})=0. \tag{C3}
\]
Here and below \(N\) means the zero-section kernel. The normalized Kummer isomorphism proved earlier and (C1) therefore give
\[
M_k[p^n]\hookrightarrow N H^1(k[t],\mathbb Z/p^n). \tag{C4}
\]
Every character in this image has zero obstruction (C2). Under multiplication \(p^{n-1}:M_k[p^n]\to M_k[p]\), its cyclic character is reduced modulo \(p\), namely its first Artin–Schreier–Witt coordinate.

The restriction \(M\to M_K\) is injective by generic injectivity for torsors on regular schemes. Also \(M_K\to M_k\) is injective: the Hochschild–Serre kernel is the image of
\[
H^1(\operatorname{Gal}(k/K),A(k[t]))=
H^1(\operatorname{Gal}(k/K),A(k)),
\]
using \(A(k[t])=A(k)\). This is a constant class, and evaluation at \(t=0\) kills it only when it is zero.

### C2. A local ramification divisibility bound

Let \(F=k((z))\), with \(z=1/t\). A nonzero normalized \(\mathbb Z/p\)-character on \(k[t]\) remains nonzero over \(F\). Indeed, write it as \(f(t)\) modulo \(g^p-g\), and suppose \(f(z^{-1})=b^p-b\) in \(k((z))\). The negative part of \(b\) is a polynomial in \(t\), and comparison of negative coefficients shows that \(f-f(0)\) is its Artin–Schreier coboundary. The constant part is also an Artin–Schreier coboundary because \(k\) is separably closed. Thus the original character would have been zero.

Fix a nonzero \(x\in M_k[p]\). Its character at infinity determines a fixed cyclic extension \(F_1/F\) of degree \(p\). Suppose
\[
x=p^{n-1}y,\qquad y\in M_k[p^n].
\]
The character of \(y\) has order \(p^n\) over \(F\), since its reduction modulo \(p\) is the fixed nonzero character of \(x\). Let \(L/F\) be the corresponding cyclic extension. The obstruction (C2) is zero, so
\[
q_n=N_{L/F}(b)
\]
for some \(b\in L^\times\). As \(q_n\) is a constant unit and the valuation extends uniquely, \(b\) is a unit.

The residue field \(\ell\) of \(L\) is a finite extension of the separably closed field \(k\), hence purely inseparable. Every element of \(\operatorname{Gal}(L/F)\) acts trivially on \(\ell\). Reducing the product formula for the norm therefore gives the exact equality
\[
q_n=\overline b^{\,p^n}. \tag{C5}
\]
Because \(q_n\notin k^p\), the element \(\overline b\) has purely inseparable degree \(p^n\) over \(k\). The fundamental valuation inequality forces
\[
[\ell:k]=p^n,\qquad e(L/F)=1,\qquad
\ell=k(\overline b).
\]
Thus this extension is in Spriano's case II: its full degree is a simple purely inseparable residue extension. It is monogenic over the valuation ring. For completeness, the powers of \(b\) lift a residue-field basis; as \(z\) remains a uniformizer, Nakayama gives \(\mathcal O_L=\mathcal O_F[b]\).

For a nonidentity \(\sigma\in G=\operatorname{Gal}(L/F)\), set
\[
i_G(\sigma)=\min_{a\in\mathcal O_L}v_L(\sigma(a)-a).
\]
These are positive finite integers. All generators of the cyclic group \(G\) have the same value \(i_G(g)\): telescoping proves \(i_G(g^a)\ge i_G(g)\), and applying the same argument to an inverse exponent modulo \(p^n\) proves equality whenever \(p\nmid a\).

Let \(H=\operatorname{Gal}(L/F_1)\), and let \(\tau\ne1\) generate \(G/H\). Spriano's Herbrand formula for monogenic extensions, Theorem 1(ii) in §18.1.1, gives
\[
i_{F_1/F}(\tau)
=\frac{1}{e(L/F_1)}
 \sum_{\sigma\mapsto\tau}i_G(\sigma)
=p^{n-1}i_G(g). \tag{C6}
\]
Its standing hypothesis that the residue field have finite \(p\)-degree is satisfied: \([k:k^p]=[K:K^p]=p^{\dim U}<\infty\).

The left side of (C6) is a fixed positive integer depending only on \(x\). Consequently
\[
n-1\le v_p(i_{F_1/F}(\tau)). \tag{C7}
\]
This proves that every nonzero order-\(p\) element of \(M_k\), hence of \(M\), has finite height. If a nonzero element of \(p^\omega M\) had order \(p^d\), its nonzero multiple \(p^{d-1}x\) would be an order-\(p\) element of infinite height. We have therefore proved
\[
\boxed{p^\omega M=0.} \tag{H1}
\]

### C3. Classes of every exact finite height over a splitting field

Fix \(n\ge1\), put \(N=p^n\), and choose a finite Galois extension \(L/K\) splitting the connected and étale terms of \(A[N]\). Such an extension exists because the étale term is a rank-one \(\mathbb Z/N\)-local system and the connected term is its Cartier dual. Let \(q\in L^\times\setminus L^{\times p}\) represent the corresponding extension.

For every \(m>0\) with \(p\nmid m\), and every \(c\in L^\times\), consider the length-\(n\) Witt vector
\[
a_{m,c}=[q(c t^m)^N]=(q c^N t^{Nm},0,\ldots,0).
\]
The square brackets here denote the multiplicative Witt representative. Beli's Lemma 2.2(i) states that \([[b],b)_{p^n}=0\) for every nonzero \(b\). Together with bilinearity in the second argument, it gives
\[
[a_{m,c},q)_{N}
=[a_{m,c},q(c t^m)^N)_{N}
 -N[a_{m,c},c t^m)_{N}=0. \tag{C8}
\]
This argument works unchanged when \(p=2\).

The Witt vector is polynomial, so it defines a character on all of \(\mathbb A^1_L\), trivial at zero. Its obstruction in \(H^2(L[t],\mu_N)\) vanishes: the map to \(H^2(L(t),\mu_N)\) is injective because \(\operatorname{Pic}(L[t])=0\) and the Brauer restriction \(H^2(L[t],\mathbb G_m)\to H^2(L(t),\mathbb G_m)\) is injective. The latter is Grothendieck's Brauer II, Corollary 1.8. Hence the character lifts to \(H^1(L[t],A[N])\). Subtracting the pullback of its value at zero makes the lift normalized without changing its cyclic character.

Thus we have a normalized finite-flat torsor \(\eta_{m,c}\) whose associated class in \(M_L[N]\) has first character \(q c^N t^{Nm}\).

### C4. Descent to \(K\) without a prime-to-\(p\) restriction

Let \(\Gamma=\operatorname{Gal}(L/K)\), and let
\[
\rho:\Gamma\to(\mathbb Z/N)^\times
\]
be the character describing the descent of the étale quotient in a fixed basis. Corestrict \(\eta_{m,c}\) to \(K[t]\). Corestriction for a commutative finite group scheme can be constructed as the contracted product of its conjugate torsors, with the natural descent datum. It commutes with the zero section and with morphisms of coefficient groups.

After restriction back to \(L\), the first cyclic coordinate of the corestriction is
\[
A(c)t^{Nm},\qquad
A(c)=\sum_{\sigma\in\Gamma}
 \overline{\rho(\sigma)}\,\sigma(q)\sigma(c)^N, \tag{C9}
\]
with a possible replacement of \(\rho\) by its inverse according to the basis convention. Only its nonzero values in \(\mathbb F_p^\times\) are used.

There is a choice of \(c\) with \(A(c)\notin L^p\). Indeed, in absolute differentials over \(\mathbb F_p\),
\[
dA(c)=\sum_{\sigma\in\Gamma}
 \overline{\rho(\sigma)}\,\sigma(c)^N\,d\sigma(q). \tag{C10}
\]
Every \(d\sigma(q)\) is nonzero, because \(q\notin L^p\) and \(L\) is finitely generated over the perfect prime field. The distinct field homomorphisms
\[
L\longrightarrow L,\qquad c\longmapsto\sigma(c)^N
\]
are linearly independent over \(L\) by Artin's independence lemma. Apply this to a nonzero coordinate of the vector-valued coefficients in (C10). Therefore (C10) is not the zero function of \(c\). Choose \(c\) with \(dA(c)\ne0\), once for this \(n\).

This handles splitting extensions of arbitrary degree, including a degree divisible by \(p\); there is no invalid division by the extension degree in the argument. For every allowed \(m\), let \(\eta_m\in N H^1(K[t],A[N])\) denote the resulting corestriction. Its first character over \(k\) is \(A t^{Nm}\), with the same \(A=A(c)\notin L^p\), and \(A\notin k^p\) because \(k/L\) is separable.

### C5. Dilation spreads a normalized finite-flat torsor over the whole affine base

We use the following elementary lemma, including its proof because it removes any assumption that \(U\) have dimension one or be everywhere ordinary.

**Dilation lemma.** Let \(R\) be an integral domain with fraction field \(K\), and let \(G/R\) be a finite locally free group scheme. A \(G_K\)-torsor on \(K[t]\), together with a trivialization at \(t=0\), becomes a \(G\)-torsor on \(R[t]\), still trivialized at zero, after a substitution \(t\mapsto a t\) for some \(a\in R\setminus\{0\}\).

**Proof.** Write \(P=\mathcal O(G)\), a finite projective \(R\)-module, and write \(B\) for the torsor algebra on \(K[t]\). Since \(K[t]\) is a principal ideal domain, \(B\) is a free \(K[t]\)-module of rank \(\operatorname{rank}P\). Choose a \(K[t]\)-linear identification \(B\simeq P_K[t]\) whose reduction at zero is the specified trivialization. This is possible by correcting any free-module identification by a constant invertible matrix over \(K\).

Transport multiplication, unit, coaction, and the canonical torsor isomorphism and its inverse to this fixed module. Each is a polynomial in \(t\) with coefficients in a finite projective Hom-module over \(R\), after tensoring with \(K\). Its constant coefficient is the corresponding integral structure map of the trivial torsor \(G/R\). There are only finitely many nonconstant coefficients. Choose a nonzero \(a\in R\) clearing all their denominators. Substitution \(t\mapsto a t\) then makes every coefficient integral. Associativity, the unit identities, the action identities, and the two inverse identities still hold: they hold after tensoring with \(K\), and the relevant projective \(R[t]\)-modules inject into their \(K[t]\)-localizations. The algebra is finite locally free, and the canonical torsor map is an isomorphism with the transported inverse. Its specialization at zero remains the trivial torsor. This proves the lemma.

Apply the lemma with \(G=A[p^n]\) to each \(\eta_m\). The group scheme is finite locally free over all of \(U\), including its supersingular fibres. We obtain
\[
y_m\in M[p^n]
\]
whose first cyclic character after passage to \(k\) is
\[
A a_m^{Nm}t^{Nm},\qquad a_m\in R\setminus\{0\}. \tag{C11}
\]
The coefficient remains a non-\(p\)th-power, since \(a_m^{Nm}\) is a \(p\)th-power and its product with \(A\) has nonzero differential.

### C6. Exact heights and independent Ulm classes

Put \(x_m=p^{n-1}y_m\). These lie in \((p^{n-1}M)[p]\). Consider a nonzero finite \(\mathbb F_p\)-linear combination
\[
x=\sum_m\lambda_m x_m.
\]
Let \(m_0\) be the largest index with \(\lambda_{m_0}\ne0\). Its first character is an Artin–Schreier polynomial whose leading term is
\[
B t^D,\qquad
D=p^n m_0,\qquad
B=\lambda_{m_0}A a_{m_0}^{Nm_0}\notin k^p.
\]
At infinity, write the degree-\(p\) extension as \(u^p-u=f(z^{-1})\), and put \(\theta=z^{D/p}u\). Its integral equation reduces to
\[
\overline\theta^{\,p}=B.
\]
Thus the residue degree is \(p\), the ramification index is one, and \(\theta\) is an integral monogenic generator. A nonidentity automorphism sends \(\theta\) to \(\theta+\lambda z^{D/p}\), \(\lambda\in\mathbb F_p^\times\). It follows directly that
\[
i_{F_1/F}(\tau)=D/p=p^{n-1}m_0. \tag{C12}
\]
In particular, this local character is nonzero, so \(x\ne0\).

If \(x\) belonged to \(p^nM\), the argument in C2 would give a cyclic degree-\(p^{n+1}\) lift with simple purely inseparable residue extension. Formula (C6) would then make (C12) divisible by \(p^n\), contrary to \(p\nmid m_0\). Therefore the \(x_m\), for the infinitely many positive integers \(m\) prime to \(p\), are linearly independent in
\[
(p^{n-1}M)[p]/(p^nM)[p].
\]
Countability gives the opposite cardinal bound. Since \(n\ge1\) was arbitrary, we have proved
\[
\boxed{u_r(M)=\aleph_0\quad\text{for every }r\ge0.} \tag{H2}
\]

### C7. From finite heights to the entire abstract group

The passage to the whole group is now justified, rather than inferred from its \(p\)-torsion. A countable abelian \(p\)-group with no nonzero element of infinite height is a direct sum of finite cyclic \(p\)-groups. A primary proof is Kulikov (1941), Theorems 2 and 3, printed pp. 168–169, whose stated corollary is Prüfer's theorem. For such a direct sum, the multiplicity of \(\mathbb Z/p^{r+1}\) is exactly \(u_r\), by the definition of the filtration. Hence
\[
M_1(U,A)\cong
\bigoplus_{h\ge1}(\mathbb Z/p^h)^{(\aleph_0)}
\quad\text{if }j(A)\notin K^p. \tag{C13}
\]

For an arbitrary nonconstant \(j(E)\), take the global antecedent \(E\simeq A_0^{(p^s)}\) established earlier, with \(j(A_0)\notin K^p\). The identities
\[
p^\omega M_s=F^s(p^\omega M_0),\qquad
u_r(M_{i+1})=u_{r-1}(M_i)\ (r\ge1)
\]
show that \(M_s\) has no infinite-height elements and determine all its higher invariants from (C13). The previously computed initial invariants give exactly
\[
M_1(U,E)\cong
\begin{cases}
\displaystyle\bigoplus_{h\ge\max(1,s)}
 (\mathbb Z/p^h)^{(\aleph_0)},
 &E\text{ ordinary at every fibre},\\[6pt]
\displaystyle\bigoplus_{h\ge1}
 (\mathbb Z/p^h)^{(\aleph_0)},
 &E\text{ has a supersingular fibre}.
\end{cases}
\]
The constant-\(j\) proof above gives \((\mathbb Q_p/\mathbb Z_p)^{(\aleph_0)}\). These groups are respectively reduced and unbounded, or divisible with zero reduced quotient. Thus the bounded-reduced-quotient assertion follows as well.

Finally, the finite direct-sum decomposition in the affine coordinates, proved earlier, applies these one-coordinate results to \(U\times\mathbb A^i\). These bases remain smooth integral affine over a finite field, preserve the ordinary/supersingular condition, and have the same Frobenius height of \(j\). A finite positive direct sum does not change any of the displayed countably infinite multiplicities. This completes the entire statement for every finite positive number of affine coordinates, all base dimensions, and every prime characteristic.

## 8. Additional primary-source locators and approach ledger

- **Spriano, L. (2000).** On ramification theory of monogenic extensions. In I. Fesenko and M. Kurihara (Eds.), *Invitation to higher local fields*, Geometry & Topology Monographs, 3, 151–164. Directly consulted: §18.0, printed p. 152 (finite residue \(p\)-degree and definition of \(i_G\)); §18.1.1, printed p. 153 (case II and Theorem 1(ii), including the exact denominator \(e(L/L^H)\)). Primary PDF: https://msp.org/gtm/2000/03/gtm-2000-03p.pdf . The theorem is cited there to Spriano's 1999 thesis, Proposition 1.5.2. The ramification argument above is a new application developed during this reconstruction, not a quotation of a manuscript proof.
- **Beli, C.-N. (2018).** *A representation theorem for the \(p^n\) torsion of the Brauer group in characteristic \(p\)* (arXiv:1711.00980v3, 12 October 2018). Directly consulted: Proposition 1.1 (cup product and norm criterion) and Lemma 2.2(i) (the multiplicative Witt self-symbol is zero). Primary text: https://arxiv.org/html/1711.00980v3 ; PDF: https://arxiv.org/pdf/1711.00980 . This is explicitly an author preprint, not claimed to be a verified journal publication.
- **Grothendieck, A. (1966).** Le groupe de Brauer: II. Théories cohomologiques. *Séminaire Bourbaki*, exposé 297, 287–307. Directly checked Corollary 1.8 and formula (4), printed p. 293, both text and page image; regularity is covered by Proposition 1.4, printed p. 291. Primary PDF: https://www.numdam.org/item/SB_1964-1966__9__287_0.pdf .
- **Kulikov, L. Ya. (1941).** On the theory of Abelian groups of arbitrary cardinality [Russian; German summary]. *Matematicheskii Sbornik*, 9(51)(1), 165–181. Directly consulted: Theorems 2 and 3 on printed pp. 168–169 and the explicit Prüfer corollary on p. 169; §1, assertion III, p. 166 states the classification of divisible primary groups. Primary PDF: https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&option_lang=rus&paperid=6054&what=fullt .
- **Prüfer, H. (1923).** Untersuchungen über die Zerlegbarkeit der abzählbaren primären Abelschen Gruppen. *Mathematische Zeitschrift*, 17, 35–61. https://doi.org/10.1007/BF01504333 . Publisher metadata checked; the original full proof was not retrieved. The exact implication used here is checked in Kulikov's primary proof, not inferred from that metadata.
- **Srimathy, S. (2025 preprint).** *Artin–Schreier–Witt lifts of purely inseparable extensions*, arXiv:2410.21612v2. Examined as a ramification lead, especially Theorem 6.7 and its dependence of the initial pole on the length. It was not used as a theorem in the final proof. It prompted a search for a quotient formula for monogenic fierce extensions.
- The local norm reduction, the search for Spriano's formula, the use of its divisibility rather than merely its lower bound, the Witt construction, the differential/Artin-independence descent, and the dilation argument were developed here from the isolated statement. The parent checked the public Spriano source and the candidate argument, and emphasized writing the dilation proof with the finite projective module \(P=\mathcal O(A[p^n])\), rather than assuming it free over \(R\). No manuscript-derived proof material was provided.
- A separate reader received only the residual lemma statement, at the parent's request. That reader was instructed to send its proof to the parent and withhold proof details from this agent until this record was frozen. No such proof was read.

- **Stacks Project / Moret-Bailly.** Remark 110.74.2, Tag 0H8E (Section Tag 0AF8), directly states generic injectivity for every noetherian regular integral base; its origin is Moret-Bailly's comment #9904 (26 December 2024) on Tag 0AF9, added to the main text in July 2025. The individual remark, section, and original comment were directly reopened. URLs: https://stacks.math.columbia.edu/tag/0H8E , https://stacks.math.columbia.edu/tag/0AF8 and https://stacks.math.columbia.edu/tag/0AF9#comment-9904 . The complete elliptic specialization of the argument is supplied in C0, and the weaker normal-base hypothesis is not substituted.

## 9. Main primary references and exact scope

1. **Tate, J., & Oort, F. (1970).** Group schemes of prime order. *Annales scientifiques de l'École Normale Supérieure*, 4e série, 3(1), 1–21. https://doi.org/10.24033/asens.1186 . Primary PDF directly opened: https://www.numdam.org/item/ASENS_1970_4_3_1_1_0.pdf . Theorem 2 is on printed p. 12; the additive-kernel description and characteristic-\(p\) Frobenius/Verschiebung interpretation are in the remarks on pp. 14–15; the characteristic-two remark is on p. 15. Used for (3.1), its duality condition, and the all-supersingular specialization.
2. **Liedtke, C., & Schröer, S. (2010).** The Néron model over the Igusa curves. *Journal of Number Theory*, 130(10), 2157–2197. https://doi.org/10.1016/j.jnt.2010.03.016 . Author PDF directly opened: https://www.math.uni-duesseldorf.de/~schroeer/publications_pdf/p-torsion-resubmit.pdf (revision dated 14 March 2010). Proposition 3.3 is on printed p. 13; Theorem 3.4 on p. 14; Lemma 9.3 on p. 25 also records the preservation of non-\(p\)th-powers under separable extension. Used for precisely the ordinary field criterion, without a characteristic or dimension restriction not present in the statement.
3. **The Stacks Project Authors. (n.d.).** Remark 110.74.2, Tag 0H8E, https://stacks.math.columbia.edu/tag/0H8E ; Lemma 110.74.3 in Section 110.74, Tag 0AF8, https://stacks.math.columbia.edu/tag/0AF8 . Both directly consulted for regular-base generic injectivity and torsion over a field. The first is not the dimension-two-only Lemma 110.74.1.
4. **The Stacks Project Authors. (n.d.).** Lemma 105.6.1, Tag 072T, https://stacks.math.columbia.edu/tag/072T , for the smooth Weierstrass atlas; Lemma 41.14.3, Tag 0EBS, https://stacks.math.columbia.edu/tag/0EBS , for relative Frobenius of an étale morphism; Tags 04DY and 03SI, https://stacks.math.columbia.edu/tag/04DY and https://stacks.math.columbia.edu/tag/03SI , for invariance of the étale site under a universal homeomorphism. Directly consulted.
5. The Spriano, Beli, Grothendieck, and Kulikov locators in Section 8 are dependencies of the completed height-zero proof. Their hypotheses have been matched explicitly in the proof, particularly finite residue \(p\)-degree, monogeneity, the exact ramification-number convention, and countability.

### Examined leads not used as proof dependencies

- **Creutz, B., & Voloch, J. F. (2017).** Local-global principles for Weil–Châtelet divisibility in positive characteristic. *Mathematical Proceedings of the Cambridge Philosophical Society*, 163(2), 357–367. https://doi.org/10.1017/S0305004117000032 . Author PDF https://www.math.canterbury.ac.nz/~b.creutz/Papers/WCDivp.pdf , especially Remark 6, printed p. 3, was examined. Its local divisibility statement was not substituted for the needed full-group assertion.
- **Zou, H. (2026, December 1).** *Rational multisections and unirationality of supersingular K3 surfaces* [author preprint]. https://www.math.uni-bielefeld.de/~hzou/papers/unirationality/ . The parent supplied only the public lead. Lemma 3.1, concerning a finite separable base-change kernel over an algebraically closed constant field, was checked but not used.
- Srimathy's preprint was a lead to ramification theory, as recorded above; its construction was not used to assert the existence of compatible lifts of a fixed first character.
- SGA 4, Exposé XV, Corollary 2.2 was considered as an affine-space invariance reference. The original scan was not successfully line-checked in this attempt; the prime-to-\(p\) argument in §2.2 is independent of it. It is not labelled a verified primary dependency.
- The possible approaches through Cartier forms, de Rham–Witt normal forms, and a fieldwise split \(p\)-divisible group were exploratory. No unproved all-level normal-form or Cartier-filtration assertion survives in the final argument.

## 10. Independent controls and their limitations

### 10.1 Full-group false control from the presentation

The implication “reduced countable \(p\)-group implies a direct sum of finite cyclic groups” is false. Consider
\[
G=\langle x,y_1,y_2,\ldots\mid
px=0,\ p^ny_n=x\ (n\ge1)\rangle.
\]
It is a countable torsion \(p\)-group. The element \(x\) is nonzero: the assignment \(x\mapsto1/p\), \(y_n\mapsto1/p^{n+1}\) defines a homomorphism to \(\mathbb Q_p/\mathbb Z_p\) with nonzero image of \(x\). The quotient by \(\langle x\rangle\) is \(\bigoplus_{n\ge1}\mathbb Z/p^n\), whose intersection of all \(p^r\)-multiples is zero. Therefore \(p^\omega G\subseteq\langle x\rangle\), while the defining relations give the reverse inclusion. Thus \(p^\omega G=\langle x\rangle\ne0\). Every divisible subgroup would be contained in this finite subgroup, so the maximal divisible subgroup is zero. The group is reduced but cannot be a direct sum of finite cyclic groups.

This is why the proof establishes \(p^\omega M=0\) itself, not just absence of a divisible summand.

### 10.2 Executable finite controls, already run before the outage

The supplied control script is
/workspace/scratch/26bba572f9b0/audit_work/records/p01_elliptic_fresh_finite_controls.py,
and the actual clean-run log is
/workspace/scratch/26bba572f9b0/audit_work/records/p01_elliptic_fresh_finite_controls.log.json.

It uses only Python's standard library. It enumerates elements of finite direct sums of cyclic \(p\)-groups from their coordinate definitions, forms the sets \(p^nG\), computes their order-\(p\) subgroups, and calculates the dimensions of the successive quotient socles. It checks the cyclic-multiplicity index \(u_{h-1}\), the shift of positive-index invariants under \(G\mapsto pG\), and positive examples for \(p=2,3,5\).

For each of those three primes it also contains a false control:
\[
\mathbb Z/p\oplus\mathbb Z/p^3
\quad\text{versus}\quad
(\mathbb Z/p^2)^2.
\]
These have the same order and the same dimension of \(p\)-torsion. They are nevertheless nonisomorphic: their finite Ulm sequences are respectively \((1,0,1)\) and \((0,2)\). The script is required to reject the false equivalence, and did so in all three characteristics.

The actual test used a new empty temporary directory, copied only the script into it, and executed
\[
\texttt{python3 -I p01\_elliptic\_fresh\_finite\_controls.py}.
\]
The initial and final directory inventories contained only that delivered script; the subprocess exited zero, with no standard-error output. The JSON log records PASS and REJECTED_AS_REQUIRED for the false controls. It requires no manuscript, external library, hidden fixture, network access, or agent file.

These finite computations check the algebraic indexing and reject inadequate \(p\)-torsion-only evidence. They are not represented as a computational proof of the geometric theorem or of an infinite-height statement. The latter is proved in C2, and every finite cyclic multiplicity is proved in C3–C6.

## 11. Final mathematical boundary and freeze requirements

The reconstruction proves the complete abstract-group classification, including constant and nonconstant \(j\), every finite inseparability height, both the everywhere ordinary and the mixed ordinary/supersingular cases, every finite cyclic multiplicity, and every finite positive number of affine coordinates. No restriction to curves or to \(p>3\) is used.

The only outstanding task at logical freeze is persistence: save this exact complete text as
/workspace/scratch/26bba572f9b0/audit_work/records/p01_elliptic_fresh_independent.md,
verify its bytes and SHA256, save a receipt identifying the statement input and delivered control files, and mark the frozen files read-only. These operations are blocked by the offline workspace. No saved-file or on-disk hash success is asserted until it is actually observed. No proof comparison is authorized by this record.
