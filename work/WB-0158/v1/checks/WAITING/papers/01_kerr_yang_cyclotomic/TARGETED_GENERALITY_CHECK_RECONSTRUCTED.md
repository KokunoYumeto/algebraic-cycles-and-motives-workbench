# Paper 01 — Targeted generality and complete admissibility check

**Checker:** GPT-6 Astra Pro; inherited reasoning effort not exposed.  
**Date:** 2026-12-06 UTC.  
**Status:** Non-byte-identical reconstruction after the execution environment was replaced. This reconstructs the completed, exposed targeted check; it is not a new blinded audit. No manuscript has been edited by this agent.

## 1. Provenance, scope, and verdict

The original statement-only attempt preceded this targeted check. The parent then asked whether the geometric assertion and admissibility hold over every field, including characteristics dividing the exponents. The completed original targeted report had SHA-256

    bb76afd72d69e79f70b273602172553759cbb950eb75619f702a5e99e74bef98

Its literal bytes were lost. The present file reconstructs the arguments and records them in full. Historical acceptance of the integrated Lemma 3.3 and unconditional Theorem A applied to candidate SHA-256

    6436a0c3fb57a3bd5cd16695f98d7725c0c0aea89c04ad470b89dc8e7cbacab2

and is not an acceptance hash for a newly rebuilt manuscript.

The recovered original source, read to check its statements and displayed tuples, is

    /tmp/audit_geometry_inputs/unpacked/WAITING/papers/01_kerr_yang_cyclotomic/source/VOL_III_A_MOTIVES_papers_cyclotomic.tex

Its SHA-256 was freshly verified as

    e563a3e64234b78c21bf259c7c9e92c0f262d5a90c906ae2a2138bdc547b31c7

The result is affirmative: for any field \(F\), any \(N\geq1\), and any \(\xi\in F\) with \(\xi^N=1\), all the displayed source graphs are admissible with their reduced graph structures, every second correction is degenerate, and the specified nondegenerate boundary prime has coefficient \(+1/(n-3)\). Rational cycle coefficients are used. Primitivity and characteristic zero are unnecessary.

**Actual check type:** Independent algebraic proof of the strengthened statement, followed historically by a targeted manuscript-passages comparison. The proof below treats closures, all faces, multiplicities relevant to the coefficient, and characteristic-dependent concerns. No finite computation substitutes for a universal admissibility argument. No formal proof assistant was run for this claim.

## 2. Conventions and models

Put \(\square=\mathbf P^1_F\setminus\{1\}\), \(r=n-2\geq2\), and

\[
h(t)=\frac{t}{t-1},\qquad
T_k=\prod_{j=1}^k t_j,\qquad
a_j=t_j^N,\qquad P_k=T_k^N.
\]

A tuple means the reduced closure of its rational image, restricted to the displayed cube. Its ordered differential is

\[
\partial=\sum_j(-1)^{j-1}(\partial_j^0-\partial_j^\infty).
\]

No alternating projection or reordering is made after omitting a coordinate. A prime is degenerate precisely when it is a pullback under some coordinate projection, equivalently a product with the omitted cube.

The coordinate transformation \(h\) is an involutive automorphism of \(\mathbf P^1\). Its matrix has determinant \(-1\), a unit over every field, including characteristic two. Its restriction identifies \(\mathbf A^1_t\) with \(\square\); explicitly \(t=h(h(t))\). Thus every first-block cube coordinate recovers a finite parameter \(t_j\) on the entire closure. This observation is essential: it rules out apparent exceptional strata at \(t_j=\infty\), because these would have \(h(t_j)=1\), outside the cube.

The source tuples are those of Kerr and Yang (2018, §4D, p. 187). To avoid overloading the surviving-prime notation, define the unweighted first-correction model

\[
X_k=\left(h(t_1),\ldots,h(t_k),B_k,C_k,D_1,\ldots,D_k,E_k\right),
\tag{2.1}
\]

where

\[
B_k=(1-\xi T_k)^{-1},\quad
C_k=\frac{\prod_{j=1}^k(u-a_j)}
{(u-P_k)(u-1)^{k-1}},\quad
D_j=a_j/u,\quad E_k=u/P_k.
\tag{2.2}
\]

The first correction is \((-1)^{n-1}X_r/(n-3)\). The leading graph is

\[
Z=\left(h(s_1),\ldots,h(s_{r+1}),
1-\xi\prod s_j,s_1^N,\ldots,s_{r+1}^N\right).
\tag{2.3}
\]

The second corrections are treated in §5; their homogeneity reduces them to \(X_{r-1}\) and the surviving prime.

## 3. The surviving prime: exact closure and every face

### 3.1 A closed graph model

Let

\[
\mathcal T_\xi=\{(t_1,\ldots,t_r)\in\mathbf G_m^r:
\xi T_r=1\}\cong\mathbf G_m^{r-1}.
\]

Since \(\xi^N=1\), one has \(\prod a_j=P_r=1\) on this torus. Set

\[
A=\frac{\prod_{j=1}^r(u-a_j)}{(u-1)^r},\qquad
q_j=a_j/u.
\]

The claimed prime is

\[
S=\left(h(t_1),\ldots,h(t_r),A,q_1,\ldots,q_r,u\right),
\qquad \xi T_r=1.
\tag{3.1}
\]

The relation \(\xi T_r=1\) is closed in the recovered finite \(t\)-coordinates, so it remains true throughout the closure. It forces all \(t_j\), and hence all \(a_j\), to be units. There are consequently no surviving strata where some \(t_j=0\).

Write \(u=[U:V]\). On \(\mathcal T_\xi\times\square_u\), the remaining coordinates are genuine morphisms to \(\mathbf P^1\):

\[
A=\left[\prod_j(U-a_jV):(U-V)^r\right],
\qquad q_j=[a_jV:U].
\tag{3.2}
\]

For \(A\), the denominator is nonzero on \(\square_u\); for \(q_j\), simultaneous vanishing would require \(U=V=0\), since \(a_j\) is a unit. Thus these are base-point-free on the indicated base. Their graph is closed. Restricting that graph to the other cube coordinates therefore gives exactly the closure meant in (3.1), with no extra components from rational-map indeterminacy.

At \(u=0\), one has \(A=\prod a_j=1\); at \(u=\infty\), the equal leading terms give \(A=1\). These loci are removed by the cube condition. The locus \(u=a_j\) is removed by \(q_j=1\). The locus \(u=1\) was already removed by the last coordinate.

For an explicit affine description put

\[
H=\prod_j(u-a_j)-(u-1)^r.
\]

Then \(S\) is isomorphic to

\[
\operatorname{Spec}
\left(
\frac{F[t_1^{\pm1},\ldots,t_r^{\pm1},u]}
{(\xi T_r-1)}
\right)
\left[
\frac1{u(u-1)H\prod_j(u-a_j)}
\right].
\tag{3.3}
\]

This description handles scheme-theoretic boundary restrictions as well as the reduced support.

The localization is nonempty. For instance, substitute
\(t_1=x,\ t_2=\xi^{-1}/x,\ t_3=\cdots=t_r=1\). Direct algebra gives

\[
A-1=-\frac{u(x^N-1)^2}{x^N(u-1)^2}.
\tag{3.4}
\]

This rational function is nonzero over every field. In particular \(H\) is a nonzero element of the torus polynomial ring. The other inverted factors are also nonzero. Therefore \(S\) is a nonempty smooth geometrically integral variety of dimension \(r\), and has codimension \(r+2=n\) in \(\square^{2r+2}\). Nonempty here is a scheme-theoretic assertion; it does not assert existence of an \(F\)-rational point for every finite \(F\).

### 3.2 Complete face classification

The only faces of \(S\) that can be nonempty are initial-coordinate infinity faces.

| Coordinate face | Reason |
|---|---|
| \(h(t_j)=0\) | Would force \(t_j=0\), incompatible with \(\xi T_r=1\). |
| \(h(t_j)=\infty\) | Exactly \(t_j=1\); these are the potentially nonempty faces. |
| \(A=0\) | Would force \(u=a_j\) for some \(j\), hence \(q_j=1\), excluded. |
| \(A=\infty\) | Would force \(u=1\), excluded by the last coordinate. |
| \(q_j=0\) or \(\infty\) | Would force \(u=\infty\) or \(0\), respectively, where \(A=1\). |
| \(u=0\) or \(\infty\) | Again \(A=1\), excluded. |

Let \(I\subseteq\{1,\ldots,r\}\) and \(s=|I|\). Intersecting the infinity faces indexed by \(I\) imposes \(t_i=1\) for \(i\in I\).

If \(s\leq r-2\), the remaining \(l=r-s\geq2\) parameters satisfy one product equation. The resulting face is an open subset of
\(\mathbf G_m^{\,l-1}\times\mathbf A^1\), of dimension \(l=r-s\). It is nonempty by the same two-variable specialization as (3.4), applied to two remaining parameters. The fixed parameters contribute powers of \(u-1\), which can be cancelled because \(u-1\) is a unit in (3.3). The face is smooth and geometrically integral.

If \(s=r-1\), the last parameter is forced to be \(\xi^{-1}\). All \(a_j\) are then \(1\), so \(A=1\) and the face is empty. If \(s=r\), the product equation is inconsistent unless \(\xi=1\); in that case again all \(a_j=1\), and the face is empty. In the coordinate ring description, these statements say that an inverted element \(H\) becomes zero. Thus nilpotent or embedded remnants cannot survive the localization.

These dimensions are exactly those required for proper intersection with every face. The equations \(t_i-1\), for the nonempty intersections, are independent parameters on the relevant product torus. For a first-coordinate infinity divisor the local coordinate is
\(1/h(t_i)=(t_i-1)/t_i\), with unit denominator, so its multiplicity is one.

This proves full admissibility of \(S\), including all simultaneous faces and the closure's exceptional loci.

### 3.3 Nondegeneracy

Omission of any one coordinate retains the function field of \(S\).

- If \(h(t_i)\) is omitted, the other initial coordinates recover all other \(t_j\), and \(\xi T_r=1\) recovers \(t_i\).
- If \(A\) or a \(q_i\) is omitted, the initial block and \(u\) recover it by its formula.
- If \(u\) is omitted, recover it as \(a_1/q_1\).

Hence every coordinate projection is generically one-to-one onto its image. A product with a missing cube has a one-dimensional generic fiber under that projection. Therefore \(S\) is nondegenerate. This argument uses no extraction of \(N\)-th roots and introduces no inseparable degree.

## 4. Complete admissibility of the first-correction model

### 4.1 Exact parameter space and absence of exceptional components

Assume first \(k\geq2\). The first block recovers finite \(t_j\). The regular projective map
\(B_k=[1:1-\xi T_k]\) equals \(1\) precisely at \(T_k=0\); since the cube excludes that value, every \(t_j\) is a unit throughout the graph.

The final coordinate recovers \(u=E_kP_k\) as a \(\mathbf P^1\)-valued parameter, because \(P_k\) is a unit. The conditions \(E_k\neq1\) and \(D_j\neq1\) exclude

\[
u=P_k,\qquad u=a_j\quad(1\leq j\leq k).
\tag{4.1}
\]

On this open subset of \(\mathbf G_m^k\times\mathbf P^1_u\), the projective numerator of \(C_k\) is nowhere zero. Its projective denominator can vanish only at \(u=1\), since \(u=P_k\) has been removed. There is consequently no base point of \(C_k\), including where some \(a_j\) or \(P_k\) is \(1\): at such a point \(u=1\) is already excluded by (4.1). All coordinate maps are morphisms on this base, and the closure in the cube is precisely their graph with \(C_k=1\) removed.

At \(u=0\), numerator and denominator of \(C_k\) both equal \((-1)^kP_k\); at \(u=\infty\), both have leading coefficient one. Thus \(C_k=1\) at both endpoints, and neither endpoint survives.

The open graph is nonempty. The difference between numerator and denominator of \(C_k\), evaluated at \(u=a_1\), is

\[
-(a_1-P_k)(a_1-1)^{k-1},
\]

a nonzero Laurent polynomial for \(k\geq2\). Therefore \(C_k\) is not identically \(1\). The source is a smooth geometrically integral open subset of a parameter space of dimension \(k+1\), and the recovered parameters make its map to the graph an isomorphism.

If \(k=1\), then \(P_1=a_1\) and \(C_1=1\) as a rational function. Its image misses the cube altogether: \(X_1\) is empty. It is not a separate exceptional component at the cancelled factors.

### 4.2 Every face and intersection

The full list is as follows. In the first two rows, \(s\) distinct initial-coordinate infinity conditions are imposed and \(l=k-s\).

| Face conditions | Result |
|---|---|
| Only \(s\) initial infinities \(t_i=1\) | A nonempty smooth open set of dimension \(k+1-s\) if \(l\geq2\); empty if \(l\leq1\). |
| \(B_k=\infty\), together with \(s\) initial infinities | A nonempty smooth open set of dimension \(k-s\) if \(l\geq2\); empty if \(l\leq1\). |
| \(C_k=\infty\) alone | \(u=1\), with all \(a_j\neq1\) and \(P_k\neq1\); dimension \(k\); divisor multiplicity \(k-1\). |
| \(C_k=\infty\) and any other face | Empty. |
| Any other zero or infinity face | Empty. |

For completeness, each assertion follows directly from the exact graph model.

The first-coordinate zero faces force \(t_j=0\), already excluded. The zero face of \(B_k\) cannot occur because its projective numerator is \(1\). Its infinity face is the reduced divisor \(\xi T_k=1\); there \(P_k=1\), and the tuple after deletion is the surviving-prime model \(S\) with \(r=k\).

For \(s>0\) initial infinities, the fixed ratio entries are \(1/u\), which themselves exclude \(u=1\). Cancelling the now-invertible factors \(u-1\) reduces the central function to that of \(X_l\), with additional \(1/u\) coordinates. This proves the first row and excludes cancellation-generated strata. Adding \(B_k=\infty\) similarly reduces to \(S_l\), with additional \(1/u\) entries, proving the second row. When \(l=1\), the central coordinate is identically \(1\); when \(l=0\), it is again \(1\) if the constraints are consistent. The relevant localized coordinate ring is then zero.

The central zero face is impossible because every factor \(u-a_j\) was excluded by a ratio entry. The central infinity face is exactly \(u=1\). Conditions (4.1) there require all \(a_j\neq1\) and \(P_k\neq1\). These exclude every initial infinity and the infinity of \(B_k\). None of the ratio or final coordinates is a face there. Its numerator and \(u-P_k\) are units, so the pole order is exactly \(k-1\), with no change in characteristic dividing \(k-1\).

Finally the zeros and poles of the ratios and final coordinate can occur only at \(u=0,\infty\), which were removed by \(C_k=1\). This exhausts every coordinate and every possible simultaneous face.

Thus \(X_k\) is admissible. For \(k=r\), it has dimension \(r+1\) in \(\square^{2r+3}\), hence codimension \(r+2=n\).

## 5. Leading graph and all second corrections

### 5.1 Leading graph

In (2.3) the first block makes all \(s_j\) finite. The middle coordinate being different from \(1\) forces \(\prod s_j\neq0\), so all \(s_j\) are units. Each power coordinate is different from \(1\), excluding \(s_j^N=1\), in particular \(s_j=1\).

Consequently all initial and power coordinates avoid both faces. The central coordinate is finite, and its only face is its zero divisor

\[
\xi\prod_{j=1}^{r+1}s_j=1.
\]

This divisor is smooth and reduced: the derivative with respect to any \(s_i\) is a unit. It has dimension \(r\), and no further faces. The graph has dimension \(r+1\) and codimension \(n\), so it is admissible.

### 5.2 Ordinary second corrections

Put \(k=r-1=n-3\) and substitute \(u=wv\). In each ordinary second correction all entries except the last become independent of \(v\). The central function becomes

\[
\frac{\prod_{j=1}^{k}(w-a_j)}
{(w-P_k)(w-1)^{k-1}},
\]

the ratio entries become \(a_j/w\), the inserted entry is \(1/w\), and the final nonfree entry is \(w/P_k\). Thus its base is \(X_k\), with an extra \(1/w\) inserted in the specified ordered position. The last coordinate \(v-1\) is free.

The extra coordinate has no zero or infinity on \(X_k\), because \(w=0,\infty\) were already excluded there. Its excluded value \(1\) removes \(w=1\), including the central pole face. All remaining faces are open subsets of the proper faces classified in §4. Adding this coordinate therefore preserves admissibility at the new codimension. For \(k=1\), the central coordinate is identically \(1\), so the entire graph is empty.

The substitution need only be birational on a dense parameter open. The closure of its image is the product of this base with the final cube, since the nonfinal entries are independent of \(v\). The translation \(v\mapsto v-1\) is an automorphism of \(\mathbf P^1\) in every characteristic. This also accounts for possible \(v=0,\infty\) closure loci, rather than silently discarding them.

### 5.3 Special second correction

The special central entry becomes

\[
\frac{(w-P_k^{-1})\prod_{j=1}^k(w-a_j)}{(w-1)^r}.
\]

Set

\[
t_r=(\xi T_k)^{-1}.
\]

Then

\[
h(t_r)=(1-\xi T_k)^{-1},\qquad
t_r^N=P_k^{-1},\qquad \xi T_r=1.
\]

Its nonfinal ordered tuple is exactly \(S\), with \(u=w\):

\[
\left(h(t_1),\ldots,h(t_k),h(t_r),
A,a_1/w,\ldots,a_k/w,P_k^{-1}/w,w\right).
\]

The special second correction is therefore literally \(S\times\square\), with last coordinate \(v-1\). It is admissible by §3.

Every second correction is degenerate. Its two last-coordinate faces are the same base with multiplicity one, and their signed contributions cancel. Its other faces retain the free last cube and are degenerate. In particular, both last faces of the special correction are \(S\). It would be false to claim that no other individual face equals \(S\); the correct statement is that these two appearances cancel.

## 6. The boundary coefficient and exclusion of cancellation

The coordinate \(B_r\) is in slot \(r+1=n-1\). Its infinity face is \(\xi T_r=1\). The local equation \(1-\xi T_r\) has a unit partial derivative on the torus, so the divisor is reduced and has multiplicity one. The recovered parameters show that the parametrization has generic degree one. Its face is exactly \(S\).

The infinity-face sign is \((-1)^{r+1}=(-1)^{n-1}\). Multiplication by the first correction's scalar gives

\[
\frac{(-1)^{n-1}}{n-3}\,(-1)^{n-1}
=\frac1{n-3}.
\tag{6.1}
\]

There are only three other types to exclude, by the complete admissibility classification.

**An initial-coordinate infinity of \(X_r\).** After deleting such a coordinate, \(B_r\) occupies slot \(r\). The final \(r+1\) entries obey

\[
E_r^{\,r}\prod_{j=1}^rD_j
=P_r^{\,1-r}
=(1-1/B_r)^{N(1-r)}.
\tag{6.2}
\]

On \(S\), the left side in those positions equals \(1\), while \(B_r\)'s position is occupied by \(h(t_r)\). The right side would equal \(t_r^{N(r-1)}\), a nonconstant Laurent monomial on \(\mathcal T_\xi\). Thus the prime cannot be \(S\). This argument remains valid if the derivative of that monomial vanishes in positive characteristic.

**The central infinity of \(X_r\).** After deletion, the first block still recovers \(t_1,\ldots,t_r\), and \(B_r\) is in the central position of \(S\). At the generic point of \(S\), \(\xi T_r=1\), so the projective relation for \(B_r\) forces it to be infinity. The central coordinate \(A\) of \(S\) is finite. Thus these primes are different. Equivalently, the actual central-pole face has \(P_r\neq1\), whereas \(P_r=1\) on \(S\).

**The only face of the leading graph.** After deleting its central zero coordinate, its first \(r\) entries recover \(s_1,\ldots,s_r\). If its prime were \(S\), their \(N\)-th-power product would be \(1\). The leading-face relation \(\xi\prod_{j=1}^{r+1}s_j=1\) would then give \(s_{r+1}^N=1\), contradicting that the last power coordinate lies in the cube.

The second corrections contribute zero in the ordinary degeneracy quotient, as proved in §5. Since \(S\) is nondegenerate, it remains a basis prime there. Equation (6.1) is consequently its nonzero coefficient in the boundary.

## 7. Exact strengthening available for the manuscript

The following wording is justified by the preceding proof:

> Let \(F\) be any field, let \(n\geq4\) and \(N\geq1\), and let \(\xi\in F\) satisfy \(\xi^N=1\). Use ordinary rational cubical precycles and the ordered differential \(\sum_j(-1)^{j-1}(\partial_j^0-\partial_j^\infty)\). Every nonempty graph in the displayed uniform formula is an admissible codimension-\(n\) precycle. The prime \(S\) of (3.1) is admissible and nondegenerate, and has coefficient \(+1/(n-3)\) in the boundary of that formula. Hence the formula is not a closed precycle.

An accompanying source-admissibility lemma can use the complete face tables in §§3–5. It requires no conditional phrase about taking the graphs to be admissible.

The integer \(n-3\) occurs in the coefficient group \(\mathbf Q\), not as an element to invert in \(F\). A field characteristic dividing \(n-3\), \(r\), or \(N\) does not invalidate (6.1). The proofs never rely on the derivative of \(t^N\), separability of a power map, or primitivity of \(\xi\). They use only nonzero Laurent monomials, the reduced product equation with unit derivatives, and explicit graph inverses.

## 8. Sources and limits

Kerr, M., & Yang, Y. (2018). An explicit basis for the rational higher Chow groups of abelian number fields. *Annals of K-Theory, 3*(2), 173–191. https://doi.org/10.2140/akt.2018.3.173  
Primary graph locator: §4D, p. 187, all three displayed families; differential convention: §2E, p. 179. Publisher PDF: https://msp.org/akt/2018/3-2/akt-v3-n2-p01-p.pdf

Levine, M. (1994). Bloch's higher Chow groups revisited. *Astérisque, 226*, 235–320. https://www.numdam.org/item/AST_1994__226__235_0/  
Locator: cubical construction and ordinary degeneracies, §3; integral cubical comparison, Theorem 4.7. The alternating comparison in Theorem 4.11 is not used to erase an ordered prime.

These sources supply the tested formulas and the standard complex. The closure, all-face, nondegeneracy, sign, and noncancellation proofs above are mathematical deductions by this checker. They are not represented as claims already proved in Kerr–Yang.

The historical accepted candidate hash is recorded only for provenance. A current rebuilt manuscript must receive its own source hash and targeted comparison. This file does not certify unseen rebuilt text.
