# Proposed additions requiring a separate check before integration

Root, GPT-6 Astra Pro; inherited effort setting not exposed. Prepared7December2026UTC. These paragraphs are not yet integrated into the posting manuscript.

## A. The divisor-product realization also includes ambient dimension three

Change the contextual hypothesis before original Lemmas5–6 from `g>=4` to `g>=3`. Their codimension is `c=g-2>=1`. The symmetric-polynomial proof still works at `c=1`: each roots-of-unity block has one entry and the map is an ordinary sum. The incidence construction has next rank stratum of codimension `2(c+1)=4>3`; its dimension is still two and its negative Koszul terms have total degree at least two. Every remaining step, including the full Picard-scheme argument, is unchanged. For `g=3`, the resulting divisor class is the sum of the very ample classes, so it is also the familiar smooth ample divisor case. No corresponding claim for `g=2` is made by this lemma.

## B. Two isogeny classes in one positive Newton stratum

Over `F_27`, let `B` be the abelian threefold with characteristic polynomial `(T^2-3T+27)^3`, and let `E_1,E_2` be elliptic curves with characteristic polynomials `T^2+8T+27` and `T^2+10T+27`. The fivefolds `A_i=B times E_i^2` have the same Newton polygon

`0^2,(1/3)^3,(2/3)^3,1^2`.

The span of algebraic surface trace forms on `A_1` contains a form outside `D_5`, whereas every geometric Tate trace form on `A_2` has split bidegree `(2,2)`. Thus an affirmative Newton stratum need not have the obstruction in every isogeny class. The negative assertion does not imply that any surface lifts.

Proof. Let `alpha^2-alpha+3=0` and `beta^2-2beta+3=0`. Both are ordinary elliptic Weil numbers over `F_3`. The construction in the fivefold theorem gives `B` from `3alpha` over `F_27`; the two elliptic curves are the base changes of the trace-one and trace-two elliptic curves over `F_3`, since their traces after a cubic extension are respectively `1^3-9=-8` and `2^3-18=-10`. Honda–Tate gives the specified threefold and the ordinary elliptic curves. Its local invariant denominators are three, and both elliptic factors have slopes zero and one.

Put `z=alpha/sqrt(3)` and `w=beta/sqrt(3)`. For `A_1`, the normalized eigenvalues have weights `(-3,-1,1,3)` with multiplicities `(2,3,3,2)` relative to `z`, which has infinite order. This is the affirmative `m=2` construction already proved in the fivefold theorem. Its invariant quartet space has50 coefficients, including four exceptional coefficients obtained from fourfold factors.

For `A_2`, `z` and `w` are multiplicatively independent modulo roots of unity. Indeed their squares lie respectively in the distinct imaginary quadratic fields `K_1=Q(sqrt(-11))` and `K_2=Q(sqrt(-2))`. If `z^a w^b` were a root of unity, squaring gives a relation between `u^a` and `v^b`, where `u=alpha/bar(alpha)` belongs to `K_1` and `v=beta/bar(beta)` to `K_2`. Apply the automorphism of the biquadratic compositum conjugating only `K_1`, and divide the two relations. Then `u^(2a)` is a root of unity. Since `u` has a nonzero3-adic valuation, `a=0`; the same argument gives `b=0`. This argument remains valid if the torsion relation is first raised to its finite order, so no extension of an automorphism to an unspecified torsion field is assumed.

The connected normalized Frobenius torus consequently has two independent characters. An invariant quartet must have equal numbers of positive and negative entries within the `B` pair of blocks and within the elliptic pair. Their dimensions are3,3,2,2. The count is `binom(3,2)^2 + (3*3*2*2) + binom(2,2)^2 =9+36+1=46`. Every such monomial has exactly two entries in the direct sum of the positive blocks and two in the negative blocks. Those two sums are complementary five-planes and split every invariant form. In particular every algebraic surface trace form has this splitting, with no full-Tate assumption needed for this negative direction.

The two supplied individual-polynomial computations and direct command-line executions agree with50 versus46 invariant quartets, with the obstruction respectively present and absent. The full polynomials are reproduced by `frobenius_examples.py`; the mathematical independence argument above proves the distinction rather than relying solely on a numerical eigenvalue test.

## C. Nonconical open sets

The protected geometry worker has independently proposed the stronger realization theorem with every nonempty affine Zariski open set in the algebraic-class span, without conicality. This addition will be based on that worker's complete frozen proof and a separate root check. No incomplete worker proof or informal status message is integrated here as evidence.
