# Paper 01 — Reconstructed independent statement-only audit

**Checker/model:** GPT-6 Astra Pro; inherited reasoning effort not exposed.  
**Date:** 2026-12-06 UTC.  
**Paper:** Boundaries and integral denominators of the cyclotomic higher Chow cycles of Kerr and Yang.  
**Recovery status:** Non-byte-identical reconstruction of a completed independent audit. No manuscript edit.

## 1. Independence record and recovery qualification

The original mathematical attempt was made from the three theorem statements supplied in work/paper01_main_statements.tex, before reading the draft proofs, previous run records, or another agent's notes. The original task allowed consulting public primary sources, particularly Kerr–Yang §4D and integral regulator formulas. That attempt and its isolated supplemental replay were completed and accepted before the subsequent exposed generality, admissibility, and arithmetic follow-ups.

The original report's verified historical SHA-256 was

    5234e02f37d10cb153f8c08527e050bf89f8acdf18053d4ec24b732cb1961905

Its literal bytes were lost when the execution environment was replaced. This file is a reconstruction from retained reasoning and historical evidence, checked against the recovered original statements. It is not asserted to have the historical hash, and is not described as another blinded attempt.

The independently recovered original source is

    /tmp/audit_geometry_inputs/unpacked/WAITING/papers/01_kerr_yang_cyclotomic/source/VOL_III_A_MOTIVES_papers_cyclotomic.tex

Freshly verified SHA-256:

    e563a3e64234b78c21bf259c7c9e92c0f262d5a90c906ae2a2138bdc547b31c7

The recovered main statements are at source lines 21–60. The graph definitions are at lines 79–106. The initial isolated statement packet itself was not recovered byte for byte, and its hash is not invented.

**Recovery notation correction.** The paper defines \(x_m=-2^{m-1}y_m\), so \(\rho_m(x_m)=(2^{m-1}-1)\zeta(m)\). An early recovery memory summary inadvertently used \(x_m\) for the auxiliary class with regulator \(\zeta(m)\). The present reconstruction follows the actual statement. When needed, the auxiliary class is denoted \(a_m\), never \(x_m\).

## 2. Conclusions and actual check types

All three original theorem statements are valid with their stated conventions.

| Statement | Verdict | What was actually checked |
|---|---|---|
| A: ordered surviving boundary prime | Valid. The coefficient is \(+1/(n-3)\) in the ordinary cubical quotient. | Independent rational-function, closure, generic-degree, face-sign, noncancellation, and degeneracy arguments. The source graph was read directly in Kerr–Yang §4D. |
| B: integral lattice and conductor-two denominators | Valid. The exact lattice is \((m-1)!\zeta(m)c_m^{-1}\mathbf Z\), with \(c_m\) finite odd. | Integral comparison and published special-value inputs were source-checked; the normalization, parity argument, functional-equation specialization, and denominator arithmetic were independently derived. This is not a new proof of the deep special-value theorem. |
| C: primitive cyclotomic trace | Valid. Transfer uses every embedding, including both members of a complex pair. | Independent Möbius-inversion proof, transfer/lattice deduction, exact gcd denominator, and two-adic comparison. |

No counterexample to these three statements was found. The geometric and arithmetic arguments are logically independent. The findings concern the uniform graph and the claimed integral multiplier; they do not refute the rational existence theorem or the regulator of a valid rational filling.

The later targeted check strengthened A to arbitrary fields, \(N\geq1\), arbitrary \(\xi^N=1\), and unconditional source admissibility. Its full reconstruction is separate, in TARGETED_GENERALITY_CHECK_RECONSTRUCTED.md. The arithmetic extensions involving range 101 and Vandiver are also separate, preserving their later, exposed status.

## 3. Theorem A: an independent ordered-face proof

### 3.1 Definitions and the face

Set \(r=n-2\geq2\), \(h(t)=t/(t-1)\), \(T=\prod_{j=1}^rt_j\), \(a_j=t_j^N\), and \(P=T^N\). The unweighted first correction in Kerr–Yang (2018, §4D, p. 187) is

\[
X=\left(h(t_1),\ldots,h(t_r),B,C,D_1,\ldots,D_r,E\right),
\]

\[
B=(1-\xi T)^{-1},\qquad
C=\frac{\prod_j(u-a_j)}{(u-P)(u-1)^{r-1}},
\qquad D_j=a_j/u,\qquad E=u/P.
\tag{3.1}
\]

Its scalar is \((-1)^{n-1}/(n-3)\). The slot of \(B\) is \(r+1=n-1\).

On the infinity face of \(B\), the equation is \(\xi T=1\), and hence \(P=1\). After deleting \(B\), the tuple is

\[
S=
\left(h(t_1),\ldots,h(t_r),
\frac{\prod_j(u-a_j)}{(u-1)^r},
a_1/u,\ldots,a_r/u,u\right),
\qquad \xi T=1.
\tag{3.2}
\]

The derivative of \(1-\xi T\) with respect to \(t_r\) is
\(-\xi\prod_{j<r}t_j\), a unit on this torus. Thus this divisor is reduced, with multiplicity one. The first coordinates recover the parameters, and the final coordinate recovers \(u\); there is no nontrivial generic degree.

The differential convention is

\[
\partial=\sum_j(-1)^{j-1}(\partial_j^0-\partial_j^\infty).
\]

The infinity sign in slot \(n-1\) is \((-1)^{n-1}\), so the coefficient from this face is

\[
\frac{(-1)^{n-1}}{n-3}(-1)^{n-1}
=\frac1{n-3}.
\tag{3.3}
\]

### 3.2 The prime exists and has no free coordinate

The involution \(h\) identifies \(\mathbf A^1\) with \(\square=\mathbf P^1\setminus\{1\}\), so all \(t_j\) remain finite on the closure in the cube. The closed equation \(\xi T=1\) forces them all to be units. Over this product torus and \(u\in\square\), the central and ratio coordinates are the regular projective maps

\[
\left[\prod_j(U-a_jV):(U-V)^r\right],
\qquad [a_jV:U],
\quad u=[U:V].
\]

There are no base points. The cube removes \(u=0,\infty\), where the central coordinate is \(1\), and \(u=a_j\), where a ratio is \(1\). It also removes the locus where the central coordinate is \(1\). The remaining graph is a nonempty geometrically integral open set of dimension \(r\).

For nonemptiness take \(t_1=x,\ t_2=\xi^{-1}/x\), all other \(t_j=1\). Writing the central function as \(A\), one obtains

\[
A-1=-\frac{u(x^N-1)^2}{x^N(u-1)^2}\neq0.
\tag{3.4}
\]

Every coordinate projection has zero-dimensional generic fiber. If \(h(t_i)\) is omitted, recover \(t_i\) from \(\xi T=1\). If the central or a ratio coordinate is omitted, recover it from the first block and \(u\). If \(u\) is omitted, recover \(u=a_1/D_1\). Thus \(S\) is not a product with any cube and is nondegenerate.

The full admissibility proof was subsequently completed in the targeted check: its only possible faces are \(s\) initial-coordinate infinities \(t_i=1\). For \(s\leq r-2\), these have dimension \(r-s\); for \(s\geq r-1\), they are empty because the central coordinate becomes \(1\). The exact closure and every simultaneous face are proved in the separate reconstructed targeted report.

### 3.3 No cancellation from another first-correction face

Ordering after deletion is essential. If any initial coordinate is deleted, \(B\) moves into position \(r\). The last \(r+1\) coordinates obey the rational identity

\[
E^r\prod_jD_j
=P^{1-r}
=(1-1/B)^{N(1-r)}.
\tag{3.5}
\]

On \(S\), the left side in those positions equals \(1\), while the right side, with \(B\) replaced by \(h(t_r)\), is \(t_r^{N(r-1)}\). This is nonconstant on the torus \(\xi T=1\), since \(r\geq2\). Thus no such face prime equals \(S\).

If a coordinate after \(B\) is deleted, \(B\) remains in position \(r+1\), the central position of \(S\). Its projective relation is
\(B_0(1-\xi T)=B_1\). At the generic point of \(S\), this forces \(B=\infty\), whereas the central coordinate of \(S\) is finite. Thus these faces cannot equal \(S\).

Deleting \(B\) itself gives only the infinity face in question: its zero face is impossible because its projective numerator is \(1\). This excludes every ordered face of the first correction except the selected occurrence.

### 3.4 Leading graph and second corrections

The leading graph has initial parameters \(s_1,\ldots,s_{r+1}\), central coordinate \(1-\xi\prod s_j\), and final power coordinates \(s_j^N\).

A first-coordinate zero face leaves a zero power coordinate; an initial infinity face leaves a power coordinate equal to \(1\), outside the cube. A power zero face leaves its paired initial coordinate zero; a power infinity forces that paired coordinate to be \(1\). None can produce the generic point of \(S\), whose coordinates are finite and nonzero. The central infinity cannot occur after recovering all finite initial parameters.

For the central zero face, \(\xi\prod_{j=1}^{r+1}s_j=1\). If its ordered prime were \(S\), the first \(r\) parameters would satisfy \(\prod_{j=1}^rs_j^N=1\). The last power coordinate would then be \(s_{r+1}^N=1\), outside the cube. This also excludes the leading central face.

For every second correction substitute \(u=wv\). Its nonfinal entries become independent of \(v\): in the ordinary terms the central function is

\[
\frac{\prod_{j=1}^{r-1}(w-a_j)}
{(w-P_{r-1})(w-1)^{r-2}},
\]

and in the special term it is

\[
\frac{(w-P_{r-1}^{-1})\prod_{j=1}^{r-1}(w-a_j)}
{(w-1)^r}.
\]

All ratios likewise depend only on \(w\). The last coordinate \(v-1\) is free. The reduced image closure is therefore a product with the last cube, so the tuple is degenerate. Its two last faces are identical with opposite boundary signs; every other face retains the free cube.

For the special term, putting \(t_r=(\xi T_{r-1})^{-1}\) identifies its nonfinal tuple with \(S\). Thus \(S\) does occur as each of its two last faces, but these appearances cancel. The coefficient assertion concerns the signed total, not uniqueness among all individual faces.

The ordinary precycle group is free on integral admissible subvarieties, and its degeneracy subgroup is generated by the primes that are products with a coordinate cube. Since \(S\) is not one of those primes, its nonzero coefficient (3.3) remains nonzero in the quotient. This proves Theorem A.

## 4. Theorem B: integral lattice and exact denominators

Write \(m\geq3\) odd and \(e=m-1\geq2\) even. Let \(X=\operatorname{Spec}\mathbf Z\), \(U=\operatorname{Spec}\mathbf Z[1/2]\), and use ordinary étale motivic cohomology.

### 4.1 Integral comparison, rank, and torsion

The required lattice comparison is integral:

\[
H^1_{\mathrm{et}}(X,\mathbf Z(m))
\ \cong\ CH^m(\mathbf Q,2m-1).
\tag{4.1}
\]

Indeed, for every dense open \(V\subset X\), localization in degree one has adjacent terms consisting of \(H^{-1}(\mathbf F_p,\mathbf Z(e))\) and \(H^0(\mathbf F_p,\mathbf Z(e))\), both zero for \(e>0\). Passing to the generic point preserves the isomorphism. Geisser's low-degree comparison identifies the étale and cycle groups; Levine's ordinary cubical comparison is integral. A merely rational comparison would not establish (4.1). Relevant primary locators are Geisser (2004, Theorem 1.2(1),(2),(4), Theorem 3.2 and Corollary 3.3(a)), Levine (1994, Theorem 4.7), and Beshenov (2024, proof of Lemma 6.4).

The group is finitely generated of rank one, and \(H^2_{\mathrm{et}}(X,\mathbf Z(m))\) is finite; these number-ring facts are inputs, stated in Flach and Morin (2018, §5.8.3, author-PDF p. 63). The rank-one regulator identification is the usual number-field Beilinson/Borel result.

The coefficient sequence identifies the torsion in degree one with \(H^0(\mathbf Q,\mathbf Q/\mathbf Z(m))\); the degree-zero rational motivic group vanishes here. Complex conjugation acts on the Tate twist by \((-1)^m=-1\), so every invariant torsion element is killed by two. The unique nonzero element of order two is fixed by the entire Galois group. Hence the torsion subgroup has order exactly two.

### 4.2 Independent parity argument for \(c_m\)

Localization also gives

\[
H^1(X,\mathbf Z(m))\cong H^1(U,\mathbf Z(m)).
\]

Consequently \(H^1(U,\mathbf Z(m))/2\) has \(\mathbf F_2\)-dimension two: one from the free rank and one from the torsion subgroup.

The coefficient exact sequence gives

\[
0\longrightarrow H^1(U,\mathbf Z(m))/2
\longrightarrow H^1(U,\mathbf Z/2(m))
\longrightarrow H^2(U,\mathbf Z(m))[2]
\longrightarrow0.
\tag{4.2}
\]

Since two is invertible on \(U\), the finite-coefficient comparison identifies
\(\mathbf Z/2(m)\) with \(\mu_2^{\otimes m}\cong\mu_2\). Kummer theory and \(\operatorname{Pic}\mathbf Z[1/2]=0\) give

\[
H^1(U,\mu_2)
\cong \mathbf Z[1/2]^\times/
\bigl(\mathbf Z[1/2]^\times\bigr)^2
=\langle -1,2\rangle
\cong(\mathbf Z/2)^2.
\tag{4.3}
\]

Thus the injection in (4.2) is between two vector spaces of dimension two and is an isomorphism. It follows that \(H^2(U,\mathbf Z(m))[2]=0\).

The localization map \(H^2(X,\mathbf Z(m))\to H^2(U,\mathbf Z(m))\) is injective, because the preceding term is \(H^0(\mathbf F_2,\mathbf Z(e))=0\). Therefore the finite group defining \(c_m\) has no element of order two, so \(c_m\) is odd. This uses no conjecture such as Vandiver and does not assume \(c_m=1\).

### 4.3 Regulator normalization and the factorial

The imported special-value theorem must be used with its exact integral units. Let \(g_m>0\) be the positive generator of the ordinary real regulator image. In odd weight the Kerr–Yang real projection takes the ordinary real part of the Deligne value, because the discarded line \((2\pi i)^m\mathbf R\) is imaginary.

The comparison with the number-ring regulator is the KLM/Beilinson comparison specified by Beshenov (2024, Remarks 6.2–6.3 and Definition 6.5). Over \(\mathbf Q\) there is one real place; there is no doubling from a complex pair. The real Tate lattice in the covolume convention is \((2\pi i)^e\mathbf Z\), so its positive length is \((2\pi)^e\). Hence the normalized covolume is

\[
R_m=\frac{g_m}{(2\pi)^e}.
\tag{4.4}
\]

Flach–Morin's negative-value formula, known for abelian number fields, specializes to

\[
|\zeta'(1-m)|=\frac{c_mR_m}{2}.
\tag{4.5}
\]

The denominator \(2\) is the degree-one torsion order. The primary author-PDF locator is §5.8.3, equation (85) on p. 65, with the established abelian case in Proposition 5.34 on p. 68. The corresponding published numbering is equation (88) and Proposition 5.35. This is an imported theorem, not an independently re-proved ingredient.

The zeta functional equation gives, for even \(e>0\),

\[
|\zeta'(-e)|=\frac{e!\,\zeta(e+1)}{2(2\pi)^e}.
\tag{4.6}
\]

Equating (4.5) and (4.6), then using (4.4), yields

\[
g_m=\frac{e!\,\zeta(m)}{c_m}.
\tag{4.7}
\]

This proves the exact integral lattice, including its factor at two.

### 4.4 Rational classes and exact denominator formulas

The rational group is one-dimensional and its real regulator is injective. The polylogarithmic rational class at \(-1\) exists by Kerr–Yang's rational construction; alternatively its regulator is a rational multiple of (4.7), which determines the unique rational class in this rank-one space.

The absolutely convergent alternating series gives

\[
\operatorname{Li}_m(-1)
=-\left(1-2^{1-m}\right)\zeta(m)
=-\frac{2^e-1}{2^e}\zeta(m).
\]

Thus, in primitive lattice units,

\[
y_m=-\frac{c_m(2^e-1)}{2^e e!}\,g,\qquad
x_m=-2^e y_m
=\frac{c_m(2^e-1)}{e!}\,g.
\tag{4.8}
\]

Here \(g\) denotes a primitive class, rather than its regulator value. Since \(c_m(2^e-1)\) is odd,

\[
d(x_m)=\frac{e!}{\gcd(e!,c_m(2^e-1))},\qquad
d(y_m)=\frac{2^e e!}{\gcd(2^e e!,c_m(2^e-1))}
=2^e d(x_m).
\tag{4.9}
\]

In particular

\[
v_2(d(x_m))=v_2(e!),\qquad
v_2(d(y_m))=e+v_2(e!).
\tag{4.10}
\]

For \(m=5\), \(e=4\), the relevant numerator for \(x_m\) is \(15c_5\), and
\(\gcd(24,15c_5)=3\) solely because \(c_5\) is odd. Therefore

\[
d(x_5)=8,\qquad d(y_5)=128.
\]

No knowledge of the odd part of \(c_5\) is required for this calculation. Similarly \(d(x_3)=2\) and \(d(y_3)=8\).

For every even \(e\geq4\), \(e!/(e-2)\) is an even integer, since its product still contains the distinct even factor \(e\). Hence
\[
v_2(e!)>v_2(e-2).
\]
The proposed multiplier \((m-3)2^{m-1}=(e-2)2^e\) therefore lacks at least one factor of two required by (4.10). An integral chain representing the multiplied rational class would force that class into the integral lattice, contradicting its exact denominator. The conclusion applies to every representative with the prescribed real regulator; it does not assert that a representative on a prescribed support attains the minimal class denominator.

For comparison only, the auxiliary class \(a_m\) with regulator \(\zeta(m)\) has denominator \(e!/\gcd(e!,c_m)\). It is not the paper's \(x_m\).

## 5. Theorem C: trace at every conductor

Let \(N\geq2\), \(m=e+1\geq3\) odd, and \(b\) prime to \(N\). Multiplication by \(b\) permutes the primitive \(N\)-th roots. Since the polylogarithm series converges absolutely at these roots for \(m>1\), all finite sums and series below may be interchanged.

For the sum over all \(d\)-th roots,

\[
\sum_{\eta^d=1}\operatorname{Li}_m(\eta)
=\sum_{k\geq1}\frac{\sum_{\eta^d=1}\eta^k}{k^m}
=d^{1-m}\zeta(m)=d^{-e}\zeta(m).
\tag{5.1}
\]

Möbius inversion consequently gives the primitive-root sum

\[
\begin{aligned}
\sum_{\substack{\eta^N=1\\\operatorname{ord}(\eta)=N}}
\operatorname{Li}_m(\eta)
&=\sum_{d\mid N}\mu(N/d)d^{-e}\zeta(m)\\
&=N^{-e}\sum_{a\mid N}\mu(a)a^e\,\zeta(m)\\
&=N^{-e}\prod_{p\mid N}(1-p^e)\zeta(m).
\end{aligned}
\tag{5.2}
\]

The sum is real, because complex conjugation pairs its summands; \(N=2\) is already real. The regulator is compatible with finite transfer. Transfer to \(\mathbf Q\) sums over all embeddings of \(\mathbf Q(\zeta_N)\), so (5.2) is exactly its regulator, with no division by two. Choosing one representative of each complex pair without the corresponding factor two would give the wrong transfer.

Put \(P_m(N)=\prod_{p\mid N}(1-p^e)\). Dividing (5.2) by the lattice generator (4.7) gives the primitive coordinate

\[
\frac{c_mP_m(N)}{N^e e!}.
\]

Therefore

\[
d(T)=
\frac{N^e e!}{\gcd(N^e e!,c_m|P_m(N)|)}.
\tag{5.3}
\]

Finite transfer carries integral higher Chow classes to integral classes. If \(D z\) is integral as a class, then \(D\,\operatorname{cor}(z)\) is integral over \(\mathbf Q\). The minimal denominator in a rank-one lattice divides every integer making a rational coordinate integral. Thus \(d(T)\mid D\), as claimed.

For \(N=2^a\), \(P_m(N)=1-2^e\) and \(c_mP_m(N)\) is odd. Equation (5.3) gives

\[
v_2(d(T))=ae+v_2(e!).
\]

The proposed multiplier \((e-2)N^e\) has two-adic valuation \(ae+v_2(e-2)\), strictly smaller for \(e\geq4\). This proves the claimed obstruction throughout the power-of-two conductor tower.

## 6. Computation evidence, with precise limits

The original supplemental script had historical SHA-256

    177a63a8d3ff117ef4e23c2957e1b0c4595464c1a7959f6f269ce28981a1ac4d

Its accepted isolated replay at 2026-12-06T22:17:03.889256+00:00 ran

    /opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python -I -B checks.py

in an otherwise fresh directory initially containing only checks.py and requirements.txt. It exited zero, with empty stderr, under Python 3.12.16, SymPy 1.14.0, and mpmath 1.3.0. Historical check counts were 12 homogeneity, 97 signs, 400 denominator, 3200 tower, and 1016 Möbius identities: 4725 total, all passed.

Those are historical observations, not current replay results. The old literal script bytes were lost. A new reconstructed package and fresh isolated replay are delivered separately under deliverables/code/cyclotomic/independent_reconstructed/. Its README and REPLAY.json identify its actual inputs, counts, versions, current source hash, and new replay. The new package must not be assigned the old source hash.

The fresh reconstruction was replayed once at 2026-12-06T23:34:36.251180+00:00 in the newly created directory work/independent01_reconstructed_05aoc9gh. It initially contained exactly checks.py and requirements.txt; afterward it additionally contained check_results.json. It exited zero with empty stderr. The delivered and replayed checker hashes both were

    0d83eb10313e22d6ff22c841bef48ddd67590a9cf060823ad63cfd426ac1b198

The current replay passed 14 homogeneity, 125 sign, 400 denominator, 960 two-adic tower, and 1016 Möbius/trace cases: **2515 total**. Its output SHA-256 is

    07c94b42b33c280f81174da99bde7317c3cd9a194a67030e4672bbc4972f4814

This current count is deliberately distinguished from the historical 4725 count. Python, SymPy, and mpmath versions were again 3.12.16, 1.14.0, and 1.3.0 respectively.

These are finite exact symbolic/rational checks of algebraic consequences. They do not prove universal admissibility, compute the actual integers \(c_m\), certify the special-value theorem, or run a formal motivic comparison. Sample odd values of \(c\) in the arithmetic tests are hypothetical inputs, not computed motivic group orders.

## 7. Source ledger and bibliography

The following source inputs were read and their indicated statements checked; subsequent deductions are separated in §§3–5.

1. **Tested graph and regulator conventions.** Kerr–Yang §4D, p. 187, supplies the literal ordered tuples. §2D, especially (2.6), fixes the real projection; §2E, p. 179, fixes the differential. Theorem 3.8 supplies the rational polylogarithmic regulator, while the integral multiplier on p. 174 is the claim tested here.
2. **Ordinary cubical integral comparison.** Levine, Theorem 4.7. The separate alternating statement in Theorem 4.11 is not substituted.
3. **Integral motivic and finite-coefficient comparisons.** Geisser, Theorem 1.2(1),(2),(4), with the norm-residue theorem now known; Theorem 3.2 and Corollary 3.3(a) provide localization. Beshenov, equations (7),(8),(16) and the proof of Lemma 6.4, give compatible finite-field and dense-open conventions.
4. **Exact regulator covolume.** Flach–Morin, §5.8.3: author-PDF pp. 63–65, equation (85), and Proposition 5.34 on p. 68; published numbering (88) and Proposition 5.35. Beshenov, Remarks 6.2–6.3 and Definition 6.5, identifies the KLM realization and integral target.
5. **No formal replay claim.** Reading these primary theorem statements is source verification. It is not an independent proof of their deep inputs or a proof-assistant verification.

Beshenov, A. (2024). Zeta-values of one-dimensional arithmetic schemes at strictly negative integers. *Kyushu Journal of Mathematics, 78*(2), 291–317. https://doi.org/10.2206/kyushujm.78.291  
Primary PDF: https://www.jstage.jst.go.jp/article/kyushujm/78/2/78_291/_pdf/-char/en

Flach, M., & Morin, B. (2018). Weil-étale cohomology and zeta-values of proper regular arithmetic schemes. *Documenta Mathematica, 23*, 1425–1560.  
Primary author PDF, with the preprint numbering explicitly used above: https://www.math.u-bordeaux.fr/~bmorin/flach-morin-169.pdf

Geisser, T. (2004). Motivic cohomology over Dedekind rings. *Mathematische Zeitschrift, 248*, 773–794. https://doi.org/10.1007/s00209-004-0680-x  
Primary author PDF: https://www2.rikkyo.ac.jp/web/geisser/Dedekind.pdf

Kerr, M., & Yang, Y. (2018). An explicit basis for the rational higher Chow groups of abelian number fields. *Annals of K-Theory, 3*(2), 173–191. https://doi.org/10.2140/akt.2018.3.173  
Primary publisher PDF: https://msp.org/akt/2018/3-2/akt-v3-n2-p01-p.pdf

Levine, M. (1994). Bloch's higher Chow groups revisited. *Astérisque, 226*, 235–320. https://www.numdam.org/item/AST_1994__226__235_0/

Voevodsky, V. (2011). On motivic cohomology with \(\mathbf Z/l\)-coefficients. *Annals of Mathematics, 174*(1), 401–438. https://doi.org/10.4007/annals.2011.174.1.11  
Locator: Theorems 6.16–6.18, pp. 436–437, for the norm-residue/Beilinson–Lichtenbaum input used by the comparison.

The original independent report's Kerr–Yang ending page was inadvertently 192. The correct range is 173–191; a separate bibliographic erratum accompanies this reconstruction. The correction does not change the §4D p. 187 locator or any mathematical conclusion.
