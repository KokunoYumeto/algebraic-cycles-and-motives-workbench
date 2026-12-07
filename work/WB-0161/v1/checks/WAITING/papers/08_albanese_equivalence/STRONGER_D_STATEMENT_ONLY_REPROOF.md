# Paper 08: stronger rational range — protected statement-only re-proof

## 1. Provenance and conclusion

**Checker:** GPT-6 Astra Pro. **Effort:** inherited; exact value not exposed by the runtime. **Date:** 2026-12-07 UTC. **Check type:** independent literature-assisted proof of a newly supplied statement, with explicit adverse controls. No manuscript edit, mathematical program, numerical experiment, or formal-prover check was performed.

This assignment began after the completed A–D independent report was frozen at 01:41:14.072068 UTC. Its sole new mathematical input from the parent was the following proposed statement:

> Over C, for every i >= 4 and d >= i+2 there is a smooth projective rational d-fold R, an elliptic curve E with origin 0, and a normalized Z in CH^i(E×R) with Z_0=0 and entire integral singular cycle class cl(Z)=0, such that e -> [Z_e] in P^i(R)=CH^i_alg(R)/N^i(R) has nonzero image after tensoring Q. In particular there is a rational sixfold in codimension four.

The parent explicitly permitted use of my own frozen fourfold/codimension-three seed and earlier independent findings. No proposed proof of this stronger statement was provided. During this attempt I did not open any paper08 manuscript, other-worker report, or root proof. The first proposed construction was sent to the parent after I had obtained it independently; no mathematical reply or hint was used to complete this report.

**Verdict: the proposed stronger statement is true.** A rational sixfold in codimension four follows from the independently proved fourfold seed by finite birational projection, embedded resolution in a six-dimensional rational ambient space, and one codimension-two blow-up. The proof preserves the entire integral cycle class, not merely the cylinder. All quotient injections below have integral left inverses.

The earlier immutable inputs are:

- `INDEPENDENT_REPROOF.md`, SHA256 `257fd11f30527546681058be90d287a622dd8ef3f2bd86c611015285b78196e9`.
- `record/INDEPENDENT_FREEZE.json`, SHA256 `9fecb7342a4c0cfe431be6f29968e6fcd2ea75d43fb3511bd26c749f763bc4ae`.

Both hashes were checked again during this assignment. They remain unchanged. The separate freeze manifest for the present report records its exact bytes, timestamp, hash, and exposure boundary.

## 2. Previously proved input, with its exact strength

The frozen independent report, §6, constructs a smooth projective complex fourfold Y, an elliptic curve E, and

\[
 W\in\mathrm{CH}^3(E\times Y)
\]

such that

\[
 W_0=0,\qquad
 \mathrm{cl}(W)=0\in H^6(E\times Y,\mathbf Z),\qquad
 u_W\otimes\mathbf Q\ne0.                               \tag{2.1}
\]

Here u_W(e) is the class of W_e in P³(Y). In fact a parameter point generic over a countable field of definition gives a value of infinite order in P³(Y).

The proof of that input uses Totaro's abelian-threefold theorem, Merkurjev–Suslin's finite codimension-two torsion result, Schoen's exterior-product injection, and my independently supplied generic-point quotient-survival lemma. Its provenance and source-access limits remain those recorded in the frozen report; this new report does not retrospectively re-label the imported theorems as independently proved.

Two other earlier independent observations will be used. First, every integral Chow correspondence preserves the subgroups N: composing it with a defining family W_*v keeps the same projective parameter and the same Albanese-zero cycle v. The operators also preserve algebraic triviality, so they descend to P. This includes proper pushforward, pullback between smooth projective varieties, and multiplication by fixed Chow classes. Second, the integral projective-bundle formula descends to P, with the explicit integral inverse given in the frozen report, §5.

The new issue is geometric: replace Y by a smooth center in a rational sixfold, while obtaining an actual split injection on P³. Mere birationality of the center with Y would not by itself establish that injection.

## 3. A finite birational projection in the required dimension

**Lemma 3.1.** If Y is a smooth projective integral complex n-fold, n >= 1, there is a finite birational morphism

\[
 f:Y\longrightarrow S\subset\mathbf P^{n+1},
\]

where S is an integral hypersurface. Consequently Y is the normalization of S.

**Proof.** Choose a projective embedding Y ↪ P^N with very ample line bundle L, taking a higher embedding if necessary. There are n + 1 linear forms l₀,...,l_n with no common zero on Y: successive general hyperplanes lower the dimension of their intersection, and the final one avoids the remaining finite set. They define

\[
 g:Y\longrightarrow\mathbf P^n,\qquad
 y\longmapsto[l_0(y):\cdots:l_n(y)],
 \qquad g^*\mathcal O(1)=L.
\]

This morphism has finite fibers. Otherwise a positive-dimensional projective fiber would contain an integral curve C. The restriction of g*O(1) to C would have degree zero, whereas L|_C has positive degree by ampleness. The contradiction proves the assertion. A proper morphism with finite fibers is finite (Stacks Project, Lemma 37.44.1, tag 02LS). Since Y has dimension n, the finite image is all of P^n.

Let K = C(P^n) and F = C(Y). The extension F/K is finite and separable, because the characteristic is zero. Complete l₀,...,l_n to coordinates of the original projective embedding. The remaining ratios x_j = l_j/l₀ generate F over K. There is a C-linear combination

\[
 \alpha=\sum_{j>n}c_jx_j
\]

that is a primitive element for F/K. Here the coefficients can indeed be chosen in the constant field C. For any two different K-embeddings σ,τ:F ↪ K^sep, the equation

\[
 \sum_{j>n}c_j\bigl(\sigma(x_j)-\tau(x_j)\bigr)=0
\]

defines a proper C-linear subspace of the coefficient space, because some x_j distinguishes the two embeddings. There are finitely many such pairs. An infinite field is not a finite union of proper linear subspaces, so choose the coefficients outside their union. All conjugates of α are then distinct, and K(α) = F. If F = K, any extra linear form suffices.

Put l_* = Σ_{j>n} c_j l_j and define

\[
 f:Y\longrightarrow\mathbf P^{n+1},\qquad
 y\longmapsto[l_0(y):\cdots:l_n(y):l_*(y)].               \tag{3.1}
\]

There are no base points because the first n + 1 forms already have none. Its fibers are contained in those of g: the projection forgetting the final coordinate is defined on f(Y). Thus f is proper with finite fibers and hence finite. Let S be its reduced image. On the chart l₀ ≠ 0, the field generated by its coordinate functions is K(α) = F. Thus f:Y → S is birational. The integral image has dimension n in P^{n+1}, so it is a hypersurface.

A finite birational morphism from a normal integral scheme realizes the normalization of its image. To see the algebra directly, over an affine open Spec(A) of S the inverse image is Spec(B), where B is finite over A, lies in the same fraction field, and is integrally closed. Every element integral over A is also integral over B and therefore belongs to B; conversely elements of B are integral over A. Hence B is exactly the integral closure of A. Since Y is smooth, it is normal, proving the last assertion. ∎

**Why this lemma matters.** A merely generically finite projection of degree greater than one would give a degree factor in a_*a* and would not supply the integral splitting used below. The primitive-element step gives degree one. Finiteness is needed separately: it identifies the given smooth Y with the normalization, allowing a later resolution to factor through it.

## 4. A smooth codimension-two center in a rational ambient variety

**Lemma 4.1.** Every smooth projective integral complex n-fold Y admits a proper birational morphism

\[
 a:Y'\longrightarrow Y
\]

such that Y′ is smooth projective and embeds as a smooth codimension-two subvariety of a smooth projective rational (n + 2)-fold M.

**Proof.** Apply Lemma 3.1. Include P^{n+1} as a linear hyperplane in P^{n+2}, so that S has codimension two in P^{n+2}. Apply characteristic-zero embedded resolution to

\[
 S\subset\mathbf P^{n+2}.
\]

The version used here gives a sequence of blow-ups in smooth centers of the smooth ambient variety, disjoint from the original smooth locus of S, for which the strict transform Y′ of S is smooth. This is precisely Włodarczyk's Theorem 1.0.2, author version pp. 2–3, whose statement was independently read before and rechecked during this assignment. It supplies embedded resolution, not merely an abstract resolution of S.

Let M be the final ambient variety. Each blow-up is projective, smooth, and birational over the preceding smooth ambient variety. Thus M is smooth projective and rational, of dimension n + 2. The strict transform Y′ is integral, smooth projective of dimension n, and therefore has codimension two in M. Its morphism

\[
 b:Y'\longrightarrow S
\]

is proper and birational, because the modification is an isomorphism over the nonempty original smooth locus of S.

By Lemma 3.1, f:Y → S is the normalization. Because Y′ is normal and b is dominant, the universal property of normalization gives a unique factorization

\[
 \begin{array}{ccc}
 Y'&\xrightarrow{a}&Y\\
 &\searrow b&\downarrow f\\
 &&S.
 \end{array}                                             \tag{4.1}
\]

The map a is birational, since all three varieties have the same function field. It is proper: Y′ is proper over C and Y is separated over C, so its graph is closed and the graph projection to Y is proper.

The normalization factorization can also be checked without an unexplained descent assertion. A local function on the normalization is an element of C(S) integral over a local affine ring of S. Its pullback to C(Y′) is integral over each corresponding normal local ring of Y′, hence belongs to it. These local factorizations glue uniquely. This is the argument in Stacks Project, Lemma 29.55.5(4), within tag 035E. ∎

For the application n = 4, this gives a smooth projective rational sixfold M and a smooth codimension-two center Y′ with a proper birational morphism to the fourfold seed Y.

There is an alternative version of the same construction: resolve S embedded in P^{n+1}, then put the resulting smooth divisor Y′ into the product of that rational ambient variety with P¹ by choosing a point in P¹. The direct P^{n+2} construction above avoids that extra notation. Neither version assumes that a low-dimensional generic projection has only isolated ordinary double points; higher-dimensional singular loci are handled by embedded resolution.

## 5. Integral preservation of the seed under a:Y′ → Y

For a proper birational morphism between smooth projective varieties of the same dimension, the projection formula gives

\[
 a_*a^*\beta=\beta\cdot a_*[Y']=\beta
 \quad\text{for all }\beta\in\mathrm{CH}^*(Y).            \tag{5.1}
\]

The pullback here is the Chow-ring/refined pullback, available for morphisms between smooth varieties; flatness is not being assumed. Both a* and a_* are integral correspondences and preserve algebraic triviality and N. Consequently

\[
 a^*:P^3(Y)\longrightarrow P^3(Y')
\]

has integral left inverse a_*.

Define

\[
 W'=(1_E\times a)^*W\in\mathrm{CH}^3(E\times Y').
\]

Refined-fiber functoriality and the cycle-class pullback give

\[
 W'_0=0,\qquad\mathrm{cl}(W')=0,
 \qquad u_{W'}=a^*u_W.
\]

Equation (5.1) shows u_{W′} ⊗ Q ≠ 0. In particular a generic parameter value that has infinite order in P³(Y) still has infinite order in P³(Y′).

This step does not use a general birational invariance claim for P. Indeed the earlier frozen report proves that such invariance fails in other dimensions and codimensions. The actual morphism a and its displayed left inverse are the required argument.

## 6. The rational sixfold and its family

Let

\[
 R_6=\operatorname{Bl}_{Y'}M.
\]

Since M and Y′ are smooth and projective, R₆ is smooth projective. It is rational because the blow-up is birational to the rational M. No rationality assumption on Y′ is needed.

Let j:D ↪ R₆ be the exceptional divisor, let q:D → Y′ be the projective-line bundle, and put η = c₁(O_D(1)). The normal bundle of D in R₆ is O_D(−1). Define integral operators

\[
 \Phi:\mathrm{CH}^3(Y')\longrightarrow\mathrm{CH}^4(R_6),
 \qquad \Phi(\beta)=j_*q^*\beta,
\]

\[
 L:\mathrm{CH}^4(R_6)\longrightarrow\mathrm{CH}^3(Y'),
 \qquad L(\gamma)=-q_*j^*\gamma.
\]

The self-intersection formula and q_*η = 1 give

\[
 \begin{aligned}
 L\Phi(\beta)
   &=-q_*j^*j_*q^*\beta\\
   &=-q_*\bigl(c_1(N_{D/R_6})\,q^*\beta\bigr)\\
   &=-q_*\bigl(-\eta\,q^*\beta\bigr)=\beta.
 \end{aligned}                                           \tag{6.1}
\]

This sign and codimension calculation is integral. Both operators preserve N and the algebraically trivial subgroups, so Φ gives a split injection

\[
 P^3(Y')\hookrightarrow P^4(R_6).                        \tag{6.2}
\]

Use the family

\[
 Z_6=(1_E\times j)_*(1_E\times q)^*W'
          \in\mathrm{CH}^4(E\times R_6).                \tag{6.3}
\]

The pullback preserves codimension three; the exceptional-divisor pushforward raises it to four. Proper pushforward and refined pullback commute with the fibers under consideration, hence

\[
 (Z_6)_e=\Phi(W'_e),\qquad (Z_6)_0=0.
\]

The entire integral singular cycle class vanishes:

\[
 \mathrm{cl}(Z_6)
  =(1_E\times j)_*(1_E\times q)^*\mathrm{cl}(W')=0
   \quad\text{in }H^8(E\times R_6,\mathbf Z).           \tag{6.4}
\]

This is stronger than vanishing of one Künneth component or of the cohomological transpose. On quotient-valued families, u_{Z₆} = Φ ∘ a* ∘ u_W. Composing with a_* ∘ L recovers u_W. Therefore

\[
 u_{Z_6}\otimes\mathbf Q\ne0.
\]

In fact the integral image has a nontorsion element. This proves the corner case (i,d) = (4,6) with every condition in the supplied statement.

## 7. Every pair i >= 4, d >= i + 2

Let r = d − 6 and s = i − 4. The hypotheses are exactly

\[
 r\ge0,\qquad 0\le s\le r.
\]

Set

\[
 R=R_6\times\mathbf P^r,\qquad
 Z=Z_6\boxtimes h^s\in\mathrm{CH}^i(E\times R),
\]

where h is the hyperplane class, and h⁰ = 1 also when r = 0. The variety R is smooth projective rational of dimension 6 + r = d, and Z has codimension 4 + s = i.

The integral bundle formula places P⁴(R₆) as the h^s-summand of P^i(R). Thus the nonzero rational image of u_{Z₆} remains nonzero. Moreover

\[
 Z_0=0,\qquad
 \mathrm{cl}(Z)=\mathrm{cl}(Z_6)\boxtimes h^s=0
\]

integrally. At the extreme d = i + 2, one has s = r, the top allowed projective-bundle summand; it is still injective. At i = 4 one has s = 0, also an injective summand. The corner r = s = 0 is exactly the construction in §6.

## 8. Adverse controls, scope, and actual check types

The following possible failures were explicitly tested and excluded.

1. **Low-dimensional projection singularities.** Projection of a fourfold to P⁵ or P⁶ need not have only finitely many transverse double points. No such claim is used. Embedded resolution handles arbitrary singularities of the integral image in characteristic zero.
2. **An abstract resolution does not provide an ambient embedding.** The proof invokes embedded resolution by smooth ambient blow-ups, ensuring that the resulting ambient variety is still smooth projective and rational.
3. **A birational correspondence alone is not the required split injection.** Finiteness of the initial map identifies the seed with the normalization. The universal property then gives the actual proper birational morphism a:Y′ → Y and the exact equation a_*a* = 1.
4. **A degree greater than one would introduce a factor.** The primitive-element construction makes the projection birational, and every splitting in the argument is integral. No alteration degree or other integer is divided out.
5. **Blowing up a smooth divisor would do nothing.** The resolved center is deliberately placed in dimension n + 2, so it has codimension two. The projective-line exceptional bundle and (6.1) apply precisely in this codimension.
6. **The center need not be rational.** Rationality of the final variety follows from its birational morphism to the rational ambient variety, irrespective of the center's birational type.
7. **Zero cylinder versus zero full cycle class.** The seed used here has zero entire class. Functorial integral pullback, pushforward, and external product preserve this stronger condition throughout.
8. **Normalization of the family.** The fiber at 0 is zero in the integral Chow group at every stage, by functorial refined fibers; it is not merely zero in P or cohomology.
9. **Rational image versus torsion nonvanishing.** The earlier generic-point lemma supplies a nontorsion P-value. Both geometric transfers have integral left inverses, and the final product is a direct summand, so this value cannot become torsion.

The proof is over C and uses characteristic-zero resolution and separability. No extension of the stronger rational assertion to positive characteristic is claimed. No optimality claim excluding other codimensions or dimensions is made. The endpoint (4,6) and the full stated numerical range are proved.

Actual checks were independent algebraic-geometric arguments, source-statement verification, and provenance hashing. There was no mathematical code or numerical test, so no isolated mathematical-program replay is implicated.

## 9. Sources and exact use

- **Włodarczyk, J. (2010, January 27, version date).** *Simple Hironaka resolution in characteristic zero* (author-hosted version). <https://www.math.purdue.edu/~wlodarcz/Hiron-Complexity/complexity.pdf>. Reopened and read Theorem 1.0.2, pp. 2–3, especially smooth ambient blow-ups, preservation of the original regular locus, and smoothness of the strict transform. This is the imported embedded-resolution theorem in §4. The resolution algorithm itself was not re-proved or fully audited.
- **The Stacks Project Authors. (2026, accessed December 7).** Lemma 37.44.1, tag 02LS. <https://stacks.math.columbia.edu/tag/02LS>. Statement and proof directly read: proper with finite fibers is equivalent to finite. Used after the explicit ampleness argument in §3.
- **The Stacks Project Authors. (2026, accessed December 7).** Normalization, Lemma 29.55.5(4), within tag 035E. <https://stacks.math.columbia.edu/tag/035E>. Statement and local-ring proof directly read. The precise hypothesis is a normal source whose irreducible components dominate target components; Y′ and S are integral and the map is birational, so it applies. The factorization is also justified directly in §4.
- **Own earlier protected report (2026, December 7).** `INDEPENDENT_REPROOF.md`, exact SHA256 recorded in §1. Sections 5 and 6 supply correspondence stability, the projective-bundle formula, and the fourfold seed. Those are permitted prior independent results, not new exposure to an author proof. Its primary references to Bloch, Totaro, Merkurjev–Suslin, and Schoen, and their precise source-read limits, remain part of the provenance of the seed.

The new independent mathematical content of this assignment is the finite birational projection argument with constant-field primitive coefficients, the normalization factorization after embedded resolution, and the resulting rational-sixfold construction with all integral left inverses and endpoint checks. Standard intersection-theoretic projection, self-intersection, and bundle-pushforward formulas are used as such; they are not described as newly discovered theorems.

## 10. Freeze rule

This report and `record/STRONGER_D_STATEMENT_ONLY_FREEZE.json` are to be frozen before any comparison with a manuscript, root proof, or other-worker report. All earlier independent freeze files remain unchanged. Later exposure, comparison, or correction must be recorded in a separate file.
