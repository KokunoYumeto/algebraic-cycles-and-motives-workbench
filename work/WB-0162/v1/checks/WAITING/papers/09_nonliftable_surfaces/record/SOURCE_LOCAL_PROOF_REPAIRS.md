# Paper 09: complete local repairs of inspected source passages

Status: citation-auditor constructions, submitted for the parent's independent check; no manuscript edits. The precise source versions and SHA-256 values below are essential. These are defects in external sources, not newly discovered defects in the supplied manuscript. Completion time of this increment: 2026-12-07 03:34 UTC. Earlier source-reading records remain unchanged.

## 1. Achinger–Zdanowicz: the necessary nondegeneracy in Proposition 3.5

**Inspected version:** arXiv:1606.04027v1, *Some elementary examples of non-liftable varieties*, actual PDF pp. 4–5, Proposition 3.5 and its proof. Local PDF SHA-256 `576886e5f1f02460157a93eee379acc227b1791a3a183a57446e8845378374ea`. URL: https://arxiv.org/pdf/1606.04027v1 . The AMS journal PDF could not be retrieved; this finding is explicitly about the inspected preprint. The p. 5 image was viewed, not merely extracted.

### Defect and counterexample

As printed, an arbitrary map from the points of the finite projective plane to the points of the projective plane over any ring that preserves collinearity forces that ring to have characteristic p. This is false: the constant map to `(1:0:0)` over `A=Q` preserves collinearity, while `pA` is nonzero. The initial normalization of four image points in the proof is therefore unjustified under the printed hypotheses.

### Correct statement sufficient for the actual lifting argument

Let A be a local ring with residue field k of characteristic p. Suppose

\[
\rho:\mathbf P^2(\mathbf F_p)\longrightarrow\mathbf P^2(A)
\]

reduces to the usual inclusion into `P²(k)` and sends every collinear triple to a collinear triple. Then `p=0` in A. More generally the same coordinate proof applies if the images of the indicated projective frame form a frame and the required line intersections have the unimodularity properties established below. The local lifting formulation is the precise one needed after Proposition 3.4; no assertion about degenerate arbitrary maps is used.

### Complete proof, including all units

Write `E1=(1:0:0)`, `E2=(0:1:0)`, `E3=(0:0:1)`, and `F=(1:1:1)`. A point of projective space over the local ring A is represented by a unimodular column vector, unique up to multiplication by a unit. Choose such vectors for the three `rho(Ei)`. Their determinant is a unit because it reduces to a nonzero determinant over k. The corresponding change of projective coordinates sends them to the three coordinate points. After this change each of the three coordinates of `rho(F)` is a unit: its reduction is a nonzero coordinate. A diagonal matrix with these three unit entries (or their inverses, according to the direction of the coordinate change) then makes `rho(F)=F` while preserving the `Ei`.

Let `E=(1:1:0)`. Collinearity puts `rho(E)` on both the line `E3 F`, whose equation is `x=y`, and the line `E1 E2`, whose equation is `z=0`. Their simultaneous solutions are exactly the multiples of `(1,1,0)`, so `rho(E)=E`. These equations have unit coefficients; this step uses no division by p.

For each nonnegative integer n, view the following source coordinates in `F_p`:

\[
 P_n=(n:0:1),\qquad Q_n=(n+1:1:1).
\]

We prove that their images have exactly the same coordinates, now read in A. The assertion holds for `P0=E3` and `Q0=F`. For `n>=1`, the two source incidence identities are

\[
P_n=\ell(Q_{n-1},E_2)\cap\ell(P_0,E_1),\qquad
Q_n=\ell(P_n,E)\cap\ell(Q_0,E_1).
\]

The two points specifying each line have distinct reductions, so they determine a unique flat line over A. Assuming the result for `Q_(n-1)`, the first pair of target line equations is `x=nz`, `y=0`. Their intersection is the point `(n:0:1)`. The second pair is `x=nz+y`, `y=z`, and its intersection is `(n+1:1:1)`. One can see uniqueness directly: the solution module is free of rank one with the displayed generator; a unimodular solution has z a unit and is normalized by dividing only by that unit. Equivalently, because the reduction of each affine source point has z nonzero, its lifted z is a unit. All pivots used in the two pairs of equations are `1` or `-1`. There is no division by n, n+1, p, or any other potentially nonunit. This also covers p=2 and the last step n=p.

In the source plane `P_p=P_0`, whereas the two target descriptions give `(p:0:1)=(0:0:1)`. Equality of these projective points means their unimodular representatives differ by a unit. The last coordinate forces that unit to be 1, and the first coordinate therefore forces `p=0` in A. This proves the corrected statement and supplies exactly the missing hypothesis in the published argument's lifting application.

## 2. Achinger–Zdanowicz Proposition 3.4: which plane is being lifted

**Locator:** same inspected PDF p. 5, penultimate sentence of the proof of Proposition 3.4.

The proof says to use the plane through the lifted points `y,x1,x2`. These points are collinear: y lies on the line through x1 and x2. They therefore do not determine the asserted unique plane. The correction is to use the span of the two distinct lifted lines, or to choose a third point from the second line that is not on the first.

Here is the complete local argument. In the nontrivial case the four source points are distinct and not all collinear. Their lines `l12` and `l34` are distinct and intersect in a rational point y. The corresponding lifted lines both contain the specified lift of y. Choose vector representatives `v,u` forming a basis of the rank-two submodule defining the first line, with v representing the lift of y. Choose a vector w on the second line whose reduction is independent of the reductions of v and u. Such w exists because the two reduced lines are distinct. A 3-by-3 minor of `(v,u,w)` is a unit, so their span is a rank-three direct summand of `A^4`. Its projectivization is a flat plane. The reductions of v and w form a basis for the second reduced line, so v and w form a basis for the second lifted line by Nakayama's lemma. Both lifted lines, and hence all four lifted points, lie in this plane. The plane is unique since the three independent reductions force any containing rank-three direct summand to be the same one. Applying this construction to the rational planes gives the required incidence-preserving lifted plane configuration. This proves the assertion needed for Proposition 3.4 without the erroneous choice of three collinear points.

## 3. Achinger–Zdanowicz Proposition 2.2: product-of-projective-spaces exception

**Locator:** same inspected PDF p. 3, Proposition 2.2. The proposition is stated for arbitrary semisimple G and `Y=G/P` not isomorphic to a projective space. Its claimed blanket nonliftability of Frobenius does not have that scope.

### Explicit counterexample

Take `k=F_p` and

\[
Y=\mathbf P^1_k\times\mathbf P^1_k
 =(\mathrm{SL}_2\times\mathrm{SL}_2)/(B\times B).
\]

This is a homogeneous space for a semisimple group and is not a projective space: its Picard group has rank two. Nevertheless it has the smooth lift `Y_A=P¹_A×P¹_A` over `A=Z/p²`, and

\[
([x:y],[u:v])\longmapsto([x^p:y^p],[u^p:v^p])
\]

is a morphism on that lift reducing to Frobenius. Each homogeneous pair generates the unit ideal on the corresponding projective chart; equivalently the homogeneous pairs have no common zero on any fibre, so the maps glue globally. Their reduction is precisely the absolute Frobenius because the base field is `F_p`. Over a general perfect k the same construction gives the relative Frobenius lift to the Witt-vector Frobenius twist. Thus the counterexample is an actual first-order Frobenius lift, not only a lift of the underlying variety.

### Precise supported replacement and effect on the cited construction

The cited primary result is Buch–Thomsen–Lauritzen–Mehta, *The Frobenius morphism on a toric variety*, author PDF, §4.4, Theorem 6, actual p. 10. URL: https://sites.math.rutgers.edu/~asbuch/papers/frobtor.pdf . SHA-256 `1cbd3dda40410181b4a263e33a550fd26c75cca0d8a7505ea28aea37bae75a74`. Its actual p. 9 and p. 10 images were viewed; font extraction from this PDF is corrupted and is not used as evidence for those statements.

The theorem states the nonliftability conclusion for a parabolic Q contained in one of the specified maximal parabolics in its list §§4.3.1–4.3.7. It also states the conclusion for a flag variety of type A that is not a projective space, in the simple type-A setting of that list. These are sufficient supported scopes. The paper's preceding restriction in the construction is to simple groups of type A, so the construction used as prior context survives; the unsupported extension to arbitrary semisimple G should be removed. No replacement classification for every homogeneous space in every type is asserted here. Products of projective spaces are explicitly liftable by the preceding formula and must always be excluded from a blanket nonliftability formulation.

## 4. Bergeron–Millson–Mœglin: a consistent normalization of the theta-lift argument

**Inspected version:** *Acta Mathematica* 216 (2016), 1–125, published PDF, DOI https://doi.org/10.1007/s11511-016-0136-2 . Local SHA-256 `b2e1c5aa12ec3b8e97112160e0f1c12a959c9eb1fe4e8cec5fe13956e996a5c6`. Downloaded primary facsimile: https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6812-11511_2016_Article_136.pdf . Printed page numbers equal physical PDF page numbers. Images of pp. 79, 89, 99, 100, and 102 were personally viewed; §§10.1–10.2, 11.1–11.5, 13.1–13.4 and the relevant appendix statement/proof were read as recorded in the source audit.

The issues below are normalization and arithmetic slips in the source proof. They do not constitute a disproof of its Theorem 9.1 or of the U(2,1) spanning input used by van Hoften–Sempliner. The following explicit repairs recover the actually needed case from the source's own residue and theta-correspondence formulas. The underlying analytic and Arthur-classification inputs are being used as the stated source theorems, not claimed to have been independently redeveloped in this audit.

### 4.1 Theorem 10.1 and Lemma 11.3

Theorem 10.1, p. 79, uses an unshifted partial L-function `L^S(s,pi×eta)`, a rightmost pole at `(a-1)/2`, and a theta source of dimension `n=m-a`. These three normalizations disagree. The source's Rallis formula on p. 80 and its proof on pp. 89–90 give

\[
u=\frac{m-n}{2},\qquad
\mathop{\rm Res}_{s=u}L^S(s+\tfrac12,\pi\times\eta),
\]

so the unshifted pole is at

\[
s_0=u+\tfrac12=\frac{m-n+1}{2}.
\]

**Correct formulation in the range needed here:** let `1<a<m` be an integer. If the unshifted partial L-function is holomorphic for `Re(s)>(a+1)/2` and has a pole at `(a+1)/2`, then the conclusion of Theorem 10.1 has `n=m-a`, with the same character restriction `eta|A_F^×=epsilon_(E/F)^(m-a)`. This is a sufficient corrected version; no unexamined claim about the endpoint n=0 is made.

**Proof from the inspected formulas.** Set `u=a/2`, which lies strictly between 0 and m/2. Proposition 10.2 and the doubling integral give a Siegel Eisenstein residue at u paired nontrivially with the cusp representation, exactly as equation (11.8). Theorem 11.2 supplies a skew-Hermitian space of dimension `m-2u=m-a` and identifies that residue, up to a nonzero constant, with the regularized theta integral. Proposition 11.1 then gives a nonzero pairing of two theta lifts, so the down-lift is nonzero. If its first nonzero occurrence in its Witt tower had dimension `n'<n`, the same formula at that first occurrence would produce an unshifted L-pole at `(m-n'+1)/2>(a+1)/2`, contrary to the holomorphy hypothesis. The first occurrence is therefore n and its lift is cuspidal. The integral interchange in §11.5 and its nonzero pairing now show that pi lies in the back-lift of this cuspidal representation. This is the source proof with the single shift made consistent. The holomorphy bound in Lemma 11.3, p. 90, must likewise be `(a+1)/2`, not `(a-1)/2`.

### 4.2 Proposition 13.4: source dimension and inequality

On p. 102 the source obtains an unshifted pole at

\[
s_0\ge\frac{m-(a+b)+1}{2}.
\]

It then prints a theta-source dimension `m-2s0-1` and an inequality in the opposite direction. The consistent formula is

\[
n=m-2s_0+1\le a+b.
\]

At the specified archimedean place, the local cohomological theta-correspondence result used in the same proof forces `n>=a+b`. Hence `n=a+b`, which is the claimed conclusion. For the actual U(2,1) use, `m=3` and `a+b=1`, the rightmost pole is `s0=3/2` and `n=1`; the corrected Theorem 10.1 uses `a'=2`, in its strict range `1<a'<m`. This verifies the required numerical instance and avoids silently importing the erroneous subtraction and inequality.

### 4.3 Proposition 13.2 and Proposition 13.3

In the second case of the proof of Proposition 13.2, p. 99, the assumption is `3a>m+|p|`. The printed intermediate assertion `a>m/2` is stronger than that hypothesis; the correct immediate bound is `a>m/3`. This weaker bound is sufficient: writing the Arthur block as `mu_j box-times R_(n_j)` with `mu_j` on `GL_(d_j)`, its dimension is `d_j n_j` and the total dimension is `sum_j d_j n_j=m`. A block with `n_j>=a>m/3` has `d_j<=2`. If `a>m/2`, it already has `d_j=1`. Otherwise, in the remaining `d_j=2` case the two regular infinitesimal-character strings have length n>=a. The string containing the exponent in question includes both central signs because `|p|<a`; the other disjoint string is entirely of one sign. Thus the number of positive or negative entries is at least

\[
a+\left\lfloor\frac{a-|p|}{2}\right\rfloor.
\]

For the trivial infinitesimal character the two sign counts are equal, and the parity relation in the source gives `3a-|p|<=m`, contrary to the hypothesis. Thus the block must have `d_j=1`, as asserted. This also makes explicit the dimension weighting suppressed in the printed `sum n_j=m` sentence.

Proposition 13.3, p. 100, prints the condition `3a>1+|p|`. Its reference to Proposition 13.2 and its proof require the condition `3a>m+|p|`. With this correction, choose the block with `n_j=b>=a` and the reciprocal/conjugate character `eta=bar(mu_j)` (the overbar is present in the image). The Euler-product factor with largest shift is the partial Hecke L-function at `s-(b-1)/2`; it has its simple pole at `s=(b+1)/2`. All other factors are holomorphic and nonzero there by the source's unitary cuspidal bounds and by choosing a largest block. This proves exactly the shifted pole statement needed for the preceding corrected theta argument. There is no missing overbar finding: the image was checked and the overbar is present.

## 5. Hazama: a direct rational repair of Theorem 7.13

**Inspected source:** F. Hazama, *On the General Hodge Conjecture for Abelian Varieties of CM-type*, Publ. RIMS 39 (2003), 625–655; SHA-256 `9d51bf73a5467b5ef6aea9d47e913fc3c26dd0d49795a3fa96ecf61c61708579`. Actual PDF pp. 21–26 are printed pp. 645–650. Images of printed pp. 649–650 were viewed. Van Hoften–Sempliner already flag the defects in Lemmas 7.11–7.12; that prior notice is credited and is not claimed as a new discovery here.

Let `B=(Z/2)^n`, let `1` denote the all-one vector, and let `e_x` be the group-algebra basis. Hazama's elements are

\[
d_x=e_x+e_{x+\mathbf1},\qquad
z_{ij}=e_0+e_{\mathbf1+e_i}+e_{\mathbf1+e_j}+e_{e_i+e_j}.
\]

For `b in B`, put `chi_b(x)=(-1)^(b dot x)`. The Fourier component of `z_ij` is

\[
1+(-1)^{|b|}\bigl((-1)^{b_i}+(-1)^{b_j}\bigr)+(-1)^{b_i+b_j}.
\]

For b of even weight, `d_x` has component `2 chi_b(x)`; the independent `d_x` indexed by `x_1=0` span all even-weight characters, exactly as Lemma 7.7. For b of odd weight at least three, choose two positions with `b_i=b_j=1`; the displayed component of `z_ij` is 4. The span of all translates is B-stable, so its rational Fourier projector contains the entire b-character line. At a character of weight one every `d_x` and every `z_ij` has zero component. Proposition 7.3 identifies the Hodge-matrix row space with exactly these weight-one character lines. Therefore the translates of the `d_x` and `z_ij` span precisely its orthogonal complement. This proves Theorem 7.13 over Q without the false unrestricted Lemmas 7.11–7.12.

The failure of the printed unrestricted Lemma 7.12 is already explicit for n=4 and `b=(1,1,1,1)`: every `z_ij` has zero component at that character, whereas `v_b` is nonzero. In Lemma 7.11 the displayed identity is valid with the missing restriction that c has even weight; then b=(111c) has odd weight. These are sufficient corrected restrictions. The rational Hodge consequence used in the current CM proof follows via Theorem 7.13, Theorem 7.14 and Corollary 7.14.1 (and the arrangement transfer already cited there). This audit does not replace the stronger general-Hodge-conjecture argument of §8 with an unexamined assertion.

