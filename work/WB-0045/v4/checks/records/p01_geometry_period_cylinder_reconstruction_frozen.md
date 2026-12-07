# Frozen reconstructions from four statements

## Exposure boundary and result

This record was written from `tmp/p01_geometry_period_cylinder_statements_only.tex`. I did not open the manuscript proofs of the four statements before freezing this record. I had already read and edited the older regular-base finite-period/Abel-map argument, so the relative-period reconstruction is **not blind to that earlier proof**. I had also completed the manuscript-led constant-torsor audit in original lines 1249–2649; its constant-group, conductor, flat-Kummer and proper-descent results were available background. I had not read the new elliptic-cylinder or universal ordinary-cylinder proofs. The original paper's basic simply-connected surface reduction was known as a statement, rather than reconstructed here.

During a primary-literature search for a suitable surface reduction, search results incidentally displayed the public older paper's abstract, mentioning its Yuan and Hilbert-square constructions. They did not expose the new prescribed-zeta proof. This incidental abstract exposure is disclosed rather than calling the geometry attempt completely blind. I then built the Weil-restriction/primitive-incidence construction below independently. External source texts opened during the attempts were Bucur–Kedlaya's published Theorem 1.2, Illusie's Cartier exact sequence, and Katz's Serre–Tate theorem and construction. I read the other worker's source manifest only to obtain those primary URLs, not that worker's mathematical audit or manuscript-proof notes.

Model: GPT-6 Astra, ChatGPT Pro mode. Reasoning-effort setting: not exposed. Date: 6 December 2026. A companion freeze JSON records this file's hash and the statement-only input hash. This file must not be overwritten after proof comparison; subsequent findings belong in an addendum.

| Statement | Reconstruction status | Main conclusion |
|---|---|---|
| `cor-brauer-prescribed-zeta` | Complete reconstruction of the new prescribed-point/Chern-ratio refinement, **conditional on the earlier basic simply-connected, coherent-irregularity-zero reduction** | Weil restriction supplies enough points in every prescribed degree; a primitive incidence calculation transfers Tate classes without an unsupported general hyperplane argument. The earlier baseline reduction itself was not reproved in this attempt. |
| `thm-brauer-relative-period` | Complete, with the disclosed older-proof exposure | The first canonical kernel has **exactly** order n. The comparison into the relative Brauer quotient is independent of the chosen degree-n Picard section after fixing the sign convention. |
| `thm-brauer-elliptic-cylinder-classification` | Partial | Countability, p-primary torsion and the constant-j divisible case reconstructed. The exact nonconstant-j cyclic multiplicities, absence of elements of infinite height, and supersingular-fibre contribution were **not** independently reconstructed. The precise missing steps are recorded below. |
| `thm-brauer-universal-ordinary-cylinder` | Complete reconstruction using the opened Cartier and Serre–Tate inputs | Symmetric independent logarithmic differentials force the normalized p-torsion to vanish by polynomial-degree descent. A genus-one negative control shows why g>=2 matters. |

## 1. Prescribed initial zeta coefficients

### 1.1 What is used from the earlier reduction

Assume the earlier theorem that divisor Tate over the fixed finite field k reduces to smooth projective geometrically simply connected surfaces Z with H¹(Z,O_Z)=0. I do not reproduce the Yuan/model or Hilbert-square proof of that prior theorem here. The task is to show that, for each such Z, its Tate conjecture follows from one of the much more constrained prescribed-point surfaces in the displayed statement.

One must not simply make a finite cover of Z. If Z has no k-rational points, a surface mapping to it cannot acquire an arbitrarily prescribed positive number of k-rational points. One also must not infer the requisite Tate transfer from a general smooth hyperplane section without proving the necessary algebraicity statement. The construction below addresses both points explicitly.

### 1.2 Supply of closed points over the original field

Choose a large prime e>B and let

\[
W=\operatorname{Res}_{k_e/k}(Z_{k_e}),\qquad k_e=\mathbf F_{q^e}.
\]

This is a smooth projective geometrically integral variety of dimension 2e. Over k_e it becomes the product of the e conjugate copies Z_i of Z. The geometric fundamental group is trivial, by the product theorem for proper varieties, and H¹(W,O_W)=0 by geometric Künneth and descent. A product polarization on the conjugate factors descends to an ample bundle H; replace it by a common power so it is very ample. Write h_i for its factor classes, so H is the sum of the h_i after splitting.

For every 1<=d<=B, coprimality of e and d gives

\[
\#W(k_d)=\#Z(k_{ed}).
\]

Consequently Möbius inversion gives the number of degree-d closed points of W as

\[
N_d(W)=\frac1d\sum_{c\mid d}\mu(d/c)\#Z(k_{ec}).
\]

The Weil estimates, or Lang–Weil with the usual fixed-Z bounds, show that the leading term is q^(2ed)/d while the proper-divisor terms have smaller exponential growth as e grows. Thus N_d(W) tends to infinity for every fixed d. Increase e so N_d(W)>=n_d simultaneously for d<=B and so the complete-intersection codimension r=2e-2 is large enough for the desired Chern ratio.

Let T consist of exactly n_d selected closed points of degree d, for each d<=B. Let L be the finite set of all other closed points of W of degree at most B. These are finite sets of closed points over k, with no rationality assumption on an individual point.

### 1.3 Smooth complete intersections with those point counts

Choose r positive rational weights a_1,...,a_r. After a common denominator is cleared, take hypersurface degrees d_i=t a_i, where t runs through positive integers. On the first infinitesimal neighbourhoods of the points of T, prescribe values zero and an independent r-tuple of cotangent vectors. At each point of L, prescribe at least one nonzero value. These are compatible nonempty Taylor conditions: dim W=r+2 leaves two tangent directions after cutting by r independent equations.

Bucur–Kedlaya, Theorem 1.2, gives positive density of smooth complete intersections with these finite Taylor conditions when all d_i grow in fixed positive ratios. Its quantitative error tends to zero because d_max is linear, hence subexponential, in d_min. The resulting smooth surface Y contains exactly the selected degree-at-most-B closed points. The very ample complete-intersection connectedness theorem, or the Koszul calculation over the algebraic closure, gives geometric connectedness; smoothness then gives geometric integrality.

For applications of the ordinary smooth flag versions of Lefschetz, the equations may additionally be chosen so every successive intersection is smooth. This follows by the same finite-point sieve: at each low-degree point impose the finitely many prefix-rank conditions, which have positive local probability; their failure probabilities are summable, and the medium/high-degree error is bounded by the sum of the finitely many prefix versions of the Bucur–Kedlaya bounds. Thus this added flag requirement does not force the degrees to grow successively at different asymptotic scales.

Etale Lefschetz gives pi_1(Y_bar)=pi_1(W_bar)=1. Serre vanishing applied to the dual negative twists in the Koszul complex gives H¹(Y,O_Y)=H¹(W,O_W)=0 for sufficiently large t. Adjunction makes omega_Y the restriction of omega_W tensor H^(sum d_i), which is very ample for large t.

### 1.4 Chern ratios and geometric genus

Put A_1=sum a_i, A_2=sum a_i², and C=(product a_i) H^(r+2)>0. Adjunction and the total Chern class formula give

\[
K_Y^2=C A_1^2t^{r+2}+O(t^{r+1}),\qquad
c_2(Y)=\tfrac C2(A_1^2+A_2)t^{r+2}+O(t^{r+1}).
\]

Hence

\[
\frac{K_Y^2}{c_2(Y)}\longrightarrow
\frac{2A_1^2}{A_1^2+A_2}.
\]

For fixed r the positive weights give a dense set in the interval between 1 and 2r/(r+1), with the lower endpoint approached by one dominant weight and the upper endpoint attained by equal weights. Letting e, and therefore r, grow makes the upper endpoint approach 2. Positive rational weights therefore approximate every requested lambda in [1,2] within any prescribed tolerance, including both endpoints. For sufficiently large t the actual ratio has the required tolerance and c_2>0. Both K² and chi(O_Y) grow; since q(Y)=0, p_g=chi-1 also exceeds N.

### 1.5 The required Tate transfer is an explicit correspondence

Over k_e write W=product Z_i. Let alpha be a Frobenius^e-invariant divisor-degree cohomology class on Z_0, first made primitive by subtracting an algebraic multiple of h_0. Transport alpha to the other factors by Frobenius and sum their pullbacks to Y. This gives a Frobenius-invariant class beta on Y over k. Tate(Y/k) makes beta the class of a divisor with Q_l coefficients over k.

Push this divisor, after base change to k_e, down the projection p_0:Y_{k_e}->Z_0. These projections are generically finite: the intersection product computing their degrees is positive. Write D=product d_i, so

\[
[Y]=D(h_0+\cdots+h_{e-1})^{2e-2}.
\]

For the summand pulled back from Z_0, projection formula gives a positive integer degree times alpha. For a summand from Z_i with i!=0, the only nonzero contribution has h_0 to degree one, h_i to degree one paired with alpha_i, and every remaining h_j to degree two. It is therefore a scalar multiple of

\[
(\alpha_i\cdot h_i)h_0=0.
\]

Thus a nonzero multiple of alpha is algebraic on Z_{k_e}. This proves Tate(Z/k_e), and restriction/corestriction gives Tate(Z/k). In particular this argument never assumes that every algebraic class on a hyperplane section which lies in ambient cohomology extends as a divisor.

The Euler-product formulation is equivalent to the point-count formulation because factors of degree>B do not affect coefficients through T^B. Conversely the exponents n_d are recovered successively from those coefficients.

### 1.6 Source correction discovered during this reconstruction

The published Bucur–Kedlaya Theorem 1.2, p.543, defines z=dim_k H⁰(Z,O_Z) and O_Z(d)=direct sum of k line bundles. It nevertheless prints #H⁰(Z,O_Z(d))=q^z and the local probability #T/q^z. The dimension is kz, so both denominators/cardinalities require q^(kz), or equivalently the invariant expression #T/#H⁰(Z,O_Z(d)). I visually inspected the printed page. The elementary independent control is T equal to the full fibre: the correct probability is 1, whereas the printed expression is q^((k-1)z). The linear restriction-surjectivity argument proves the corrected factor immediately. The positivity consequence used above is unchanged. This is an external-source error, not a false theorem newly identified in the manuscript. Root was asked to confirm independently before integrating a correction note.

## 2. Relative curves of finite Picard period

### 2.1 Exact canonical kernel

The degree sequence of etale sheaves is

\[
0\longrightarrow J\longrightarrow P\longrightarrow\mathbf Z\longrightarrow0.
\]

Connectedness gives H⁰(S,Z)=Z. Its boundary sends 1 to c=[P¹], whose order is exactly n by definition. Thus the image of the boundary is the cyclic subgroup <c> of exact order n.

The group H¹(S,Z) is torsion-free even when S is not normal. For each positive integer m, global sections of Z/m are the locally constant functions on connected components; reduction H⁰(S,Z)->H⁰(S,Z/m) is onto. The coefficient long exact sequence makes multiplication by m on H¹(S,Z) injective.

It follows that any torsion class q in H¹(S,P) lifts to a class g in H¹(S,J). If q has order m, then mg lies in <c>, so nmg=0. Hence this lift is torsion. We obtain the exact sequence

\[
0\longrightarrow\langle c\rangle\cong\mathbf Z/n
\longrightarrow G\longrightarrow Q\longrightarrow0.
\]

The original “order dividing n” can therefore be strengthened to **order exactly n**. This uses the order in the statement, not an arbitrary annihilator of P¹. If one instead calls any annihilating integer n a “period bound,” exact equality would not follow; that distinction must remain explicit.

### 2.2 An actual positive-degree line bundle and the full base kernel

For g>=2 the relative canonical line has positive degree 2g-2. For g=0 its inverse has degree 2. Both cases therefore have finite Picard period automatically.

For genus one, a section x of P^n defines the gerbe of line bundles representing x. A universal twisted line on Y over that gerbe has Euler characteristic n. Its determinant of cohomology has weight n, so n times the gerbe class is zero. Consequently nx is represented by an actual line bundle of degree n². Conversely any actual line bundle of nonzero relative degree d gives dc=0. For a genus-one family, the canonical identification of Y with P¹ as J-torsors identifies c with the original torsor class (up to the harmless standard sign convention). This proves all three equivalent finite-period formulations.

Now suppose L is an actual line bundle of positive degree d and gamma belongs to the kernel of H²(S,Gm)->H²(Y,Gm). A gamma-twisted line M exists on Y. The virtual perfect complex

\[
Rf_*(M\otimes L)-Rf_*M
\]

has rank d, by the fibrewise Euler-characteristic difference for a line bundle on a curve. Its determinant has gerbe weight d; therefore d gamma=0. This proves the claimed bound on the **full** H² kernel over an arbitrary base. It avoids the incorrect assertion that the closure of a generic effective divisor is necessarily finite over the base.

The conic control prevents an excessive strengthening: over a suitable finite-type base in odd characteristic a nonsplit conic can have Picard period n=1 but a nonzero order-two base Brauer kernel. For example take the conic of the Azumaya quaternion class (s,t) over F_q[s^{±1},t^{±1}]; its generic residue at s=0 is the nonsquare class of t. Thus the full base kernel cannot be declared killed by n merely from the Picard period. The theorem correctly bounds it by the degree of an actual line bundle.

### 2.3 The injection from the relative Brauer group

The positive-degree line gives relative projectivity. Etale locally on an affine base, the torsion of R²f_*Gm vanishes: an Azumaya representative becomes trivial after finding a sufficiently positive quotient line on the geometric curve, whose deformation obstruction vanishes and whose section therefore lifts etale locally. This is the torsion relative-curve argument, not an application of a regular-base theorem to a singular base.

Thus a Brauer class on Y lies in the first Leray filtration and has an edge class in H¹(S,P), necessarily torsion. If its edge is zero, it equals f^*h for h in full H²(S,Gm). If the image is killed by m, then mh is in the full pullback kernel, which is killed by d; hence dmh=0. Therefore h is itself a Brauer class. The induced canonical map

\[
e:B\hookrightarrow Q
\]

is injective.

### 2.4 Construct the comparison and its bounds

For x in P^n(S), the relative Abel map

\[
a_x:Y\longrightarrow J,\qquad y\longmapsto[O(ny)]-x
\]

is defined without choosing a divisor representing x. The canonical principal polarization of J and the Poincare biextension give a normalized lift from H¹(S,J) to H²(J,Gm); the zero section removes the base ambiguity. Pull back this lift along a_x. The usual Abel/Poincare identity says its Leray edge is n times the natural map H¹(S,J)->H¹(S,P). Fixing the overall sign of the principal-polarization identification makes this +n; an opposite convention changes the constructed homomorphism by a global minus sign and none of the bounds.

For torsion input the resulting class is a Brauer class. Modulo base Brauer classes this defines Phi_x:G->B with

\[
e\Phi_x=n h,\qquad h:G\twoheadrightarrow Q.
\]

This one identity proves the remaining assertions. Since h is onto, nQ lies in e(B), so Q/e(B) is killed by n. If Phi_x(g)=0, then ng belongs to ker h=<c>, and n²g=0. For b in B choose g with h(g)=e(b); injectivity of e gives Phi_x(g)=nb. Hence the cokernel of Phi_x is killed by n.

There is a further natural strengthening: Phi_x is **independent of x** as a map into B. Indeed its composition with the injection e is always nh. Equivalently, nQ is contained in e(B), and the unique preimage of nq defines a canonical map Q->B; composing with h is Phi. The choice x constructs the map but does not affect its relative class. Root was informed of this optional formulation; no manuscript was edited here.

At primes not dividing n the two canonical maps are isomorphisms on primary subgroups. The finite prime-to-p errors follow from finite fixed-level etale Kummer cohomology: G[l^a] is finite for l!=p, and only the finitely many primes dividing n occur. The same finite-cotype property passes to Q and B. Since the relevant cokernels contain the n-multiples, their prime-to-p parts are finite as well.

The n² bound for Phi cannot be improved merely by the displayed abstract group diagram: take G=Z/n², c=n, Q=B=Z/n and Phi=0. Then ePhi=nh, ker h has exact order n, and ker Phi has exponent n². This is an abstract sharpness control, not a claim that every such diagram is realized geometrically.

## 3. Elliptic cylinder: reconstructed part and precise remaining steps

Let M be the normalized H¹ defect on U[t]. Properness and the Weil extension theorem give E(U[t])=E(U); regularity injects torsor H¹ into its generic-field group, so all torsor classes, and hence M, are torsion. The data are of finite presentation over a countable ring, so M is countable. For l!=p, finite etale Kummer and affine-line homotopy invariance make the normalized H¹(E[l^a]) vanish. Thus M is p-primary.

For constant j, the elliptic scheme is an etale form of a constant curve after a finite constant/etale cover. Its constant p-divisible-group decomposition descends because the factors are canonical. The normalized multiplicative Kummer contribution is zero: units and Picard groups of a regular affine are unchanged by a polynomial variable, and descent preserves this normalized vanishing. The etale p-group factors have affine cohomological dimension at most one; the local-local factors have characteristic filtrations by alpha_p powers twisted by vector bundles, whose H² vanishes on an affine. Therefore the normalized nonmultiplicative p-divisible cohomology is divisible. The Kummer section term has zero normalized part since sections are unchanged.

There are infinitely many independent polynomial Artin–Schreier or alpha_p classes in a nonzero nonmultiplicative factor, so the p-rank is countably infinite. The result is a countable sum of Q_p/Z_p. The same calculation with finitely many polynomial variables still has countably infinite rank. This reconstructs the constant-j conclusion and its vanishing reduced quotient, with the usual classification of divisible torsion groups as an external group-theoretic input.

For nonconstant j I can reconstruct the initial obstruction but **not the full stated cyclic decomposition from the statement alone**. After finite separable splitting, at level p the ordinary extension has a Kummer parameter q in K^*/K^{*p}. An Artin–Schreier polynomial f(t) lifts precisely when the Cartier Brauer obstruction f(t)dlog q vanishes. The example f=q t^p gives an exact differential t^p dq=d(qt^p), hence a nonzero normalized p-class when q is not a pth power. It is nonzero in the Artin–Schreier quotient because a polynomial whose pth-power leading coefficient is q would require a pth root of q in K. This supports nonvanishing in the generic nonisotrivial case and provides the genus-one negative control used in Section 4.

The missing independent reconstruction is the **integral repeated Frobenius/Verschiebung recursion**, not merely p-level nonvanishing. To prove the exact theorem I would still need to establish all of the following from the statements or primary inputs:

1. A separated height filtration on M which rules out elements of infinite p-height for nonconstant j. Countability alone does not imply a direct sum of finite cyclic groups.
2. The exact relation between the generic p-root height s of j and the first nonzero finite cyclic multiplicity; in particular the threshold max(1,s), rather than s+1, requires a verified indexing calculation.
3. Independent polynomial witnesses in every exact cyclic order at or above that threshold, together with a proof that they survive the quotient detecting cyclic summands of that exact order, rather than merely having that order in a bounded subgroup.
4. On an ordinary base, vanishing of every smaller cyclic multiplicity; the existence of p-torsion itself does not decide this, since it may be divisible inside longer finite cyclic summands.
5. At a supersingular fibre, classes of all shorter exact cyclic orders which extend over the given smooth affine base. Generic-field calculations alone do not prove this extension or its local height.
6. Compatibility of the decomposition with additional affine coordinates and the exact claim about boundedness of the reduced quotient.

I have no counterexample to these assertions. This frozen attempt is not a proof of them and does not label their manuscript proof invalid. The separate manuscript-led worker's audit is the relevant completed proof check until these missing independent steps are supplied.

## 4. Universal ordinary cylinder

### 4.1 Reduce to a split generic ordinary p-torsion extension

Over a smooth integral base, regular generic injection reduces the normalized defect to the corresponding group over K[t], where K is the function field. Prime-to-p normalized torsion vanishes by Kummer homotopy invariance, and all classes are torsion by the same generic-injection argument.

Pass to a finite Galois separable extension L/K which splits the level-p etale and multiplicative factors. This does not lose injectivity on the normalized defect even when [L:K] is divisible by p. Inflation–restriction identifies the kernel with cocycles in A(L[t]); properness gives A(L[t])=A(L), so every class in the kernel comes from the constant base and has zero normalized part. Thus it suffices to work after this splitting.

There is an exact sequence

\[
0\longrightarrow\mu_p^g\longrightarrow A[p]
\longrightarrow(\mathbf Z/p)^g\longrightarrow0.
\]

Normalized H¹(mu_p^g) on K[t] is zero because K[t]^*=K^* and Pic(K[t])=0. The normalized p-torsor group therefore injects into a vector of Artin–Schreier polynomial classes. The boundary of a vector f=(f_j) is represented, in the i-th multiplicative coordinate, by

\[
\alpha_i=\sum_j f_j(t)\omega_{ij},\qquad
\omega_{ij}=d\log x_{ij}.
\]

This cup-product formula can be checked directly: on a cover z^p-z=f, the closed form z^p dlog x has (1-C)-image f dlog x, and changing z by an F_p constant produces the Kummer cocycle for x. Thus the formula has the required extension orientation without relying on a sign guessed from notation.

### 4.2 Cartier and the leading polynomial degree

For the smooth essentially finite-type F_p-algebra K[t], Illusie's logarithmic Cartier sequence gives

\[
0\longrightarrow O^*/O^{*p}\xrightarrow{d\log}Z^1
\xrightarrow{1-C}\Omega^1\longrightarrow0
\]

on the etale site. Frobenius makes Z¹ a coherent module, so it has no higher cohomology on this affine. Flat Kummer and etale/fppf comparison therefore identify the degree-two mu_p group with the cokernel of 1-C on global forms. In particular a zero boundary alpha_i can be written beta_i-C beta_i with beta_i closed and polynomial in t.

Give t weight one, dt weight one, and coefficient differentials over K weight zero. Cartier divides positive polynomial weight by p (or kills the term), while exact forms are killed. Hence the highest positive-weight part of beta-C beta is the highest part of beta and is closed. If d is the greatest degree of a nonconstant vector coefficient of f, and a_j are its leading coefficients, vanishing of all the boundary classes implies

\[
d\bigl(t^d\sum_j a_j\omega_{ij}\bigr)=0
\quad\text{for every }i.
\]

If p does not divide d, the dt component gives sum_j a_j omega_ij=0. Independence of the entries in any row forces all a_j=0, a contradiction. If p divides d, the remaining equations are

\[
\sum_j da_j\wedge\omega_{ij}=0\qquad\text{for every }i.
\]

### 4.3 The symmetric linear-algebra lemma

Let the symbols omega_ij=omega_ji, i<=j, be linearly independent in a vector space of differentials, with g>=2. If vectors v_j satisfy sum_j v_j wedge omega_ij=0 for every i, then every v_j is zero.

First project onto the quotient by their span: for any fixed i, independence of the row entries forces the component of each v_j outside that span to vanish. For a pair i!=j, project onto the three-dimensional span of omega_ii, omega_ij, omega_jj and use the two corresponding row equations. Writing these three symbols as a,b,c gives

\[
v_1\wedge a+v_2\wedge b=0,
\qquad v_1\wedge b+v_2\wedge c=0.
\]

Writing v_1=Aa+Bb+Cc and v_2=Da+Eb+Fc, the first equation gives D=B and C=F=0; the second gives A=D=E=0, hence all coefficients vanish. This works also in characteristic two. The coefficients of a form omega_jk not involving a fixed index i are eliminated by the coefficient of omega_jk wedge omega_ii in row i; no other summand can supply that wedge. These pairwise and remaining-coefficient observations eliminate every component of every v_i.

Applying the lemma to v_j=da_j gives da_j=0. Since K is finitely generated over a perfect field, the kernel of the absolute differential is K^p. Write a_j=b_j^p. Subtract the Artin–Schreier coboundary

\[
(b_jt^{d/p})^p-b_jt^{d/p}
\]

from each f_j. This removes its degree-d coefficient without changing the boundary class and strictly lowers the maximal degree. Induction leaves only constants; normalization at t=0 removes them. Therefore the normalized p-torsion group is zero. A nonzero p-primary torsion group always has a nonzero element of order p, so the entire normalized group is zero.

This proves the generic matrix criterion. Applying it successively over K(t_1,...,t_{r-1}) proves the result for every finite number of affine coordinates, since the independent differentials remain independent under a separable purely transcendental extension.

### 4.4 Why ordinary Siegel moduli satisfies the criterion

Katz's Serre–Tate Theorem 2.1 identifies the formal deformation space of an ordinary g-fold with bilinear multiplicative parameters on its etale Tate module and the dual Tate module. The duality formula in part (3), together with the lifting criterion in part (4) for a principal polarization, makes the parameter matrix symmetric. The independent upper-triangle parameters give the formal coordinates of the polarized deformation space.

After choosing dual bases, write those parameters q_ij=1+t_ij. Their logarithmic differentials are independent in the continuous cotangent space, and the construction of the p-divisible extension on pp.149–152 identifies their level-p Kummer coordinates with the stated x_ij. Smoothness of the fine moduli scheme and faithful flatness of completion transfer this independence to the generic function field. A nonempty open has the same generic point, so the criterion applies to every U in the statement. Finite auxiliary symplectic level only provides a fine moduli scheme and a universal family; taking the finite field to contain the level pairing is exactly the required field-of-definition condition.

### 4.5 Genus-two pointed families

Use the ordinary principally polarized g=2 moduli space. Its decomposable locus has dimension two, whereas the ordinary space has dimension three, so a nonempty open consists of indecomposable polarized abelian surfaces. Etale locally a relative ample line representing the polarization exists; the zero section removes the Brauer obstruction to an actual rigidified line. Its unique relative theta divisor gives a family of curves.

An indecomposable principal theta divisor on an abelian surface is a smooth genus-two curve. Its self-intersection is two and adjunction gives arithmetic genus two. If an irreducible theta divisor were singular, its normalization would have genus at most one: genus zero cannot map nontrivially to an abelian variety, while a genus-one image is an elliptic translate with self-intersection zero, contradicting ampleness. If theta were reducible, the intersection calculation gives two elliptic factors meeting once, which is precisely the decomposable polarization excluded above. The usual Abel map identifies its Jacobian with the given principally polarized surface; the degree-one claim also follows by comparing the principal theta self-intersections under the resulting isogeny.

Pull the curve family back to a suitable smooth affine open of its own total space. The diagonal is now a section. This base maps smoothly and dominantly to the ordinary moduli open, so the generic Kummer differential independence survives. Everything is defined after a finite extension of the finite field, as permitted by the existential assertion. The relative-period result with a section has n=1 and identifies the relative Brauer group with torsion H¹ of the Jacobian. The universal cylinder isomorphism therefore gives the asserted relative Brauer invariance. No assumption of p-primary Brauer homotopy invariance for the base is made.

### 4.6 Independent controls

The separate program `code/2612.00004v4/constant/reconstruction_controls.py` constructs the symmetric wedge-equation matrix from the definition of exterior products, rather than entering its expected rank. For g=1,...,6 and p=2,3,5,7 it finds kernel dimension one when g=1 and zero for every g>=2. Removing the off-diagonal independent form in g=2 produces a nonzero kernel, confirming that independence cannot be discarded. This is a finite control of the proved linear lemma, not a replacement for it.

There is also a geometric differential negative control for g=1. In K=F_p(q), set omega=dlog q and f=q t^p. Then f omega=t^p dq=d(qt^p) is exact, although f is not an Artin–Schreier coboundary modulo constants. Thus the one-dimensional version of the generic matrix hypothesis cannot imply cylinder invariance.

The program also checks the product-incidence multinomial coefficients, the exact finite-fibre probabilities detecting the Bucur–Kedlaya typo, and the abstract finite-period diagram. It was rerun from an isolated directory containing only the script, with identical output and no stderr. The exact hashes and command are recorded in `reconstruction_clean_rerun.json`.

## Primary sources newly opened in these attempts

- Bucur, A., & Kedlaya, K. S. (2012). *The probability that a complete intersection is smooth*. Journal de Théorie des Nombres de Bordeaux, 24(3), 541–556. Theorem 1.2, p.543, and surrounding explanation pp.542–544; primary published PDF: https://jtnb.centre-mersenne.org/item/10.5802/jtnb.810.pdf. SHA256: `d2c2e546c337a357ad2b0ea78ba1f7b4d3b163217ec8ac8dc57cf80cd4c57efe`. The rank-k local probability typo is separately recorded above.
- Illusie, L. (1979). *Complexe de de Rham-Witt et cohomologie cristalline*. Annales Scientifiques de l'École Normale Supérieure, series 4, 12(4), 501–661. Section 0, Theorem 2.1.17 and Corollary 2.1.18, p.517; (2.1.22)–(2.1.24), p.518. Primary PDF: https://www.numdam.org/item/ASENS_1979_4_12_4_501_0.pdf. SHA256: `bf9b783b4f5f255133c68ccb544aec029f25828aa943a744ccb6958d51f218d8`.
- Katz, N. M. (1981). *Serre–Tate local moduli*. In *Algebraic Surfaces*, Lecture Notes in Mathematics 868, pp.138–202. Theorem 2.1(1)–(4), pp.148–149; construction pp.149–152. Primary author scan: https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf. SHA256: `9c1209a71dbcd8f14da7cc42cf768fcfabaf43d2dc317483a992d5ceaf377938`.

Existing exact-source records cover the regular generic-injectivity, finite-flat affine cohomology, Poincare/Abel and finite-field finiteness inputs. No external paper is copied into this delivered reconstruction record.
