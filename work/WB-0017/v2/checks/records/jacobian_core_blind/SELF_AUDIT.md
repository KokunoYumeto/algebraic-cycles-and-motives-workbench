# Self-audit before comparison

Agent: **GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; numerical effort not exposed**.

This audit concerns only the independent reconstruction in this directory. No source-proof comparison has occurred. This is same-model checking, not human, model-diverse, or formal verification.

## 1. Verdicts

| Packet item | Independent result | Main dependency or delicate point |
|---|---|---|
| A, ppav dimensions at most five | Proved for positive-dimensional curve-class clause and all scalar cases | Complex Prym dominance, exact adjoint coefficient two, principal-polarization lifting and integral cycle specialization |
| A, ppav dimension six | Proved | ADFIO exponent-six theorem/curve corollary, then lifting and specialization |
| A, arbitrary surfaces/threefolds | Proved | Full polarization quotient in arbitrary characteristic; degree equals Euler characteristic; ample gcd; `chi(P)=±1` on `A x widehat A` |
| B | Proved | Curve-to-homomorphism lemma for the first divisibility; integral Hodge theorem on products of Jacobians for the second |
| C | Proved as a deduction from identified contemporary primary theorems | Explicit preprint versions supply `m=2`, `m=6`, and prime divisibility; their long proofs/computations are imported |
| D | Proved directly | Normalization of integral curves, Abel–Jacobi duality, faithful Tate realization at one prime; no rational denominators |
| Q | Proved | Proper abelian subvarieties have dimension `g`; Fourier rank-one lattice `eac=b²`; integral Hodge curves in dimensions two and three |

No substantive counterexample or unresolved proof gap was found. There is a literal edge-case correction: the stronger curve-class formula in A needs `g>=1` if the scalar sentence is intended to include dimension zero.

## 2. Coefficients and integrality checks

### Scalar ideal

The set of individually realizable integers is closed under addition and integer multiplication by actual product/sum maps. A Bezout combination therefore gives a real scalar factorization, not merely a numerical gcd.

### Minimal class

The divided power `theta^(g-1)/(g-1)!` is integral in the exterior cohomology lattice. Pairing with `H^1 wedge H^1` gives the inverse principal alternating form with coefficient one. For a nonprincipal polarization, the corresponding tensor is the adjugate `chi(L) lambda_L^{-1}`.

### Prym coefficient

Restriction of the Jacobian polarization is `2 theta`, hence the integral adjoint composed with the inclusion is `[2]`. The pushforward Abel–Jacobi curve is exactly twice the minimal class. No alternative Prym curve convention or power-of-two class is substituted.

### Prym–Tyurin coefficient

The same calculation uses exponent six, giving six rather than thirty-six. The specialization occurs at the cycle level and introduces no field-degree multiplier.

### Isogeny transfer

For the polarization quotient `q`, `deg(q)=chi(L)` follows by taking the positive square root of the polarization-degree equality. The scalar inverse supplied by killing the finite kernel is `[deg q]`, rather than an inverse in `Hom tensor Q`. The finite group scheme, not just its geometric points, is used in inseparable cases.

### Ample gcd

Backward finite differences of the integer-valued Hilbert polynomial recover any Euler characteristic from ample ones. No factorial or hidden rational interpolation coefficient is introduced.

### Square in B

The operation is pushforward on a curve class: `[s]_*` acts by `s²`. Confusing this with the contravariant action `s^(2g-2)` or the degree `s^(2g)` would invalidate the stated bound. The proof uses neither of those actions.

### Integral cycle coefficients

All produced cycles have integer coefficients. Negative coefficients are allowed as in the packet. Singular curves are normalized with degree-one pushforward. No proof replaces ordinary integer cycles with only `Z_ell`-linear combinations.

## 3. Characteristic and field checks

1. The low-dimensional ppav constructions are used over the complex numbers, then specialized. No assertion is made that an étale Prym moduli construction or an E_6 cover has the same form in characteristic two or three.
2. Principal polarizations are separable in every characteristic. Oort's Corollary 2.4.2 thus applies at characteristic two.
3. The curve classes specialize in every prime-to-characteristic integral cohomology group simultaneously, because a single ordinary integer cycle is specialized.
4. The exact homomorphism equality is detected at one allowed prime. This does not assert the Tate conjecture or fullness of the Tate realization.
5. The unrestricted polarization quotient is essential for arbitrary polarizations of degree divisible by the characteristic. Milne's prime-to-characteristic Corollary 13.10 was explicitly rejected as an insufficient citation for that step. The full theorem is recorded with Mumford's exact locator and Oort's explicit published restatement.
6. Descent to a field of finite type and a finite-type cycle parameter space handles algebraically closed fields that do not themselves embed into the complex numbers.
7. The proof uses algebraic closedness for basepoints, normalizations over a perfect field, and principal polarization quotienting. It does not claim the same result over nonclosed fields.

## 4. Detailed check of D

For one normalized curve with projections `(x,y)`, the action is `y_*x^*`. Under the specified duality it is the realization of

`y_J lambda_C^{-1} widehat{x_J}: A -> A`.

Given a factorization component `b_i a_i`, choose the first curve projection using `widehat{a_i} lambda_C`, and the second using `b_i`. Duality then recovers `a_i` exactly, because the Jacobian polarization is symmetric. This proves both directions without clearing denominators.

The universal sign is harmless: use one convention consistently, or multiply the constructed cycle by the global sign. The integer zero and negative integers are included. Genus-zero components have no effect on the relevant action.

## 5. Detailed check of Q

### The integral basis

`NS(X)=Z D + Z P + Z Dhat` is the full lattice, not just a rational spanning set. `End(A)=Z` determines the mixed Hom generator; primitivity of the given polarization and the exponent `e` determine the diagonal generators. The canonical Poincaré class is primitive independently of the polarization type.

### Proper support

Simplicity and the isotypic decomposition of `X` force every proper positive-dimensional abelian subvariety to have dimension exactly `g`. Fourier functoriality pulls a divisor class back from a quotient of that dimension. Thus each generating image is rank one in the two-by-two scalar matrix. A sum of such images need not itself have rank one; the proof correctly takes the subgroup they generate.

### Exact equation

The polarization matrix becomes `[[a,b],[b,ce]]` after rational identification of the isogenous factors. Its determinant is `eac-b²`. There is no factor two multiplying the mixed coefficient. This matches the normalized Poincaré bundle convention in the packet.

### Integral upper containment

A rank-one integral divisor form descends to the quotient by its saturated radical lattice. This gives an integral divisor class on the quotient. Its inverse Fourier class is algebraic by the dimension-two/three lemma, and dual inclusion supplies a cycle supported on a proper abelian subvariety. Thus rank-one classes are genuinely realized; rational generation alone was not used.

### Arithmetic generator

`e | b²` forces `v_ell(b)>=ceil(v_ell(e)/2)`. Conversely `(a,b,c)=(1,kappa,u)` realizes the bound. Examples: for `e=8`, `kappa=4` and `(1,4,2)` works; for `e=12`, `kappa=6` and `(1,6,3)` works; for `e=18`, `kappa=6` and `(1,6,2)` works. These are direct arithmetic checks, not evidence substituting for the proof.

### `R_A`

The Fourier image is `±P`, because the Poincaré polarization homomorphism on `A x widehat A` is unimodular factor interchange. It is not `eP`. The sign has no effect on the subgroup or its positive generator.

### Scope

The result is about curves on translates of proper abelian subvarieties only. No conclusion about all algebraic curves, nonalgebraicity of `R_A`, or nonsplitting of `A` is inferred.

## 6. External-dependency and verification limits

The reconstruction does not independently prove Beauville's Prym dominance, the ADFIO dimension-six dominance computation, the Beckmann–de Gaay Fortman integral Hodge theorem, or the recent matroid obstruction theorems. Their exact versions and propositions are recorded in the source log. Those are explicit inputs, as permitted by the packet.

Mumford's original book page was not directly opened; its precise unrestricted polarization-quotient statement is explicitly restated and cited in the inspected primary Oort paper. A source audit requiring direct inspection of every original edition should record that distinction rather than mark Mumford as directly read.

The complete computer-assisted rank calculation in the dimension-six obstruction paper was not rerun. This attempt is a mathematical reconstruction of the packet using that theorem, not a reproduction of the theorem's computational proof.

No theorem prover was used. No claim of human verification, cross-model checking, or numerical effort level is made.

## 7. Independence audit

* Only the statement packet was read as local project input.
* No project source proof, historical checker record, other worker's reconstruction, or completed-paper artifact was opened.
* One broad literature-search batch incidentally displayed apparent project-authored search snippets, including active-paper statement snippets and unrelated project-family snippets. These were disclosed immediately to the root and are fully logged. They were not opened or accepted as evidence.
* External primary proofs and theorem statements were permitted and were read as logged. “Independent” here means independent of the project's proof, not independent of published mathematical literature.
* The proof, self-audit, source/exposure log, freeze declaration, and SHA256 manifest are sealed before comparison. Any later comparison must be separate from these frozen files.
