# Self-audit of the frozen statement-only reconstruction

Author and environment: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode, 30 November 2026. Numerical effort setting, temperature and random seed are not exposed. This is a same-model check. It is not formal verification, a different-model check, or a human referee report.

## Final result

- S: proved for every complex abelian surface by `c_3(E_Z)`; no granted factor-2 input is needed.
- P: exact formula and parity proved by `P c_2(E_Z)`. Applying the formula to `ell boxtimes ell` constructs a factorization of -2, so the odd-parity existence criterion also avoids the granted input.
- No counterexample or unresolved proof gap was found in the requested surface statements.
- The argument has a dimension-independent extension, isolated in `HIGHER_DIMENSION_AUDIT.md` and Section 9 of the proof. Its strength is a specific reason to obtain another independent check. No novelty claim is made.

## Potential failure points examined

| Potential failure | Audit outcome |
|---|---|
| Confusing Hodge bidegree with factor cohomological degree | All `(a,b)` calculations concern factor degrees. The integral cycle has Hodge type separately. |
| Incorrect Künneth convention | The packet uses `p_1* (Z p_2*alpha)`. In the exterior model `Delta=product(b_i-a_i)` has components acting as the required projectors. |
| A Fourier-transform sign in delta_1 or delta_2 | `F(O_Delta)=P_A` gives `F(delta_i)=P^i/i!`. The exact exterior computation independently checks all five i. |
| Assuming an integral Chow Fourier transform | Not assumed. Only K-theory pullback, tensor by a line bundle, and proper alternating pushforward are used. The Chow cycles are integral Chern classes. |
| An omitted Todd factor | The relative tangent of the projection is the trivial tangent bundle of an abelian surface; its Todd class is 1. |
| Starting with a rational or etale cycle | The starting class is represented by an ordinary integral cycle. Its structure sheaves give an integral algebraic K-class. |
| Singular support of Z | Smoothness is required of the ambient variety, not of the support. Finite locally free resolutions and the top-term formula apply. |
| Virtual rather than actual bundle | Total Chern classes of a difference of vector bundles are integral Chow classes. Neither rank nor concentration in a single derived degree is needed. |
| Higher Chern-character corrections contaminating the mixed component | Every correction has strictly positive first-minus-second factor degree. A table lists all surface possibilities. Products cannot create degree difference zero. |
| A lost factor 2, 3 or 6 in c_3 | `c_3=2ch_3-c_1^3/3+c_1c_2`. For delta_1 its mixed component is `-P^3/3+P^3/2=P^3/6`. |
| Dividing an algebraic cycle by a factorial | No such division is made. The fractional formulas calculate the cohomology of integral Chern-class cycles. |
| Wrong sign in the mixed Matsusaka map | The oriented exterior pairing of `Q=P^3/6` with `x_i y_j` is `delta_ij`. This matches the packet's stated normalization. |
| Removing extra components by an unavailable algebraic projector | No projector is needed. Subtracting `[0_A] x p_Ahat* C` removes the only remaining `(4,2)` component integrally. This refinement is optional. |
| Treating a rational eigenvalue as automatically integral | The scalar is a rational eigenvalue of an integral matrix; it is an algebraic integer and hence an integer. For n one can also use primitivity of ell directly. |
| Off-diagonal maps between T and Q ell | There are no rational `(1,1)` classes in T. Polarized Hodge duality rules out the reverse map as well. |
| Incorrect denominator in the ell projector | Type `(1,2)` gives `ell^2=4`. Pairing ell with an integral class of value 1 shows that 4, not just 2, divides n-s. |
| Implicitly assuming End(A)=Z or A simple in S | Neither is used. The mixed class is the canonical identity tensor, and cohomology is faithful for all complex abelian varieties. |
| Replacing actual splitting by isogeny splitting | Every curve supplies integral maps through its Jacobian. Integer coefficients are absorbed in outgoing maps. Their composite is the actual identity. |
| Negative coefficients and reducible cycles | Chow cycles may have negative multiplicities. Normalize each irreducible curve and use a product of Jacobians; no positivity assumption is made. |
| Circular use of the desired minimal Poincaré class | The proof constructs that class from Chern classes. No algebraicity of Q is assumed. The Beckmann–de Gaay Fortman equivalences consulted for context are not used. |

## Simple cases and attempted counterexamples

1. **The diagonal.** For `Z=Delta`, `(t,s,n)=(1,1,1)` and the formula gives m=0. The K-transform is the Poincaré line bundle, whose second and third Chern classes vanish. This is consistent; the ordinary diagonal does not make every abelian surface a summand.
2. **The negative diagonal.** For `Z=-Delta`, `(t,s,n)=(-1,-1,-1)` gives m=6. The K-transform is the negative of the line-bundle class; its second Chern class is `P^2`, so multiplication by P gives `P^3=6Q`. Thus nonlinear dependence on t is required and consistent.
3. **The divisor product.** For `Z=ell boxtimes ell`, `(t,s,n)=(0,0,4)` gives m=-2. This checks the sign and factor in the `(n-s)/2` term and supplies the factorization of 2 within P.
4. **The first projector.** For `[Z]=delta_1`, the `P c_2` construction gives 3 while `c_3` gives 1. The first result alone would leave a Bezout step; the second eliminates it.
5. **The third projector.** Its balanced transform is Q in `ch_3`, not P in `ch_1`; the third Chern class then has coefficient 2. This confirms that the first-projector indexing matters. If needed, transposition interchanges the first and third algebraic projectors.
6. **Products and non-simple surfaces.** The construction uses only the canonical Poincaré pairing, dimension, and the equality `[Z]=delta_1`. Decomposition into simple factors is unnecessary. It does not silently use a principal polarization on A.
7. **Finite scalar checks.** The exact script verifies the P formula for all 343 triples with `-3<=t,s,r<=3` and `n=s+4r`. These are arithmetic consistency checks, not a substitute for the symbolic proof.

## The c3 audit in explicit terms

For the first-projector input, the only possible Chern-character entries are

`ch_1(E)=P+alpha_(2,0)`,

`ch_2(E)=beta_(3,1)+gamma_(4,0)`,

`ch_3(E)=eta_(4,2)`.

No product involving any of alpha, beta, gamma or eta has bidegree `(3,3)`. Therefore the mixed part of the total Chern class is `exp(P)` through degree three. This is the essential step removing the factor-2 input from S. It is a direct polynomial calculation, rather than an assumption about a hypothetical integral Fourier transform on Chow groups.

The same nonnegative-degree-difference argument in arbitrary dimension would settle the general reverse implication mentioned as open in the published 2024 source. That surprising consequence has been recorded rather than hidden. A further checker should attack the leading-term K-class lift, the relative Riemann–Roch calculation, the degree-difference ring projection, and the geometric mixed-homomorphism identification. Those are the exact hinges.

## Evidence limits

The exterior script uses exact rational arithmetic and checks exterior signs, coefficient identities, and normalization matrices. It does not verify Grothendieck–Riemann–Roch, the integral Lefschetz (1,1) theorem, the structure-sheaf leading-term theorem, or facts about Jacobians. Those are classical mathematical inputs with source locators in the proof.

No manuscript, project proof, project public note, prior run, other current checker report, or source reconstruction was read before freezing. The statement packet and public external primary materials were the only mathematical inputs. Root sent task-management messages and received interim findings; root supplied no proof content.
