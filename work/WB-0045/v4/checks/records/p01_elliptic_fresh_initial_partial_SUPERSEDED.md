# P01 — frozen independent reconstruction of the elliptic cylinder statement

## Status and provenance

**Status: incomplete independent proof attempt; no counterexample found.** This record proves the constant-$j$ classification, the basic countable $p$-primary assertion, a global Frobenius-descent reduction, the Frobenius/Verschiebung recursion for all finite Ulm invariants, and the low-height invariants controlled by inseparability and supersingular fibres. It does **not** prove the two residual assertions at inseparability height zero listed in §10. In particular it does not certify the full nonconstant-$j$ classification or its reduced-quotient consequence.

The only manuscript input was:

`/workspace/scratch/26bba572f9b0/tmp/p01_elliptic_classification_statement_only.tex`

Its SHA256 is `e690971758ea9ed79cd45567eabce135ce4e459d7d063b6f26bcd90674139a28`.

No other manuscript, draft, audit proof, or agent proof record was opened before freezing. Public primary mathematical sources were consulted as identified in §12. Root supplied one public-literature lead, Zou's Lemma 3.1, during the attempt; that source was opened but was not used in any conclusion below. The argument and finite controls below were reconstructed independently from the statement, not copied from another audit.

Model identification supplied for this audit: **GPT-6 Astra, ChatGPT Pro mode**. The runtime does not expose a reasoning-effort setting; none is asserted here. Freeze time and hashes are recorded in the accompanying receipt. This file must not be changed after freezing; subsequent comparison belongs in a separate record.

## 1. Notation and the exact missing group-theoretic information

Let $S=U=\operatorname{Spec}R$, let $X_r=S\times\mathbb A^r$, and let $e:S\to X_r$ be the zero section. For a commutative group scheme $G/S$ put

$$
N_rH^i(G)=\ker\bigl(H^i(X_r,G)\xrightarrow{e^*}H^i(S,G)\bigr).
$$

Write $M_r(A)=N_rH^1(A)$ for an elliptic scheme $A/S$. Cohomology of finite flat group schemes below is fppf cohomology. For the smooth groups $A$ it agrees with the étale convention in the statement.

The zero section makes $N_r$ an exact direct-summand operation on compatible long exact cohomology sequences: it is the image of the idempotent $1-\pi^*e^*$. This observation avoids hidden surjectivity assumptions when normalizing a sequence.

For a $p$-primary abelian group $G$ define

$$
P_n(G)=(p^nG)[p],\qquad
u_n(G)=\dim_{\mathbb F_p}P_n(G)/P_{n+1}(G),\qquad
p^\omega G=\bigcap_{n\ge0}p^nG.
$$

For a direct sum of finite cyclic $p$-groups, $u_n$ is the multiplicity of $\mathbb Z/p^{n+1}$. A complete proof by countable-group structure theory must establish the finite invariants **and** eliminate infinite-height elements. Merely establishing that the maximal divisible subgroup vanishes is insufficient; §11 gives a counterexample to that abstract inference.

## 2. Rigidity, countability, torsion, and the prime-to-$p$ part

### 2.1 Rigidity of sections

For every $r\ge1$,

$$ A(X_r)=A(S). \tag{2.1}$$

Over the generic field $K$, a morphism $\mathbb A^1_K\to A_K$ extends to $\mathbb P^1_K$ by properness. A genus-one curve admits no nonconstant morphism from $\mathbb P^1$. This remains true for inseparable maps: factor the map through a Frobenius power of the source and apply the separable genus formula. Varying one affine coordinate at a time proves that a morphism $\mathbb A^r_K\to A_K$ is constant. A section over $X_r$ therefore agrees generically with its value at zero; separatedness gives equality over $X_r$.

Consequently, for every positive integer $n$ the Kummer sequence gives a canonical isomorphism

$$ M_r(A)[n]\simeq N_rH^1(A[n]). \tag{2.2}$$

### 2.2 Torsion in every base dimension

For a regular integral base $T$ and an elliptic scheme $A/T$, an $A$-torsor that is trivial at the generic point is trivial on $T$. Here is the dimension-independent extension argument relevant to this claim.

Étale-locally a torsor is $A$. A rational section of $A$ corresponds, by $A\simeq\operatorname{Pic}^0_{A/T}$, to a degree-zero line bundle on the generic fibre. Represent that line bundle by a divisor and take its closure on $A$. The total space $A$ is regular, so the resulting Weil divisor is Cartier. Its associated line bundle has degree zero on every fibre because fibre degree is locally constant. It therefore supplies the desired section of the relative $\operatorname{Pic}^0$. Uniqueness follows from separatedness, and the étale-local extensions glue. This is the Picard argument recorded in the Stacks Project, Remark 110.74.2, Tag 0AF8.

Over a field, a smooth torsor acquires a point over some finite separable extension; restriction followed by corestriction shows that its class is torsion. Applying the injectivity just proved with $T=X_r$ shows that $H^1(X_r,A)$, hence $M_r(A)$, is torsion.

These groups are countable. The base rings are countable, and a torsor under a smooth finite-presentation group has a finite-presentation algebraic-space presentation with finite-presentation descent data. There are only countably many such presentations over a countable ring.

### 2.3 No prime-to-$p$ torsion

For $n$ prime to $p$, $A[n]$ is finite étale. Over a separable closure of $K$, it is constant. After passing further to the algebraic closure, which does not change the étale site under the purely inseparable extension, an $A[n]$-torsor on $\mathbb A^1$ is a finite étale cover with abelian prime-to-$p$ Galois group. Its compactification has possible ramification only at infinity, and that ramification is tame. The Riemann–Hurwitz formula excludes a nontrivial such cover. Iterating one coordinate, or using the usual affine-space prime-to-$p$ invariance, gives

$$
H^1(K,A[n])\simeq H^1(K[t_1,\ldots,t_r],A[n]).
$$

For the iteration one may apply the one-variable result successively over the intermediate rational function fields and the finite-torsor extension argument in the following paragraph. Thus no general dimension bound is being assumed.

If $G$ is finite flat over a normal integral scheme $T$, a generically trivial $G$-torsor is trivial: it is finite over $T$, and its rational section extends since an integral element of the fraction field of a normal domain belongs to that domain. Therefore normalized classes on $X_r$ inject into the normalized generic-base calculation. It follows that $N_rH^1(A[n])=0$. By (2.2), $M_r(A)$ is countable and $p$-primary.

Primary checks for the standard étale inputs are Stacks Tags 04DY/03SI (universal-homeomorphism invariance), and SGA 4, Exposé XV, **Corollary** 2.2 (affine-space acyclicity away from residual characteristics). The latter is a bibliographic locator; its original scan was not opened in this attempt. The elementary degree-one argument above is sufficient here.

## 3. The rank-$p$ additive calculation and Verschiebung

Let $H$ be a finite flat group of order $p$ whose Cartier dual has zero Frobenius. The Tate–Oort classification supplies an invertible sheaf $L$ and a morphism $a:L\to L^{\otimes p}$ such that

$$
0\longrightarrow H\longrightarrow\mathbb V(L)
\xrightarrow{\;P\;}\mathbb V(L^{\otimes p})\longrightarrow0,
\qquad P(x)=x^{\otimes p}-a(x). \tag{3.1}
$$

This is exact in the fppf topology. Locally its defining polynomial is monic of degree $p$. The group law on the kernel is additive because the second Tate–Oort parameter is zero. This description includes $p=2$. See Tate and Oort (1970), Theorem 2 and §2, Remarks 1–3, printed pp. 12–15.

Since vector bundles have no higher fppf cohomology on an affine scheme,

$$ H^i(X_r,H)=H^i(S,H)=0\quad(i\ge2). \tag{3.2}$$

If $I_r=(t_1,\ldots,t_r)R[t_1,\ldots,t_r]$, then

$$
N_rH^1(H)=
\frac{\Gamma(S,L^{\otimes p})\otimes_R I_r}
{P\bigl(\Gamma(S,L)\otimes_R I_r\bigr)}. \tag{3.3}
$$

This $\mathbb F_p$-vector space has countably infinite dimension. Choose a nonzero section $b\in\Gamma(S,L^{\otimes p})$. The classes $b t_1^m$, for positive $m$ prime to $p$, are linearly independent. Indeed any nonzero polynomial $f$ in the source of $P$ has leading monomial in $P(f)$ equal to the $p$th power of its leading monomial. It cannot equal a nonzero linear combination whose largest $t_1$-degree is prime to $p$. One can first set the other coordinates to zero. The same leading-term assertion applies over the fraction field after trivializing the line bundle, so cancellation from a nontrivial line bundle is not an issue.

For any elliptic scheme $A/S$ let $F_A:A\to A^{(p)}$ and $V_A:A^{(p)}\to A$ be Frobenius and Verschiebung. The group $H_A=\ker V_A$ satisfies (3.1), since its dual is $\ker F_A$. From (2.1), (3.2), and normalization we obtain

$$
0\longrightarrow C_r(A)\longrightarrow M_r(A^{(p)})
\xrightarrow{V_A}M_r(A)\longrightarrow0,
\qquad C_r(A)=N_rH^1(H_A)
\simeq(\mathbb Z/p)^{(\aleph_0)}. \tag{3.4}
$$

No ordinary-locus assumption is needed in (3.4).

## 4. Injectivity of Frobenius for a generically ordinary scheme

Assume the generic fibre of $A$ is ordinary. For each $n\ge1$,

$$ N_rH^1(A[F_A^n])=0. \tag{4.1}$$

Over $K$, the group $A[F_A^n]$ is a form of $\mu_{p^n}$, split by a finite separable extension. For $\mu_{p^n}$ over a polynomial ring over a field, the normalized first cohomology vanishes because its units are constant and its Picard group is zero. Descent through a finite Galois splitting extension is injective on first cohomology here: the group has only the identity section over every reduced scheme, so the degree-zero group-cohomology term in the descent kernel vanishes. This proves normalized vanishing over $K[t_1,\ldots,t_r]$. The finite-torsor normality argument of §2.3 proves (4.1) over $S$.

Thus

$$
F_A:M_r(A)\longrightarrow M_r(A^{(p)})
\quad\hbox{is injective}. \tag{4.2}
$$

This remains true when supersingular fibres occur. It is generic ordinarity, not ordinarity at every point, that was used.

## 5. Globalizing Frobenius descent

For the generic ordinary fibre, Liedtke and Schröer (2010), Proposition 3.3, identify the following conditions: $j(A_K)\in K^p$; existence of a Frobenius antecedent over $K$; and splitting of the connected–étale extension of $A_K[p]$. Their proof covers characteristics 2 and 3.

The generic antecedent extends over the present normal base. Here is an argument that does not depend on a dimension-one extension theorem for abelian schemes.

Let $\mathcal M=\mathcal M_{1,1,\mathbb F_p}$. The absolute Frobenius $F_{\mathcal M}:\mathcal M\to\mathcal M$ is representable and finite. To check this, choose a finite-type étale atlas $Y\to\mathcal M$. Its Frobenius square is cartesian: relative Frobenius of an étale morphism is an isomorphism. Consequently the base change of $F_{\mathcal M}$ to $Y$ is $F_Y$, which is finite for a finite-type $\mathbb F_p$-scheme. Representability and finiteness descend. The standard Deligne–Mumford property here holds also at 2 and 3: the general Weierstrass atlas is smooth, and infinitesimal automorphisms fixing the origin vanish since $H^0(A,T_A(-0))=0$. The Weierstrass atlas is recorded in Stacks Tag 072T; the relative-Frobenius fact is Tag 0EBS.

Pull back $F_{\mathcal M}$ along the classifying map $S\to\mathcal M$. This produces a finite algebraic space over $S$, hence a finite scheme, representing Frobenius antecedents together with the required isomorphism. A generic antecedent is a rational section of this finite morphism. Normality of $S$ extends that section, by the integral-element argument of §2.3. It gives an elliptic scheme $B/S$ and an isomorphism $B^{(p)}\simeq A$.

Therefore, if $j$ is nonconstant and

$$ s=\max\{a:j\in K^{p^a}\},$$

then there is an elliptic scheme $A_0/S$ with $j(A_0)\notin K^p$ and

$$ E\simeq A_s:=A_0^{(p^s)}. \tag{5.1}$$

The integer $s$ is finite. On a normal projective model of $K$ a nonconstant rational function has a nonzero divisor coefficient somewhere; membership in $K^{p^a}$ makes that coefficient divisible by $p^a$. A function with zero divisor on that model would instead be a constant in the finite constant field. Frobenius antecedents preserve the ordinary/supersingular status of all geometric fibres.

For a constant ordinary $j$ the same argument gives antecedents of every depth, since the finite constant field is perfect.

## 6. Complete proof of the constant-$j$ classification

### 6.1 Ordinary constant $j$

For every $n$, an antecedent of depth $n$ gives an étale subgroup $D_n\subset E[p^n]$ of order $p^n$, namely the kernel of the corresponding $V^n$. The connected subgroup $C_n=E[F^n]$ is of multiplicative type. On every geometric fibre the product map gives an isomorphism, and hence

$$ E[p^n]\simeq C_n\oplus D_n. \tag{6.1}$$

The étale summands are unique and compatible as $n$ varies. Equation (4.1) and Kummer yield

$$ M_r(E)[p^n]\simeq N_rH^1(D_n). \tag{6.2}$$

The exact sequence $0\to D_1\to D_{n+1}\xrightarrow pD_n\to0$ has $H^2(X_r,D_1)=0$ by the additive rank-$p$ resolution (3.1). Therefore multiplication by $p$ from level $n+1$ to level $n$ in (6.2) is surjective, including after normalization. Thus $M_r(E)$ is divisible. Its $p$-torsion has countably infinite dimension by §3.

### 6.2 Supersingular constant $j$

Every fibre is supersingular. In the Tate–Oort descriptions of both $\ker F_E$ and $\ker V_E$, both relevant parameters vanish. This follows fibrewise and then globally because $S$ is reduced. Each kernel is a line-bundle form of $\alpha_p$ and has a resolution $0\to H\to\mathbb V(L)\xrightarrow F\mathbb V(L^{\otimes p})\to0$. Its second cohomology on an affine base vanishes. Hence both Frobenius and Verschiebung are surjective on the normalized first cohomology groups, and their composition $[p]$ is surjective on $M_r(E)$. The normalized first cohomology of $\ker F_E$ injects into $M_r(E)[p]$ by (2.1), and has countably infinite dimension by the monomial calculation.

The classification of divisible torsion groups therefore gives, in both cases,

$$
\boxed{M_r(E)\simeq(\mathbb Q_p/\mathbb Z_p)^{(\aleph_0)}}
\qquad(r\ge1). \tag{6.3}
$$

The reduced quotient is zero in this case. This proof includes nonconstant twists with constant $j$, all positive base dimensions, and $p=2,3$.

## 7. A full-group recursion for nonconstant $j$

Use the antecedent $A_0$ of §5 and write

$$
M_i=M_r(A_i),\quad H_i=\ker(V_i:A_{i+1}\to A_i),
\quad C_i=N_rH^1(H_i).
$$

All $A_i$ are generically ordinary. Equations (3.4) and (4.2) give an injective $F_i:M_i\to M_{i+1}$ and a surjective $V_i:M_{i+1}\to M_i$ with

$$
F_iV_i=p\text{ on }M_{i+1},\qquad V_iF_i=p\text{ on }M_i.
$$

In particular,

$$
M_{i+1}[p]=\ker V_i=C_i,\qquad
pM_{i+1}=F_iM_i. \tag{7.1}
$$

The first equality uses injectivity of $F_i$. It does **not** require ordinary fibres everywhere. Consequently

$$
u_n(M_{i+1})=u_{n-1}(M_i)\quad(n\ge1), \tag{7.2}
$$

and

$$
p^\omega M_s=F_{s-1}\cdots F_0(p^\omega M_0). \tag{7.3}
$$

These identities hold for the actual full groups. They are stronger than an assertion about the dimensions of $M_i[p]$.

## 8. Computed low Ulm invariants

### 8.1 Every twist of depth at least two

Choose the additive description of $H_0$ in (3.1). Put $L_i=F_S^{i*}L$ and $a_i=F_S^{i*}a:L_i\to L_{i+1}$. Then $H_i=H_0^{(p^i)}$ has the corresponding resolution. Write $B_i=\Gamma(S,L_i)\otimes_R I_r$. Thus

$$ C_i=B_{i+1}/(F-a_i)B_i.$$

The map on these cokernels induced by $F_i$ is the $p$th-power map on the coefficient sections and affine monomials. For $i\ge1$, (7.1) gives

$$
u_0(M_{i+1})=
\dim_{\mathbb F_p}
\frac{B_{i+1}}{F(B_i)+a_i(B_i)}. \tag{8.1}
$$

If $E$ is ordinary everywhere, $a_i$ is an isomorphism of line bundles, so (8.1) is zero.

If there is a supersingular fibre, $a_i$ is not an isomorphism. Its coherent cokernel is nonzero and has a nonzero global section because the base is affine. Choose $b\in\Gamma(S,L_{i+1})$ with nonzero class modulo $a_i\Gamma(S,L_i)$. For positive $m$ prime to $p$, the classes $bt_1^m$ in (8.1) are independent. The $F(B_i)$ term has only monomials whose exponent vector is divisible by $p$, and the other term has coefficients in the image of $a_i$. Thus (8.1) has dimension $\aleph_0$.

This computes the extra low-height contribution of a supersingular fibre directly, without replacing the base by its ordinary locus.

### 8.2 The first twist has infinitely many height-zero classes

Assume $j(A_0)\notin K^p$. Then

$$ u_0(M_1)=\aleph_0. \tag{8.2}$$

The exact finite-flat sequence

$$
0\to A_0[F_0]\to A_0[p]\xrightarrow{F_0}H_0\to0
$$

and normalization identify $C_0/F_0M_0[p]$ with the image of its boundary in $N_rH^2(A_0[F_0])$. By (7.1), this quotient is precisely the vector space defining $u_0(M_1)$.

Over a finite separable field extension $L/K$ splitting $H_0$, the sequence is an extension of $\mathbb Z/p$ by $\mu_p$. Its extension class is represented by some $q\in L^*/L^{*p}$. It is nonzero: a separable extension cannot make $j(A_0)$ a $p$th power, and Proposition 3.3 of Liedtke–Schröer detects splitting. Their Theorem 3.4 gives the extension-class interpretation.

Choose any nonzero global target section $b$ in the additive resolution of $H_0$. After trivialization over $L$, the classes represented by $b t_1^m$ become Artin–Schreier classes $[c t_1^m]$ for a fixed $c\in L^*$. Their boundary classes at the generic point are the cyclic symbols

$$ [c t_1^m,q)_p. \tag{8.3}$$

The boundary/cup-product identity here follows by representing the extension by the $\mu_p$-torsor of lifts of $1\in\mathbb Z/p$. The associated obstruction to lifting an Artin–Schreier cocycle is the cyclic algebra with parameter $q$; its vanishing is equivalent to $q$ being a norm from the cyclic extension.

The symbols (8.3), for positive $m$ prime to $p$, are linearly independent over $\mathbb F_p$. For a nonzero finite linear combination let $m$ be its largest exponent and complete at $z=t_1^{-1}=0$. The Artin–Schreier equation has a pole of order $m$, with $p\nmid m$. Its degree-$p$ extension is totally ramified with unchanged residue field: the root has valuation $-m/p$, forcing ramification index $p$. A unit norm from this extension has residue a $p$th power, because every conjugate has the same residue. But $q$ is a unit with non-$p$th-power residue in $L$. It cannot be a norm. This proves independence. For several coordinates one first sets $t_2=\cdots=t_r=0$. Countability proves (8.2).

### 8.3 Consequences already established

For a nonconstant $j$ of inseparability height $s\ge1$:

- If all fibres are ordinary, $u_n(M_s)=0$ for $0\le n<s-1$ and $u_{s-1}(M_s)=\aleph_0$.
- If a supersingular fibre exists, $u_n(M_s)=\aleph_0$ for $0\le n<s$.
- In either case $u_n(M_s)=u_{n-s}(M_0)$ for every $n\ge s$, and (7.3) identifies the unresolved infinite-height subgroup.

These are statements about finite Ulm invariants. They are not yet a claim that $M_s$ is a direct sum of finite cyclic groups.

## 9. Several affine coordinates

The full several-coordinate assertion reduces formally to the one-coordinate classification. Let $S_i=U\times\mathbb A^i$. Successive evaluation maps give

$$
M_r(U,E)\simeq\bigoplus_{i=0}^{r-1}M_1(S_i,E_{S_i}). \tag{9.1}
$$

Each $S_i$ satisfies the original geometric hypotheses. The inseparability height of $j$ does not change in $K(t_1,\ldots,t_i)$: a root of a constant rational function is algebraic over $K$, and $K$ is relatively algebraically closed in a purely transcendental extension. The ordinary and supersingular alternatives do not change under this faithfully flat base change. Each abstract group appearing in the proposed one-coordinate classification is isomorphic to any positive finite direct sum of itself, since all its nonzero multiplicities are $\aleph_0$. Thus no new group-classification obstruction occurs for $r>1$. Formula (6.3) proves the constant-$j$ case outright; the nonconstant case still needs §10.

## 10. Exact boundary of the incomplete step

The remaining problem is confined to the following case:

$$ A/S\text{ generically ordinary},\qquad j(A)\notin K^p.$$

This record has **not** proved either of the required assertions

$$
\text{(H1)}\quad p^\omega M_1(A)=0,
\qquad
\text{(H2)}\quad u_n(M_1(A))=\aleph_0\quad\text{for every }n\ge0. \tag{10.1}
$$

In particular, (8.2) computes $u_0$ of the **first Frobenius twist**, not $u_0$ of the height-zero curve itself. Confusing those groups would silently assume the central missing step.

If (H1) and (H2) were independently established, the countable Prüfer/Ulm classification, (7.2), (7.3), §8, and (9.1) would yield the whole statement, including the precise ordinary cutoff, all low cyclic multiplicities at supersingular fibres, and the reduced-quotient assertion. The present record neither substitutes $M[p]$ for that information nor asserts that unbounded exponent alone suffices.

Routes considered but **not** used as proofs include a description by Artin–Schreier–Witt symbols after Tate uniformization, a conductor bound forcing finite $p$-height, and formal/Cartier-module descriptions of polynomial torsors. No complete compatible all-level argument was obtained from those ideas. A single-level cyclic-symbol calculation does not establish (H1) or all of (H2).

## 11. Independent controls and a false inference

The delivered standard-library script `p01_elliptic_fresh_finite_controls.py` enumerates elements of finite groups $\prod_i\mathbb Z/p^{a_i}$, computes $p^nG$ and their $p$-torsion as actual sets, and extracts the quotient dimensions. It checks the indexing convention and the shift of finite Ulm invariants under the $p$-image. It includes a deliberately false control: equality of group order and $p$-torsion dimension does not identify a group. The examples

$$
\mathbb Z/p\oplus\mathbb Z/p^3,
\qquad
(\mathbb Z/p^2)^2
$$

have the same order and the same $p$-torsion dimension, but finite Ulm profiles $(1,0,1)$ and $(0,2)$. The script tests $p=2,3,5$ and must reject the false claim. Its clean-run log is delivered separately. It requires no files beyond the delivered script and no packages beyond the Python standard library. These controls check group bookkeeping only.

There is also a fully explicit infinite abstract false control against replacing (H1) by reducedness. Let

$$
G=\langle x,y_1,y_2,\ldots\mid px=0,\ p^ny_n=x\ (n\ge1)\rangle.
$$

This is a countable torsion $p$-group. The element $x$ is nonzero, as shown by the homomorphism to $\mathbb Q_p/\mathbb Z_p$ sending $x\mapsto1/p$ and $y_n\mapsto1/p^{n+1}$. It has infinite height. Also

$$ G/\langle x\rangle\simeq\bigoplus_{n\ge1}\mathbb Z/p^n,$$

so $p^\omega G\subseteq\langle x\rangle$, while the defining relations give the reverse inclusion. Thus $p^\omega G=\langle x\rangle\simeq\mathbb Z/p$. Every divisible subgroup lies in $p^\omega G$, whose only divisible subgroup is zero. Hence $G$ is reduced but is not a direct sum of finite cyclic groups. This independently demonstrates why an assertion only about the maximal divisible subgroup would leave a genuine logical gap.

## 12. Sources, exact locators, and approach origins

The proof architecture in §§2–9 was reconstructed from rigidity, finite-torsor normality, Frobenius/Verschiebung, and the definition of the Ulm filtration. The monomial independence and local norm arguments are supplied in the text, rather than invoked as unnamed classification results.

1. **Tate, J., & Oort, F. (1970).** Group schemes of prime order. *Annales scientifiques de l’École Normale Supérieure, 4e série, 3*(1), 1–21. https://doi.org/10.24033/asens.1186. Primary PDF opened: https://www.numdam.org/item/ASENS_1970_4_3_1_1_0.pdf. Exact used locators: Theorem 2, printed p. 12; §2, Remarks 1–3, printed pp. 14–15; Remark 4 on $p=2$, printed p. 15. Used for the rank-$p$ line-bundle description and its Frobenius/Cartier-duality interpretation.

2. **Liedtke, C., & Schröer, S. (2010).** The Néron model over the Igusa curves. *Journal of Number Theory, 130*(10), 2157–2197. https://doi.org/10.1016/j.jnt.2010.03.016. Author's revised primary PDF opened: https://www.math.uni-duesseldorf.de/~schroeer/publications_pdf/p-torsion-resubmit.pdf (dated 14 March 2010). Exact used locators in that PDF: Proposition 3.3, printed p. 13; Theorem 3.4, printed p. 14; Lemma 9.3, printed p. 25. Used for the generic $j$/Frobenius/splitting criterion and the extension-class interpretation, including small characteristic. The global extension in §5 is an additional argument in this attempt.

3. **The Stacks Project Authors. (2026).** *The Stacks Project*. Primary project pages checked: Tag 0AF8, Remark 110.74.2 and Lemma 110.74.3, https://stacks.math.columbia.edu/tag/0AF8; Tag 0A3J, Lemma 59.63.1, https://stacks.math.columbia.edu/tag/0A3J; Tags 04DY/03SI for topological invariance, https://stacks.math.columbia.edu/tag/04DY and https://stacks.math.columbia.edu/tag/03SI; Tag 072T, Lemma 105.6.1, https://stacks.math.columbia.edu/tag/072T; Tag 0EBS, Lemma 41.14.3, https://stacks.math.columbia.edu/tag/0EBS. Accessed 6 December 2026. Used as exact checks of the standard supporting facts specified in the body. The degree-one arguments were also reconstructed explicitly.

4. **Artin, M., Grothendieck, A., & Verdier, J.-L. (Eds.). (1973).** *Théorie des topos et cohomologie étale des schémas, Tome 3* (SGA 4, Lecture Notes in Mathematics 305). Springer. Exact background locator: Exposé XV, Corollary 2.2. The original source scan was not opened; a secondary transcription/search result confirmed the numbering. It is not being represented as a line-by-line primary-source check.

5. **Creutz, B., & Voloch, J. F. (2017).** Local-global principles for Weil–Châtelet divisibility in positive characteristic. *Mathematical Proceedings of the Cambridge Philosophical Society, 163*(2), 357–367. https://doi.org/10.1017/S0305004117000032. Primary author PDF opened: https://www.math.canterbury.ac.nz/~b.creutz/Papers/WCDivp.pdf. Remark 6, printed p. 3, was examined as a possible source for a height-zero descent approach. It is **not** used to infer (10.1).

6. **Zou, H. (2026, December 1).** *Rational multisections and unirationality of supersingular K3 surfaces* [Public manuscript]. https://www.math.uni-bielefeld.de/~hzou/papers/unirationality/. Lemma 3.1 was opened after root supplied it as a public-source lead. It concerns a fixed finite separable splitting extension of $l(t)$ over algebraically closed $l$. It is **not** used in the present proof, and its finiteness statement does not by itself settle (10.1).

The finite controls and the infinite reduced-group counterexample in §11 originate in this independent attempt. No finite computation is claimed to validate an infinite geometric classification.

## Freeze conclusion

**Proved here:** the basic countable $p$-primary assertion; the entire constant-$j$ branch; the global Frobenius-descent reduction; all twist recursions; the stated low finite Ulm invariants for $s\ge1$; and the formal reduction from several coordinates to one.

**Unproved here:** (H1) and (H2) of (10.1), and therefore the complete nonconstant-$j$ direct-sum classification and the boundedness characterization of its reduced quotient. No counterexample to the manuscript statement has been established.
