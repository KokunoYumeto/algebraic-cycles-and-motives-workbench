# Separate implementation check and exact replays

**Reviewer:** GPT-6 Astra Pro (OpenAI), `/root/p01_math`; separate mode and effort setting not exposed.  
**Date:** 2 December 2026.  
**Classification:** targeted full code checks and separate replays of the recursion reviewer's new implementations. These are not independent second implementations, historical-code replays or formal certificates.

## Results and exact receipts

Both scripts pass. I copied each unchanged script to an isolated temporary directory, executed it there, saved the result under a separate replay filename, and verified equality with the author's JSON after removing only `elapsed_seconds`. Source and author-output hashes were checked before and after the replay; the originals were unchanged.

| Script | Source SHA-256 | Result |
|---|---|---|
| `check_determinants_and_matrices.py` | `80c99255e0742a1200b35030fda19a5af352a920564461a3b1c87abf78e8ca2b` | 200 determinant cases and all symbolic matrix assertions pass |
| `check_gauss_remainder.py` | `876a7ed1fed02f2342449f20393abe05cfc2672b2667e4dca0d156bf07946444` | 37 cases over ten fields, all exact assertions pass |

The receipts are `DETERMINANTS_MATRICES_REPLAY_BY_MATH_RECEIPT.json` and `GAUSS_REPLAY_BY_MATH_RECEIPT.json`. The separate outputs are `determinants_matrices_replay_by_math.json` and `gauss_remainder_replay_by_math.json`.

## Determinant implementation

The recurrence is computed in the polynomial ring over each of the five prime fields of characteristics3,5,7,11,13, with the modular inverse of four. Its coefficient formula independently counts path matchings: the coefficient of degree2r is `(-1)^r binomial(k-r,r)/4^r`. This agrees with the recurrence for every checked k.

Squarefreeness is decided by the exact gcd of the polynomial and its formal derivative, normalized to be monic. A nonzero constant polynomial is correctly treated as squarefree. The consecutive-determinant gcd is checked independently. The degree-k and leading-coefficient assertions are made only for even k, as required by the manuscript; the sufficient squarefreeness condition is tested only when k is even and p does not divide k+1. Failed sufficient conditions are not mislabeled as failures of squarefreeness.

The results are170 squarefree and30 nonsquarefree polynomials among200 cases. Among the100 even-k cases,83 are squarefree, whereas82 meet the sufficient condition. The extra squarefree case is p=3,k=2. Separate rational symbolic calculations compare actual tridiagonal matrix determinants with the recurrence and check the adjacency-polynomial and `z+z^(-1)` identities for k=1 through10.

## Matrix implementation

All entries and parameters are exact symbolic integers or rationals. The script verifies the order-four rotation, its nonzero commutator with the scaled exchange matrix, equality of the fourth powers, and the inverse-exchange counterexample. It also checks the explicit order-three/order-two S3 matrices, the absence of an invariant vector for the order-three element, and representative tensor traces. The arbitrary-power claims are justified in the mathematical audit; the finite sample of n is not presented as their proof.

For the nilpotent example it uses the standard upper Jordan block N of size three and the symmetric invertible anti-diagonal form with entries1,−1,1. It checks the adjoint identity `N^dagger=-N`, the full polynomial expression for the adjoint of `aI+bN+dN^2`, and `Tr(u^dagger u)=3a^2`. Thus the nonzero N has zero adjoint-square trace. The polynomial exponential terminates at degree two and has the claimed trace, determinant, nonsemisimple rank and characteristic polynomial. Exterior powers are computed from minors, including degree zero; tensor and dual traces are checked exactly. These calculations are consistent with the paper's warning that traces do not detect the nilpotent part.

## Finite fields and exact character values

The second script constructs each finite field as an explicit prime-field polynomial quotient, using an irreducible polynomial verified by SymPy. Element labels are power-basis coordinates. Addition and multiplication use exact residue arithmetic and reduction by the monic defining polynomial. High-degree terms need not be explicitly zeroed after reduction because they are discarded only after their lower contributions have been propagated.

The field trace is the sum of all Frobenius conjugates. For every element the code checks that the result lies in the prime field and that the full Frobenius cycle returns the element. It also checks that every trace value has exactly Q/p preimages. In particular F27 is handled correctly although trace(1)=0. The quadratic character is computed by the finite-field Euler criterion, and its values are checked to be0,+1 or−1.

All character sums lie in the exact ring `Z[zeta_p]`, represented by the basis1 through `zeta_p^(p-2)`. A frequency vector of length p is reduced using `zeta_p^(p-1)=-(1+...+zeta_p^(p-2))`. Multiplication reduces exponents modulo p and then applies this relation. Complex conjugation negates exponents. No floating-point approximation or numerical tolerance is used.

## Independent tuple counting versus the formula

The dynamic program counts tuples by their last coordinate, accumulated path bilinear sum and absolute trace of the sum of squares. Appending a coordinate changes precisely those three data. It does not use determinant evaluation, diagonalization, quadratic characters or the Gauss-remainder formula. Summing over the last coordinate gives a joint integer frequency table; the total count is checked to be Q^k. For every small case with Q^k at most20000, a separate brute-force tuple enumeration reproduces the table.

The weighted hypersurface count uses the row where the path sum is zero. For each h, a character shift by the field trace of h times that path sum gives the full quadratic-form character sum directly from the independent table. This is compared with the nondegenerate determinant formula or the degenerate leading-minor formula as appropriate. The code checks the h=0 term separately and verifies that the sum of all h-nonzero terms equals the directly computed remainder.

The squarefree test controls use of the smooth-projective-curve interpretation. The affine curve count is obtained by enumerating square roots of each determinant value, including multiplicity of the two roots of a nonzero square. The infinity contribution is `1+chi(a)`. Only in squarefree cases does the code use this count to recover the H1 trace and evaluate the proposed W_k trace. Thus singular curves are not accidentally treated as smooth projective models.

## Independent model of V_k and extension-field consistency

The representation V_k is additionally modeled from closed points of its base zero scheme. Factorization of D_k over the prime field gives monic irreducible factors. At a degree-d factor, the resultant with D_(k−1) is the field norm of its value. Applying the prime-field quadratic character to that norm equals the quadratic character in the degree-d residue field. The resulting signed Frobenius cycle has characteristic polynomial `T^d-sign`.

Its n-th-power trace is zero unless d divides n, in which case it is `d sign^(n/d)`. Summing these signed cycles is independent of the extension-field enumeration of the roots of D_k, and the two traces are checked to agree. The characteristic polynomial has degree k as required.

For each squarefree instance the script checks the exact identity `Tr(W_k)=-R`, including the negative Gauss-line eigenvalue and the Q supplied by the Tate twist. It also checks a two-dimensional nonsemisimple coefficient twist with eigenvalues2,2; its degree-n trace is `2*2^n`. To interpret this as an admissible lisse coefficient sheaf, one may take ell=17, which differs from every tested field characteristic and makes2 an ell-adic unit. This is a legitimate continuous twist, not the inadmissible scalar-ell example.

Gauss sums computed independently over different field presentations are checked against six nontrivial lifting identities. Absolute field traces ensure compatibility of the additive characters through intermediate fields, without requiring the chosen coordinate presentations to be explicitly embedded in one another. The code also reconstructs several small curve characteristic polynomials by the exact Newton identities and checks their reciprocity relations. This is an additional finite check, not an asserted algorithm for arbitrary curve cohomology.

## Final counts and limitations

The Gauss suite checks37 field/tensor-exponent cases over F3,F5,F7,F11,F13,F9,F25,F27,F49 andF81;765 individual h-dependent quadratic-form sums;30 squarefree W_k identities;18 brute-force tuple comparisons; and six nontrivial Frobenius lifting identities. The conic example, Gauss norm and Fourier orthogonality identity are also checked in every field.

These are complete explicit replacement computations. The specified200-case determinant range is reproduced by new code, while the additional Gauss suite has newly specified inputs. The runs do not establish the general theorem by finite testing, and no recovery of historical programs is claimed. Their role is to test every numerical identity against exact independently formed finite sums and to make the claimed computations reviewable and repeatable.
