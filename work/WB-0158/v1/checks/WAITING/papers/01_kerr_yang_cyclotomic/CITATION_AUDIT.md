# Paper 01 — citation, source-proof, and scope audit

## 1. Scope, recovery, and decision

**Worker:** /root/cyclotomic_citations, GPT-6 Astra Pro; inherited effort setting, exact value not exposed. **Task date:** 6 December 2026. **Fresh source-check completion:** 2026-12-06T23:43:59.635517+00:00. This report is newly reconstructed after deletion of the original temporary working directory. It is not the lost report with historical SHA-256 `52089c730fb1abc6f1db346807c4c92b22e93f7cf10a957359a1f16e58747c1e`. Recovery history and retained observations are preserved in `recovery/CITATIONS_RECOVERY.md`.

The original supplied manuscript has been obtained again from the original archive, not recreated from memory. Its SHA-256 is `e563a3e64234b78c21bf259c7c9e92c0f262d5a90c906ae2a2138bdc547b31c7`, matching the historical input hash. I reread its full ten-entry bibliography and the cited passages relevant to this task. The fifteen-entry body-complete candidate inspected here was `posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_01.tex`, SHA-256 `caf2962893547d8d66f486cd5303ac689b11ac6a14298ab87349b8f66ed09f72`. The body review attaches to those exact bytes; the subsequent final abstract-credit check is recorded in §11 below.

**Citation decision:** the inspected candidate correctly incorporates the first/alternative weight-four distinction, prior-work credit, the Beshenov locator repair, the missing Kerr–Li factor, the parity-explicit Fourier repair, and the newly matched arithmetic inputs. No remaining citation-level blocking error was found in those passages. This is not a substitute for the independent proof/admissibility audit of the main geometric theorem or the fresh referee's whole-manuscript reading. The worker did not edit the manuscript.

Fifteen primary PDFs are now available outside deliverables. Fourteen match historical hashes exactly; the HHO PDF is a new post-recovery local download. Fresh inspection is distinguished below from inherited RH/formalization checks. The global 36-entry literature register also records considered and unverified inputs; inclusion is not certification of every proof or external computation.

## 2. Findings and classification

| ID | Exact location | Finding and correction | Classification and candidate status |
|---|---|---|---|
| C01 | Kerr–Yang, p.186; Kerr–Li, p. 548 n.10 | The literal first KY W2 is nondegenerate. The ratio substitution in KL gives degeneracy of the alternative W2. The source order is unchanged in arXiv v2. | Mathematical/attribution correction. Candidate distinguishes both graphs, credits KL, and proves the first graph nondegenerate. |
| C02 | Kerr–Li, sentence after (5-4), p. 548 | The regulator is 2 ell^2 Li_3(zeta_ell), modulo (2 pi i)^3 Z. The printed sentence omits ell^2. | Mathematical normalization error in the external source. Candidate supplies the power-differential count and correction's zero contribution. |
| C03 | Kerr–Yang, Corollary 3.9, p.184 | At N=2 and odd n, the normalized value is Li_n(-1)=-(1-2^(1-n)) zeta(n), not zeta(n). | Mathematical source error. Candidate corrects it and separates a valid rational filling from the failed literal uniform graph. |
| C04 | Kerr–Yang, proof of Corollary 3.10, p.184 | A generator of (Z/NZ)^* need not exist; N=8 is a counterexample. Full-character Fourier decomposition preserves the spanning conclusion. | Source-proof defect, repaired in the candidate with correct parity and imprimitive factors. |
| C05 | Kerr–Yang, proof of Lemma 3.7, p.183 | The support relation uses the product of t_i=z_i/(z_i-1), not the product of z_i. The printed sign-ray exclusion can fail at N=2. | Source-proof defect. The t-coordinate argument proves the needed cut vanishing, including N=2; the candidate uses it. |
| C06 | Beshenov journal, Lemma 7.1(2), p.304 | The displayed leading-value formula omits the star on zeta and a torsion qualifier on H^{-1}(X_et,Z^c(n)). | Mathematical source notation defects. Candidate uses equations(3),(4),(13), Theorem 1.2 and FM instead. |
| C07 | Beshenov journal, proof of Lemma 7.1(2), p.305 | The group in 2^delta=|H^1(X_et,Z(n))| “by (13)” must be H^1(X_et,Z^c(n)). | Mathematical source notation error, visually confirmed. The candidate uses the correct dimension-indexed groups. |
| C08 | Beshenov author copy, Lemma 6.4, p.14 versus journal p.303 | The author-copy X/Z notation discrepancy is corrected in the journal. | Version distinction; it is not a remaining published error. |
| C09 | Kerr–Yang appendix, U3, p.190 | Its seventh coordinate is printed t_3^N/u; comparison with its defining W2^(2) face gives t_2^N/u. | Mathematical source formula error, visually confirmed. Candidate uses neither this coordinate nor this U3 boundary claim. |
| C10 | Kerr–Yang appendix, W1, p.189 | The central quotient uses an undefined exponent l where the conductor N is used elsewhere. Replacing all those l exponents by N gives the weight-five specialization of §4D. | Presentation inconsistency, with the intended correction fixed by §4D. Candidate derives its formula from §4D. |
| C11 | Kerr–Yang bibliography | The official journal page range is 173–191. | Metadata correction to the contrary 173–192 attribution in an independent note. The original independent report is not altered. |

These are external-source findings or corrections to the manuscript's use of them. They should not be combined into an undifferentiated count of errors in the supplied manuscript. The main failure of the uniform §4D closedness assertion is independently proved by the geometric audit; this worker verified its source formulas and scope rather than claiming that independent theorem reproof.

## 3. Literal Kerr–Yang coordinates, multiplier, and weight four

The primary journal PDF is [Kerr and Yang (2018)](https://msp.org/akt/2018/3-2/akt-v3-n2-p01-s.pdf). Page174 states the proposed multiplier `(n-3)N^(n-1)` for a normalized class with regulator Li_n(zeta_N^b), with normalization `hat Z=(-1)^n tilde Z/N^(n-1)`. It directs the reader to Theorems 3.3,3.8,4.2. Theorem 3.3 on p.182 is the rational existence/support construction; the literal uniform formulas and their asserted closedness are in §4D, Theorem 4.2, pp.187–188. Those two levels of assertion must be separated.

For the uniform formula, set r=n-2, a_j=t_j^N, P=product a_j and q(t)=t/(t-1). The first correction has ordered coordinates

\[
\left(q(t_1),\ldots,q(t_r),(1-\xi\prod t_j)^{-1},
\frac{\prod_j(u-a_j)}{(u-P)(u-1)^{r-1}},
\frac{a_1}{u},\ldots,\frac{a_r}{u},\frac{u}{P}\right)
\]

with coefficient `(-1)^(n-1)/(n-3)`. In each ordinary second correction the central quotient and subsequent ratio coordinates are homogeneous of degree zero in u,v; the last coordinate is v-1. The exceptional second correction has the reciprocal factor `(u-v/product a_j)^(-1)` in its denominator, exactly as printed. Thus its numerator after clearing that reciprocal also has the same total degree in u,v as its denominator. Under u=wv, every coordinate except v-1 becomes independent of v. The ordering, the insertion of v/u in slot n+i-1, and that reciprocal exponent are all essential source data; silently replacing the printed graph by a preferred reordered graph would not check Theorem 4.2.

The alternative weight-four formula on p.186 has a different first-correction sign from the n=4 specialization of §4D. The source's statement that the latter recovers the former is therefore too literal if signs are ignored. The candidate explicitly records residual coefficients -1 and +1 respectively, while the independent geometric proof establishes their noncancellation.

### 3.1 The literal first W2 is nondegenerate

In the first W2 on p.186 put a=t^N and v=uw. The seven coordinates are

\[
\left(q(t),(1-\xi t)^{-1},C,D,aw,w/a,1/w\right),
\quad C=\frac{u(w-a)(w-a^{-1})}{(w-u)(uw-1)},
\quad D=\frac{(u-a)(1-w/a)}{u(1-w)^2}.
\]

The exact derivatives are

\[
 C_u=\frac{(w-a)(w-a^{-1})w(u^2-1)}{(w-u)^2(uw-1)^2},
 \qquad D_u=\frac{a-w}{u^2(1-w)^2}.
\]

They are generically nonzero in characteristic zero. After deleting any one coordinate, at least one of the first two coordinates recovers t, and at least two of the last three coordinates remain. Equivalently, any two of aw,w/a,1/w recover a,w up to finite ambiguity even without those first coordinates. At least one of C,D remains and recovers u up to finite ambiguity. Every single-coordinate projection is therefore generically finite. A prime pullback with a free cube coordinate has a one-dimensional fiber under the corresponding projection, so this graph is not cubically degenerate.

For the alternative W2, the central function becomes `(1-wa)(1-w/a)/(1-w)^2` under v=uw; the first six coordinates are independent of u, and the final coordinate uw-1 is free. One can instead use u=wv to make the final v-1 free. This is precisely the existing ratio-substitution mechanism in [Kerr and Li (2020), footnote10](https://msp.org/pjm/2020/306-2/pjm-v306-n2-p06-s.pdf), p. 548. Footnote10 describes it as applying to the first construction, but the ordered formulas show that it applies to the alternative construction. The correct credit is that Kerr–Li already observed this degeneracy mechanism and supplied the replacement (5-5); this audit corrects which literal graph it concerns.

The same order occurs in [arXiv1608.07477v2](https://arxiv.org/pdf/1608.07477v2), p.14. Kerr–Li's theorem-number reference 3.6 agrees with that version; journal Theorem 3.8 is the corresponding regulator result. This numbering change is not a separate mathematical mistake.

### 3.2 Appendix corrections do not supply a replacement proof

On p.189 the exponent l in W1's central quotient is undefined. Replacing it by N gives

\[
\frac{(u-t_1^N)(u-t_2^N)(u-t_3^N)}
{(u-1)^2(u-t_1^Nt_2^Nt_3^N)},
\]

which is exactly §4D at n=5. This is a presentation correction fixed by the defining uniform formula, not a way to restore closedness.

On p.190 U3 has ordered coordinates whose seventh entry is printed t_3^N/u. The corresponding W2^(2) on p.189 has parameters t1,t2,u,v and the segment `(vt_1^N/u, v/u, vt_2^N/u, u/(vt_1^Nt_2^N),v-1)`. On its final zero face v=1, deletion of v-1 gives `(t_1^N/u,1/u,t_2^N/u,u/(t_1^Nt_2^N))`. Thus the corrected seventh coordinate of U3 is t_2^N/u. A free additional t3 would change the dimension and would not describe that face. The candidate's U5 identification uses none of this erroneous U3 coordinate.

The concluding p.190 assertions about an integral double with regulator 15 zeta(5) are separately contradicted by the integral lattice computation below. Replacing the two notation errors does not address that arithmetic contradiction or the surviving geometric face.

## 4. Kerr–Li (5-4): full corrected regulator calculation

[Primary source](https://msp.org/pjm/2020/306-2/pjm-v306-n2-p06-s.pdf), printed pp. 547–548: Proposition 5.2, (5-1), (5-4), the sentence following (5-4), and Table 1. The corrected value of the displayed weight-three cycle is

\[
 R(Z_\ell^3)=2\ell^2\operatorname{Li}_3(\zeta_\ell)
 \quad\text{in }\mathbf C/(2\pi i)^3\mathbf Z.
\]

For the leading graph, the cycle coefficient is -2 and each of the two power coordinates contributes `dlog(t_i^ell)=ell dlog(t_i)`. The first two negative-real cuts place t1,t2 in (0,1). The third coordinate `1-zeta_ell t1 t2` has positive real part there, so subsequent-cut terms vanish. The remaining value is

\[
 (-2)\ell^2\int_0^1\!\int_0^1
 \log(1-\zeta_\ell st)\,\frac{ds}{s}\frac{dt}{t}
 =2\ell^2\operatorname{Li}_3(\zeta_\ell).
\]

The logarithm series can be integrated absolutely termwise: the integrals of the absolute values are bounded by `sum 1/k^3`. Its kth integrated term is `-zeta_ell^k/k^3`. This also handles the endpoint singularity when zeta_ell=1.

The correction graph is

\[
\left(q(t),(1-\zeta_\ell t)^{-1},
\frac{(u-t^\ell)(u-t^{-\ell})}{(u-1)^2},t^\ell u,u/t^\ell\right).
\]

It is a complex surface. Terms in the R5 current containing four or three holomorphic logarithmic differentials vanish by dimension. All remaining terms require the first two negative-real cuts simultaneously. The first cut forces 0<t<1. Then `(1-zeta_ell t)^(-1)` is nonreal if zeta_ell is nonreal, and positive if zeta_ell=1 or -1. Thus the second cut is absent and the correction contributes zero. This supplies the missing geometric part of the factor-count proof.

Proposition 5.2's general normalization `(r-1)! ell^(r-1) Li_r` agrees with `2 ell^2 Li_3`. The special ell=1 sentence is unchanged. The error concerns this one displayed sentence, not the general proposition.

## 5. Exceptional value, cut-support proof, and rational spanning

### 5.1 The N=2 value and Lemma 3.7

Kerr–Yang Theorem 3.8, p.183, gives Li_n(zeta) for the normalized rational class. At zeta=-1,

\[
\operatorname{Li}_n(-1)=-(1-2^{1-n})\zeta(n).
\]

For odd n this is already real and is the required ordinary real regulator. Corollary 3.9's N=2 odd-weight value on p.184 is therefore incorrect. Its nonzero value still gives rank-one spanning.

The correction-support proof in Lemma 3.7 on p.183 also needs the correct variables. With f_j=1-zeta^b product t_i and t_i=z_i/(z_i-1), support on f_j=0 imposes `product t_i=bar(zeta)^b`. The printed statement uses product z_i and a sign-ray exclusion; that sign-ray exclusion fails for zeta=-1 in one parity. On simultaneous negative z cuts, however, every t_i lies in [0,1], so their product cannot be any root of unity other than 1. All primitive roots of order N≥2 are therefore excluded. This proves the required correction cut vanishing, including N=2. On the leading graph, `1-zeta^b product t_i` cannot lie on the negative-real cut either. Thus the intended regulator argument survives this local source-proof correction for a valid filling.

### 5.2 Full character proof replacing the nonexistent generator

Let n≥2, N>2, G=(Z/NZ)^*, and epsilon=(-1)^(n-1). Define

\[
 f_n(a)=\frac{\operatorname{Li}_n(\zeta_N^a)
                 +\varepsilon\operatorname{Li}_n(\zeta_N^{-a})}{2}.
\]

It is Re(Li_n) in odd weight and i Im(Li_n) in even weight. Keeping the common i factor is necessary for the exact Gauss formula; the numerical imaginary part alone introduces 1/i. Complexify the parity space `V_epsilon={h:h(-a)=epsilon h(a)}`. Its character basis consists of the characters chi with chi(-1)=epsilon. For

\[
 (Tc)(a)=\sum_{b\in G}c(b)f_n(ab),\qquad
 S_\chi=\sum_{b\in G}\chi(b)f_n(b),
\]

one has `(T chi)(a)=chi(a)^(-1) S_chi` by changing b to a^(-1)b.

Suppose chi is induced by primitive chi0 of conductor f and put M=N/f. Extend Dirichlet characters by zero off the units and use

\[
 \tau(\chi_0)=\sum_{a\bmod f}\chi_0(a)e^{2\pi ia/f}.
\]

Then

\[
 S_\chi=M^{1-n}\tau(\chi_0)L(n,\overline{\chi_0})
 \prod_{p\mid M}(1-\chi_0(p)p^{n-1}).
\]

Here is the complete derivation, including imprimitive characters. Parity lets one replace f_n by the full polylogarithm in S_chi. At primitive conductor f, interchanging the absolutely convergent series with the finite character sum gives `tau(chi0) L(n,bar(chi0))`. At conductor N, temporarily allow every residue coprime to f. Summing over the M lifts of each residue modulo f gives zero in the kth coefficient unless M divides k, and then gives M; thus it contributes M^(1-n) times the primitive sum. To impose coprimality with N, apply inclusion–exclusion to primes p dividing N but not f. On residues divisible by a squarefree product d of those primes, writing b=dc contributes chi0(d), and the lift factor changes from M^(1-n) to `(M/d)^(1-n)`. Relative to the unrestricted sum, the factor is chi0(d)d^(n-1). Summing these signs factors as the displayed product. Primes dividing f already give chi0(p)=0, so including them among p|M contributes one. The argument includes f=1 with the usual trivial character modulo1 and tau=1.

All factors are nonzero. A primitive Gauss sum is nonzero. The absolutely convergent Euler product makes L(n,bar chi0) nonzero for n>1. A remaining factor is either1 or `1-alpha p^(n-1)` with |alpha|=1 and p^(n-1)>1, hence is nonzero. Therefore T sends each character line isomorphically to its inverse-character line and is invertible on V_epsilon. This works for every finite abelian G, including G at N=8, which has exponent2 and no generator.

The regulator translates of the rational classes thus span the full parity space of dimension phi(N)/2. Borel's rank, recalled in Kerr–Yang §1 and Corollary 3.10, identifies this as the rational rank of the higher Chow group; the nonzero regulator matrix establishes that the rational classes span it. At N=2 the even-weight rank is zero, while in odd weight the displayed nonzero Li_n(-1) supplies the rank-one value. For a subfield E, restriction followed by transfer is multiplication by the field degree on its rational Chow group. Transfer of a spanning expression for the restriction of any class gives spanning over E.

This repairs the abstract rational-class spanning argument. It does not assert that a nonclosed literal §4D graph becomes a representative merely because its intended regulator vector has the right rank.

## 6. Integral comparison, ordinary groups, and exact regulator units

### 6.1 Comparison hypotheses and the two-primary input

[Geisser (2004)](https://www2.rikkyo.ac.jp/web/geisser/Dedekind.pdf), Theorem 1.2(2), printed p.774, supplies the integral truncated Beilinson–Lichtenbaum comparison under its norm-residue premise; Theorem 1.2(4) identifies finite-coefficient motivic sheaves with the étale root-of-unity sheaf when the coefficient is invertible on the base. Theorem 3.2 p.779 and Corollary 3.3(a) p.780 supply localization. The source hypotheses concern smooth schemes over the stated regular Dedekind base, satisfied here by the identity over Spec Z; application only in the low degrees used in the paper stays inside the comparison range.

[Voevodsky (2011)](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Voe-mot.pdf), Theorems 6.16–6.18, pp.436–437, supplies the field norm-residue result for characteristic different from ell and the finite/integral comparison bounds. It is the field input to Geisser's Dedekind-base result, not an unqualified separate integral theorem over every arithmetic scheme.

For H1 over Spec Z, localization terms at a removed closed point are degree -1 and degree0 finite-field groups in positive weight m-1, both zero. Taking the limit over opens therefore gives the integral H1 comparison with the higher Chow group over Q. [Beshenov (2024)](https://www.jstage.jst.go.jp/article/kyushujm/78/2/78_291/_pdf), (7) p.295 and (16) p.300, provides the dimension-indexed finite-field formulas after translating `Z^c(n)=Z(d-n)[2d]` at d=0. Finite cycle data spread out after removing finitely many primes. [Levine (1994)](https://www.numdam.org/article/AST_1994__226__235_0.pdf), Theorem 4.7 p.296, is the ordinary integral cubical/simplicial comparison. Theorem 4.11 p.306 is instead the rational alternating comparison; it supplies no additional factorial or integral saturation here. Both displays were inspected visually because extraction was imperfect.

[Kolderup, Röndigs, and Østvær (2025), arXiv2509.16404v1](https://arxiv.org/pdf/2509.16404v1), Theorem 10.1 p.39 and explanation p.40, gives H1=Z⊕Z/2 for odd weight m≥3 and finite odd-order H2. The notation (0?) is explained as finite odd-order and conjecturally trivial; it must not be read as a theorem of zero in every weight. These are ordinary motivic groups; Geisser's low-degree comparison identifies the étale groups used here. This direct citation is the main parity input in the candidate.

[Rognes and Weibel (2000)](https://sites.math.rutgers.edu/~weibel/archive/papers-dir/RognesWeibel.pdf), Proposition 6.13 and its proof p.35, was used in the earlier supplemental two-primary rank check. Its even/odd formulas are retained in the record. The final candidate does not infer general ordinary étale vanishing from a compactified/Weil–étale calculation, nor erase the real-place two-primary groups in other degrees.

### 6.2 Flach–Morin normalization and cancellation of the factor two

[Flach and Morin (2018)](https://ems.press/content/serial-article-files/26429?nt=1), §5.8.3 pp.1503–1504, defines the ordinary groups `H^{i,n}=H^i(X_et,Z(n))`, states the required finiteness, and specifies the regulator target in `(2 pi i)^(n-1)` units with the corresponding integral lattice. It defines h_n as the H2 order and w_n as the H1 torsion order. Equation(88) p.1505, at the negative argument 1-m, and Proposition 5.35 p.1510 for abelian number fields give, over Q,

\[
 |\zeta'(1-m)|=\frac{c_m R_m}{w_m},\qquad
 c_m=|H^2(X_{et},\mathbf Z(m))|,\quad w_m=2.
\]

Kerr–Yang §2D (2.6),(2.7), p.177, projects the rational Deligne value to the real-coefficient quotient. For odd m the ordinary real coordinate is the real part. There is one embedding of Q, so invariant tuples do not double it. The factor involving2 in Lemma 2.8 p.178 belongs to comparison with the Borel regulator. It must not be inserted again into this ordinary coordinate.

If g is a positive primitive generator modulo torsion, the integral period convention gives `R_m=rho_m(g)/(2 pi)^(m-1)`. The functional equation gives

\[
 |\zeta'(1-m)|=\frac{(m-1)!\zeta(m)}{2(2\pi)^{m-1}},
 \qquad
 \rho_m(g)=\frac{(m-1)!\zeta(m)}{c_m}.
\]

The factor2 from w_m cancels the analytic factor1/2. [Beshenov](https://www.jstage.jst.go.jp/article/kyushujm/78/2/78_291/_pdf), Remarks 6.2–6.3 pp.302–303 and Definition 6.5 p.303, identifies the KLM realization and the integral dual lattice. Equations(3),(4),(13), Theorem 1.2 yield the same normalization.

The candidate's use of those correct locators avoids Lemma 7.1(2)'s defective display on p.304. Its corrected display is $\zeta^*(X,n)=\pm |H^0(X_{et},\mathbf Z^c(n))|\,R_{X,n}/|H^{-1}(X_{et},\mathbf Z^c(n))_{\rm tors}|$. It requires a leading zeta value and the torsion subgroup when taking the finite order of a group with a free part. Under the dimension-one twist conversion, the degree-minus-one group here is the degree-one group in cohomological notation. In the proof on p.305, the reference to (13) requires `2^delta=|H^1(X_et,Z^c(n))|`, not the printed Z(n). Formula(13) on p.300 itself makes this correction unambiguous. The journal Lemma 6.4 already corrects the X/Z typo in the author copy, so only the relevant version should be criticized.

### 6.3 Low weight c5 and what is actually needed

For odd m, the class coordinates in primitive lattice units are

\[
 X_m=\frac{(2^{m-1}-1)c_m}{(m-1)!},\qquad
 Y_m=-\frac{X_m}{2^{m-1}}.
\]

At m=3, X=3c3/2 has denominator2. At m=5, X=15c5/24=5c5/8 has denominator8 because c5 is odd. The normalized denominators are8 and128 respectively. No claim c5=1 is needed for either calculation. In particular15 zeta(5) is 5c5/8 primitive units, and30 zeta(5) is5c5/4 units; both are nonintegral. The newer finite-range K-group inputs strengthen c5 to1 but are logically unnecessary for these contradictions.

## 7. Later arithmetic inputs: verified range and precise limits

The initial accepted range was odd m≤61 from Mok–Zheng's degree120 theorem. The larger degree200 source was initially provisional until its OneCharU_s premise was matched. The later decision accepts odd m≤101 at the posted theorem/input level, using the two papers together. The historical change is retained; the provisional status is not the final result.

[Mok and Zheng (2026), Hexagon2611.00998v1](https://hexagonmath.org/2611.00998v1), §2 pp.2–3, has even e≥2, prime ell>2^31, 2e<ell-1; level2, trivial character, coefficients Z_ell; fields Q(sqrt(-3)), Q(sqrt(-7)). The strict Selmer group uses `(Q_ell/Z_ell)(-e)`, is unramified at every finite place and locally zero at2 andell. At each Galois element sigma, if every admissible trace difference from `1+chi_ell(sigma)^e+chi_ell(sigma)^(-e)` is an ell-adic unit, the group is zero. Its interface identifies the same integral length, with predicates Adm3U_s at level2 and Adm2A at level2d. The source does not state a max/min valuation formula in this passage, and none is invented in the candidate.

I freshly read the restored `2611.00998/selmer.tex` in full, SHA-256 `07f11c10e0c1ad9d2a2e6e00bf2dead94c7c9f08b0a21ff1cd25630fb225a684` (4957bytes), and the relevant §1.1 of Pintar's restored main.tex. The restored archive source reading is direct; byte identity with the serving Hexagon source is not inferred solely from its filename. The root and two independent workers also opened the current primary source and matched the theorem interface.

[Pintar (2026), Hexagon2611.01064v1](https://hexagonmath.org/2611.01064v1), Theorem 1 and §1.1, uses exactly the above unit implication through its contrapositive: if the strict group is nonzero, at every Galois element there exists an admissible representation giving the required congruence. Its subsequent proof supplies the pointwise-to-uniform conversion. For even e≤100 and prime ell≥2^31, the Mok–Zheng conditions hold: 2^31 is composite, and2e≤200<ell-1. Thus the joint theorem/input statements give K_(4k)(Z)=0 for1≤k≤50.

The integral bridge is deliberately finite-coefficient. Localization injects A=H2(Spec Z,Z(m)) into B=H2(Spec Z[1/ell],Z(m)); its cokernel lies in the finite-field H1 group of order ell^(m-1)-1 and is prime toell. Hence A/ell≅B/ell. The coefficient sequence injects B/ell into H2_et(Z[1/ell],mu_ell^m). [Weibel (2013), VI Corollary 8.3, chapter p.48](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf), identifies this group with K_(2m-2)(Z)/ell. This comparison was freshly verified by the root and /root/rh_sources; my reading of those comparison results is inherited. No unproved inverse-limit equality or vanishing of adjacent integral H3 is needed. Since2m-2≤200 and c_m is odd, every prime is excluded and c_m=1 through odd m=101.

The older degree104 Pintar source, Jordan et al.'s corrected arXivv3, Step17 theorem interface, and certificate links remain in the global register as considered/supporting literature. No pinned Lean kernel/dependency closure, modified proof entry point, Gaussian extension, external Hecke matrix, or determinant-certificate replay was performed. These limits apply to the accepted theorem-level range and must remain visible.

### 7.1 Vandiver-supported denominators beyond the full-lattice range

[Weibel, VI Proposition 10.5 p.63 and Theorem 10.9/proof p.65](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf), gives absence of ell-torsion in every K_(4k)(Z) at a Vandiver primeell. Theorem 10.9 begins with an irregular-prime hypothesis, so Proposition 10.5 is retained for regular primes. There is no small-twist bound in this all-k conclusion. I directly reread both locators after recovery. The preceding integral bridge then gives ell not dividing c_m for every odd m≥3.

[Hart, Harvey, and Ong (2017)](https://doi.org/10.1090/mcom/3211), §1 item(2), reports verification for every odd primeell < 2^31. The first page of [arXiv1605.02398v1](https://arxiv.org/pdf/1605.02398v1) was read directly and the downloaded PDF is hashed below. The official AMS metadata identifies Mathematics of Computation86(308),3031–3049, electronic publication 3 March 2017; arXiv v1 is 9 May 2016. Direct AMS PDF open failed, but AMS-indexed primary metadata and the arXiv primary text were available. Their reported computation was not replayed.

For A=N^(m-1)(m-1)! and D0=A/gcd(A,|P|), elementary gcd cancellation gives

\[
 d(T)=\frac{A}{\gcd(A,c_m|P|)}
     =\frac{D_0}{\gcd(D_0,c_m)}.
\]

Since c_m is odd, if every odd prime factor of D0 is verified Vandiver, the exact denominator is D0. A sufficient range is odd 3≤m≤2^31+1 with every prime divisor ofN below2^31: at the endpoint all odd prime factors of(m-1)! are still strictly below the bound. Conductor2 therefore has

\[
 d(y_m)=\frac{2^{m-1}(m-1)!}
 {\gcd((m-1)!,2^{m-1}-1)}
\]

through that range. This determines those denominators without asserting c_m=1 beyond 101. Primes already canceled from D0 require no Vandiver check.

## 8. Prior work and novelty boundaries

[Li (2018)](https://www.imath.kiev.ua/~sigma/2018/118/sigma18-118.pdf), Theorem 7.2 p.11, §8 pp.11–12 and Proposition 8.1 p.12, constructs the integral regulator on the appropriate normalized complexes and gives low-weight examples. The source discusses weights2,3, refers weight4 to Kerr–Li, and leaves higher-weight normalized generators as further work. It does not supply a corrected uniform family of closed graphs in every weight. Its article number is118,12pages.

[Sakugawa (2021)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B08F41641AF6FEE54CED590D02D5288B/S0008414X20000073a.pdf/generalized-beilinson-elements-and-generalized-soule-characters.pdf), Theorem 1.1 and Main Theorem pp.543–544, gives the earlier factorial comparison `-(m-1)! reg_l-et(c_m(zeta))=[tilde chi_m^zeta]` with a modified generalized Soulé character. Its attribution includes Beilinson, Deligne, Huber, Wildeshaus, and Kings. The étale comparison and modified character must remain attached to that source's conventions; it is not the ordinary real integral-covolume computation by itself.

The corrected scope is therefore: an audit of the literal higher-weight graphs and proposed multiplier, an ordinary integral class-denominator calculation using established arithmetic inputs, and explicit corrections to source specializations/proofs. The first observation of weight-four degeneracy is prior Kerr–Li work. The rational existence theorem remains useful. No all-weight corrected explicit representative with prescribed supports, admissibility and real-position proof is produced by merely deleting degenerate terms. Class-denominator equality also does not prove that the minimum denominator is attained by a representative on the printed supports.

### 8.1 Search coverage and current access limitations

The original bounded searches used both web indexes, journal/arXiv pages, the author's publication list, and natural alternative terms: cyclotomic higher Chow cycles, boundary, correction/erratum, integral regulator, factorial, class denominator, and128. Native Hexagon search attempts failed; indexed searches and explicit versioned pages were usable. Those failures were not bypassed. The lost original query log is not reconstructed as a verbatim transcript.

After recovery I freshly reran the following queries on 6 December 2026 UTC (7 December 2026 Europe/Berlin):

- System2: `site:msp.org/akt/2018/3-2 "Kerr" "173"`; `"Kerr" "Yang" "higher Chow" correction erratum cyclotomic`; `site:arxiv.org "cyclotomic" "integral" "regulator" "Kerr"`.
- System1: `"Kerr Yang" cyclotomic higher Chow correction erratum denominator` (365-day recency); `site:hexagonmath.org cyclotomic "regulator"` (365-day recency); `site:arxiv.org "higher Chow" "integral" "factorial"`.
- Primary pages directly opened: [MSP author index](https://msp.org/index/ail.php?jpath=akt&l=K) and [Matt Kerr's institutional publication list](https://www.math.wustl.edu/~matkerr/).

These searches returned the Kerr–Yang/Kerr–Li/Li lineage and did not locate an additional directly relevant all-weight correction or exact class-denominator theorem. This is a bounded negative search result, not proof of exhaustive novelty. Nonprimary search hits were not used as mathematical evidence. Indexed results need not give complete coverage of Hexagon or newly submitted arXiv/journal material. Explicit versioned Hexagon source checks for the newer arithmetic inputs are separately recorded, and no peer-review status is inferred from posting.

The fresh MSP author index explicitly gives 173–191; the primary article ends at printed 191. Extra PDF pages are publisher matter. This resolves the optional 173–192 typo without altering the independent report that contained it.

## 9. Current candidate acceptance and control execution

The following checks attach to candidate SHA `caf2962893547d8d66f486cd5303ac689b11ac6a14298ab87349b8f66ed09f72`:

| Changed passage | Acceptance |
|---|---|
| Proposition on the first weight-four W2 | Exact C,D, derivative formulas, ordered graph, and generic projection argument agree with the source. Alternative degeneracy is credited to Kerr–Li. |
| Special-value normalization and Beshenov citation | Correct ordinary groups, period lattice, torsion factor and safe locators; no extra factor2. |
| Kerr–Li weight-three paragraph | Correct ell^2 factor; the added correction-graph cut argument proves its zero contribution. |
| Rational-spanning proposition | Correct full-character decomposition, even-weight i factor, primitive/imprimitive local factors, N=2 and transfer argument. |
| Finite-range corollary | Exact all-unit pointwise Selmer implication and range match; conclusion attributed jointly to Mok–Zheng and Pintar. |
| Vandiver corollary | Includes regular-prime Proposition 10.5 and irregular-prime Theorem 10.9; strict HHO bound and canceled-prime criterion are correct. |
| Low-weight contradictions and scope | Need only oddness of c3,c5; do not assume c_m=1 globally or promise a corrected all-weight representative. |
| Bibliography | Fifteen current keys are represented in the global register; KY pages173–191 and Li article118 are correct. |

The reconstructed control program is `code/cyclotomic/citation_controls.py`. It was copied alone into a new temporary directory and run with `python -I`. Python3.12.16, SymPy1.14.0, mpmath1.3.0; exit0. It proves exact substitution/derivative identities and generic-rank minors, rejects the false first-W2 degeneracy claim, verifies the two logarithmic ell factors, and checks exact character matrices for moduli5,6,8. Ten 60-digit numerical Gauss/Fourier cases cover primitive and imprimitive characters in both parities; the worst error is below 7e-61. N=2 parity and the even-weight phase negative control also pass. Numerical checks supplement, rather than replace, the analytic proof above.

The first post-recovery control attempt timed out after 60 seconds expanding an unnecessary generic determinant. It was replaced by the exact Laplace expansion through two monomial coordinates without removing any assertion; the resulting clean run completed successfully. This history is preserved in `citation_controls_RUN.md`. These new program bytes are not claimed to be the lost original script.

Control hashes:

- Script: `ec6efb5e749bd8bb59b5cfff0d2674be0636a543817195a93fece12ac44fe434`.
- Output: `50b61b5ae4306a74880644e4453c319826d02a319217e7932fb59b3a9646a05c`.
- Run record: `5dfe9b2cc1a858b0106a60bfd0e54120d81185acdd224274bcee3a84d565d1c9`.

No code test establishes full admissibility, the general motivic comparison, the recent formal theorem kernel, or an external arithmetic computation. Those boundaries remain explicit in the candidate and global register.

## 10. Primary-source byte and page provenance

The table below identifies the actual fresh/reused primary files. Paths and exact inspection locators are also recorded in `SOURCE_PROVENANCE.json`. Source files, renderings, and downloaded repositories remain outside deliverables. Mathematical source text is not copied into this report beyond the limited formulas necessary to identify and repair the cited claims.

| ID and primary URL | Bytes / PDF pages | Current SHA-256 | Fresh inspection locators |
|---|---|---|---|
| [KY-J](https://msp.org/akt/2018/3-2/akt-v3-n2-p01-s.pdf) | 846518 / 22 | `21f0bedf433b4c7ad70f9c1ab46d0e0ad58718adcca2a066de4d5d88bb4b74fb` | Printed p.174 (proposed multiplier); §2D (2.6),(2.7), p.177 and Lemma 2.8 p.178; Proposition 2.13 p.180; Theorem 3.3 and Remark 3.4 p.182; Lemma 3.7 and Theorem 3.8 p.183; Corollaries 3.9–3.10 p.184; both ordered W2 graphs p.186; §4D and Theorem 4.2 pp.187–188; §4E pp.188–189; appendix pp.189–190; final article page191. Physical PDF pages3,6–7,9,11–13,15–20. Images inspected for pp.183,186–187,189–190. |
| [KY-A2](https://arxiv.org/pdf/1608.07477v2) | 288824 / 19 | `ffcb4a6a5815c911fa3dd09ed3b49cf5828b22653addf2957559dc59af3ee40f` | arXiv1608.07477v2, p.14: exact first/alternative weight-four graph order; Theorem 3.6 versus journal Theorem 3.8 numbering. |
| [KL](https://msp.org/pjm/2020/306-2/pjm-v306-n2-p06-s.pdf) | 417696 / 21 | `a95c410123cbce3e485b90afa857f5a0d92a4ababaa33ab16019ddc013465e8c` | §1; Example5.1; Proposition 5.2 and (5-1), printed p. 547 (physical10); printed p. 548 (physical11), (5-4), following regulator sentence, (5-5), footnote10. Page548 inspected visually. |
| [FM](https://ems.press/content/serial-article-files/26429?nt=1) | 970098 / 136 | `6bec18d3f87c7c1270df4ddfb11f3009e665b193b8cff169ecb1d0a1f5d07f5a` | §5.8.3, printed pp.1503–1505 (physical79–81): ordinary groups H^{i,n}, exact regulator target and integral lattice, h_n and w_n, equation(88); Proposition 5.35 p.1510 (physical86). |
| [G](https://www2.rikkyo.ac.jp/web/geisser/Dedekind.pdf) | 226872 / 22 | `88b92df6124b0e3a2be09ac24250c2b811572628d17a6282e787e0883160091f` | Theorem 1.2(1),(2),(4), printed p.774 (physical2): truncation, integral comparison, invertibility of finite coefficient; Theorem 3.2 p.779 (physical7), Corollary 3.3(a) p.780 (physical8): localization over Dedekind base. |
| [V](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Voe-mot.pdf) | 518784 / 38 | `bd8826e0dc729ce4d105d2410dc3f392dfc2ac6024172d89bc3e648061035bb2` | Theorems 6.16–6.18, printed pp.436–437 (physical36–37): norm residue over fields of characteristic different from ell; finite/integral comparison degree bounds. |
| [L](https://www.numdam.org/article/AST_1994__226__235_0.pdf) | 5491369 / 87 | `5f4de92e51f03dfb9a4708f70ed9a8f58d2c2a51e310eeb4d597be84c7450984` | Theorem 4.7, printed p.296 (physical63): ordinary integral cubical/simplicial comparison; Theorem 4.11, printed p.306 (physical73): rational alternating comparison. Both theorem displays inspected visually after recovery. |
| [RW](https://sites.math.rutgers.edu/~weibel/archive/papers-dir/RognesWeibel.pdf) | 748888 / 54 | `9d770c079313ccc26f29da641d301269edf12985f122fd107ab201f086e8f446` | Proposition 6.13 and its proof, printed p.35 (physical35): parity of two-primary rank; retained supplemental input. |
| [B-A](https://www.beshenov.org/beshenov-weil-etale-1-dim.pdf) | 506754 / 29 | `0fec90f85a4acf1fe8ca7d8bf1d3c16ea88d75bfd6352817c70037838c7a2838` | Author-copy p.14, Lemma 6.4: X/Z notation discrepancy, compared with corrected journal p.303. |
| [B-J](https://www.jstage.jst.go.jp/article/kyushujm/78/2/78_291/_pdf) | 763345 / 27 | `1e31201e92c3b1c4d49be719c8a5bf3fe399f34e499dc625cd73568bbf3e9211` | Equations(3) p.292, (4) and Theorem 1.2 p.293, (7) p.295, (13),(16) p.300; Remarks 6.2–6.3 pp.302–303, Lemma 6.4 and Definition 6.5 p.303; Lemma 7.1(2) p.304 and proof p.305. Missing superscript c in proof on p.305 visually confirmed. Physical PDF pages2–5,10,12–15. |
| [LI](https://www.imath.kiev.ua/~sigma/2018/118/sigma18-118.pdf) | 426958 / 12 | `5054852c48995a797d8fcae1e10f57905c9c8a3a4d48a7e3f7890dbb663dde90` | §7, Theorem 7.2, p.11; §8 pp.11–12, Proposition 8.1 p.12: integral regulator and stated low-weight applications. |
| [S](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B08F41641AF6FEE54CED590D02D5288B/S0008414X20000073a.pdf/generalized-beilinson-elements-and-generalized-soule-characters.pdf) | 1419910 / 30 | `981ca4932e1ca51ff71dc04de66d15d6668caa7f36bf43d92fca3eac69a96dd4` | Theorem 1.1 and Main Theorem, printed pp.543–544 (physical2–3): factorial and modified generalized Soule character; precise étale-regulator scope. |
| [KRO](https://arxiv.org/pdf/2509.16404v1) | 611366 / 53 | `2a3c812e4c91fd606e8380c2887c17ed1baf57ccab48fa4f1359f4bb33f72a90` | arXiv2509.16404v1, Theorem 10.1 p.39 and explanation p.40: ordinary motivic H1 and H2, finite odd-order notation (0?). |
| [W](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf) | 673944 / 66 | `efca16d77ed598735aa4e819be48d10d35bec0cf1b4138548f94f67922d40cd1` | VI Proposition 10.5, chapter p.63, and Theorem 10.9/proof, p.65 directly reread after recovery. VI Theorem 8.2, Corollary 8.3 p.48, Corollary 9.8 comparison checks are inherited from /root/rh_sources and root, freshly reverified by them. |
| [HHO](https://arxiv.org/pdf/1605.02398v1) | 243602 / 19 | `9cba5cdae4927fc7687db1c3f48fb5ae70b3198ca452d65663b87f88e929416f` | arXiv1605.02398v1, p.1, §1 introduction and item(2): all odd primes ell < 2^31. Fresh local PDF first-page reading; AMS metadata and indexed first-page text checked separately. |

Fourteen historical hashes match exactly; HHO has no earlier local hash. FM, Geisser and Weibel were reused from the independently re-downloaded files supplied by /root/rh_sources, then copied and rehashed by this worker. Other listed PDFs were downloaded directly from the primary URLs after recovery. See each JSON entry for HTTP/final URL, download time and version information.

## 11. Final abstract-credit check

2026-12-06T23:47:37.549440+00:00: The parent reported a final abstract-only credit edit, leaving the mathematics unchanged. I directly reread the resulting abstract and verified the source SHA-256 `5371e0f793950d1361f44a3e252ae40753e68b82b73d50592bb48e4ac1dafd67`. The abstract now explicitly credits the extension of Kerr and Li's weight-four degeneracy observation. This accords with the primary-source distinction and prior-work scope documented in §§3 and8; targeted citation acceptance is granted. The full body citation checks above remain tied to the earlier `caf2962893547d8d66f486cd5303ac689b11ac6a14298ab87349b8f66ed09f72` bytes, with unchanged mathematics reported by the parent. No new literature search, manuscript edit or full mathematical re-review was needed for this credit-only change.

## 12. Final unambiguous abstract attribution and event log

2026-12-06T23:52:56.819879+00:00: I directly inspected the final abstract and verified source SHA-256 `f16ab6823adebcbceb98ce239181213151fba0a34cb13f9a169b2c04ced70b38`. The sentence now explicitly names Kerr and Yang as the authors of the uniform formula while crediting the extension of Kerr and Li's weight-four degeneracy observation. The antecedent ambiguity is removed; targeted credit/citation acceptance is granted. The parent reports no body or reference changes. This supersedes the abstract-only hash in §11 while preserving that earlier check as history.

This worker's actual post-recovery source, targeted-proof and computation events are appended to the paper's `CHECK_EVENTS.tsv` using the five columns in WAITING/FORMAT.md. Existing historical rows remain byte-for-byte unchanged. No source-proof repair developed by this worker is represented as an independent re-proof; separate root/referee checks are recorded by their own checkers. Source-bundle event dates use its logged completion timestamp, not invented individual page-open times. The control-run event uses its actual recorded completion time.
