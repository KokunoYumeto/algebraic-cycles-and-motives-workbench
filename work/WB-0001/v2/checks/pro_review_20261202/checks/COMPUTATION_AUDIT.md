# Exact computation audit for E_H01_DELIGNE_v3

GPT-6 Astra Pro (OpenAI), 2 December 2026; separate mode and effort setting not exposed. Run /root/p01_recursion. The complete mathematical justification is in recursion/AUDIT.md.

## What was reproduced

The submitted paper explicitly specifies the determinant recurrence and the range of odd primes up to13 and k≤40. The new program reproduces that range exactly for every positive k=1,...,40. The even-k theorem cases form a recorded subset; odd determinants are included without assuming that their degree or leading coefficient has the even-k formula.

The submitted sign and nilpotent examples specify their matrices symbolically. Those identities were checked symbolically over Q(c,L,a,b,d,n), so no arbitrary numerical value of c or L is being passed off as a universal check.

The finite-field Gauss tests are new explicit checks of the current formula, beyond the historical k=2 check mentioned in the source. They are not described as historical tests. The original corresponding programs were not identified in the bounded cited workbench records; WORKBENCH_RECEIPT.json records this search. The relevant F50 intake does describe its historical proof and a bad-length example q=5,k=4, but supplies no executable Gauss/squarefreeness script. The new program includes that field and length for the quadratic character formula, and correctly does not apply the smooth-curve W_k formula because D_4 is not squarefree there.

## Results

| Check | Exact scope | Result |
|---|---|---|
| Determinant squarefreeness | 5 primes ×40 positive lengths | 200 cases;170 squarefree,30 nonsquarefree |
| Even-k subset | 5 primes ×20 even lengths | 83 squarefree;82 satisfy p∤k+1; the extra case is(3,2) |
| Consecutive determinant gcds | Same200 cases | Every gcd is1 |
| Symbolic determinants and path identities | Lengths1,...,10 | Tridiagonal determinant, recurrence, reciprocal adjacency formula and Laurent identity agree |
| Sign/S3 counterexamples | Symbolic matrices plus explicitly stated tensor/power ranges | PASS |
| Nilpotent adjoint/traces | Symbolic size-three Jordan block, general u∈Q[N] | PASS |
| Exact finite-field Gauss remainder | 37(field,k) cases in10 fields | PASS |
| Individual quadratic-form sums | Every h in each of the37 cases | 765 exact equalities |
| Direct tuple enumeration | All selected cases with Q^k≤20,000 | 18 independent enumeration checks |
| W_k formula | Every selected case with D_k squarefree | 30 exact equalities |
| Gauss extension relation | Base fields and recorded extension degrees | 16 checks, including6 nontrivial extensions |
| Fourier orthogonality and conic example | Each of10 fields | Exact K K*=Q I and N=Q-1,R=-Q |

All completed checks pass. The original programs and the separate instance replay outputs are kept distinct. The exact scripts are check_determinants_and_matrices.py and check_gauss_remainder.py; their final SHA-256 values are80c99255e0742a1200b35030fda19a5af352a920564461a3b1c87abf78e8ca2b and876a7ed1fed02f2342449f20393abe05cfc2672b2667e4dca0d156bf07946444, respectively.

## Determinant and matrix algorithm

For each p, the program constructs D_j in F_p[h] by the recurrence and independently compares its coefficients with sum_r(-1)^r binom(j-r,r)(h^2/4)^r. The derivative gcd decides squarefreeness exactly, including degree drops for odd j. The polynomial and derivative-gcd coefficients are retained for all200 cases. The program separately computes actual symbolic tridiagonal determinants up to size10 and compares them with the recurrence and path-polynomial formula.

The sign checks include the commuting single-insertion cancellation, the inverse-exchange example with even composite-power trace2, the noncommuting order-four example with equal fourth powers, and exact integral S3 matrices. For the nilpotent example it supplies a nondegenerate symmetric form B, verifies its determinant and adjoint, evaluates Tr(u^dagger u), and computes the trace of u exp(nN), characteristic polynomial, exterior powers, tensor powers and dual trace. These universal symbolic identities support the reasoning; finitely many tested tensor exponents are not presented as the proof for all tensor powers.

## Independent tuple-count algorithm

Finite fields are constructed as F_p[X]/G with a verified monic irreducible polynomial. Field elements have explicit power-basis integer labels. The actual field trace is the sum of Frobenius conjugates, checked to land in F_p and to be surjective. F_27 is included, so multiplying a single coordinate by the extension degree would fail the tests.

The dynamic program counts tuples by three data: their last coordinate, the sum of adjacent products, and the absolute field trace of the sum of coordinate squares. Appending a coordinate updates these data by field arithmetic. It uses no quadratic diagonalization, determinant, quadratic character or W_k formula. After the last step, summing over the last coordinate gives exact integer frequencies indexed by path sum and character exponent. Eighteen small cases are checked again by exhaustive tuple enumeration.

Every additive character value is represented in Z[z]/(1+z+...+z^(p-1)). Frequency vectors of length p are reduced by subtracting the final coefficient from the others. Multiplication uses exact cyclic convolution followed by that reduction. All reported Gauss sums, remainders and comparisons are algebraic integers in this exact quotient; no complex floating-point tolerance is used.

For each h, the independent frequency table gives the quadratic-form sum. The program compares it with chi(D_k(h))g_E^k in the nonsingular case and Q chi(D_(k-1)(h))g_E^(k-1) in the degenerate case. It compares their h≠0 sum with QN-M^k, also computed from the tuple table.

## W_k, finite étale signs, and point counts

In squarefree cases the program counts the affine curve points directly by testing z^2=D_k(h), adds the correct infinity contribution1+chi(a), and obtains the H1 trace. It constructs a second model of V_k from the irreducible factors of D_k over F_p. A degree-d factor yields a signed Frobenius cycle T^d-epsilon; epsilon is the quadratic character of the resultant norm of D_(k-1). Traces from these signed cycles agree with the direct sum over rational roots. This independently checks the finite étale anti-invariant interpretation and its signs.

Combining those two traces with gamma_E=-g_E and the Tate factor Q gives exactly -R. The twist check uses the nonsemisimple matrix [[2,1],[0,2]], whose extension-degree trace is2·2^n. A coefficient prime such as ell=17 makes this a valid continuous Galois representation for every tested characteristic. The tensor factor multiplies both sides by the kth power of that trace.

The fields and tested lengths are:

| Field size | k values |
|---:|---|
|3,5,7,11,13,9,27|2,4,6,8|
|25,49,81|2,4,6|

The Gauss lifting check includes F_9/F_3, F_25/F_5, F_27/F_3, F_49/F_7, F_81/F_3, and F_81/F_9. It therefore tests both non-prime base fields and extension degree divisible by the characteristic.

For additional exact consistency, Newton identities recover these H1 characteristic polynomials from the counted extension-field traces: for p=3,k=4, T^2+3; for p=3,k=6, T^4+2T^3+3T^2+6T+9; for p=7,k=4, T^2-4T+7. Their integral coefficients and expected reciprocal relations are verified. The genus-zero p=3,k=2 case yields the constant polynomial1.

## Provenance and limits

This reproduces the stated determinant range and exact matrix formulas with new code, and supplies explicit additional Gauss/W_k checks. It is not a replay of an unidentified historical executable. Neither finite testing nor point-count reconstruction is substituted for the universal proof in recursion/AUDIT.md. Nonsquarefree cases retain the exact quadratic-form decomposition but are excluded from the smooth-curve W_k assertion.

RUN_HISTORY.md records the sole initial execution failure: SymPy's expression-level factor-list wrapper tried to order FLINT modular coefficients. Switching to the polynomial object's factor_list method resolved that interface issue; the complete run then passed. No failed run is counted as a mathematical pass. Execution receipts record the source and result hashes and the observed timings. Separate-instance code review and isolated replays provide the second check.
