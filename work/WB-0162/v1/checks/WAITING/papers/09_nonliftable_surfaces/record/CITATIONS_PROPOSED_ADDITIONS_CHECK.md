# Targeted pre-integration check of proposed additions A and B

Checker: `/root/cyclotomic_citations`, GPT-6 Astra Pro; inherited effort setting not exposed. Target: `PROPOSED_SCIENTIFIC_ADDITIONS.md`, SHA-256 `c054f257f89d39fc1e9668c61731d3e765fe1f1820efd7f051350af5f4dfe630`. This check does not concern proposal C or disclose any proof to the protected independent workers. Both A and B are accepted at the proof level, subject to retaining the stated distinction between a positive Newton stratum and all of its isogeny classes.

## A. Ambient dimension three — PASS

I reread original Lemmas 5–6 and their complete proofs. With g=3 the codimension d=g−2 is one. The elementary-symmetric map is simply the sum of its entries, so the roots-of-unity specialization and the positive-grid density argument remain valid. For the incidence construction, N>d gives m=N−1; the matrix is N by N. Its corank-two stratum has codimension four, strictly larger than dim A=3. Thus a general matrix has only corank-one degeneracy, and the same local invertible-minor argument identifies the incidence surface with its image. The resulting divisor has class sum c_1(L_i), an ample class.

The Koszul bound is unchanged: a nonzero negative-column cohomology term has total degree g+m−u≥g+m−N=2. Consequently the H^0/H^1 restriction statements, geometric-point kernel argument, tangent-space calculation, and full connected Picard-scheme isomorphism all survive. Bertini is applied only while the ambient section has dimension at least three. No g=2 claim follows. This is the familiar ample-divisor range, and should not be advertised as a new obstruction theorem in dimension three.

## B. Two F_27 isogeny classes — PASS

For alpha^2−alpha+3=0, multiplication of its two complex conjugates is 3 and both have absolute value sqrt(3). Hence pi=3 alpha is a 27-Weil number with minimal polynomial T^2−3T+27. The two primes above 3 in Q(sqrt(−11)) have normalized slopes 1/3 and 2/3 for pi. The local division-algebra index is three, giving a simple threefold with characteristic polynomial (T^2−3T+27)^3. This is exactly the Honda–Tate application already used in the fivefold construction.

For the trace-one and trace-two ordinary elliptic curves over F_3, cubic base change gives traces t^3−9t equal to −8 and −10. Their F_27 polynomials are therefore T^2+8T+27 and T^2+10T+27. Their products with the threefold have the same asserted fivefold polygon.

The normalization must retain the cubic exponent on the second elliptic factor: A_1 has characters z^{±1} with multiplicity three and z^{±3} with multiplicity two, while A_2 has z^{±1} with multiplicity three and w^{±3} with multiplicity two. That exponent does not affect the independence argument or the count in A_2. In A_1 the balanced quartets contribute

`C(3,2)^2 + (3·3·2·2) + C(2,2)^2 = 9+36+1 = 46`.

Any other zero-weight quartet must use all three entries of one B-weight block and one entry of the opposite elliptic block, since the nonzero weight imbalance must be cancelled by three. There are two choices of sign and two choices of elliptic coordinate, hence exactly four additional coefficients and a total of 50. These are precisely the fourfold-factor coefficients in the existing affirmative construction. The fourfold Tate theorem supplies their algebraicity; no arbitrary-dimensional full-Tate input is introduced by this example.

For A_2, put u=alpha/bar(alpha) and v=beta/bar(beta). They lie in the distinct quadratic fields Q(sqrt(−11)) and Q(sqrt(−2)). Their 3-adic valuations are nonzero. After raising a hypothesized root-of-unity relation to its order and squaring the normalized eigenvalues, it becomes u^{aN}v^{bN}=1 in their biquadratic compositum. Conjugating only the first quadratic field and dividing yields u^{2aN}=1, so a=0, and similarly b=0. Thus the connected torus has two independent characters. Every invariant quartet balances separately in each factor and there are exactly 46. Each is of bidegree (2,2) for the complementary sums of the two positive and the two negative blocks. Every algebraic class is a geometric Tate class, so the negative conclusion needs no converse Tate assertion.

The conclusion is existence of both behaviors in one Newton stratum. It does not show that the second variety, or any of its surfaces, lifts. This limitation is correctly stated in the proposal.

## Source-repair controls — reviewed, with limits

I inspected the actual definitions of `generated_order`, the Agugliaro Hodge-list checks, and the Kleiman Chern-sign checks in `code/nonliftable_surfaces/adverse_checks.py`. The permutation closure is built from the given generators and genuinely tests the false two-cycle criterion, including the D_8 example at g=4 and a proper subgroup at g=6. Adding a (g−1)-cycle verifies the two finite examples of the repaired criterion; the general proof remains the two-transitivity argument in `SOURCE_CHECKS_AFTER_0253.md`. The Hodge lists correctly move g/2+1 into the holomorphic/zero-valuation list. The Chern-sign control derives the first nonzero Chern class from Newton's identities with ch_c(O_Z)=[Z], rather than inserting the desired sign. These finite checks support the exact local corrections; they do not prove the number-field weak-approximation construction or any universal geometric assertion. I did not perform an unnecessary duplicate run of the root's complete program here.
