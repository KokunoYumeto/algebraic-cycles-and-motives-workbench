# One independent statement-only attempt

## Frozen verdict

**PARTIAL — the universal assertion over the prime field is not proved or refuted.**

This one attempt establishes:

1. The requested construction for every prime when h = 1.
2. The requested construction for (p,h) = (2,2).
3. For every p and h ≥ 2, an explicit polynomial over F_p, together with an explicit affine family of perturbations, whose top Artin–Mazur formal group has height exactly h.
4. That this family has smooth, geometrically integral members over some finite extension of F_p.

The missing step is to exhibit, or prove the existence of, a smooth F_p member of the family for general p,h. A nonempty open subset defined over F_p does not by itself supply an F_p point. Consequently item 4 does **not** establish the assigned assertion. No project lemma is used.

The packet was read in full and its SHA256 matched
3817230293a7ca548a97a7c34d2d1c91af5f86e34d89e954f546f9fb131b5c71.

Throughout, put q = p^h, d = q+p+1, N = d−1, and n = d−2. All explicit coefficients below belong to F_p.

## 1. Imported results and their exact application

### 1.1 Stienstra's logarithm theorem

The primary source actually inspected is Jan Stienstra, “Formal group laws arising from algebraic varieties,” American Journal of Mathematics 109 (1987), 907–925, **Theorem 1, printed p. 907**. The original article was opened as a scan hosted by the University of Rochester; PDF page index 1 was visually inspected. Sections 2.1–2.3 on printed pp. 909–910 and Sections 3–4 on pp. 911–912 were also inspected.

The theorem assumes a Noetherian ring K, a homogeneous regular sequence F_1,...,F_r in K[T_0,...,T_N], a flat closed subscheme X of P^N_K cut out by that sequence, and degrees d_i with D = Σd_i and d_i ≥ D−N ≥ 1. It gives a formal group H^{N−r}(X, Ĝ_m,X) of dimension binomial(D−1,N). If K is also flat over Z, it gives a logarithm whose coefficient matrix is obtained by extracting T^{mj−i} from (F_1...F_r)^{m−1}, with i,j positive exponent vectors of total D.

Here r=1 and D=d=N+1, so the formal group has dimension one. Its logarithm is
\[
 \ell_f(T)=\sum_{a\ge0}\frac{b_a(f)}{a+1}T^{a+1},
 \qquad
 b_a(f)=[(x_1\cdots x_d)^a]\,f^a.
\]
This is an integral formal group law, although its logarithm is written over Q_p. Smoothness of the hypersurface is not among the hypotheses of this theorem.

For each polynomial used below, choose the indicated integral lift over Z_(p). The lift is nonzero modulo p and hence cuts out a flat hypersurface over Z_(p): if pA=fB, reduction modulo p in the polynomial ring forces B=pB_1 and then A=fB_1. Thus the quotient is p-torsion free, and the same is true on its affine localizations. Torsion-free modules over a DVR are flat; see Stacks Project, Lemma 15.22.11(1), tag 0AUW. The single defining polynomial is a nonzerodivisor in the polynomial ring over Z_(p).

Primary source:
https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/stienstra1.pdf

Flatness reference, actually opened:
https://stacks.math.columbia.edu/tag/0AUW

### 1.2 Identification with the functor in the question

For a local Artinian F_p-algebra R with residue F_p and maximal ideal I, the units sequence for the trivial deformation is split by pullback:
\[
 1\longrightarrow 1+I\mathcal O_X
 \longrightarrow \mathcal O_{X_R}^{\times}
 \longrightarrow \mathcal O_X^\times
 \longrightarrow1.
\]
Consequently the kernel of H^n(X_R,G_m)→H^n(X,G_m) is H^n(X,1+I O_X). This is precisely Stienstra's degree-n Artin–Mazur functor evaluated at the nilpotent algebra I. Its construction commutes with restricting the integral formal group to F_p-algebras. The comparison between Zariski and étale computations of the principal-unit sheaf follows from its finite filtration by coherent additive sheaves.

This agrees with the original treatment in Michael Artin and Barry Mazur, “Formal groups arising from algebraic varieties,” Ann. Sci. École Norm. Sup. (4) 10 (1977), 87–131: Chapter II, §1, printed pp. 103–104; Corollaries 2.4 and 2.5, printed p. 106; Corollary 4.2 and the complete-intersection special case, printed pp. 109–110. The latter assumes a complete intersection of dimension at least two in projective space over a field. In that case the top functor is a formal Lie group. All our dimensions satisfy n≥3.

Original primary article, actually opened, with pp. 106, 109 and 110 visually inspected:
https://www.numdam.org/item/10.24033/asens.1322.pdf

### 1.3 Cohomology, anticanonical class, and geometric integrality

For a degree-d hypersurface in P^{d−1}, the exact sequence
\[
 0\longrightarrow O_{\mathbf P^{d-1}}(-d)
 \xrightarrow{\ f\ }O_{\mathbf P^{d-1}}
 \longrightarrow O_X\longrightarrow0
\]
gives H^i(X,O_X)=0 for 0<i<n and H^n(X,O_X)≅k. The projective-space cohomology used here holds over every ring and in every characteristic; specifically H^{d−1}(P^{d−1},O(−d)) is free on the Čech monomial 1/(x_1...x_d), and all intervening cohomology vanishes. The exact source is Stacks Project, Lemma 30.8.1 in tag 01XS.

The Euler sequence on P^{d−1} gives K_P=O_P(−d). For a smooth hypersurface the conormal sequence, locally obtained by differentiating its equation, is
\[
 0\longrightarrow O_X(-d)\xrightarrow{\,df\,}
 \Omega^1_P|_X\longrightarrow\Omega^1_X\longrightarrow0.
\]
Its left injection is a subbundle because the gradient does not vanish. Taking determinants gives K_X≅O_X. Thus a smooth degree-d member is anticanonical and has the stated dimension q+p−1.

The Euler sequence is Stacks Project, Lemma 50.11.1, tag 0FMG. The conormal sequence here is also directly checked on each affine chart: the unique relation among the ambient coordinate differentials is df, and one coefficient is invertible at every smooth point.

A smooth positive-degree hypersurface in projective space of dimension at least two is geometrically integral in the present situation. Indeed, over an algebraic closure, a factorization f=uv into positive-degree forms forces V(u) and V(v) to meet, and every partial derivative of f vanishes at their intersection. The needed nonemptiness statement is Stacks Project, Lemma 33.34.3 in tag 0B2N: nonempty closed subsets of P^a of dimensions r,s meet when r+s≥a. Repeated factors also contradict smoothness. These arguments are applied only after smoothness has actually been established.

References actually opened:
- https://stacks.math.columbia.edu/tag/01XS
- https://stacks.math.columbia.edu/tag/0FMG
- https://stacks.math.columbia.edu/tag/0B2N

No crystalline slope comparison, Fermat-height theorem, or project lemma is used in the height calculations below.

## 2. A useful elementary logarithm calculation

Suppose an integral one-dimensional formal group over Z_(p) has
\[
 \ell(T)=T+cT^{q}+O(T^{q+1}),\qquad q=p^h.
\]
Then
\[
 [p](T)=\ell^{-1}(p\ell(T))
       =pT+(p-p^q)cT^q+O(T^{q+1}).
\]
If c=B/p^h and v_p(B)=h−1, the degree-q coefficient is
\[
 (1-p^{q-1})\frac{B}{p^{h-1}},
\]
a p-adic unit. Every coefficient between degrees 1 and q vanishes. Reduction therefore has height exactly h in the definition given in the packet. This calculation uses formal composition only.

For height one a second convenient observation is that if b_a(f)=1 for 0≤a≤p−1, then the logarithm through degree p agrees with −log(1−T). The p-series through degree p consequently agrees with 1−(1−T)^p, whose reduction begins with T^p. Thus the height is one. No claim about the higher logarithm coefficients is needed.

## 3. Complete construction for h=1

Here d=2p+1.

### 3.1 Odd characteristic

Use cyclic subscripts and put
\[
 f=\sum_{i=1}^{d} x_i^{2p}x_{i+1}+x_1\cdots x_d,
 \qquad x_{d+1}=x_1.
\]
Let P=x_1...x_d. Its partial derivatives are
\[
 f_{x_i}=x_{i-1}^{2p}+\prod_{j\ne i}x_j.
\]

If at least two coordinates vanish, every product in the derivatives vanishes, and then all coordinates vanish. If exactly one coordinate vanishes, choose i such that neither i nor i−1 is that coordinate; the ith derivative cannot vanish. Thus any projective common zero of the derivatives would have all coordinates nonzero.

At such a point, multiplying the ith equation by x_i gives x_{i−1}^{2p}x_i=−P. Multiplying all d equations yields P^d=(−P)^d=−P^d, because d is odd. This is impossible in odd characteristic. Hence the hypersurface is smooth over an algebraic closure.

For a≤p−1, none of the terms x_i^{2p}x_{i+1} can occur in a contribution to P^a, since its large exponent already exceeds a. Therefore b_a(f)=1. Section 2 gives height one. Section 1.3 gives geometric integrality and the required canonical class.

### 3.2 Characteristic two

Here d=5. Put
\[
 f=x_1^5+x_2^5+x_3^5+x_4^5+x_5^5
   +x_1x_2x_3x_4x_5+x_1^4x_2.
\]
The derivatives are
\[
 f_{x_1}=x_1^4+P/x_1,\quad
 f_{x_2}=x_2^4+x_1^4+P/x_2,\quad
 f_{x_i}=x_i^4+P/x_i\quad(3\le i\le5),
\]
where P/x_i means the polynomial product of the other coordinates.

With at least two zero coordinates, these equations force all coordinates to vanish. With exactly one zero coordinate, the first derivative forces x_1=0 unless that coordinate is x_1; in the latter case the third derivative forces x_3=0. Both possibilities are impossible.

On the torus, the derivative equations for i≠2 give x_i^5=P. Multiplying them and using P^5=∏x_i^5 gives x_2^5=P as well. The second derivative, multiplied by x_2, now says x_1^4x_2=0, a contradiction.

Thus this hypersurface is smooth and geometrically integral. Its product-monomial coefficient b_1 is 1, so Section 2 gives height one. This treats p=2 explicitly.

## 4. An explicit coefficient construction for all h≥2

This is the main partial result. It does not itself prove smoothness over F_p.

Put m=q−1. Define positive integral weights by taking:

- 2p−1 copies of 1;
- 2p−2 copies of p^j for each 1≤j≤h−2;
- p−2 copies of p^{h−1}.

The middle list is empty for h=2, and the last list is empty for p=2. Let w_1,...,w_r denote these weights. Then
\[
 r=(2h-1)(p-1),\qquad \sum_{i=1}^r w_i=p^h-1=m.
\]

### 4.1 An explicit relation matrix

Group the indices by equal weight. Choose the first index c_j in every nonempty group I_j of weight p^j.

For every i∈I_j other than c_j, take the row vector e_i−e_{c_j}. Between every two consecutive nonempty groups, choose the first p distinct indices a_1,...,a_p in the lower group and take the row
\[
 e_{c_{j+1}}-e_{a_1}-\cdots-e_{a_p}.
\]
There are enough lower-group indices: 2p−1≥p at level zero, and 2p−2≥p at every other required level.

These are r−1 vectors v_1,...,v_{r−1} in {−1,0,1}^r. Every one is orthogonal to w. Their common kernel over Q is exactly Qw: the same-level relations make a kernel vector constant within each group, and the between-level relations multiply those constants by p. Thus their rank is r−1.

Set
\[
 s=d-2(r-1).
\]
One has s≥3. At h=2 this is p^2−5p+9≥3 for every prime p. Incrementing h changes s by (p−1)(p^h−4), which is nonnegative for h≥2. This verifies the variable count, including the small case p=2.

Use variables a_1,b_1,...,a_{r−1},b_{r−1},z_1,...,z_s, a total of d variables. Define
\[
 M_i=
 \left(\prod_{\ell=1}^{r-1}
       a_\ell^{\,1+v_{\ell i}}b_\ell^{\,1-v_{\ell i}}\right)
 \left(\prod_{\nu=1}^{s}z_\nu\right),
 \qquad
 G=\sum_{i=1}^{r}M_i.
\]
Every exponent is 0,1, or 2, and every M_i has degree d. The columns are distinct: equality of columns i,j would put e_i−e_j in Qw, which is impossible because w is positive. Thus G has exactly the stated monomials with coefficient 1.

### 4.2 Exact coefficient calculation

Let P denote the product of all d variables. If a term in G^a contributes to P^a, write k_i for the number of occurrences of M_i. The two exponent equations for each pair a_ell,b_ell imply
\[
 \sum_i v_{\ell i}k_i=0.
\]
Consequently k=cw. Since some w_i=1 and k is integral, c is a nonnegative integer. Summing multiplicities gives a=cm.

It follows that
\[
 b_a(G)=0\quad(1\le a<m),\qquad
 b_m(G)=B:=\frac{m!}{\prod_i w_i!}.
\]
More generally the only possible indices are multiples of m.

The p-adic valuation of B is exactly h−1. Indeed, the elementary factorial formula
\[
 v_p(t!)=\sum_{j\ge1}\lfloor t/p^j\rfloor
        =\frac{t-s_p(t)}{p-1}
\]
and the facts s_p(w_i)=1 and s_p(m)=h(p−1) give
\[
 v_p(B)
 =\frac{r-h(p-1)}{p-1}=h-1.
\]

For any homogeneous H of degree d in which every monomial has at least one exponent ≥q, no monomial involving H can contribute to P^a for a≤q−1. Therefore the same coefficients through a=m hold for F=G+H.

Stienstra's theorem and Section 2 now prove:
\[
 \ell_F(T)=T+\frac{B}{p^h}T^{p^h}+O(T^{p^h+1}),
 \qquad \operatorname{ht}\Phi_F=h.
\]
This is a statement about the actual one-dimensional top Artin–Mazur formal group, even if the hypersurface is singular. It is not merely a numerical proxy for height.

For example:

| p | h | Weights | B | v_p(B) |
|---|---|---|---|---|
| 2 | 2 | 1,1,1 | 6 | 1 |
| 2 | 3 | 1,1,1,2,2 | 1260 | 2 |
| 3 | 2 | 1,1,1,1,1,3 | 6720 | 1 |

### 4.3 Generic smoothness and its exact limitation

Relabel all d variables as x_1,...,x_d and put Q=d−1=q+p. Consider the explicit affine family
\[
 F_A=G+\sum_{i,j=1}^{d} A_{ij}x_i^Qx_j,
 \qquad A\in\mathbf A^{d^2}_{\mathbf F_p}.
\]
These perturbations are invisible to all the coefficients just calculated.

Since Q is divisible by p,
\[
 \frac{\partial}{\partial x_j}
 \left(\sum_{i,k}A_{ik}x_i^Qx_k\right)
 =\sum_i A_{ij}x_i^Q.
\]
At any fixed geometric projective point x, choose i with x_i≠0. Varying the d coefficients A_{ij} independently prescribes all d gradient coordinates. Thus the incidence variety of pairs (A,x) with zero gradient has fibers of codimension d in parameter space. On each coordinate chart it is an affine bundle over that chart, of total dimension d^2−1.

Its projection to A^{d^2} is closed because the point x ranges over projective space. Its image is proper by the dimension bound. Hence the complement U is a nonempty open subset over F_p. Every member parametrized by U is smooth; by Section 1.3 it is geometrically integral and anticanonical, and by Section 4.2 its formal group has height h.

A nonempty finite-type open subset over F_p has a closed point, whose residue field is a finite extension. One can therefore enumerate finite extensions and matrices, checking the projective gradient ideal, and eventually obtain a smooth member. This yields the requested shape and height **over a finite extension**, not necessarily over F_p.

**Gap:** I have not shown U(F_p) is nonempty, nor supplied a uniform explicit A in M_d(F_p). Taking U to be nonempty over an algebraic closure is insufficient. The packet expressly forbids treating this weaker field statement as completion.

## 5. A complete additional boundary case: p=2, h=2

Here d=7 and n=5. In variables a,b,c,z_1,z_2,z_3,z_4, put
\[
 Z=z_1z_2z_3z_4,\qquad K=a^2b+b^2c+c^2a,
\]
\[
 F=a^7+b^7+c^7+\sum_{\nu=1}^4 z_\nu^7+ZK+a^6b.
\]

### 5.1 Height

The three monomials of K have balanced multiplicities only when all three multiplicities are equal. Thus the coefficients of the complete product in (ZK)^1 and (ZK)^2 are zero, and its coefficient in (ZK)^3 is 3!=6. Every other monomial of F has an exponent at least 6, so it contributes nothing at these indices. Hence
\[
 \ell_F(T)=T+\frac64 T^4+O(T^5),
 \qquad [2](T)=2T-21T^4+O(T^5).
\]
The reduction has height two.

### 5.2 Smoothness: the boundary

The three active derivatives are
\[
 F_a=a^6+Zc^2,\quad
 F_b=b^6+a^6+Za^2,\quad
 F_c=c^6+Zb^2.
\]
The remaining derivatives are
\[
 F_{z_\nu}=z_\nu^6+(Z/z_\nu)K.
\]

If a padding coordinate z_nu vanishes, Z=0, and the first three equations force a=b=c=0. The remaining equations then force every z_nu=0. Thus all z_nu are nonzero at a projective common zero.

With Z≠0, any zero among a,b,c forces all three to vanish: a=0 forces c=0 and then b=0; b=0 forces c=0 and then a=0; c=0 forces b=0 and then a=0. The z derivatives would again be impossible. Therefore every coordinate of a hypothetical singular point is nonzero.

### 5.3 Smoothness: the torus

Normalize a=1 and write b=r,c=s. The first and third derivatives give
\[
 Z=s^{-2},\qquad r=s^4.
\]
The second derivative yields
\[
 s^{26}+s^2+1=0.
\]
Each padding derivative gives z_nu^7=ZK. Multiplying the four equations gives Z^3=K^4. Since K=s^4+s^9+s^2, this becomes
\[
 s^{42}+s^{22}+s^{14}+1=0.
\]
In characteristic two the two equations are squares. They require a common zero of
\[
 A=s^{13}+s+1,\qquad B=s^{21}+s^{11}+s^7+1.
\]
The following exact Euclidean certificate over F_2 proves that their gcd is 1. Define
\[
\begin{aligned}
R_1&=s^{11}+s^9+s^8+s^7+1,\\
R_2&=s^{10}+s^8+s^7+s^2+s,\\
R_3&=s^7+s^3+s^2+1,\\
R_4&=s^6+s^5+s^4+s^3+1,\\
R_5&=s^2+s.
\end{aligned}
\]
Direct multiplication gives
\[
\begin{aligned}
B&=s^8A+R_1,\\
A&=(s^2+1)R_1+R_2,\\
R_1&=sR_2+R_3,\\
R_2&=(s^3+s+1)R_3+R_4,\\
R_3&=(s+1)R_4+R_5,\\
R_4&=(s^4+s^2)R_5+1.
\end{aligned}
\]
There is no common root, so the gradient has no projective zero over the algebraic closure. The hypersurface is smooth, geometrically integral, anticanonical, and has height exactly two over F_2.

The certificate was also checked by exact SymPy arithmetic. That computation is corroboration of the displayed identity, not a claim of formal verification.

## 6. Boundaries of the result and unsuccessful candidate

The simple cyclic polynomial Σx_i^{d−1}x_{i+1}, without its product term, is smooth because its derivatives are individual (d−1)st powers. Its coefficient equations force all monomial multiplicities to be equal, however. At every index a≤p^h−1<d, the relevant coefficient is zero. It therefore cannot supply the required first logarithm term at p^h in this approach. Adding the complete product instead makes the hypersurface ordinary, which is useful for h=1 but does not supply higher height.

The general construction in Section 4 solves the coefficient problem and admits a generic smoothing. It does not prove prime-field smoothness. No inference from a nonempty open subset to a prime-field point is made here, and no counterexample to the original assertion has been found.

The statement-only attempt is frozen with the partial verdict above. Later exposure or comparison must be recorded separately and must not overwrite this attempt.

