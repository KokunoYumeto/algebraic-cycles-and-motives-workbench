# Whole-paper referee report: paper 01

## Continuity and document status

This report was reconstructed from the preserved conversation record after the code-execution runtime was replaced and its stored values were lost. The previous report buffer had 36,237 characters. Its full original wording is not recoverable in the active context, so this is not represented as a byte-for-byte recovery. The mathematical findings, candidate hashes, primary-source locators, outstanding points, and the complete accepted Vandiver addendum have been preserved. No new manuscript reading or filesystem operation is implied by this reconstruction.

At the time of reconstruction, the execution environment was unavailable and this report had not yet been saved as a file. The reconstruction was prompted by the confirmed loss of the code-mode value store; it did not itself establish workspace-file deletion. Later materialization and the final candidate check are to be recorded separately.

## Identity, scope, and candidate

- Referee: GPT-6 Astra Pro, a separate same-model instance that did not write the manuscript.
- Effort: inherited from the coordinating session; the exact effort setting is not exposed by the runtime. No numeric effort setting is inferred.
- Audit date: 6 December 2026.
- Initial complete candidate examined: SHA-256 c63b2e203ffed1c57744a2255982f23d868193abcba12d1cf7d5f8ecba394be8.
- Strengthened complete candidate examined: SHA-256 6436a0c3fb57a3bd5cd16695f98d7725c0c0aea89c04ad470b89dc8e7cbacab2.
- Candidate: posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_01.tex.
- Intended report filename: REFEREE_cyclotomic.md.
- Subsequent directed revisions: full c_m=1 through odd weight 101 was independently checked against Mok–Zheng section 2 and Pintar Theorem 1. A separate prime-support sharpening makes the exact conductor-two denominators explicit through odd weight 2^31+1 using classical Vandiver implications and Hart–Harvey–Ong. Both precise arguments are accepted below; their local insertion and new candidate hash remain to be verified after execution is restored.
- Check type: whole-paper referee reading and targeted proof checks by the same model. This is not a statement-only independent re-proof and is not human review.
- Independence: I first read the manuscript and reconstructed its mathematical arguments. I then opened the primary sources at the relevant locators and ran fresh current-literature searches. I did not use an earlier referee report as evidence that any argument was correct.

The review covers all twelve numbered statements, their proofs, the unnumbered regulator-scaling calculation, the illustrative computations, the source comparisons, the literature claims, the introduction and abstract, the proof outlines, and the closing scope statement. The new source-graph admissibility lemma was separately read in full after it was inserted. PDF building and inspection of every final PDF page are production gates assigned to the coordinator; this report does not certify those gates.

## Recommendation

The mathematics of the strengthened candidate is acceptable. The geometry is proved in its stated generality over every field, including characteristics dividing N or n-3. The integral arithmetic distinguishes the ordinary integral higher Chow lattice from its rationalization and correctly retains the unknown odd group order where it is needed. The application of recent finite K-group vanishing results has the correct degree conversion and does not infer integral vanishing merely from a statement about zeta zeros.

Both directed arithmetic strengthenings are mathematically approved: full c_m=1 through odd weight 101 by the exact source chain below, and explicit c_m-free denominators through odd weight 2^31+1 by the prime-support argument in the addendum. They must still be inserted into the local candidate and included in its final recorded hash.

One minor presentation point remains in the reviewed candidate: the sentence announcing the distinction between the two weight-four terms is separated from its proposition by an unrelated sentence about weight five. Move the weight-five sentence before that announcement or after the proposition. This does not change any mathematical assertion. Acceptance for posting also requires the coordinator's recorded final build and page-inspection gates and verification that the closing methodological description matches the actual check records.

No unresolved mathematical objection was found. The source-graph admissibility argument removes the conditional formulation in the initial candidate and makes Theorem A an assertion about an actual cubical boundary.

## Statement-by-statement mathematical assessment

| Statement | Finding and decisive check | Result |
| --- | --- | --- |
| Theorem A: boundary of the uniform graph | The surviving ordered face is the B=infinity face of the first correction. Its scheme-theoretic multiplicity is one. The differential and source coefficient have the same sign, leaving +1/(n-3). Other faces are excluded by identities in the ordered face cube. The source graphs are admissible by the new lemma. | Accepted |
| Lemma 3.1: degeneracy of the second corrections | Substitution u=wv removes v from every coordinate except v-1. Equal numerator and denominator degrees make the reduced image closure a product. Restriction to the cube preserves the product. Empty tuples are properly interpreted as zero. | Accepted |
| Lemma 3.2: the prime S | The first coordinates identify the parameter torus with product xi*T=1, and the last identifies u. Coordinate maps have no surviving common-zero locus on the specified base. Every coordinate omission is rationally recoverable or gives a generically finite projection. The admissibility catalogue is complete. | Accepted |
| Lemma 3.3: source-graph admissibility | Dangerous base loci are removed by coordinates equal to one. In the first correction, u=a_j is removed by D_j=1, u=P by E=1, and every common zero at u=1 has D_j=1. Ordinary second corrections remove w=1. The special correction is literally S times the last cube. | Accepted |
| Lemma 4.1: integral comparison and two-primary factor | Localization uses residue groups in degrees -1 and 0, which vanish in positive twist. Geisser's comparison applies in the required low degrees; Levine's integral cubical comparison is the relevant input. Kolderup–Røndigs–Østvær's table supplies rank one, torsion order two, and finite odd H2. | Accepted |
| Proposition 4.2: regulator lattice | Flach–Morin use the full invariant lattice (2pi i)^(m-1)Z at the real place. Their equation (88), proved for Q by Proposition 5.35, gives absolute zeta derivative = c_m*R_m/2. The functional equation contributes exactly one factorial. No additional Borel comparison factor belongs in this real coordinate. | Accepted |
| Theorem B: exact denominator at -1 | In primitive integral units, x has coordinate (2^(m-1)-1)c_m/(m-1)!. Its reduced numerator remains odd; division by 2^(m-1) therefore multiplies the denominator by exactly that factor. The chain-to-class obstruction uses freeness of the ordinary quotient chain groups. | Accepted |
| Corollary 4.3: explicit finite range | Localization changes H2 by a prime-to-ell quotient. The coefficient sequence injects the modulo-ell quotient into H2 with mu_ell coefficients, identified by Weibel VI.8.3 with K_(2m-2)(Z)/ell. Mok–Zheng Theorem 1 gives m<=61 in the reviewed text; Mok–Zheng section 2 plus Pintar Theorem 1 gives the directed stronger range m<=101. | Printed proof and precise strengthening accepted |
| Proposition 5.1: first weight-four correction | The first and second terms denoted W2 on the cited journal page are distinct. In the first, the displayed C and D remain nonconstant in u over F(t,w); coordinate omissions preserve full image dimension. The second has a free last coordinate. | Accepted |
| Corollary 5.2: exceptional real value and weight five | Li_m(-1)=-(1-2^(1-m))zeta(m), with the ordinary integral lattice giving the stated low-weight denominators. The conductor-two formula and the weight-five identification are consistent. | Accepted |
| Proposition 5.3: rational spanning using all characters | The finite Fourier transform is taken over every character of the abelian unit group, with the appropriate parity. The exact Gauss-sum and Euler-factor formula is nonzero for every relevant character. Cyclicity of the unit group is unnecessary. | Accepted |
| Theorem C: exact trace denominator | The primitive-root sum is N^(1-m) P_m(N) zeta(m). Division by the ordinary integral regulator period and reduction of the rational coefficient give the stated exact denominator. Integral transfer gives the asserted divisibility lower bound upstairs. | Accepted |

## Detailed mathematical checks

### 1. Scope of the geometric assertion and the cubical quotient

The relevant source is Kerr and Yang (2018), especially the general n construction on pp.187–188. The theorem concerns those printed rational functions in the ordinary cubical cycle complex. It does not silently replace that complex with its alternating rational summand.

The field assumptions are minimal: F is any field, n>=4, N>=1, and xi is an element of F satisfying xi^N=1. This already implies xi is nonzero. Primitivity of xi is not used. The coefficient 1/(n-3) belongs to the rational coefficient group of cycles; it is not division by n-3 inside F. Thus positive characteristic dividing n-3 causes no coefficient problem.

A cycle is zero in the ordinary normalized cubical quotient only when its class is generated by genuine coordinate pullbacks. The manuscript proves this for the second corrections and disproves it for S by examining all coordinate projections. A change of parameter that merely changes the appearance of an individual coordinate would not suffice; the actual reduced image closure and its product structure are what matter.

### 2. Degeneracy of the second corrections

Use r=n-2 and s=n-3. For each second correction substitute u=wv. All entries except the final v-1 become functions of the t-parameters and w alone. In the ordinary terms the numerator and denominator in the central rational function both have degree s in v; in the special term both have degree s+1. Thus the cancellation of the v-factor is exact in every characteristic.

The closure of the reduced image is the product of the reduced image of the earlier entries with the final projective line. Intersecting with the cubical open set retains the corresponding free cubical factor. This is precisely a degenerate cycle. At s=1, the central coordinate of the ordinary terms is identically one, so those tuples have empty intersection with the cube and represent zero. The special second correction is, more precisely, the product S times the last cube. This also supplies its admissibility once S is known to be admissible.

No derivative of t^N or division by N is used. Inseparability of power maps in positive characteristic therefore does not invalidate this argument.

### 3. The surviving prime S

Write q(t)=t/(t-1), a_j=t_j^N, T_j=product(t_1,...,t_j), and P_j=T_j^N. The first correction has the ordered form
\[
(Q_r,B,C,D_1,\ldots,D_r,E),
\quad
B=(1-\xi T_r)^{-1},
\quad
D_j=a_j/u,
\quad E=u/P_r,
\]
with
\[
C=\frac{\prod_{j=1}^r(u-a_j)}
        {(u-P_r)(u-1)^{r-1}}.
\]
At B=infinity, xi*T_r=1 and P_r=1. Its ordered face is
\[
S=
\left(
Q_r,\,
C_*,\,
a_1/u,\ldots,a_r/u,\,
u
\right),
\qquad
C_*=\frac{\prod_{j=1}^r(u-a_j)}{(u-1)^r}.
\]

The parameter relation solves t_r=(xi*T_(r-1))^(-1). It does not involve extracting an N-th root. The remaining graph is an open subset of a smooth torus times an affine parameter line. The removed loci include u=0, infinity, 1, every u=a_j, and C_*=1. The rational function C_* is not identically one: allowing one t-variable and its compensating reciprocal to vary already gives a nonconstant numerator difference. Thus the open image is nonempty geometrically, integral, and smooth over F.

The only surviving cubical faces of S come from q(t_j)=infinity, equivalently t_j=1. The nonconstant-coordinate blocks are otherwise units on its base. Imposing any proper allowable collection of these equations has the expected codimension in the product-one torus. If all but at most one t-variable are forced to one, the relation xi*T_r=1 makes every a_j=1, so C_*=1 and the intersection leaves the cube. This removes the potentially dependent terminal intersections.

For nondegeneracy, omitting any one q-coordinate still permits reconstruction of its t-parameter from the product relation and the remaining q-coordinates. Omitting C_* or a D_j leaves the parameters visible. Omitting the final u still allows reconstruction from any a_j/u and the q-coordinates. Every coordinate projection consequently preserves image dimension. A prime pullback from a smaller cube would lose a free coordinate and have a projection of smaller dimension. S is therefore a nondegenerate prime in the ordinary quotient.

### 4. Source-graph admissibility, including closure points

This lemma closes the principal issue in the initial candidate. The statement now applies to actual admissible cycles, rather than to a conditional computation on rational parametrizations.

For the leading graph, q-coordinates restrict the t-parameters to finite values. A zero t-parameter makes the central coordinate equal to one; t_j=1 makes a power coordinate equal to one. These loci are absent from the cube. The only possible nonempty face is the zero of 1-xi*T_(r+1), a proper divisor with no unwanted further face intersection.

For the first correction, B not equal to one forces all t_j to be units. The D_j coordinates remove u=a_j; E removes u=P_r. Both u=0 and u=infinity give C=1 and are excluded. At u=1 a possible numerator zero would require a_j=1 and hence D_j=1, again excluded. If P_r=1, E also excludes u=1. Thus there is no surviving common-zero base locus of the central numerator and denominator at which an exceptional component could enter the cube.

The complete surviving face catalogue consists of t_j=1, xi*T_r=1, and the C=infinity face at u=1. The last is isolated from the other faces because there all a_j differ from one and P_r differs from one. Its pole order is the integer r-1, including when the characteristic divides that integer; an order of vanishing is not reduced modulo the characteristic. Intersections among the q-faces and B=infinity have the expected dimension until the central function becomes one, when they are absent from the cube.

For the ordinary second corrections, the coordinate 1/w removes w=1; the a_j/w coordinates remove w=a_j; and w/P_s removes w=P_s. The central rational function equals one at w=0 and infinity. These exclusions remove its possible problematic base loci and leave only q-infinity and B-infinity faces, with the same proper-intersection argument. The s=1 ordinary tuple is empty. The special second correction is exactly S times a cube, and its admissibility follows from the preceding proof for S.

These arguments concern the full closures in the cubical ambient space. They do not rely on testing only a dense parametrized subset.

### 5. Multiplicity, sign, and noncancellation

At the generic B=infinity face, 1-xi*T_r is a local equation. Its derivative with respect to the last t-parameter is a unit on the parameter torus. The face is reduced with multiplicity one, even if the characteristic divides N.

B is in position r+1. With the stated differential convention, its infinity face contributes the sign (-1)^(r+1), which equals (-1)^(n-1). Multiplication by the first correction's coefficient (-1)^(n-1)/(n-3) leaves the coefficient +1/(n-3).

The ordered-face distinction is essential. If a coordinate before B is omitted, the surviving entries satisfy
\[
E^r\prod D_j=(1-1/B)^{N(1-r)}.
\]
On S, the left side is one; under the relevant ordered identification the right side is t_r^{N(r-1)}, a nonconstant function. Thus such a face is not S. If a coordinate after B is omitted, the surviving q-block and B satisfy B(1-xi*T_r)=1. On S the product relation makes its left side zero, so equality of those primes is impossible.

The leading graph has fixed relations between its q-coordinates and power coordinates. On S the latter corresponding entries have the extra common u denominator. The relation would force u=1, which lies outside the cube. This excludes the leading central face. The second corrections are degenerate in the quotient by the independent product argument. The coefficient of S in the boundary is consequently the claimed nonzero rational number.

### 6. Integral comparison and the regulator covolume

The arithmetic uses odd m>=3 and
\[
c_m=
\left|H^2_{\mathrm{et}}(\operatorname{Spec}\mathbf Z,\mathbf Z(m))\right|.
\]
The candidate correctly treats this as a finite odd integer and does not infer its triviality from the question mark attached to the corresponding table entry in Kolderup, Røndigs, and Østvær (2025, Theorem 10.1 and the following paragraph).

The localization comparison of the integral H1 group over Z with the ordinary higher Chow group over Q uses the finite-residue groups in degrees -1 and 0 with positive twist. Those groups vanish. It does not use or mistakenly set to zero the degree-one finite-field groups. Geisser (2004, Theorem 1.2, Theorem 3.2, and Corollary 3.3) supplies the required comparison. Levine (1994, Theorem 4.7) supplies the integral cubical comparison; his Theorem 4.11 concerns the rational alternating assertion and should not be substituted for it. I inspected the page image of Levine's Theorem 4.7 because its extracted formula was corrupted.

Let L_m be the image of the integral group in its one-dimensional rationalization, and let rho_m denote the real regulator coordinate used in the manuscript. A primitive generator of the free integral quotient has regulator
\[
\rho_m(g)=\frac{(m-1)!}{c_m}\zeta(m).
\]
The factor is fixed by the source normalization, not merely by a rational nonvanishing statement.

Specifically, Flach and Morin (2018, section 5.8.3) use the full invariant real-place lattice (2pi i)^(m-1)Z. If R_m=rho_m(g)/(2pi)^(m-1), their equation (88), with the Q-case supplied by Proposition 5.35, gives
\[
|\zeta'(1-m)|=c_mR_m/2.
\]
The functional equation at the negative even integer 1-m gives
\[
|\zeta'(1-m)|
=\frac{(m-1)!\zeta(m)}{2(2\pi)^{m-1}}.
\]
Combining the two identities gives the claimed lattice. Introducing a further Borel regulator factor of two would change the integral answer and is not justified in this chosen coordinate. The table's torsion order two and the determinant normalization have already accounted for the relevant factor.

### 7. Exact conductor-two denominators and the integral-chain obstruction

The rational class y_m has regulator
\[
\rho_m(y_m)=\operatorname{Li}_m(-1)
=-(1-2^{1-m})\zeta(m).
\]
Set x_m=-2^(m-1)y_m. In units of a primitive generator of L_m, x_m has coefficient
\[
\frac{(2^{m-1}-1)c_m}{(m-1)!}.
\]
Thus
\[
d(x_m)=
\frac{(m-1)!}
{\gcd((m-1)!,(2^{m-1}-1)c_m)},
\qquad
d(y_m)=2^{m-1}d(x_m).
\]
The second equality is exact because the reduced numerator for x_m is odd.

For m=3, these give d(x_3)=2 and d(y_3)=8; for m=5 they give d(x_5)=8 and d(y_5)=128. These two examples do not require c_3=c_5=1: the formulas hold for every possible odd value of those group orders.

The two-adic valuation is
\[
v_2(d(y_m))=m-1+v_2((m-1)!).
\]
For every odd m>=5, this exceeds the valuation of the proposed multiplier (m-3)2^(m-1), since the factorial contains both m-3 and another even factor. Therefore that multiplier cannot put the class in L_m, independently of any unknown odd part of c_m.

The passage from chain claims to class claims is legitimate. In the ordinary normalized cubical complex the quotient is free on nondegenerate prime cycles. If an integral chain becomes closed after rationalization, its integral boundary is zero; torsion in a chain group cannot hide a nonzero boundary. Its rational class must then lie in the image of the integral higher Chow group. The computed denominator therefore obstructs an asserted integral representative of that class.

### 8. The finite c_m=1 range and exact newer input

For an odd prime ell, localization from Z to Z[1/ell] changes the relevant integral H2 group by a subgroup of H1(F_ell,Z(m-1)). Its order is prime to ell. Consequently reduction modulo ell is unchanged. The coefficient sequence injects this quotient into H2(Z[1/ell],mu_ell^{tensor m}), and Weibel VI.8.3 identifies that group with K_(2m-2)(Z)/ell. Vanishing of K_(2m-2)(Z) removes every odd prime divisor of c_m; c_m was already known to be odd.

The reviewed candidate cited Mok and Zheng (2026, Theorem 1), which gives K_(4k)(Z)=0 for 1<=k<=30. Since 2m-2=4k means k=(m-1)/2, that source alone gives odd m<=61. It does not give the next odd weight 63.

The newer Pintar (2026) Theorem 1 reaches K_(4k)(Z)=0 through k=50, but explicitly assumes the input called OneCharU_s in level two, with trivial character and Z_ell coefficients, for Q(sqrt(-3)) and Q(sqrt(-7)), even 2<=e<=100 and prime ell>=2^31. It must not be described as unconditional in isolation.

I opened the official main, selmer, and verified-proof sources of Mok–Zheng. Their section 2 supplies precisely this pointwise estimate for both fields and the same character and coefficient setting, for arbitrary even e>=2 subject to ell>2^31 and 2e<ell-1. The source describes the construction of the OneCharU_s proof term and the discharge of HypothesesH' using published_hypotheses_from_patching_alt applied to litN and SR.descWeak. This general input is not limited to e<=60 by the range of their own final theorem.

For Pintar's even e<=100 and prime ell>=2^31, equality ell=2^31 is impossible and 2e<=200<ell-1. The precise hypotheses therefore match. Citing Mok–Zheng section 2 and Pintar Theorem 1 together gives k<=50, hence c_m=1 for every odd m<=101. This implication was independently challenged by another same-model worker and reviewed by the coordinator. It does not infer integral vanishing from a zeta-zero statement and does not establish m=103.

The pinned external Lean endpoints were unavailable to the independent input checker. This review relies on the explicitly stated and explained deposited arithmetic input, as it relies on other cited theorems. It does not claim to have rebuilt that external Lean development, checked its exact pinned bytes, or rerun external determinant archives. Both recent works must be cited in the exact form and versions actually consulted.

### 9. Two distinct weight-four formulas and the weight-three normalization

Kerr and Yang (2018, p.186) display distinct terms called W2 in two constructions. The first is not made degenerate by the same substitution as the general-family second correction. In its formula the remaining C and D coordinates remain nonconstant in u over F(t,w). Checking every coordinate omission shows preservation of the graph's image dimension. The alternate displayed term does have a genuinely free final coordinate after u=wv.

This distinction is necessary for accurate source credit. Kerr and Li (2020) had already identified the weight-four degeneracy mechanism. The present uniform noncancellation theorem extends the analysis to the general family and supplies the explicit surviving coefficient; it should not be advertised as the first discovery of the weight-four issue.

I also checked the unnumbered weight-three scaling against Kerr and Li (2020, equation (5-4), pp.547–549). The leading coefficient is -2, the two power-coordinate logarithmic differentials contribute ell^2, and the correction term has zero cut integral in the calculation. The resulting value is 2ell^2 Li_3(zeta_ell). The subsequent printed sentence loses ell^2; Proposition 5.2 is consistent with the correctly scaled value. The ell=1 specialization is unaffected. The manuscript's correction is properly confined to this normalization.

### 10. Full-character Fourier spanning

Let G=(Z/N)^times and epsilon=(-1)^(n-1). Use
\[
f_n(a)=
\frac{\operatorname{Li}_n(\zeta_N^a)
+\epsilon\operatorname{Li}_n(\zeta_N^{-a})}{2}.
\]
For a character chi with the required parity, the Fourier coefficient is a nonzero scalar times chi(a)^(-1). If chi_0 is the primitive character inducing chi, f its conductor, and M=N/f, the scalar is
\[
M^{1-n}\tau(\chi_0)L(n,\overline{\chi_0})
\prod_{p\mid M}(1-\chi_0(p)p^{n-1}).
\]
The primitive Gauss sum is nonzero. For n>1 the Dirichlet L-value is nonzero by its absolutely convergent Euler product. Each displayed additional Euler factor is nonzero: its potentially nonzero second term has absolute value p^(n-1)>1. The full finite Fourier transform is therefore invertible on the appropriate parity subspace.

This proof works for noncyclic G; N=8 is a useful diagnostic example. The field-descent step uses restriction and transfer with their degree relation after rationalization, so no integral descent assertion is accidentally inferred from the rational argument. The conductor-two real case is separately consistent with the expected parity and rank.

### 11. Trace denominators

For odd m>1, absolute convergence justifies summation over primitive roots and the Dirichlet series. The resulting regulator is
\[
N^{1-m}P_m(N)\zeta(m),
\qquad
P_m(N)=\prod_{p\mid N}(1-p^{m-1}).
\]
The same formula follows from the Ramanujan-sum expansion and elementary divisor rearrangement. Relative to the integral lattice, the rational coefficient is c_m P_m(N)/(N^(m-1)(m-1)!). Hence, writing A=N^(m-1)(m-1)!,
\[
d(T_{m,N})=
\frac{A}{\gcd(A,c_m|P_m(N)|)}.
\]

Transfer preserves integral cycles and classes. Consequently the denominator of the trace divides every denominator that makes the original upstairs class integral. This is a lower bound upstairs, not a proof of equality there.

For N=2^a the factor P_m(N)=1-2^(m-1) and c_m are both odd, giving
\[
v_2(d(T_{m,2^a}))
=a(m-1)+v_2((m-1)!).
\]
For N=2 the trace is the conductor-two class, so this agrees exactly with Theorem B.

## Explicit edge and consistency checks

- The smallest geometric weight n=4 has r=2 and s=1. The ordinary second tuples are empty, the special one is S times a cube, and the surviving coefficient is one.
- N=1 and xi=1 are allowed. The nonconstant parameter torus and central rational function survive; no primitive-root hypothesis is concealed.
- In characteristic dividing N, the key divisor is still 1-xi*T, whose relevant derivative is a unit. The proof does not differentiate the inseparable power map.
- In characteristic dividing n-3, rational cycle coefficients remain well-defined, and an integer order of pole does not become zero.
- Characteristic two does not identify a forbidden cube coordinate with an allowed one or invalidate the ordered rational-function contradictions.
- Lack of F-rational points in a particular open set over a small finite field would not imply absence of its nonempty geometrically integral prime cycle.
- The arithmetic low-weight denominators are independent of any unproved triviality of c_3 or c_5.
- The degree conversion for the finite vanishing results is k=(m-1)/2, so the accepted endpoint is 101 and the next odd weight is not covered.
- Noncyclic unit groups are handled by all characters; a chosen generator is never required.
- The trace denominator specializes correctly to conductor two and its two-adic valuation agrees with the separate conductor-two result.

## Fresh literature search and scope assessment

Search date: 6 December 2026. Searches were initiated from the manuscript's statements, independently of previous search reports. The original report recorded 23 queries before the Vandiver addendum and three additional queries afterward. The exact wording of the first 22 query strings is not preserved in the active context after the runtime-store loss; it is not invented here. Their preserved topics include Kerr–Yang corrections and corrigenda, ordinary versus alternating cubical complexes, integral regulator normalizations, polylogarithmic cycles and denominators, current K-group vanishing ranges, and the cited authors' current work.

The following exact retained query entries are:
23. K_(4m) vanishing 2026 (30-day recency).
24. "Vandiver" "verified" "2026" (365-day recency).
25. "Vandiver" "verified" "bound" 2025 2026 (730-day recency).
26. "Vandiver" "higher Chow" denominator.

Primary literature and author/journal records were opened. Secondary aggregator results were not used to establish a mathematical claim. Matt Kerr's current publication page lists the Kerr–Yang and Kerr–Li papers but no separate corrigendum matching the all-weight result. The searches located the published weight-four correction and integral-regulator literature, but no earlier source giving the manuscript's all-weight ordered noncancellation coefficient or the same exact class/trace-denominator application. This is a bounded novelty search, not proof that no overlooked publication exists.

Additional terminology searches located Oliver Petras's 2008 Mainz dissertation, Functional equations of polylogarithms in motivic cohomology. The public search-indexed excerpt of Remark 3.1.5, p.70, records Kerr's earlier rational weight-three cycle with its ell-squared normalization. Direct opening of both the repository item page and its PDF was denied by an anti-bot page. The excerpt was not used as a proof dependency or as a claim of full source verification. It concerns a low-weight construction already credited to Kerr and is consistent with the independently checked scaling calculation; it does not supply the all-weight boundary or denominator result. Repository record: https://openscience.ub.uni-mainz.de/items/0a758ce6-e1f8-419b-b46c-3818ac1ff689 .

The searches located Pintar's degree-200 statement and prompted the precise Mok–Zheng-input matching described above. The three Vandiver searches did not locate a primary verification with a larger bound or an earlier source giving this precise denominator application. Secondary summaries were discovery aids only.

## Primary sources opened at relevant locators

- Beshenov, A. (2024). Zeta-values of one-dimensional arithmetic schemes at strictly negative integers. Kyushu Journal of Mathematics, 78, 291–317. Journal PDF, equations (7), (13), (16), Remarks 6.2–6.3, Lemma 6.4, and Definition 6.5. https://www.jstage.jst.go.jp/article/kyushujm/78/2/78_291/_pdf
- Flach, M., & Morin, B. (2018). Weil-étale cohomology and zeta-values of proper regular arithmetic schemes. Documenta Mathematica, 23, 1425–1560. Section 5.8.3, pp.1503–1505, equation (88), and Proposition 5.35, p.1510. https://ems.press/content/serial-article-files/26429?nt=1
- Geisser, T. (2004). Motivic cohomology over Dedekind rings. Mathematische Zeitschrift, 248, 773–794. Theorem 1.2(2),(4), Theorem 3.2, and Corollary 3.3(a). https://www2.rikkyo.ac.jp/web/geisser/Dedekind.pdf
- Hart, W., Harvey, D., & Ong, W. (2017). Irregular primes to two billion. Mathematics of Computation, 86, 3031–3049. https://doi.org/10.1090/mcom/3211 . Independently opened primary preprint: https://arxiv.org/pdf/1605.02398 , section 1, item (2), p.1.
- Kerr, M., & Li, M. (2020). Two applications of the integral regulator. Pacific Journal of Mathematics, 306, 539–556. Proposition 5.2, (5-4), (5-5), p.548 footnote 10, and p.549. https://msp.org/pjm/2020/306-2/pjm-v306-n2-p06-s.pdf
- Kerr, M., & Yang, Y. (2018). An explicit basis for the rational higher Chow groups of abelian number fields. Annals of K-Theory, 3, 173–191. Pp.174,178–179,183–184,186–188,190. https://msp.org/akt/2018/3-2/akt-v3-n2-p01-s.pdf
- Kolderup, H., Røndigs, O., & Østvær, P. A. (2025). Hermitian K-theory and Milnor-Witt motivic cohomology over Z. arXiv:2509.16404v1, Theorem 10.1 and following paragraph, pp.39–40. https://arxiv.org/abs/2509.16404v1
- Levine, M. (1994). Bloch's higher Chow groups revisited. Astérisque, 226, 235–320. Theorem 4.7, p.296, independently inspected as a page image because the extracted formula was corrupted; Theorem 4.11, p.306, distinguishes the rational alternating assertion. https://www.numdam.org/article/AST_1994__226__235_0.pdf
- Li, M. (2018). Integral regulators for higher Chow complexes. SIGMA, 14, Article 118. Sections 7–8, Theorem 7.2, and Proposition 8.1. https://www.imath.kiev.ua/~sigma/2018/118/sigma18-118.pdf
- Mok, C. P., & Zheng, H. (2026). Vanishing of K_(4m)(Z) through degree 120. hexagon:2611.00998v1, Theorem 1 and section 2. https://hexagonmath.org/2611.00998v1 . Official source files main.tex, selmer.tex, and verified-proof.tex were opened; section-2 source: https://hexagonmath.org/api/v1/works/2611.00998v1/source?path=selmer.tex
- Pintar, L. (2026). Two-field Hecke tests for vanishing of K_(4k)(Z) through degree 200. hexagon:2611.01064v1, Theorem 1. https://hexagonmath.org/2611.01064v1 ; official source https://hexagonmath.org/api/v1/works/2611.01064v1/source?path=main.tex
- Sakugawa, K. (2021). Generalized Beilinson elements and generalized Soulé characters. Canadian Journal of Mathematics, 73, 542–571. Theorem 1.1 and Main Theorem, pp.543–544. https://doi.org/10.4153/S0008414X20000073
- Voevodsky, V. (2011). On motivic cohomology with Z/l-coefficients. Annals of Mathematics, 174, 401–438. Theorems 6.16–6.18, pp.436–437. https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Voe-mot.pdf
- Weibel, C. A. (2013). The K-book: An introduction to algebraic K-theory. American Mathematical Society. Chapter VI, Corollary 8.3 and Example 8.3.2, PDF p.48; Proposition 10.5, PDF p.63; Theorem 10.9, PDF p.65. https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf

## Presentation, generality, and focus

The title states the principal finding in neutral mathematical language. The abstract correctly separates geometric nonclosure from integral denominator failure and credits the earlier weight-four mechanism. Section 1 states all three main theorems with their hypotheses, explains their distinct significance, and identifies the ordinary lattice rather than a rational or alternating substitute. The proof overview explains why an ordered-face comparison and an integral covolume calculation are needed.

Keeping the complete proofs in the main text is appropriate. The arithmetic and geometric tests independently address the same printed cycle-and-multiplier assertion, so they belong together. The Fourier spanning repair and weight-three normalization correction are short and explain which conclusions of the source survive.

The new generality in Theorem A is justified. No primitivity or characteristic-zero hypothesis is used, and the proof is not based on dividing by N in F. The arithmetic statements correctly retain characteristic zero through their number-field setting and restrict to odd weights where the relevant real rank is one.

The manuscript distinguishes facts proved here from known theorems, and distinguishes exact transfer denominators from lower bounds on cyclotomic classes upstairs. It does not claim an explicit corrected universal representative or an optimal representative on prescribed supports. The precise finite-range assertions must retain the exact citations and distinctions recorded above.

The Vandiver sharpening belongs as a short corollary: it strengthens the practical content of the exact denominator theorem without changing its proof or introducing an unrelated topic. The classical primewise K-theory implication must be credited. The new application concerns denominator support; it does not prove a new case of Vandiver's conjecture or full c_m=1 through the larger range.

## Points and responses

| ID | Kind | Place | Referee point | Required response/status |
| --- | --- | --- | --- | --- |
| R01 | mathematics | Initial Theorem A and source graphs | Initial candidate made nonclosure conditional on admissibility of the source graphs. | Resolved in strengthened candidate by Lemma 3.3; its complete closure and face proof was independently checked here. |
| R02 | presentation | Paragraph immediately before Proposition 5.1 | The announcement of the weight-four distinction is interrupted by the weight-five identification with U5. | Move the weight-five sentence before the announcement or after the proposition. No mathematical change. |
| R03 | credit and citation / mathematics | Corollary 4.3 and current-literature scope | The newer degree-200 theorem has an explicit OneCharU_s premise; it cannot be cited as unconditional in isolation. | The exact premise is supplied by Mok–Zheng section 2 in the required ranges. The directed strengthening to odd weights at most 101, citing both sources, is mathematically accepted. Local insertion and final source hash are pending execution recovery. |
| R04 | presentation | Closing method paragraph and final PDF | Method claims must agree with recorded checks; the final build must have no undefined references or overfull line beyond 2 pt, and every final PDF page must be inspected. | Coordinator to complete and record production gates. This report does not substitute for them. |
| R05 | mathematics / credit | Subsequent prime-support corollary | Eliminate c_m from denominators using only primewise vanishing; do not infer c_m=1 up to 2^31+1. | The precise statements and full direct descent check in the addendum are accepted. Cite the classical Vandiver/K-theory implication and Hart–Harvey–Ong; final insertion and hash are pending. |

No remaining proof gap is open in this report. After insertion of the accepted R03 and R05 strengthenings, the R02 wording change, and the ordinary production gates, I recommend the paper for the requested posting-ready package, within the explicitly disclosed same-model scope of the review.

## Targeted addendum: prime support and the Vandiver sharpening

### Status and scope

This addendum was requested after the complete manuscript reading. The environment was still offline, so no inserted manuscript text or new source hash is certified here. The exact proposed statements and their proofs below are mathematically accepted. The last fully read candidate remains SHA-256 6436a0c3fb57a3bd5cd16695f98d7725c0c0aea89c04ad470b89dc8e7cbacab2.

The new conclusion is materially stronger for exact denominators: the factor c_m can be omitted from the conductor-two formula for every odd 3 <= m <= 2^31+1. This conclusion does not assert c_m=1 throughout that range. The full integral regulator lattice is presently made explicit through odd m<=101 by the separately checked Mok–Zheng/Pintar theorem chain.

### All-weight primewise assertion

Let ell be an odd prime for which ell does not divide the class number of Q(zeta_ell)^+, and let m>=3 be odd. Then ell does not divide c_m. No inequality relating m to ell is required, and no congruence class of odd m is excluded.

This is a classical implication of Vandiver's condition. I independently opened Weibel's K-book, Chapter VI, Theorem 10.9 (PDF p.65). Its final assertion says that Vandiver's condition at an irregular ell implies the absence of ell-torsion in K_(4k)(Z) for every k. The regular-prime case is covered by Proposition 10.5 and Example 8.3.2. The manuscript's already checked coefficient-comparison injection then gives the assertion for c_m. Credit belongs to Kurihara and the cited K-theory literature, rather than to this manuscript.

I also reconstructed the descent argument directly, to check its parity, exceptional congruences, and possible ramification terms. Put U=Spec Z[1/ell], R=Z[zeta_ell,1/ell], and G=Gal(Q(zeta_ell)/Q). The covering Spec R -> U is finite étale of degree ell-1, which is invertible modulo ell. The unique prime of Z[zeta_ell] over ell is principal, so inverting it does not change the class group. Moreover Br(R)=0: this cyclotomic field is totally imaginary, only one finite prime is removed, and the sum-of-local-invariants condition forces the one possible local invariant to vanish. Consequently the Kummer sequence identifies H^2(R,mu_ell) with Pic(R)/ell.

Over R all ell-th roots of unity are present. Twisting the Kummer identification, and then taking G-invariants by the finite étale descent spectral sequence, gives
\[
H^2(U,\mu_\ell^{\otimes m})
 \cong
 \bigl(\operatorname{Pic}(R)/\ell
       \otimes\mu_\ell^{\otimes(m-1)}\bigr)^G.
\]
There are no positive-degree G-cohomology terms because |G|=ell-1 is invertible on these ell-torsion groups. Complex conjugation acts on the twist by (-1)^(m-1)=+1. Any invariant must therefore come from the plus part of Pic(R)/ell. Extension and norm between the real subfield and the cyclotomic field identify the odd-primary plus part with the real class-group part: their compositions are multiplication by 2 on that part, an invertible operation at ell. The Vandiver hypothesis annihilates it. Hence H^2(U,mu_ell^{tensor m})=0.

Equivalently, if omega denotes the mod-ell cyclotomic character, the relevant class-group eigenspace is omega^(1-m). Its exponent is even for every odd m. In particular m congruent to 1 modulo ell-1 gives the trivial character, which is still in the plus part and causes no exception. The argument does not use a Fontaine–Laffaille range or the unrelated inequality 2e<ell-1 from the later K-group papers.

For completeness, write A=H^2_et(Spec Z,Z(m)) and B=H^2_et(U,Z(m)). The integral localization sequence used in the existing corollary embeds A in B and embeds B/A in H^1(F_ell,Z(m-1)). The latter finite group has order ell^(m-1)-1, which is prime to ell. Thus A/ell -> B/ell is an isomorphism. The coefficient sequence injects B/ell into H^2(U,mu_ell^{tensor m}), now zero. Since A is finite, A/ell=0 is equivalent to ell not dividing |A|=c_m. This also explains precisely why removing the ramified prime does not introduce an omitted ell-primary contribution.

### Denominator consequences and strongest useful criterion

Set F=(m-1)! and Q=2^(m-1)-1. The accepted theorem gives
\[
d(y_m)=\frac{2^{m-1}F}{\gcd(F,Qc_m)}.
\]
Define
\[
D_{0,y}=\frac{2^{m-1}F}{\gcd(F,Q)}.
\]
Because c_m is odd, exact cancellation gives
\[
d(y_m)=\frac{D_{0,y}}{\gcd(D_{0,y},c_m)}.
\]
Therefore it suffices that every odd prime dividing D_(0,y) satisfy Vandiver's condition. Requiring every odd prime dividing F to satisfy it is a convenient stronger hypothesis.

Hart, Harvey, and Ong's primary paper, section 1 item (2), verifies Vandiver's condition for every odd prime below 2^31. I opened the paper itself at arXiv:1605.02398; the quantifier over all odd primes below that bound and item (2) both appear on the first page. For odd m<=2^31+1, every prime dividing F is at most 2^31; since 2^31 is composite, each such prime is strictly below 2^31. The odd primes are therefore covered by the published computation, while the prime 2 is excluded from c_m by the existing lemma. The explicit formula
\[
d(y_m)=
\frac{2^{m-1}(m-1)!}
     {\gcd((m-1)!,2^{m-1}-1)}
\quad (3\leq m\leq2^{31}+1,\ m\text{ odd})
\]
is accepted. The corresponding c_m-free formula for d(x_m) follows by dividing by 2^(m-1).

For the trace, retain the manuscript's notation
\[
A=N^{m-1}(m-1)!,
\qquad P=P_m(N),
\qquad D_{0,T}=\frac{A}{\gcd(A,|P|)}.
\]
The exact theorem is equivalent to
\[
d(T_{m,N})=
\frac{D_{0,T}}{\gcd(D_{0,T},c_m)}.
\]
To see this without an implicit valuation argument, put g=gcd(A,|P|), A=gD and |P|=gE. Then gcd(D,E)=1 and
gcd(A,c_m|P|)=g gcd(D,c_mE)=g gcd(D,c_m).
Hence the c_m-free trace formula is valid whenever every odd prime of the residual denominator D_(0,T) satisfies Vandiver's condition. In particular it is valid whenever every prime dividing N(m-1)! is below 2^31, as proposed by the coordinator. The residual-denominator condition is more general because primes cancelled by P do not require any vanishing input.

These implications concern denominators in the integral lattice, not equality of the entire lattice with the c_m=1 lattice. A hypothetical factor of c_m at a prime above the verified bound would not affect a denominator whose residual support consists only of verified primes. This is the reason the explicit denominator range can exceed the currently established c_m=1 range.

### Fresh search, credit, and placement

The three further Vandiver searches are recorded as entries 24–26 above. They did not locate a primary verification with a larger bound or an earlier source giving this precise denominator application. Secondary summaries were treated as discovery aids, not proof sources. This is a bounded search, not an assertion that no stronger computation or overlooked application exists.

The sharpening merits a short corollary in the paper. It makes the main exact denominator theorem explicit over a very large range and at all conductors satisfying a transparent prime-support condition. It should not be advertised as a new proof of Vandiver's condition or as a new all-weight theorem about K_(4k)(Z). The existing denominator theorem together with the classical primewise vanishing is the substantive application. A short proof citing Weibel and Hart–Harvey–Ong is sufficient in the manuscript; the detailed descent audit above can remain in the checking record.


## Fresh full review of the reconstructed candidate — 6 December 2026

### Current decision and exact candidate

**Mathematical acceptance: yes. No unresolved mathematical or source-credit issue was found in the complete reconstructed candidate identified below.** This assessment supersedes the earlier pending-insertion status for R02, R03 and R05. The final compilation and all-page visual-inspection gates remain the coordinator's responsibility.

Referee: GPT-6 Astra Pro, the same separate referee instance identified above. Effort remains inherited; the exact setting is not exposed by the runtime. No manuscript edit was made by this referee.

The candidate was read completely at:
posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_01.tex

Initial hash for this fresh full reading:
SHA-256 931493ab8a8417ff0debfed441607e70ced2796652062537825e060a01294023

The coordinator then expanded the Kerr–Li zero-cut explanation. I read that complete expansion and independently inspected the literal source formula in the journal PDF. The accepted current candidate is:
SHA-256 caf2962893547d8d66f486cd5303ac689b11ac6a14298ab87349b8f66ed09f72

A read-only check replaced precisely the expanded Kerr–Li paragraph by the earlier paragraph in memory. The resulting SHA-256 was exactly 931493ab8a8417ff0debfed441607e70ced2796652062537825e060a01294023. Thus the current file differs from the fully read initial reconstruction only by the separately read and checked expansion. The current text contains thirteen numbered mathematical statements.

This was a fresh reading of all reconstructed text, not an inference that reconstruction reproduced the earlier candidate with hash 6436a0c3fb57a3bd5cd16695f98d7725c0c0aea89c04ad470b89dc8e7cbacab2. Every proof, the abstract, introduction, proof outlines, examples, source comparisons, closing scope statement, methods paragraph and bibliography was read.

### Assessment of all thirteen numbered statements

| Statement | Fresh assessment of the literal reconstructed text | Decision |
| --- | --- | --- |
| Theorem A | All-field hypotheses are exact. The source graphs are admissible, S is a nondegenerate prime, its multiplicity is one, and the signed coefficient is +1/(n-3). Ordered identities exclude all other possible contributions. | Accepted |
| Theorem B | The ordinary integral lattice, unique rational classes, gcd denominators, and representative-independent obstruction follow with the stated normalization. The weight-five denominator is 128 without assuming c_5=1. | Accepted |
| Theorem C | The embedding sum includes both members of a conjugate pair. Möbius inversion gives the correct conductor factor; transfer yields an exact denominator downstairs and the stated divisibility lower bound upstairs. | Accepted |
| Lemma 3.1 | Substitution u=wv gives an actual product of image closures. Empty ordinary terms at s=1 and the cancellation of the last two faces are handled correctly. | Accepted |
| Lemma 3.2 | The exact open-graph description handles closure points, geometric nonemptiness, smoothness and all simultaneous faces. Every coordinate omission preserves dimension. The local parameter gives multiplicity one in every characteristic. | Accepted |
| Lemma 3.3 | The exclusions by other coordinates remove every indeterminacy of the central rational functions. The face catalogue is complete, including the isolated C=infinity face. The special correction is precisely S times the final cube. | Accepted |
| Lemma 4.1 | The integral, low-degree comparison and finite-residue localization are used in their appropriate degrees. The ordinary motivic group computation supplies rank, torsion and oddness without assuming the uncertain group is trivial. | Accepted |
| Proposition 4.2 | Tate-lattice units, the torsion factor two, the functional-equation derivative, and the real coordinate are matched. One factorial appears; no additional Borel comparison factor is introduced. | Accepted |
| Corollary 4.3 | The exact Mok–Zheng pointwise input matches Pintar's stated premise for even e<=100 and all primes in his required range. The integral localization/coefficient comparison then gives c_m=1 through odd m=101. | Accepted |
| Corollary 4.4 | The residual-denominator identity is exact. Classical Vandiver implications apply at every odd weight, including exceptional residue classes. The strict prime bound correctly gives m<=2^31+1 and the stated conductor condition. | Accepted |
| Proposition 5.1 | The literal first W2 formula remains nonconstant in u after the ratio substitution; both derivative identities are correct. Every omission preserves transcendence degree three. The alternative W2 is a product. | Accepted |
| Corollary 5.2 | The exceptional conductor-two value, denominators (2,8) and (8,128), and the nonintegrality of both 15 zeta(5) and 30 zeta(5) in ordinary units are correct. | Accepted |
| Proposition 5.3 | The full-character argument and imprimitive Fourier factors are correct, including f=1, primes dividing both conductor and modulus ratio, N=2, and noncyclic unit groups. Rational transfer to each subfield has the correct degree relation. | Accepted |

### Source admissibility and arbitrary characteristic

I rechecked the reconstructed closure argument from its literal equations. In the first correction, the q-coordinates make every t finite and B not equal to one makes all t units. E recovers u as u=EP_r. The D_j and E exclusions eliminate u=a_j and u=P_r. At u=1, any zero of the central numerator would have a_j=1 and hence D_j=1; those points are outside the cube. At u=0 and infinity the central coordinate is regularly equal to one. Thus there is no unresolved base point contributing a hidden closure component inside the cube.

The remaining faces are t_j=1, xi*T_r=1, and the pole C=infinity at u=1. At that pole every a_j differs from one and P_r differs from one, so it is disjoint from all other faces. Its order r-1 is an integer order of pole, also in characteristics dividing r-1. Intersections among q-faces and the product divisor have their expected codimension until at most one t-variable is unfixed; then the central quotient cancels to one and the intersection is absent.

For ordinary second corrections, 1/w removes w=1 and the remaining tail entries remove w=a_j and w=P_s. The central value one removes w=0 and infinity. No central face or base point remains. At s=1 the tuple is empty. The special correction identifies q(t_(s+1)) with B for t_(s+1)=(xi*T_s)^(-1), and identifies its power with P_s^(-1), giving exactly S times a cube.

The proof of S itself correctly uses the product relation to recover a missing initial coordinate and a_j/u to recover a missing last coordinate. The generic numerator at u=1 is nonzero, including when N is divisible by the characteristic; distinct Laurent monomials also establish the needed nonidentity. The decisive multiplicity uses the derivative of 1-xi*T_r, not a derivative of a power map. There is no concealed separability, primitivity or characteristic-zero requirement.

The two last faces of the special correction are both S. The reconstructed theorem proof explicitly says that they cancel in the signed sum, rather than asserting their individual absence. This is the correct ordinary cubical argument.

### Exact source matching for the weight-101 corollary

The newly expanded unit implication was checked against the restored original source, not merely against an earlier report. The file read was:
RH_AND_AFTER/consequences/2611.00998/selmer.tex

SHA-256 07f11c10e0c1ad9d2a2e6e00bf2dead94c7c9f08b0a21ff1cd25630fb225a684

The source defines the rational strict Selmer group as classes in H1(Q,(Q_ell/Z_ell)(-e)) unramified at every finite place and locally zero at two and ell. It states exactly that if every admissible trace difference at the chosen Galois element is an ell-adic unit, then this group is zero. It identifies the two admissibility predicates, the level and coefficient setting, and the interpretation of the integral length. Thus the reconstructed corollary's use of the word “every” is accurate; no numerical minimum or maximum valuation formula has been invented.

I then read the statement and section 1.1 of Pintar's restored main.tex:
RH_AND_AFTER/consequences/2611.01064/main.tex

SHA-256 919d4587f9d7403961113a3f599d335035875842e78e0660f0ea19c5aecdf577

Pintar explicitly uses the contrapositive: a nonzero strict Selmer group implies that for every Galois element there exists an admissible representation matching its target trace modulo ell. His text identifies this as the only Selmer implication subsequently used. The reconstructed manuscript properly leaves the passage from those pointwise choices to a single representation inside Pintar's proof.

The numerical match is exact: prime ell>=2^31 means ell>2^31, while even e<=100 gives 2e<=200<ell-1. The fields, trivial character, level two, and coefficient ring Z_ell agree. The conclusion through K_200 gives precisely odd weight 101. No independent rerun of an external formal proof or determinant archive is claimed by this acceptance.

Fresh direct web opens of the two source URLs failed during this final reading; the actual restored source bytes at the paths and hashes above were available and were read. The earlier successful primary web/source checks remain part of the provenance record.

### Vandiver and the denominator range

The inserted Corollary 4.4 accurately uses the classical primewise assertion for all k, together with the known finiteness of the positive even K-groups of Z. Absence of ell-torsion in those finite groups therefore gives a zero quotient modulo ell. The same coefficient and localization comparison excludes ell from c_m for every odd m, with no restriction on m modulo ell-1.

Its strongest formulation uses D_m^0(N), after cancellation against P_m(N). The elementary identity
gcd(A,c_mP)=gcd(A,P) gcd(A/gcd(A,P),c_m)
is justified by coprimality after dividing by gcd(A,P). Consequently only odd primes of the remaining denominator need the Vandiver input.

For m<=2^31+1, the factorial has no prime divisor at or above 2^31: the possible endpoint 2^31 is composite. The additional condition on primes dividing N is sufficient for the trace, and N=2 yields precisely y_m. The paragraph immediately after the corollary correctly distinguishes these denominator conclusions from knowledge of c_m or of the complete regulator lattice.

### Kerr–Li correction and source credit

I independently inspected printed p.548, physical PDF page 11, of Kerr and Li (2020). The retrieved source has SHA-256:
a95c410123cbce3e485b90afa857f5a0d92a4ababaa33ab16019ddc013465e8c

The expanded paragraph reproduces the literal correction graph in (5-4), including the entries t^ell*u and u/t^ell. On a complex surface, the regulator-current terms with three or four holomorphic logarithmic differentials vanish by dimension. Every other correction term needs the first two negative-real cuts simultaneously. The first implies 0<t<1; then (1-zeta_ell*t)^(-1) is nonreal for nonreal zeta_ell and positive for zeta_ell=±1. Hence the second cut is absent.

For the leading graph, the first two cuts give 0<t_1,t_2<1 and the central coordinate has strictly positive real part, preventing a third cut. Only the displayed double-cut integral remains. The two logarithmic differentials of the powers each contribute ell, and the literal coefficient -2 yields 2ell² Li_3(zeta_ell). The integrated series is absolutely summable because the absolute integrated terms sum to zeta(3), including zeta_ell=1. The normalization correction and its unchanged ell=1 specialization are therefore justified with the now explicit argument.

The reconstructed text also credits the existing weight-four degeneracy observation to Kerr and Li while distinguishing the two different W2 formulas on Kerr–Yang p.186. The interrupted paragraph identified in R02 has been repaired.

### Fourier repair, examples, and presentation

The imprimitive Fourier factor was rederived from the distribution sum over M residue lifts followed by inclusion–exclusion. A prime of M not dividing f contributes 1-chi_0(p)p^(n-1); a prime already dividing f contributes one because chi_0(p)=0. This verifies the displayed formula without a cyclicity assumption on the unit group. All factors are nonzero for n>1. The N=2 parity cases and restriction/transfer argument are stated correctly.

The sample point in weight four, the two distinct signs of its residual component in the two source formulas, the weight-five coefficient 1/2, and the conductor-four example were rechecked. At N=4,m=5 the primitive coordinate is -5c_5/2048, with odd numerator, so 2048 is the exact transfer denominator and a lower bound upstairs, while the proposed 512 is insufficient.

The introduction, abstract and final scope statement agree with the proved results. They separate the universal geometric nonclosure, the exact ordinary integral denominator calculation, the finite full-lattice range, and the larger denominator range. They retain the rational existence statement and do not claim a corrected uniform family of representatives. The method statement remains bounded to mathematical-interface checks; the formal external implementation and computations were not rebuilt by this referee. The reconstruction and missing-query-string limitations in the earlier report remain historical provenance and are not represented as recovered evidence.

### Current disposition of referee points

| Point | Current status at caf2962893547d8d66f486cd5303ac689b11ac6a14298ab87349b8f66ed09f72 |
| --- | --- |
| R01: full source admissibility | Resolved; freshly checked in the reconstructed text. |
| R02: paragraph order | Resolved. |
| R03: exact degree-200 input match and weight 101 | Resolved; literal inserted text and restored primary sources freshly checked. |
| R04: final production gates | Mathematical methods wording accepted; final build and all-page visual inspection remain with the coordinator. |
| R05: Vandiver prime support and larger denominator range | Resolved; literal inserted statement and proof freshly checked. |
| Additional Kerr–Li zero-cut explanation | Resolved by the separately checked expansion included in the accepted hash. |

No further mathematical change is required by this referee. Acceptance attaches to the exact candidate hash above; subsequent substantive edits require an appropriate additional check.

## Final abstract-credit check — 6 December 2026

**Final editorial and mathematical acceptance applies to source SHA-256 f16ab6823adebcbceb98ce239181213151fba0a34cb13f9a169b2c04ced70b38.**

The final abstract now contains the exact sentence:

> Extending Kerr and Li's weight-four degeneracy observation, we prove that Kerr and Yang's uniform formula has a nonzero boundary in every weight at least four.

This gives explicit prior-idea credit in the abstract and unambiguously attributes the defective uniform formula to Kerr and Yang. It is consistent with the previously checked source discussion and Kerr–Li's weight-four observation.

I verified that the sentence occurs exactly once, inside the abstract. Replacing it in memory by the former sentence, “We prove that their uniform formula has a nonzero boundary in every weight at least four.”, gives SHA-256 caf2962893547d8d66f486cd5303ac689b11ac6a14298ab87349b8f66ed09f72, the candidate covered by the fresh complete review above. Thus this is the only change from that fully accepted source. Every mathematical statement, proof, example, citation and all other text remain covered by that review.

The intermediate abstract-only candidate with hash 5371e0f793950d1361f44a3e252ae40753e68b82b73d50592bb48e4ac1dafd67 had added the prior credit while retaining the pronoun “their”; the final explicit naming resolves that minor attribution ambiguity. No mathematical change or additional mathematical check is required.

The final build and inspection of the changed PDF page remain the coordinator's production gates. This referee did not edit the manuscript.


