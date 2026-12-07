# Relative unit-cup criterion: independent check of a strengthening

**Date:** 6 December 2026. **Status:** mathematically valid on this targeted independent check; no manuscript or merged-draft file was edited. This check is a new argument about the proposed strengthening after exposure to the original proofs, not a statement-only reconstruction of the paper. Root and the whole-paper referee should record their separate checks of the strengthened statement.

## Strongest natural statement

Let $S$ and $X$ be finite-type $\mathbb F_p$-schemes and let $f:X\to S$ be any morphism. Write

\[
 R=\mathbb Z[1/p],\qquad D=(\mathbb Q/\mathbb Z)[p'],\qquad
 U_Y=\Gamma(Y,\mathcal O_Y^\times),\qquad
 T_Y=\operatorname{Br}(Y)[p'],
\]

\[
 B_Y=H^2_{\mathrm{et}}(Y,\mathbb G_m)\otimes R,
 \qquad C_Y=\operatorname{im}(c_Y:U_Y\otimes D\longrightarrow B_Y).
\]

Assume the equivalent universal conditions of Theorem D (old Theorem B), in particular the surface condition $\mathsf T_p$. Then the following four conditions are equivalent:

1. $\operatorname{coker}(T_S\xrightarrow{f^*}T_X)$ is finite.
2. $B_X/f^*B_S$ is finitely generated over $R$.
3. $f^*C_S=C_X$.
4. $\operatorname{coker}(U_S\xrightarrow{f^*}U_X)$ is a torsion abelian group.

Condition 4 is equivalently surjectivity of $U_S\otimes\mathbb Q\to U_X\otimes\mathbb Q$. In multiplicative language, **every global unit on $X$ has a positive integral power pulled back from a global unit on $S$**. No uniform exponent is required in this wording, though the finite-rank unit lattices give a uniform exponent after discarding unit torsion.

The equivalence of conditions 3 and 4 uses no Tate conjecture. The equivalence of all four only needs the two local hypotheses that $B_S/C_S$ and $B_X/C_X$ are finitely generated over $R$; the universal theorem supplies those hypotheses for every $S$ and $X$.

## Complete proof

Naturality gives $f^*C_S\subseteq C_X$. Both groups are divisible prime-to-$p$ torsion groups. Images and quotients of divisible groups are divisible. A finitely generated $R$-module has no nonzero divisible subgroup: its torsion subgroup is finite, while in its free part $R^r$ an element divisible by arbitrarily high powers of a fixed prime $\ell\ne p$ must vanish. A divisible subgroup of the remaining finite torsion group also vanishes.

Under $\mathsf T_p$, the original universal theorem gives $B_Y/C_Y$ finitely generated and $T_Y/C_Y$ finite, for $Y=S,X$.

**3 implies 1 and 2.** If $C_X=f^*C_S$, then $C_X\subseteq f^*T_S\subseteq f^*B_S$. Therefore $T_X/C_X$ surjects onto $T_X/f^*T_S$, and $B_X/C_X$ surjects onto $B_X/f^*B_S$. These are respectively finite and finitely generated.

**1 implies 3.** The image of $C_X$ in the finite group $T_X/f^*T_S$ is divisible, hence zero. Thus $C_X\subseteq f^*T_S$. The divisible group $C_X/f^*C_S$ is now a subgroup of

\[
 f^*T_S/f^*C_S,
\]

which is a quotient of the finite group $T_S/C_S$. Hence $C_X/f^*C_S=0$.

**2 implies 3.** The image of $C_X$ in the finitely generated $R$-module $B_X/f^*B_S$ is divisible, hence zero. Thus $C_X\subseteq f^*B_S$. Consequently the divisible group $C_X/f^*C_S$ embeds in the finitely generated $R$-module

\[
 f^*B_S/f^*C_S,
\]

which is a quotient of $B_S/C_S$. It is therefore zero. This argument uses the full image of $B_S$ and does **not** assume that a torsion image comes from a torsion element of $B_S$.

**4 implies 3, without $\mathsf T_p$.** A torsion group tensored with a divisible group is zero. Right exactness of tensor product therefore makes $U_S\otimes D\to U_X\otimes D$ surjective. Naturality of the cup maps gives $f^*C_S=C_X$.

**3 implies 4, without $\mathsf T_p$.** Put $V=U_X\otimes D$ and $J=\operatorname{im}(U_S\otimes D\to V)$. By the unconditional unit-cup lemma (merged Lemma 12.1, original Lemma 6.1), $K=\ker(c_X)$ is finite. If condition 3 holds, then $c_X(J)=c_X(V)$, so $V=J+K$. Thus $V/J$ is a quotient of the finite group $K$. It is also a quotient of the divisible group $V$, so it is zero.

To recover the integral unit condition from this tensor statement, use the finite free unit lattices $\Lambda_Y=U_Y/(U_Y)_{\mathrm{tors}}$. The canonical maps identify $U_Y\otimes D$ with $\Lambda_Y\otimes D$. If $\Lambda=\operatorname{coker}(\Lambda_S\to\Lambda_X)$ has rank $r$, then

\[
 V/J\simeq\Lambda\otimes D\simeq D^r.
\]

Its vanishing forces $r=0$. Hence $U_S\otimes\mathbb Q\to U_X\otimes\mathbb Q$ is surjective, which is exactly that $\operatorname{coker}(U_S\to U_X)$ is torsion. This proves all four equivalences.

## Independent exact controls and boundary cases

### A nonisomorphic unit map that satisfies the criterion

For $f:\mathbb G_m\to\mathbb G_m$ given by $t\mapsto z^n$, with $n\ge1$, the map of unit lattices is multiplication by $n$ on $\mathbb Z$. Its cokernel is $\mathbb Z/n\mathbb Z$, including when $p\mid n$. On arithmetic cups the map is multiplication by $n$ on $D$, which is surjective. Thus the original assumption of an isomorphism on global units excludes valid examples whenever $n>1$.

As a concrete check, for $p=2,n=3$, a target cup parameter $a/3^m$ has preimage $a/3^{m+1}$. On primary components at primes different from 3, multiplication by 3 is an automorphism. This also supplies a negative control for an incorrect finite-level test: multiplication by 3 on $\mathbb Z/3^m\mathbb Z$ is not surjective, although it is surjective on $\mathbb Q_3/\mathbb Z_3$. The criterion concerns the divisible direct limit.

### Rank deficiency must fail

For the structure morphism $\mathbb G_m\to\operatorname{Spec}\mathbb F_p$, the base has no unit lattice and the target has unit lattice $\mathbb Z$. The arithmetic cup of $t$ has residue $-\chi$ at $t=0$ in the convention already fixed in the paper. Thus these cups give an injected copy of $D$ in $\operatorname{Br}(\mathbb G_m)[p']$, while the finite field has zero Brauer group. The relative Brauer cokernel is infinite, and the localized relative group contains a nonzero divisible subgroup. Both finiteness conclusions fail, without any use of $\mathsf T_p$.

### Infinite torsion in the unit cokernel is allowed

For $\operatorname{Spec}\mathbb F_p[t,\epsilon]/(\epsilon^2)\to\operatorname{Spec}\mathbb F_p[t]$, the extra units are $1+\epsilon\mathbb F_p[t]$. They form an infinite group killed by $p$. Their tensor product with $D$ is zero, so the criterion holds. Replacing “torsion” by “finite” would unnecessarily exclude this nonreduced example.

### Nontorsion source elements can map to torsion

Take $R=\mathbb Z[1/2]$. An $R$-linear map $R\to\mathbb Q_3/\mathbb Z_3$ can send 1 to an element of order 9: denominators that are powers of 2 act invertibly on that finite group. Thus it is false that every torsion image must arise from source torsion. Nevertheless its image has order 9 and cannot exhaust $\mathbb Q_3/\mathbb Z_3$. The proof of 2 implies 3 handles this precisely through the finitely generated quotient $f^*B_S/f^*C_S$.

The source finiteness hypothesis is essential to that inference. Without it, let $B_S=R[1/3]$, $C_S=0$, $B_X=C_X=R[1/3]/R\simeq\mathbb Q_3/\mathbb Z_3$, and let $f^*$ be the quotient map. Then $B_X/f^*B_S=0$ is finitely generated but $f^*C_S\ne C_X$. This is an abstract module control, not a claimed geometric counterexample under $\mathsf T_p$; it violates exactly the required finite generation of $B_S/C_S$.

## Consequences for editing and audit classification

The old equal-units assertion is correct but not sharp. Replacing it by the four-condition criterion is a **mathematical strengthening**, not repair of a false theorem. All original cases remain included, especially smooth proper families with geometrically connected fibres. A separate theorem or corollary can state the criterion without changing the universal equivalences themselves.

Under the universal hypothesis, $C_Y$ is also the maximal divisible subgroup of both $T_Y$ and $B_Y$: it is divisible and the corresponding quotients have no nonzero divisible subgroup. Condition 3 therefore has an intrinsic interpretation as surjectivity on these maximal divisible subgroups.

No additional external theorem or bibliography entry is needed. The decisive inputs already proved in the paper are the finite unit-cup kernel, the finite unit lattices, and the universal finite-generation/finiteness conclusions. Any integrated strengthened statement needs its own statement-table row and independent final-referee check; the old equal-units statement should remain explicitly identified as valid but strengthened.

## Integrated-text verification

The exact merged TeX was read after root integrated the strengthening; its SHA-256 at this check was `bd633fa0f2d98a94af5e6f2437d6f3cd9fc172614c0a67bb1e25fb2de875356f`. The checked passages are Theorem D conditions (a)–(d), the unconditional (c)–(d) sentence, the power-map explanation, the complete proof of Theorem D, and the fixed-prime corollary and its final deduction from Theorem D. Verdict: **PASS**. The argument correctly retains the full source module when source classes of infinite order map to torsion. Root separately reported that the whole-paper referee checked the strengthening.

The newly inserted definition before Lemma 13.1 was also checked against Bhatt–Scholze Definition 2.1 (printed p.4), and Definitions 3.1–3.2 (printed p.10). The required valuation-ring extension is injective and local; this is equivalent to faithful flatness for such an inclusion. Merely injective would be insufficient, since the nonlocal inclusion of a nonfield valuation ring into its fraction field would permit the generic point alone to cover its spectrum. The finite-type proof and the perfection argument are unchanged.

A proposed insertion fragment is retained only as an audit artifact; it was not inserted into the manuscript by this checker. The integrated version is the theorem extension written by root and checked above. A final PDF rebuild and assigned-page visual reinspection remain pending.
