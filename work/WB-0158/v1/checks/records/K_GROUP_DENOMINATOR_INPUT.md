# K-group inputs for paper 01's denominator theorem

Date: 6 December 2026, Europe/Berlin.
Checker: GPT-6 Astra Pro; inherited effort setting, not otherwise exposed. Worker: /root/rh_sources.

**Recovery status.** Reconstructed after the former /dev/shm working directory was deleted. This is a newly written, source-checked report, not a byte-identical recovery of the original note. Original input files were recovered separately. The original note's recommendation to stop the unconditional specialization at odd weight61 was superseded by an independently accepted premise match; that history is preserved below.

## 1. Result to incorporate

For the ordinary integral motivic complex of paper 01, let
\[
c_m=\left|H^2_{\mathrm{et}}(\operatorname{Spec}\mathbb Z,\mathbb Z(m))\right|,
\qquad m\ge3\text{ odd}.
\]
Then
\[
c_m=1\qquad\text{for every odd }3\le m\le101.
\]

The arithmetic attribution is **Mok–Zheng §2 together with Pintar, hexagon:2611.01064v1, Theorem 1**. The first source supplies the precise pointwise arithmetic statement assumed in the second. The deduction uses the integral mod-prime comparison in §3 below. It does not derive this arithmetic input merely from the assertion of RH.

This conclusion imports published mathematical results. No determinant certificate, Hecke matrix reconstruction, original Lean proof, or Gaussian-field Lean modification was rerun in this audit.

## 2. Exact finite-degree scopes and matching

| Primary source | Statement inspected | Exact range and dependency |
|---|---|---|
| Pintar, hexagon:2611.00829v3 | Main theorem, §1 | \(K_{4k}(\mathbb Z)=0\), \(1\le k\le26\), from the arithmetic construction behind corGK_of with corGK inputs |
| Mok–Zheng, hexagon:2611.00998v1 | Theorem 1, p.2 | Unconditional \(K_{4k}(\mathbb Z)=0\), \(1\le k\le30\) |
| Pintar, hexagon:2611.01064v1 | Theorem 1, p.1 | \(K_{4k}(\mathbb Z)=0\), \(1\le k\le50\), from OneCharU_s at the displayed fields, weights, coefficients and level |

### The premise is supplied

Mok–Zheng §2, source selmer.tex, begins with arbitrary even \(e\ge2\), prime \(\ell>2^{31}\), and \(2e<\ell-1\). It identifies OneCharU_s for the trivial character modulo2, coefficient ring \(\mathbb Z_\ell\), and \(E_d=\mathbb Q(\sqrt{-d})\), \(d=3,7\). The paragraph after Proposition2 identifies its proof term, explains how corGK supplies HypothesesH', and verifies the field conditions. It then identifies the same rational strict Selmer group and the pointwise target trace.

Pintar requires exactly those fields, level2, trivial character and coefficients, for even \(2\le e\le100\) and prime \(\ell\ge2^{31}\). A prime satisfying the latter inequality is strictly greater than \(2^{31}\), since \(2^{31}\) is composite. Moreover \(2e\le200<\ell-1\). Thus the displayed range satisfies all numerical restrictions of the supplied input.

Both sources use \((\mathbb Q_\ell/\mathbb Z_\ell)(-e)\), classes unramified at finite places and locally trivial at2 and \(\ell\), the same trace target \(1+\chi_\ell^e+\chi_\ell^{-e}\), and the same two admissible branches. The statement quantifies over each Galois element with a witness allowed to vary. Pintar's Proposition2 supplies the subsequent fixed-representation step. No interchange of those quantifiers is assumed by this comparison.

The result is \(K_{4k}(\mathbb Z)=0\) for \(1\le k\le50\). Setting \(e=m-1=2k\) gives the claimed odd-weight range through101.

**Historical correction.** This worker's first note cited Mok–Zheng Theorem1 to obtain odd weights through61 and retained the degree-200 input as an explicit qualification, because its pinned Lean interface could not be opened. Other workers subsequently checked the published §2 input and accepted the matching above. Recovery re-read selmer.tex and Pintar's current PDF and confirms that published-input match. The degree61 recommendation is historical, not the current conclusion.

### Certificate scope remains separate

Mok–Zheng's provenance reports an incomplete full rebuild of the modified Gaussian-field entry point used in the degrees108–120 computation. Its §2 odd-discriminant fields \(-3,-7\), used in the degree-200 composition, use the unmodified arithmetic input. Pintar's §6 separates checking recorded residues and pivot products from reconstructing matrices and recomputing determinants. The short verify.py performs the former. This worker performed neither operation.

The degree-104 source's internal manuscript version5 must not be confused with Hexagon v3. Recovery recomputed its supplied main.tex hash, together with the other two main files; all match the historical records.

## 3. Integral proof sufficient for finite-range vanishing

Let \(X=\operatorname{Spec}\mathbb Z\), let \(m\ge3\) be odd, and suppose \(K_{2m-2}(\mathbb Z)=0\). Put
\[
A=H^2_{\mathrm{et}}(X,\mathbb Z(m)).
\]
Use paper01's separately established finiteness and odd order of \(A\). Fix any odd prime \(\ell\), let \(U_\ell=\operatorname{Spec}\mathbb Z[1/\ell]\), and set \(B=H^2_{\mathrm{et}}(U_\ell,\mathbb Z(m))\).

Motivic localization and the low-degree Zariski-to-étale comparison give
\[
0\longrightarrow A\longrightarrow B\longrightarrow
H^1_{\mathrm{et}}(\mathbb F_\ell,\mathbb Z(m-1)).
\]
Here the preceding residue term is \(H^0(\mathbb F_\ell,\mathbb Z(m-1))=0\). The displayed residue group is \(\mathbb Z/(\ell^{m-1}-1)\), so the quotient \(B/A\) is finite of order prime to \(\ell\). Therefore
\[
A/\ell A\simeq B/\ell B.
\]

The coefficient triangle and the étale coefficient comparison give an injection
\[
B/\ell B\hookrightarrow
H^2_{\mathrm{et}}(U_\ell,\mathbb Z/\ell(m))
\simeq H^2_{\mathrm{et}}(U_\ell,\mu_\ell^{\otimes m}).
\]
Weibel, VI, Corollary8.3, applied with \(i=m-1>0\), identifies the last group with \(K_{2m-2}(\mathbb Z)/\ell\). Thus \(A/\ell A=0\). Every prime dividing the order of a finite abelian group gives nonzero reduction modulo that prime. Applying this to every odd \(\ell\) and using the oddness of \(A\) proves \(A=0\), hence \(c_m=1\).

This is an integral implication. Rational K-theory alone would not prove it.

Exact comparison locators:

- Geisser (2004), Theorem1.2(1),(2),(4), pp.774–775; Theorem3.2 and Corollary3.3(a), pp.779–780. The Bloch–Kato premise in the 2004 formulation is supplied by the norm-residue theorem; it is not left as an assumption of this corollary.
- Weibel (2013), VI, Corollary8.3, chapter p.48.
- Paper01's independently checked finiteness/oddness argument, using ordinary motivic cohomology. Flach–Morin §5.8.3 distinguishes that ordinary theory from the Weil–étale complexes.

The same argument could use Mok–Zheng Theorem1 alone to give odd \(m\le61\); the §2/Pintar composition supplies the stronger accepted range.

## 4. Full order comparison

The stronger equality
\[
c_m=|K_{2m-2}(\mathbb Z)|
\]
also follows prime by prime. Localization identifies \(A\{\ell\}\simeq B\{\ell\}\). For every \(r\ge1\),
\[
0\longrightarrow B/\ell^rB
\longrightarrow H^2_{\mathrm{et}}(U_\ell,\mu_{\ell^r}^{\otimes m})
\longrightarrow H^3_{\mathrm{et}}(U_\ell,\mathbb Z(m))[\ell^r]
\longrightarrow0.
\]
The last group vanishes. Flach–Morin §5.8.3 gives only real-place 2-torsion in \(H^3(X,\mathbb Z(m))\), and localization, with \(H^2(\mathbb F_\ell,\mathbb Z(m-1))=0\), makes \(H^3(U_\ell,\mathbb Z(m))\) its quotient. Finite-coefficient \(H^1\) groups are finite, so the possible inverse-limit \(\varprojlim^1\) term vanishes by Mittag–Leffler. Thus the inverse limit identifies \(B\{\ell\}\) with continuous \(H^2_{\mathrm{et}}(U_\ell,\mathbb Z_\ell(m))\).

Weibel VI, Theorem8.2, chapter p.47, identifies this group with the \(\ell\)-primary part of \(K_{2m-2}(\mathbb Z)\). Corollary9.8, p.55, gives zero 2-primary part when \(2m-2\) is a positive multiple of4, matching the oddness of \(A\). This proves the order equality. The shorter proof in §3 is enough for the finite-range specialization and avoids adding an inverse-limit argument to the article if unnecessary.

## 5. Denominator specializations

For every odd \(3\le m\le101\), the general formulas checked in paper01 become
\[
\rho_m(L_m)=(m-1)!\,\zeta(m)\mathbb Z,
\qquad
d(x_m)=\frac{(m-1)!}{\gcd((m-1)!,\,2^{m-1}-1)},
\qquad d(y_m)=2^{m-1}d(x_m).
\]
For conductor \(N\ge2\), the trace formula becomes
\[
d(T)=
\frac{N^{m-1}(m-1)!}
{\gcd\!\left(N^{m-1}(m-1)!,
\left|\prod_{p\mid N}(1-p^{m-1})\right|\right)}.
\]
These concern the integral class lattice. They do not prove that the original faulty graph supports attain a class denominator or give an admissible representative.

## 6. K17/KTOWER inputs

Recovery re-read the exact relevant rows of the supplied STATEMENTS.tsv:

- E:K17:theorem-088d786b, VK-PT/VK-LOCAL: canonical odd-primary duality with the strict Selmer group.
- E:K17:VK-EXP7: an unevaluated absolute constant in the seventh-power bound.
- E:KTOWER:KT-QUARTIC-QUARTER: under its carried-source convention,
  \(\log|K_{2e}(\mathbb Z)|<e^4/4\) for even \(e\ge2\), with the sharper coefficient \(239/960\) for even \(e\ge4\).
- E:KTOWER:K17-S17-JOINT: nonzero strict Selmer length forces one globally matching residual representation under nine named archive inputs.

The full comparison in §4 transfers the quartic bounds to \(\log c_m\) with \(e=m-1\). This worker read the catalogue statements and check histories, not the complete proof of the quartic refinement. Earlier archive checks must not be logged as new checks by this audit. The finite specialization through101 uses the external published composition above and does not require the quartic result.

## 7. Sources and recovery provenance

- Mok, C. P., & Zheng, H. (2026). Vanishing of \(K_{4m}(\mathbb Z)\) through degree120. Hexagon2611.00998v1. [PDF](https://hexagonmath.org/pdf/2611.00998v1). Theorem1 p.2; §2 pp.2–3; source selmer.tex and its attached provenance note.
- Pintar, L. (2026). Two-field Hecke tests for vanishing of \(K_{4k}(\mathbb Z)\) through degree200. Hexagon2611.01064v1. [PDF](https://hexagonmath.org/pdf/2611.01064v1). Theorem1 p.1; §1.1 p.2; Proposition2 §2; certificate discussion §6.
- Pintar, L. (2026). Vanishing of \(K_{4k}(\mathbb Z)\) through degree104 from Alpöge's Step17. [Hexagon2611.00829v3](https://hexagonmath.org/2611.00829v3).
- Geisser, T. (2004). Motivic cohomology over Dedekind rings. Mathematische Zeitschrift, 248, 773–794. [Author-hosted published PDF](https://www2.rikkyo.ac.jp/web/geisser/Dedekind.pdf).
- Flach, M., & Morin, B. (2018). Weil-étale cohomology and zeta-values of proper regular arithmetic schemes. Documenta Mathematica, 23, 1425–1560. [Published article](https://ems.press/journals/dm/articles/8965580), §5.8.3.
- Weibel, C. A. (2013). The K-book: An introduction to algebraic K-theory. [Chapter VI](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf), Theorem8.2, Corollaries8.3 and9.8.

The corrected Jordan–Klagsbrun–Poonen–Skinner–Zaytman [arXiv v3](https://arxiv.org/html/1703.00108v3), Theorems2.1 and5.1, was also inspected before the loss. It provides the mod-prime comparison and cyclotomic formulation; v3 corrects Lemma2.3 relative to the 2020 journal version. The present proof uses Weibel directly.

After recovery, the original three K-paper main.tex hashes were recomputed and match the pre-loss records:

| Source | Bytes | SHA-256 |
|---|---:|---|
| 2611.00829/main.tex | 29840 | da58fa02f92402f05d79e7af17dcab23422afb49fa21c529ab1252ca5e913fff |
| 2611.00998/main.tex | 5383 | c33ac109acb46dab8faa9e729dd8faf729ce4c5d1132dfdb4eb161a869e3637a |
| 2611.01064/main.tex | 38325 | 919d4587f9d7403961113a3f599d335035875842e78e0660f0ea19c5aecdf577 |

These identify main.tex, not the complete packages or remotely served PDFs. Current PDFs of the degree120 and degree200 papers and Weibel's chapter were reopened; Geisser's theorem/localization and Flach–Morin's ordinary-cohomology statements were reopened in the primary published PDFs. The current degree200 input match agrees with the restored texts.

No source file or downloaded PDF is copied into these deliverables. All mathematical deductions here are distinct from the external formal and computational verifications cited by the papers.

## Recovered comparison PDFs

The three primary-host downloads below completed during recovery and exactly match their pre-loss byte records. They are stored outside deliverables, under /tmp/audit_geometry_inputs/rh_recovered_sources/.

| File | Bytes | SHA-256 |
|---|---:|---|
| Geisser_2004.pdf | 226872 | 88b92df6124b0e3a2be09ac24250c2b811572628d17a6282e787e0883160091f |
| Flach_Morin_2018.pdf | 970098 | 6bec18d3f87c7c1270df4ddfb11f3009e665b193b8cff169ecb1d0a1f5d07f5a |
| Weibel_Kbook_VI_2013.pdf | 673944 | efca16d77ed598735aa4e819be48d10d35bec0cf1b4138548f94f67922d40cd1 |
