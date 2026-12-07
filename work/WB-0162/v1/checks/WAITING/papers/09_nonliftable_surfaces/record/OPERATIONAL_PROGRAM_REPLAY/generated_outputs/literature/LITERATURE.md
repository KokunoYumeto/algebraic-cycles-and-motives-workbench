# Global literature register — papers 01, 07 and 08, and relevant RH background

**Audit date:** 6 December 2026 (Europe/Berlin; supplied task date). **Compiler:** GPT-6 Astra Pro, `/root/cyclotomic_citations`. Inherited effort setting; exact value not exposed. The initial register covers paper01 and the relevant RH background. Paper07 was added on7December2026 after fresh primary-source checks. Paper08 was added on7December2026 after the source and scope checks recorded below. Papers02–06 and09 have not been started by this worker. This register does not recursively import every reference in the supplied archive.

The companion `LITERATURE.tsv` has one row per citable work/artifact; its artifacts column is compact JSON with exact local byte records. The BibTeX file preserves the paper01 `ky-*` keys and the paper07 source keys; paper08 uses the alb-* keys. No source text, PDF, or downloaded repository is reproduced in these deliverables.

## Recovery disclosure

This register is reconstructed from retained audit notes and tool-call text after the temporary working directory was deleted. All fifteen paper01 primary PDFs are now available and freshly checked at the recorded locators; fourteen match their historical hashes, and HHO is a new download. Fresh recovery work occurred on 6 December UTC / 7 December Europe/Berlin; the checked_on field retains the original task-date audit, with fresh timestamps in source provenance. It is not a recovered copy of a previously saved register: the original write attempt never executed. Mathematical checks predating the outage remain explicitly historical; fresh source downloads and locator rechecks are recorded separately. Missing objects have null current hashes. Historical hashes do not establish that missing bytes have been recovered. See `recovery/CITATIONS_RECOVERY.md`.

## Verification labels

- **VERIFIED_DIRECT_STATEMENT:** the compiler opened the cited primary text at the locator. This does not claim that every proof in the entire work was audited. The corrections suffix identifies defects discussed in the citation audit.
- **VERIFIED_INHERITED_STATEMENT:** the named checker in each TSV row inspected the cited statement or formal interface. Most inherited checks are by `/root/rh_sources` and are recorded in the RH or K-group audit note; the later Mok–Zheng/Pintar premise match was checked by the root and two independent workers. The compiler read the records and checked available local metadata/hashes, without claiming a second personal proof reading.
- **VERIFIED_MIXED_DIRECT_AND_INHERITED_STATEMENTS:** the row names the directly inspected locators and separates them from inherited checks.
- **VERIFIED_DIRECT_METADATA_ONLY:** bibliographic metadata or a correction notice was personally checked; full proof/interface remains unchecked.
- **UNVERIFIED_LOCATOR_ONLY**, **UNVERIFIED_CERTIFICATE_LOCATOR**, **UNVERIFIED_EXTERNAL_THEOREM_INTERFACE:** the named check has not been completed.
- **RECORDED_STATEMENT_ONLY:** a supplied catalogue records the assertion and earlier check history; this does not become a new proof check.

No Lean build, Comparator run, original Step 17 proof replay, external Hecke-matrix reconstruction, or determinant-certificate replay is claimed by this consolidation. Repository reports of machine verification are distinguished from work performed here.

## Current finite-range decision

The final accepted range is c_m=1 for odd 3≤m≤101. The initial degree 120-only reading supported m≤61 and left m≤101 provisional. The root, fresh referee, and independent worker then read Mok–Zheng § 2 pp. 2–3 and Pintar Theorem 1 and matched the exact inputs: level 2, trivial character, coefficients Z_ell, fields Q(sqrt(-3)) and Q(sqrt(-7)), even e≥2, prime ell>2^31, and 2e<ell−1. For Pintar's even e≤100 and prime ell≥2^31, the conditions hold because 2^31 is composite and 2e≤200<ell−1. Thus the combination gives K_(4k)(Z)=0 for 1≤k≤50 and the existing integral bridge gives the stated range. Cite both sources; do not attribute an unconditional theorem to Pintar alone. This is acceptance at the published theorem/input level, without replay of pinned Lean, kernels, or external determinant certificates.

### Vandiver-supported denominator cancellation

For any odd m ≥ 3, Vandiver at an odd prime ell implies ell ∤ c_m. Weibel VI Theorem 10.9 and its proof, chapter p. 65, give the all-weight assertion for irregular primes; Proposition 10.5, chapter p. 63, handles regular primes. Hart–Harvey–Ong §1 item (2), arXiv v1 p. 1, verifies Vandiver for every odd ell < 2^31. Thus gcd(D0,c_m)=1 whenever every odd prime divisor of D0 lies among verified Vandiver primes. This is a prime-support test for a denominator, not a proof that c_m=1 beyond the separately established odd range m≤101.

Write
\[
 A=N^{m-1}(m-1)!,\qquad D_0=\frac{A}{\gcd(A,|P|)}.
\]
The transfer formula in paper 01 then becomes
\[
 d(T)=\frac{A}{\gcd(A,c_m|P|)}
     =\frac{D_0}{\gcd(D_0,c_m)}.
\]
The second equality follows by dividing \(A\) and \(P\) by their gcd. Since \(c_m\) is odd, it suffices to check Vandiver at every odd prime dividing \(D_0\). The HHO range supplies a convenient sufficient condition: odd \(3\le m\le 2^{31}+1\), with every prime divisor of \(N\) below \(2^{31}\). Every odd prime dividing \((m-1)!\) is then strictly below \(2^{31}\), including the endpoint because \(2^{31}\) is composite.

For conductor \(2\), the numerator is \(2^{m-1}-1\), up to sign, and this gives
\[
 d(y_m)=\frac{2^{m-1}(m-1)!}
 {\gcd\!\left((m-1)!,\,2^{m-1}-1\right)}
 \quad\text{for odd }3\le m\le 2^{31}+1.
\]
The general prime-support criterion can also apply outside this convenient range.

This addition was checked directly on 6 December 2026 against the [arXiv primary PDF](https://arxiv.org/pdf/1605.02398v1), p. 1, §1 item (2), and [Weibel's primary chapter PDF](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf), Proposition 10.5 and Theorem 10.9, chapter pp. 63 and 65. The [AMS primary metadata](https://doi.org/10.1090/mcom/3211) was retrieved through indexed primary-source search; direct AMS article/PDF opening failed. No HHO computation was replayed. After recovery, the arXiv v1 PDF was freshly downloaded and its first page reread: 243602 bytes, SHA-256 `9cba5cdae4927fc7687db1c3f48fb5ae70b3198ca452d65663b87f88e929416f`. This new local hash supersedes the earlier web-only status.

The directly cited Kolderup–Röndigs–Østvær table supplies finite odd-order motivic cohomology. Flach–Morin supplies the integral covolume. Kerr–Li supplies the earlier weight-four degeneracy mechanism. These are inputs or prior work; source corrections and the claimed extensions are distinguished in the paper 01 citation audit.

## 1. Directly inspected paper 01 literature

| Key and work | Date/version | Exact locators | Verification and use |
|---|---|---|---|
| `ky-besh` — Beshenov, Alexey. [Zeta-values of one-dimensional arithmetic schemes at strictly negative integers](https://www.jstage.jst.go.jp/article/kyushujm/78/2/78_291/_pdf) | 2024; Published version with separately recorded comparison copy; Publication year; no unverified exact day inferred | Equations(3) p.292, (4) and Theorem1.2 p.293, (7) p.295, (13),(16) p.300; Remarks6.2–6.3 pp.302–303, Lemma6.4 and Definition6.5 p.303; Lemma7.1(2) p.304 and proof p.305. Missing superscript c in proof on p.305 visually confirmed. Physical PDF pages2–5,10,12–15. | **VERIFIED_DIRECT_STATEMENT_WITH_RECORDED_CORRECTIONS**. Integral regulator pairing and negative-weight special-value formula. Replace the defective Lemma 7.1(2) display with equations (3), (4), (13), and Theorem 1.2; the author-copy Lemma 6.4 X/Z typo is corrected in the journal version. **Decision:** USED_OR_RETAINED_SUPPLEMENTAL_INPUT. Fresh local-primary locator inspection after recovery; source bytes hashed and checked against the historical identity where available. This is a cited-statement audit, not a complete proof audit of the work. Relevant statements inspected, not every page or proof in the work. |
| `ky-fm` — Flach, Matthias and Morin, Baptiste. [Weil-étale cohomology and zeta-values of proper regular arithmetic schemes](https://ems.press/content/serial-article-files/26429?nt=1) | 2018; Published version; Publication year; no unverified exact day inferred | §5.8.3, printed pp.1503–1505 (physical79–81): ordinary groups H^{i,n}, exact regulator target and integral lattice, h_n and w_n, equation(88); Proposition5.35 p.1510 (physical86). | **VERIFIED_DIRECT_STATEMENT**. Ordinary motivic groups, finite H2, real-place torsion, exact integral regulator units, formula (88), unconditional abelian-field case. Do not substitute Weil–étale groups for the ordinary groups. **Decision:** USED_OR_RETAINED_SUPPLEMENTAL_INPUT. Fresh local-primary locator inspection after recovery; source bytes hashed and checked against the historical identity where available. This is a cited-statement audit, not a complete proof audit of the work. Relevant statements inspected, not every page or proof in the work. |
| `ky-geis` — Geisser, Thomas. [Motivic cohomology over Dedekind rings](https://www2.rikkyo.ac.jp/web/geisser/Dedekind.pdf) | 2004; Published version; Publication year; no unverified exact day inferred | Theorem1.2(1),(2),(4), printed p.774 (physical2): truncation, integral comparison, invertibility of finite coefficient; Theorem3.2 p.779 (physical7), Corollary3.3(a) p.780 (physical8): localization over Dedekind base. | **VERIFIED_DIRECT_STATEMENT**. Integral comparison and localization; norm-residue premise is discharged by Voevodsky. Finite-coefficient sheaf comparison requires invertibility on Z[1/ell]. **Decision:** USED_OR_RETAINED_SUPPLEMENTAL_INPUT. Fresh local-primary locator inspection after recovery; source bytes hashed and checked against the historical identity where available. This is a cited-statement audit, not a complete proof audit of the work. Relevant statements inspected, not every page or proof in the work. |
| `ky-kl` — Kerr, Matt and Li, Muxi. [Two applications of the integral regulator](https://msp.org/pjm/2020/306-2/pjm-v306-n2-p06-s.pdf) | 2020; Published version; Publication year; no unverified exact day inferred | §1; Example5.1; Proposition5.2 and (5-1), printed p.547 (physical10); printed p.548 (physical11), (5-4), following regulator sentence, (5-5), footnote10. Page548 inspected visually. | **VERIFIED_DIRECT_STATEMENT_WITH_RECORDED_CORRECTIONS**. Prior weight-four degeneracy and replacement. The footnote 10 substitution applies to the alternative W2 despite its wording about the first construction. After (5-4), the regulator must be 2 ell^2 Li_3(zeta_ell). No new complete admissibility proof of (5-5) is claimed. **Decision:** USED_OR_RETAINED_SUPPLEMENTAL_INPUT. Fresh local-primary locator inspection after recovery; source bytes hashed and checked against the historical identity where available. This is a cited-statement audit, not a complete proof audit of the work. Relevant statements inspected, not every page or proof in the work. |
| `ky-original` — Kerr, Matt and Yang, Yu. [An explicit basis for the rational higher Chow groups of abelian number fields](https://msp.org/akt/2018/3-2/akt-v3-n2-p01-s.pdf) | 2018; Published version with separately recorded comparison copy; Publication year; no unverified exact day inferred | Printed p.174 (proposed multiplier); §2D (2.6),(2.7), p.177 and Lemma2.8 p.178; Proposition2.13 p.180; Theorem3.3 and Remark3.4 p.182; Lemma3.7 and Theorem3.8 p.183; Corollaries3.9–3.10 p.184; both ordered W2 graphs p.186; §4D and Theorem4.2 pp.187–188; §4E pp.188–189; appendix pp.189–190; final article page191. Physical PDF pages3,6–7,9,11–13,15–20. Images inspected for pp.183,186–187,189–190. | **VERIFIED_DIRECT_STATEMENT_WITH_RECORDED_CORRECTIONS**. Target of correction: exact ordered uniform graphs, multiplier, and abstract normalization. Full character decomposition repairs Corollary 3.10; conductor-two and appendix values require correction, as detailed in the citation audit. The journal article ends at p. 191, not p. 192. **Decision:** CORRECTED_TARGET_SOURCE. Fresh local-primary locator inspection after recovery; source bytes hashed and checked against the historical identity where available. This is a cited-statement audit, not a complete proof audit of the work. Relevant statements inspected, not every page or proof in the work. |
| `ky-lev` — Levine, Marc. [Bloch's higher Chow groups revisited](https://www.numdam.org/article/AST_1994__226__235_0.pdf) | 1994; Published version; Publication year; no unverified exact day inferred | Theorem4.7, printed p.296 (physical63): ordinary integral cubical/simplicial comparison; Theorem4.11, printed p.306 (physical73): rational alternating comparison. Both theorem displays inspected visually after recovery. | **VERIFIED_DIRECT_STATEMENT**. Theorem 4.7 is integral ordinary cubical–simplicial comparison; Theorem 4.11 is rational alternating comparison. Displayed map visually inspected because extracted text is corrupt. **Decision:** USED_OR_RETAINED_SUPPLEMENTAL_INPUT. Fresh local-primary locator inspection after recovery; source bytes hashed and checked against the historical identity where available. This is a cited-statement audit, not a complete proof audit of the work. Relevant statements inspected, not every page or proof in the work. |
| `ky-li` — Li, Muxi. [Integral regulators for higher Chow complexes](https://www.imath.kiev.ua/~sigma/2018/118/sigma18-118.pdf) | 2018; Published version; Publication year; no unverified exact day inferred | §7, Theorem7.2, p.11; §8 pp.11–12, Proposition8.1 p.12: integral regulator and stated low-weight applications. | **VERIFIED_DIRECT_STATEMENT**. Integral regulator construction and precise low-weight examples; this does not construct normalized closed cyclotomic graphs in every higher weight. Article 118, 12 pages. **Decision:** USED_OR_RETAINED_SUPPLEMENTAL_INPUT. Fresh local-primary locator inspection after recovery; source bytes hashed and checked against the historical identity where available. This is a cited-statement audit, not a complete proof audit of the work. Relevant statements inspected, not every page or proof in the work. |
| `ky-rw` — Rognes, John and Weibel, Charles. [Two-primary algebraic K-theory of rings of integers in number fields](https://sites.math.rutgers.edu/~weibel/archive/papers-dir/RognesWeibel.pdf) | 2000; Published version; Publication year; no unverified exact day inferred | Proposition6.13 and its proof, printed p.35 (physical35): parity of two-primary rank; retained supplemental input. | **VERIFIED_DIRECT_STATEMENT**. Proof of Proposition 6.13 supplies mod-two dimension in supplemental parity check. Appendix by Manfred Kolster. Main revised lemma now cites Kolderup–Röndigs–Østvær. **Decision:** USED_OR_RETAINED_SUPPLEMENTAL_INPUT. Fresh local-primary locator inspection after recovery; source bytes hashed and checked against the historical identity where available. This is a cited-statement audit, not a complete proof audit of the work. Relevant statements inspected, not every page or proof in the work. |
| `ky-saku` — Sakugawa, Kenji. [Generalized Beilinson elements and generalized Soulé characters](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B08F41641AF6FEE54CED590D02D5288B/S0008414X20000073a.pdf/generalized-beilinson-elements-and-generalized-soule-characters.pdf) | 2021; Published version; Publication year; no unverified exact day inferred | Theorem1.1 and Main Theorem, printed pp.543–544 (physical2–3): factorial and modified generalized Soule character; precise étale-regulator scope. | **VERIFIED_DIRECT_STATEMENT**. Earlier factorial comparison with modified Soulé character and its attribution. This étale-regulator comparison is not the ordinary real integral-covolume computation. **Decision:** USED_OR_RETAINED_SUPPLEMENTAL_INPUT. Fresh local-primary locator inspection after recovery; source bytes hashed and checked against the historical identity where available. This is a cited-statement audit, not a complete proof audit of the work. Relevant statements inspected, not every page or proof in the work. |
| `ky-voev` — Voevodsky, Vladimir. [On motivic cohomology with Z/l-coefficients](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Voe-mot.pdf) | 2011; Published version; Publication year; no unverified exact day inferred | Theorems6.16–6.18, printed pp.436–437 (physical36–37): norm residue over fields of characteristic different from ell; finite/integral comparison degree bounds. | **VERIFIED_DIRECT_STATEMENT**. Norm-residue and comparison ranges; combine field theorems with Geisser's Dedekind-base result. **Decision:** USED_OR_RETAINED_SUPPLEMENTAL_INPUT. Fresh local-primary locator inspection after recovery; source bytes hashed and checked against the historical identity where available. This is a cited-statement audit, not a complete proof audit of the work. Relevant statements inspected, not every page or proof in the work. |
| `ky-kro` — Kolderup, Håkon and Röndigs, Oliver and Østvær, Paul Arne. [Hermitian K-theory and Milnor–Witt motivic cohomology over Z](https://arxiv.org/pdf/2509.16404v1) | 2025; arXiv2509.16404v1; Publication year; no unverified exact day inferred | arXiv2509.16404v1, Theorem10.1 p.39 and explanation p.40: ordinary motivic H1 and H2, finite odd-order notation (0?). | **VERIFIED_DIRECT_STATEMENT**. Theorem 10.1 pp. 39–40 gives odd-weight H1=Z plus Z/2 and finite odd-order H2. (0?) means conjecturally trivial, not proved zero. Only low degrees transferred by Geisser are used. **Decision:** USED_OR_RETAINED_SUPPLEMENTAL_INPUT. Fresh local-primary locator inspection after recovery; source bytes hashed and checked against the historical identity where available. This is a cited-statement audit, not a complete proof audit of the work. Relevant statements inspected, not every page or proof in the work. |

## 2. Finite-range denominator inputs

| Key and work | Date/version | Exact locators | Verification and use |
|---|---|---|---|
| `ky-weibel` — Weibel, Charles A.. [The K-book: An Introduction to Algebraic K-Theory](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.VI.pdf) | 2013; ; Publication/version date from cited evidence record | Chapter VI, Theorem 8.2; Corollary 8.3, chapter p. 48; Corollary 9.8; Proposition 10.5, chapter p. 63; Theorem 10.9 and proof, chapter p. 65 | **VERIFIED_MIXED_DIRECT_AND_INHERITED_STATEMENTS**. The mod-prime K/étale comparison supports the integral bridge. Proposition 10.5 covers odd regular primes; Theorem 10.9 shows that Vandiver at an irregular prime ell eliminates ell-torsion in every K_(4k)(Z), with no small-weight bound. **Decision:** USED_MOD_PRIME_COMPARISON. Comparison reading VI8.2/8.3/9.8 is inherited from /root/rh_sources and root, both freshly reverified after recovery. Compiler directly reread VI10.5, VI10.9 and its proof in the local primary PDF; no full chapter audit. Theorem10.9 starts with an irregular-prime hypothesis, so VI10.5 is retained for regular primes. |
| `ky-jkpsz` — Jordan, Bruce W. and Klagsbrun, Zev and Poonen, Bjorn and Skinner, Christopher and Zaytman, Yevgeny. [Statistics of K-groups modulo p for the ring of integers of a varying quadratic number field](https://arxiv.org/abs/1703.00108v3) | 2025-08-22; arXiv:1703.00108v3; journal version 2020; Publication/version date from cited evidence record | Theorems 2.1, 5.1; arXiv v3 correction notice | **VERIFIED_INHERITED_STATEMENT**. Alternative mod-prime comparison and cyclotomic class-group formulation. Corrected v3 repairs proof of Lemma 2.3; results unchanged. **Decision:** SUPPORTING_COMPARISON. Mathematical checking is inherited. The compiler directly opened arXiv metadata only. Published in Tunisian Journal of Mathematics 2 (2020), pp. 287–307; the correction in v3 must be retained. |
| `ky-mokzheng` — Mok, Chung Pang and Zheng, Huimin. [Vanishing of K_4m(Z) through degree 120](https://hexagonmath.org/2611.00998v1) | 2026-11-24; hexagon:2611.00998v1; Hexagon date 24 November; supplied manuscript title date 23 November | Theorem 1 p. 2; § 2 pp. 2–3 pointwise Selmer input; provenance statement | **VERIFIED_MIXED_DIRECT_AND_INHERITED_STATEMENTS**. Theorem 1 gives degree 120 vanishing. Its § 2 general pointwise input matches Pintar's degree 200 premise, yielding the joint odd-weight range 3≤m≤101 through the existing integral bridge. **Decision:** USED_DEGREE120_AND_GENERAL_POINTWISE_INPUT. Exact §2 conditions directly rechecked in restored selmer.tex: even e≥2, prime ell>2^31, 2e<ell−1, level2, trivial character, Z_ell, E=Q(sqrt(-3)),Q(sqrt(-7)); every admissible trace difference being an ell-adic unit at a Galois element forces the strict group zero. Published-primary premise matching is inherited from root/referee/independent worker; no numerical max/min valuation formula is inferred. No Lean entry point/Gaussian extension or external certificates rebuilt. |
| `ky-pintar200` — Pintar, Leo. [Two-field Hecke tests for vanishing of K_4k(Z) through degree 200](https://hexagonmath.org/2611.01064v1) | 2026-11-29; hexagon:2611.01064v1; Landing-page date 29 November; PDF/manuscript title date 25 November | Theorem1 p.1 and §1.1 exact unit implication, together with Mok–Zheng §2 pp.2–3; fields, level, character, coefficients and prime/weight conditions matched | **VERIFIED_MIXED_DIRECT_AND_INHERITED_STATEMENTS**. Pintar Theorem 1 gives K_(4k)(Z)=0 for 1≤k≤50 under its stated OneCharU_s premise. Root, fresh referee, and independent worker matched that premise to Mok–Zheng § 2; jointly the published inputs give c_m=1 for odd 3≤m≤101. **Decision:** ADOPTED_RANGE101_FROM_MATCHED_PUBLISHED_INPUTS. Joint published-theorem/input conclusion, not attribution to Pintar alone. Mok–Zheng allows even e≥2, prime ell>2^31, 2e<ell−1 at level 2, trivial character, Z_ell, fields Q(sqrt(-3)), Q(sqrt(-7)); for Pintar's e≤100 and prime ell≥2^31 these hold since 2^31 is composite and 2e≤200<ell−1. No pinned Lean/kernel or external determinant replay. Compiler freshly checked the unit implication and its contrapositive in the restored source; whole-proof audit and current-primary theorem matching remain inherited. |
| `ky-hho` — Hart, William and Harvey, David and Ong, Wilson. [Irregular primes to two billion](https://doi.org/10.1090/mcom/3211) | 2017-03-03; Journal publication 2017; first-page source checked in arXiv:1605.02398v1; AMS electronic-publication date; arXiv v1 submitted 9 May 2016 | §1, introduction and item (2), arXiv v1 p. 1; AMS journal metadata and indexed first-page text | **VERIFIED_DIRECT_STATEMENT**. The source reports verification of Kummer–Vandiver for every odd prime ell < 2^31. Together with Weibel VI Proposition 10.5, Theorem 10.9 and the integral bridge, these primes do not divide c_m for any odd m ≥ 3. **Decision:** USED_VERIFIED_PRIME_SUPPORT_CRITERION. Primary arXiv v1 first page was read directly before and after recovery; the freshly downloaded PDF is hashed in the artifact record. AMS primary metadata and indexed first-page text were checked; direct AMS article/PDF opens failed. The reported 8.6 million core-hour computation was not replayed. |

## 3. Considered ranges, source premises, and certificate locators

| Key and work | Date/version | Exact locators | Verification and use |
|---|---|---|---|
| `pintar-104-2026` — Pintar, Leo. [Vanishing of K_4k(Z) through degree 104 from Alpöge's Step 17](https://hexagonmath.org/2611.00829v3) | 2026-11-23; hexagon:2611.00829v3; manuscript version 5; Manuscript title date; exact Hexagon revision timestamp unestablished | Main theorem; corGK_of arithmetic premise; provenance | **VERIFIED_INHERITED_STATEMENT**. Range 1≤k≤26 carries arithmetic construction at commit 7cbf7a0 with inputs supplied by corGK. **Decision:** CONSIDERED_SUPERSEDED_RANGE. Hexagon v3 differs from internal version 5. Certificates not rerun. Mathematical/current-page check inherited; compiler checked supplied title/date. |
| `alpoge-step17-pinned` — {Alpöge development, pinned archive}. [Pointwise Step 17 arithmetic input: OneCharU_s and corGK_of](https://github.com/CocoSgt/riemann-hypothesis-lean/blob/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Development/AutomorphicArithmetic/AutomorphicVarieties/ModularityArgument/ThresholdArguments/DenseThresholdCases/NumberU3US.lean) | 2026; commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4; Publication/version date from cited evidence record | OneCharU_s lines 49–59; CorGKOf.lean lines 10–27, source-linked locators | **UNVERIFIED_LOCATOR_ONLY**. Exact pinned locator of arithmetic premise of degree 200 result. **Decision:** RECORDED_PINNED_IMPLEMENTATION_NOT_REPLAYED. Pinned source did not open in inherited check and its kernel/dependency closure was not replayed. The adopted degree 200 consequence instead uses the checked match of Mok–Zheng § 2's published arithmetic input to Pintar Theorem 1; it is not inferred solely from RH. |
| `mokzheng-certificates-2026` — {HermannWeyl2026}. [Pointwise Hecke certificates: degree 108–120 archive](https://gitlab.com/HermannWeyl2026/pointwise-hecke-certificates/-/tree/fabdbee9a6126411f35de7d9e881c38579be3c40) | 2026; commit fabdbee9a6126411f35de7d9e881c38579be3c40; Publication/version date from cited evidence record | evidence/k108-k120/certificates; UPDATES.md | **UNVERIFIED_CERTIFICATE_LOCATOR**. Certificate provenance linked by degree 120 and degree 200 papers. **Decision:** RECORDED_CERTIFICATE_LOCATOR. No replay, matrix reconstruction or determinant verification. Account name is recorded, not resolved as personal authorship. |
| `pintar-certificates-104` — Pintar, Leo. [Hecke K-theory degree 104 code and certificates](https://github.com/leopintar05/hecke-k-theory-104/releases/tag/v5) | 2026; release v5; Publication/version date from cited evidence record | Adjoint verifier; reproduction instructions; source certificate archive | **UNVERIFIED_CERTIFICATE_LOCATOR**. Code/certificate archive cited by degree 104 and degree 200 manuscripts. **Decision:** RECORDED_CERTIFICATE_LOCATOR. Earlier source-reported checks were not repeated. Recorded residues are not reconstructed matrices. |
| `pintar-interpolation-supplement` — Pintar, Leo. [Conditional K-theory through degree 72 and the obstruction through 100](https://github.com/leopintar05/hecke-k-theory-104/releases/tag/v1.0) | 2026; release v1.0; Publication/version date from cited evidence record | §§ 10–11; pointwise-cover.md, cited by degree 200 source | **UNVERIFIED_LOCATOR_ONLY**. Earlier interpolation supplement named by Pintar 200. **Decision:** RECORDED_ADJACENT_SOURCE. Not independently opened or checked; not a validated dependency. |
| `k17-catalogue` — {User-supplied research catalogue}. K17: recorded K-group and strict Selmer statements [catalogue entry] | 2026; Supplied catalogue, state 1 December 2026; Publication/version date from cited evidence record | E:K17:theorem-088d786b (VK-PT/VK-LOCAL); VK-EXP7; low-degree entries | **RECORDED_STATEMENT_ONLY**. Catalogue records odd-primary duality, absolute unevaluated C7 bound, and low-degree vanishing. **Decision:** CATALOGUE_CONTEXT_ONLY. Earlier check histories are not new proof verification. Full quantitative-bound proof not read. Descriptive catalogue title is not asserted publication title. |
| `ktower-checkpoint-11` — {Grothendieck–Montpellier workbench}. [KTOWER checkpoint 11: K-group bounds and joint representation statements](https://github.com/KokunoYumeto/grothendieck-montpellier-archive/blob/edb183a9af46cb9568e0d3caf2248e98b491e6fb/raw/research_returns/KTOWER_checkpoint_11_20261122T0001Z_unzipped/KTOWER.tex) | 2026-11-22; commit edb183a9af46cb9568e0d3caf2248e98b491e6fb; checkpoint 11; Date encoded in pinned archive checkpoint path | E:KTOWER:KT-QUARTIC-QUARTER; E:KTOWER:K17-S17-JOINT | **RECORDED_STATEMENT_ONLY**. Catalogue records quartic bounds/joint representation theorem under arithmetic-source inputs; Pintar cites latter as alternative route. **Decision:** NOT_IMPORTED_WITHOUT_SOURCE_PROOF. Full quartic-bound proof not inspected; pinned public source did not open. No stronger bound on c_m imported from catalogue. |

## 4. RH background and formalization scope

| Key and work | Date/version | Exact locators | Verification and use |
|---|---|---|---|
| `alpoge-remark-2026` — Alpöge, Levent. [Remark [announcement of RH and Dirichlet GRH, with Claude]](https://alpo.ge/remark.pdf) | 2026-11-20; ; Supplied READ_FIRST announcement date; not PDF timestamp | p. 1 announcement; p. 4 Step 17/footnote 6 context | **VERIFIED_INHERITED_STATEMENT**. Announces RH and all-moduli Dirichlet GRH; complete proof is not in the four-page announcement. **Decision:** BACKGROUND_ANNOUNCEMENT. Source reports formalization without additional assumptions. This audit does not verify the full proof from the announcement. |
| `sernau-grh-lean-2026` — {Sernau, colleagues at Anthropic, and Claude}. [GRH for Dirichlet L-functions: readable Lean edition](https://github.com/lsernau/grh-lean) | 2026-11-25; Reported origin 72fead102f663d5c7a407964a13dc0cf9d977207; Lean 4.35.0; Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679; Reported community-main migration date | Root README; grh/README.md, sections Theorems, Build, and Checks | **VERIFIED_INHERITED_STATEMENT**. Five conclusions cover RH and every Dirichlet character modulo every positive modulus. Source reports three standard axioms and independent kernel checks. **Decision:** BACKGROUND_FORMAL_STATUS_REPORTED. No build, Comparator or closure replay performed. Source reports no mathematician read complete proof. Supplied README hashes do not pin current main. |
| `leancommunity-rh-2026` — {Lean community}. [Riemann-hypothesis project: public theorem interfaces](https://github.com/leanprover-community/riemann-hypothesis) | 2026; Serving main on audit date; origin commit reported, no current commit pinned; Publication/version date from cited evidence record | src/Statements.lean; src/Main.lean; README theorem/version tables | **VERIFIED_INHERITED_STATEMENT**. Definitions/declarations cover all positive moduli; principal pole excluded exactly. Five public conclusions inspected. **Decision:** BACKGROUND_INTERFACE_CHECK. Inherited interface reading, not proof replay. Separate abelian Dedekind certificate not among five inspected conclusions. Mutable main not newly pinned. |
| `abelian-erh-formal` — {senamakel repository}. [Abelian ERH formalization: conditional library and unconditional wrapper](https://github.com/senamakel/abelian-erh) | 2026; Restored archive source; README reports community dependency pin507a75d91d; no fresh git revision comparison; Publication/version date from cited evidence record | README.md and Unconditional/AbelianERHUnconditional.lean; declaration AbelianERH.Unconditional.abelianERH and analytic-continuation existence | **VERIFIED_INHERITED_STATEMENT**. The restored unconditional wrapper composes abelianERH_of_GRH with the community Dirichlet theorem and Kronecker–Weber theorem, and supplies a genuine analytic continuation of Dedekind zeta. The README reports the standard three Lean axioms for its unconditional conclusions. **Decision:** BACKGROUND_UNCONDITIONAL_INTERFACE_INSPECTED. The earlier locator-only status is superseded by fresh restored-source interface inspection. Conditional main library and unconditional wrapper are distinguished. The compiler did not independently read the declaration or replay a kernel; the checker read but did not compile or replay it. README-reported axioms are not a fresh audit execution. |
| `axiom-erh-paper-2026` — {Axiom Math}. [The extended Riemann hypothesis for Dedekind zeta functions of totally real fields](https://hexagonmath.org/2611.01389v1) | 2026-11-29; hexagon:2611.01389v1; 73-page paper; Publication/version date from cited evidence record | Theorems 1.1, 1.3, 1.4; Corollary 1.2; equation (1.4), Remark 1.5; Proposition 6.1; Appendix A, pp. 69–71 | **VERIFIED_INHERITED_STATEMENT**. Totally real/CM Dedekind and norm-composed Dirichlet cases; uniform-real-sign ray-class scope; exact pole-removal convention. **Decision:** BACKGROUND_SCOPE_ONLY. Inherited source reading, not full proof audit. Three literature inputs retained. Not unrestricted Hecke/Artin GRH. Pole-removed is not gamma-completed. |
| `axiom-erh-formal-2026` — {Axiom Math}. [ERH for totally real fields: formalization and literature axioms](https://github.com/AxiomMath/erh-totally-real) | 2026; Serving repository; current commit not pinned; Publication/version date from cited evidence record | README theorem/axiom tables; external.lean | **VERIFIED_INHERITED_STATEMENT**. Seven public theorems; standard axioms plus averaged Colmez and two Brumer–Stark inputs. **Decision:** BACKGROUND_FORMAL_STATUS_WITH_INPUTS. No compile/kernel replay. Original literature statements were not independently matched line by line to formal axioms. |
| `liu-grh-real-cm-2026` — Liu, Baiying. [On the Generalized Riemann Hypothesis for Totally Real and CM Fields](https://hexagonmath.org/2611.01371v3) | 2026-12-01; hexagon:2611.01371v3; 188-page PDF; Publication/version date from cited evidence record | Theorems 1.1–1.3; PDF pp. 4–6 | **VERIFIED_INHERITED_STATEMENT**. Totally real/CM Dedekind and specified Artin/Hecke/Weil families under splitting-field, sign, norm-pullback and determinant conditions. **Decision:** BACKGROUND_SCOPE_ONLY. Not unrestricted Hecke/Artin GRH. Inherited statements/scope reading only; no full proof audit or Lean verification claim found. PDF title retained despite differing landing title. |
| `cureton-thorner-2026` — Cureton, Dean and Thorner, Jesse. [A quasi-Riemann hypothesis for Dedekind zeta functions](https://hexagonmath.org/2610.00200v2) | 2026-10-12; hexagon:2610.00200v2; 36-page PDF reported; Publication/version date from cited evidence record | Theorem 1.1; Cor 1.2; metadata and repository interface | **VERIFIED_INHERITED_STATEMENT**. All-number-field Dedekind and finite-order Hecke zero-free half-plane Re(s)>31/32 with principal pole exclusion. **Decision:** BACKGROUND_SCOPE_BOUND. Inherited landing/interface check. PDF recognized but subsequent opening unreliable; no full PDF reading. This is not arbitrary-field critical-line RH. |
| `axiom-dedekind-zero-free-2026` — {Axiom Math}. [DedekindZetaZeroFree: formal theorem interfaces](https://github.com/AxiomMath/DedekindZetaZeroFree) | 2026; Serving repository; current commit not pinned; Publication/version date from cited evidence record | README; complete two Challenge/DedekindZetaChallenge.lean interfaces | **VERIFIED_INHERITED_STATEMENT**. Continuation matches Dirichlet series in Re(s)>1 and is nonzero in Re(s)>31/32; nonprincipal Hecke continuation entire. Source reports standard axioms only. **Decision:** BACKGROUND_INTERFACE_CHECK. Challenge placeholders are intentional, not solution proof. README identifies solution separately. No solution build/replay. |

## 5. Named external literature inputs

| Key and work | Date/version | Exact locators | Verification and use |
|---|---|---|---|
| `yuan-zhang-colmez-2018` — Yuan, Xinyi and Zhang, Shou-Wu. [On the averaged Colmez conjecture](https://doi.org/10.4007/annals.2018.187.2.4) | 2018; ; Publication/version date from cited evidence record | Theorem 1.1 named by AxiomMath; see 2023 erratum | **UNVERIFIED_EXTERNAL_THEOREM_INTERFACE**. Named averaged-Colmez input of totally-real/CM formalization. **Decision:** EXTERNAL_INPUT_NOT_REAUDITED. Metadata from Axiom bibliography. Original theorem and formal interface not independently matched; do not mark fidelity check complete. |
| `yuan-zhang-colmez-erratum-2023` — Yuan, Xinyi and Zhang, Shou-Wu. [Erratum to On the averaged Colmez conjecture](https://annals.math.princeton.edu/2023/198-2/p08) | 2023-08-31; ; Publisher online publication date | Official metadata/abstract; correction of Theorem 2.7 | **VERIFIED_DIRECT_METADATA_ONLY**. Publisher identifies repair of earlier Theorem 2.7 by weaker statement sufficient for main results. **Decision:** METADATA_NOTICE_ONLY. Compiler directly checked official metadata; full erratum and external-axiom fidelity not audited. |
| `dasgupta-kakde-2023` — Dasgupta, Samit and Kakde, Mahesh. [On the Brumer–Stark conjecture](https://doi.org/10.4007/annals.2023.197.1.5) | 2023; ; Publication/version date from cited evidence record | Theorem 1.3 named by AxiomMath | **UNVERIFIED_EXTERNAL_THEOREM_INTERFACE**. Named published Brumer–Stark input. **Decision:** EXTERNAL_INPUT_NOT_REAUDITED. Metadata inherited through Axiom bibliography; original theorem/formal interface not compared line by line. |
| `dasgupta-kakde-silliman-wang-2023` — Dasgupta, Samit and Kakde, Mahesh and Silliman, Jesse and Wang, Jiuya. [The Brumer–Stark conjecture over Z](https://arxiv.org/abs/2310.16399v1) | 2023; arXiv:2310.16399v1; Publication/version date from cited evidence record | Theorem 1.1 of v1, named dyadic input | **UNVERIFIED_EXTERNAL_THEOREM_INTERFACE**. Named integral/dyadic input of the formalization. **Decision:** EXTERNAL_INPUT_NOT_REAUDITED. Retain exact v1 locator; original proof and equivalence to external.lean not independently audited. |

## 6. Version and pagination controls

Hexagon and arXiv versioned papers are preprints here; no peer-review status is inferred from their availability. Repository entries are software or certificate locators, not journal publications.

| Work | Required distinction |
|---|---|
| Kerr–Yang | Journal pp. 173–191. Additional PDF pages are publisher matter, not p. 192. The arXiv v2 has the same first/alternative weight-four ordering; theorem/subsection numbering differs. |
| Beshenov | Journal p. 303 corrects author-copy X/Z typo in Lemma 6.4; journal p. 304 retains Lemma 7.1(2) omissions, and p. 305 drops c from Z^c(n) when referring to (13). Both copies are hashed separately. |
| Kolderup–Röndigs–Østvær | Theorem 10.1 pp. 39–40: (0?) means finite odd-order, conjecturally trivial. |
| Jordan et al. | Corrected v3, 22 August 2025; repairs Lemma 2.3 relative to 2020 journal proof without changing results. |
| Mok–Zheng | Hexagon 24 November 2026; supplied manuscript title 23 November. |
| Pintar 104 | Hexagon v3 versus internal manuscript version 5 dated 23 November. |
| Pintar 200 | Landing 29 November versus PDF/manuscript 25 November; Mok–Zheng §2 supplies the now-matched arithmetic input; larger range is a joint-source conclusion, without kernel replay. |
| Hart–Harvey–Ong | Journal 2017, electronic publication 3 March; first-page source checked in arXiv v1 of 9 May 2016. Strict prime bound ell < 2^31, with no computation replay. |
| Liu | Retain v3 of 1 December and PDF title. An archive folder named v1 does not establish a remote-version match. |
| Repositories | Main URLs are mutable; an origin commit/toolchain is not a fresh pin or replay of current main. Challenge placeholders are not submitted solution proofs. |

## 7. Search coverage and access limits

The paper 01 citation worker used both available web indexes, journal/arXiv records, and the institutional author list. Queries combined Kerr/Yang, cyclotomic higher Chow cycles, boundary, correction/erratum, integral regulator, factorial, denominator, 128, and the manuscript title. Domain restrictions included arXiv, MSP, EMS, Hexagon; recent 365-day queries and unrestricted older queries were used. The searches located the Kerr–Li/Li lineage and did not locate an additional directly relevant all-weight correction or exact class-denominator theorem. This bounded search result is not proof of exhaustive novelty.

Native Hexagon search requests failed; a public HTTP attempt returned 403. Indexed Hexagon queries remained available. The RH worker obtained current primary content from explicit versioned pages after unversioned pages failed. Direct PDF downloads of the newer K-group papers returned 403, while the web service supplied readable current content. Uploaded LaTeX hashes identify those supplied files, not byte-identical copies of serving PDFs. The Cureton–Thorner PDF remained unreliable after recognition, so no complete PDF reading is claimed.

The inherited RH checks do not prove unrestricted Hecke/Artin GRH or establish simplicity of zeros. The separate abelian Dedekind unconditional wrapper and README were inspected after recovery; its certificate was not compiled or replayed. This supersedes the earlier locator-only status. The three literature inputs of AxiomMath's totally-real/CM formalization remain named; their complete source-to-formal-interface fidelity comparison is unverified. Additional direct checks during consolidation comprised the corrected 1703.00108v3 metadata, official Yuan–Zhang erratum metadata, HHO/Weibel passages, and restored Mok–Zheng §2/Pintar §1.1 source interfaces. Fresh exact search queries and post-recovery source corrections are preserved in the citation audit. Bibliographic fields were also cross-checked against primary publisher or author metadata; these metadata checks are not new proof audits.

## 8. Evidence records

- `WAITING/papers/01_kerr_yang_cyclotomic/CITATION_AUDIT.md` — 43153 bytes; SHA-256 `81f06db017099f688b10c6e8fa8be7f1fd4bf9dc437daf4001d4a90a6e14b5f8`. Hash identifies the current audit record, not an external proof artifact.
- `records/RH_PRIMARY_SOURCE_CHECK.md` — 10020 bytes; SHA-256 `9f90ef7adf968a2eb3d2309d4fbfd5b8408b3317847a40a5ad83e346fb0477b7`. Hash identifies the current audit record, not an external proof artifact.
- `records/K_GROUP_DENOMINATOR_INPUT.md` — 12779 bytes; SHA-256 `59a6e719e16bae2123638104d53a98daf74510df6584ea6eb95a11734d5b7f31`. Hash identifies the current audit record, not an external proof artifact.

## 9. Byte provenance

Only available local objects were hashed. Rows marked unavailable have no current byte count or hash; historical download hashes are explicitly separate in the TSV. Supplied copies do not imply identity with current remote versions. Web-only/locator-only works have no invented hash.

| Work keys | Local object | Origin | Bytes | SHA-256 |
|---|---|---|---:|---|
| `ky-besh` | `/tmp/audit_geometry_inputs/sources/Beshenov_2024_author.pdf` | downloaded_primary | 506754 | `0fec90f85a4acf1fe8ca7d8bf1d3c16ea88d75bfd6352817c70037838c7a2838` |
| `ky-besh` | `/tmp/audit_geometry_inputs/sources/Beshenov_2024_journal.pdf` | downloaded_primary | 763345 | `1e31201e92c3b1c4d49be719c8a5bf3fe399f34e499dc625cd73568bbf3e9211` |
| `ky-fm` | `/tmp/audit_geometry_inputs/sources/Flach_Morin_2018.pdf` | downloaded_primary | 970098 | `6bec18d3f87c7c1270df4ddfb11f3009e665b193b8cff169ecb1d0a1f5d07f5a` |
| `ky-geis` | `/tmp/audit_geometry_inputs/sources/Geisser_2004.pdf` | downloaded_primary | 226872 | `88b92df6124b0e3a2be09ac24250c2b811572628d17a6282e787e0883160091f` |
| `ky-hho` | `/tmp/audit_geometry_inputs/sources/Hart_Harvey_Ong_2016_arxiv_v1.pdf` | downloaded_primary | 243602 | `9cba5cdae4927fc7687db1c3f48fb5ae70b3198ca452d65663b87f88e929416f` |
| `ky-kl` | `/tmp/audit_geometry_inputs/sources/Kerr_Li_2020.pdf` | downloaded_primary | 417696 | `a95c410123cbce3e485b90afa857f5a0d92a4ababaa33ab16019ddc013465e8c` |
| `ky-original` | `/tmp/audit_geometry_inputs/sources/Kerr_Yang_2018.pdf` | downloaded_primary | 846518 | `21f0bedf433b4c7ad70f9c1ab46d0e0ad58718adcca2a066de4d5d88bb4b74fb` |
| `ky-original` | `/tmp/audit_geometry_inputs/sources/Kerr_Yang_arxiv_v2.pdf` | downloaded_primary | 288824 | `ffcb4a6a5815c911fa3dd09ed3b49cf5828b22653addf2957559dc59af3ee40f` |
| `ky-kro` | `/tmp/audit_geometry_inputs/sources/Kolderup_Rondigs_Ostvaer_2025_v1.pdf` | downloaded_primary | 611366 | `2a3c812e4c91fd606e8380c2887c17ed1baf57ccab48fa4f1359f4bb33f72a90` |
| `ky-lev` | `/tmp/audit_geometry_inputs/sources/Levine_1994.pdf` | downloaded_primary | 5491369 | `5f4de92e51f03dfb9a4708f70ed9a8f58d2c2a51e310eeb4d597be84c7450984` |
| `ky-li` | `/tmp/audit_geometry_inputs/sources/Li_2018.pdf` | downloaded_primary | 426958 | `5054852c48995a797d8fcae1e10f57905c9c8a3a4d48a7e3f7890dbb663dde90` |
| `ky-rw` | `/tmp/audit_geometry_inputs/sources/Rognes_Weibel_2000.pdf` | downloaded_primary | 748888 | `9d770c079313ccc26f29da641d301269edf12985f122fd107ab201f086e8f446` |
| `ky-saku` | `/tmp/audit_geometry_inputs/sources/Sakugawa_2021.pdf` | downloaded_primary | 1419910 | `981ca4932e1ca51ff71dc04de66d15d6668caa7f36bf43d92fca3eac69a96dd4` |
| `ky-voev` | `/tmp/audit_geometry_inputs/sources/Voevodsky_2011.pdf` | downloaded_primary | 518784 | `bd8826e0dc729ce4d105d2410dc3f392dfc2ac6024172d89bc3e648061035bb2` |
| `ky-weibel` | `/tmp/audit_geometry_inputs/sources/Weibel_Kbook_VI_2013.pdf` | downloaded_primary | 673944 | `efca16d77ed598735aa4e819be48d10d35bec0cf1b4138548f94f67922d40cd1` |
| `pintar-104-2026` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/consequences/2611.00829/main.tex` | supplied_archive_copy | 29840 | `da58fa02f92402f05d79e7af17dcab23422afb49fa21c529ab1252ca5e913fff` |
| `ky-mokzheng` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/consequences/2611.00998/main.tex` | supplied_archive_copy | 5383 | `c33ac109acb46dab8faa9e729dd8faf729ce4c5d1132dfdb4eb161a869e3637a` |
| `ky-mokzheng` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/consequences/2611.00998/selmer.tex` | supplied_archive_copy | 4957 | `07f11c10e0c1ad9d2a2e6e00bf2dead94c7c9f08b0a21ff1cd25630fb225a684` |
| `ky-pintar200` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/consequences/2611.01064/main.tex` | supplied_archive_copy | 38325 | `919d4587f9d7403961113a3f599d335035875842e78e0660f0ea19c5aecdf577` |
| `cureton-thorner-2026` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/generalizations/2610.00200/DedekindZeta.tex` | supplied_archive_copy | 142663 | `f54808ad0f967b5429c7ac30d7b27ff25671e02d7fb43cf753b2b826c9d35df4` |
| `liu-grh-real-cm-2026` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/generalizations/2611.01371/GRH_Total_Real_CM_v1/GRH_Total_Real_CM_v1.tex` | supplied_archive_copy | 685897 | `73d8a853b39914a66ec252be9f5e985b976ef134e3559f0d96b60d50f62280b7` |
| `axiom-erh-paper-2026` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/generalizations/2611.01389/erh-preprint/paper.tex` | supplied_archive_copy | 4284 | `5c5ea7d489283131c11237dbbe3f5eb96b39298ec1effdb350c2637e5a4d6a13` |
| `yuan-zhang-colmez-2018`, `dasgupta-kakde-2023`, `dasgupta-kakde-silliman-wang-2023` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/generalizations/2611.01389/erh-preprint/references.bib` | supplied_archive_copy | 26203 | `102de2e594c572d8cca7af7ba754faf78d5298d171b4ba23fa1b293f52bb4d10` |
| `axiom-dedekind-zero-free-2026` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/generalizations/lean/AxiomMath_DedekindZetaZeroFree/README.md` | supplied_archive_copy | 2092 | `9418b33d234d7b49f8cbc2a52c5f0f7bbe24251976996f1d5a3c09d834b75b83` |
| `axiom-erh-formal-2026` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/generalizations/lean/AxiomMath_erh-totally-real/README.md` | supplied_archive_copy | 2897 | `692ec617d8c159855daff98be93af0bcf3dc270a4e97548ce65ee6feee9a0767` |
| `axiom-erh-formal-2026` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/generalizations/lean/AxiomMath_erh-totally-real/external.lean` | supplied_archive_copy | 4725 | `9217015ace0016b58ef7944eed137b253d84ca015a179078e75e60a1930a6602` |
| `abelian-erh-formal` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/generalizations/lean/senamakel_abelian-erh/README.md` | supplied_archive_copy | 17783 | `0805f0f9e395b92749d034557ba638bdb7881e1fef3add8e3c66aabc6fb41bdd` |
| `abelian-erh-formal` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/generalizations/lean/senamakel_abelian-erh/Unconditional/AbelianERHUnconditional.lean` | supplied_archive_copy | 3806 | `62aa0c6728319da1fb693dab3b44f514de8be1186f3077b4af634ca6ca93432e` |
| `k17-catalogue`, `ktower-checkpoint-11` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/ours/BY_SUBJECT.md` | supplied_archive_copy | 34440 | `8eb54987ff3ec752d99ca49fcb9a7c6a7536ce39d94a12e6b617d845a754aa45` |
| `k17-catalogue`, `ktower-checkpoint-11` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/ours/STATEMENTS.tsv` | supplied_archive_copy | 1689745 | `622520f4eab978464cae7ba9e3a5f5319eca955bfdc7bddea36be571bd7febe6` |
| `alpoge-remark-2026` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/proof/alpoge_remark.pdf` | supplied_archive_copy | 245114 | `3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d` |
| `sernau-grh-lean-2026` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/proof/lean/grh-lean/README.md` | supplied_archive_copy | 1274 | `64013d96486fb6b91793cfb522f9ab0b221ed8c81e96690a4f4c41ca5b8a7851` |
| `sernau-grh-lean-2026` | `/tmp/audit_geometry_inputs/unpacked/RH_AND_AFTER/proof/lean/grh-lean/grh/README.md` | supplied_archive_copy | 5217 | `2b4950f6495cd801359292328c932a0cb8aaf3e6deafd67460e85825e5de6a7a` |

Exact URLs for downloaded objects and identity qualifications are retained in the TSV JSON cells. Source copies remain outside deliverables.

<!-- PAPER07_APPEND_BEGIN -->
## 10. Paper07: primary sources, prior work and scope corrections

**Fresh audit:**7December2026 UTC / Europe/Berlin. Eight primary PDFs were downloaded and their stated locators personally inspected by the compiler; three arXiv landing/HTML copies additionally record version metadata. No manuscript edit, formal proof replay or external-source-wide certification is claimed. Exact source/proof checks are in `WAITING/papers/07_solvable_surface_groups/CITATION_AUDIT.md` and `SOURCE_PROVENANCE.json`.

The required priority corrections are: both integer one-puncture depth cases follow from Yamaguchi2024 Lemmas1.10 and1.11(2),(3); the free zero-component obstruction is in Yamaguchi2023; and the pro-ell Hilbert90 discussion has the Demuškin/Kummerian orientation precedent. The regular-exponent extension was separately reviewed after seeing the author proof. The unrestricted general-profinite version of Quadrelli–Weigel2020 Proposition5.2 has an external-source scope defect; a counterexample and corrected finite-residual-twist formulation are proved in the dedicated record. None of these latter source corrections is an error in the paper explicit pro-Sigma crossed-homomorphism proof.

| Key and primary work | Date/version | Exact inspected locators | Verification, use and limits |
|---|---|---|---|
| `Grothendieck` — Grothendieck, Alexander. [La Longue Marche à travers la théorie de Galois](https://grothendieck.umontpellier.fr/140-2.pdf) | undated manuscript; Montpellier archive cote140-2; current575-page scan; No exact composition/publication date asserted | §13bis scan118 (archivep117), heading scan115; §35 scan501 (archivep500,manuscriptfolio254), heading scan491; adjacent scans116-117,499-500 visually inspected. | **VERIFIED_DIRECT_STATEMENT_CONTEXT_ONLY**. Historical peripheral normalizer, open-subgroup centralizer and handle-power assertions. The closed handle formula is admitted in the manuscript, not proved on the cited scan. No fixed derived-depth result is attributed to it. **Use:** USED_HISTORICAL_QUESTION_AND_CONTEXT. Selected scans personally viewed. Complete575-page manuscript not audited; no theorem-proof status inferred for an admitted assertion. |
| `YamaguchiCenter` — Yamaguchi, Naganori. [Center-freeness of finite-step solvable groups arising from anabelian geometry](https://arxiv.org/abs/2601.07112v4) | 2026-01-12; v4 2026-05-24; arXiv2601.07112v4; current landing version; arXiv submission history; PDF internal date26May2026; servedHTML internal date24August2026 | PDFpp5-13: Lemma1.4,Theorem1.5,Corollary1.6; Theorem2.9,Corollary2.10; paragraph beforeProposition2.6. Bibliography p16; nearest finite-rank proofs. | **VERIFIED_DIRECT_STATEMENT_AND_NEAREST_PROOF**. Free-basis centralizers and free slimness for nonzero integer powers; closed-surface torsion-freeness and centre-freeness. The general slimness question is distinguished. Regular profinite exponents are an extension of its coefficient argument, not the cited theorem. **Use:** USED_VERIFIED_FINITE_RANK_INPUT_AND_METHOD_CREDIT. PinnedPDF used. PDF/HTML internal dates differ and no full-text identity is asserted. Infinite-rank portions not independently proved; no formalization replay. |
| `YamaguchiFaithful` — Yamaguchi, Naganori. [Ab-faithfulness of absolute Galois groups in number theory](https://arxiv.org/abs/2610.05634v1) | 2026-10-04; arXiv2610.05634v1; current landing version; arXiv submission4October2026; PDF dated6October2026 | PDFpp9-12: Lemma5.1,Proposition5.2,Definition6.1,Lemmas6.2-6.3,Theorem6.4,Corollary6.5; bibliography pp14-15; nearest proofs. | **VERIFIED_DIRECT_STATEMENT_AND_NEAREST_PROOF**. Exact sufficient slimness hypotheses: all finite split embedding problems with abelian kernel, or appropriate formalHilbert90 orientations with infinite image. The manuscript correctly shows these hypotheses fail for the closed-surface application; they are not necessary conditions. **Use:** USED_COMPARISON_OF_EXACT_HYPOTHESES. Selected statements and their nearest proofs checked, not all number-field applications. NYLL formalization was a search lead, not a certificate replay. |
| `Monoid` — No personal author listed in PDF. [The profinite Grothendieck–Teichmüller monoid is a group, on a question of Lochak and Schneps](https://hexagonmath.org/2611.01024v2) | header2026-11-25; history2026-12-02; PDF2026-12-01; Hexagon2611.01024v2; latest shown by opened versioned history; Versioned Hexagon landing/history and PDF internal date personally observed | PDFp3 TheoremE(a); pp4-5 Lemmas2.1-2.2 and complete E(a) proof; versioned landing/history. | **VERIFIED_DIRECT_STATEMENT_AND_NEAREST_PROOF**. Boundary-unit endomorphism criterion for full profinite surface groups with nonempty boundary. Contextual predecessor; not a finite-derived centralizer theorem or a logical input to the new proof. Source makes no priority claim for E(a). **Use:** USED_CONTEXT_ONLY. E(a) proof personally checked. Other GT applications and E(b) not audited. Direct HTML and unversioned/native-search access failed; versionedPDF was downloaded. No later version was shown in the opened history; subsequent updates not excluded. |
| `YamaguchiGenusZero` — Yamaguchi, Naganori. [The geometrically m-step solvable Grothendieck conjecture for genus 0 curves over finitely generated fields](https://arxiv.org/abs/2010.00290v3) | 2023-09; arXivv3 2023-02-18; Journal2023; latest arXiv2010.00290v3 personally read; Primary journal metadata and arXiv history; first arXiv submission1October2020 | arXivPDFpp5-9; Lemmas1.1.3(2),1.1.4,1.1.5(2); Proposition1.1.6; Corollaries1.1.7-1.1.8; Lemma1.2.2,Remark1.2.3,Proposition1.2.4. | **VERIFIED_DIRECT_STATEMENT_WITH_RECORDED_PROOF_HISTORY**. Prior free-metabelian zero-component obstruction, free integer-power centralizers/slimness, and several-puncture normalizers. General lambda with vanished components follows from gamma lambda=lambda; the free retract transfers the counterexample to closed surfaces. **Use:** ADDED_REQUIRED_PRIOR_WORK_CREDIT. Proof-history qualification: the earlier free-centralizer argument has a gap explicitly repaired by Yamaguchi2026a; corrected finite-rank theorem supports the geometric deductions. Journal metadata checked, journal pagination not personally mapped; locators refer to current arXivPDF. |
| `YamaguchiAffine` — Yamaguchi, Naganori. [The geometrically m-step solvable Grothendieck conjecture for affine hyperbolic curves over finitely generated fields](https://arxiv.org/abs/2302.09253v1) | 2024-05; arXivv1 2023-02-18; Journal2024; arXiv2302.09253v1 remains latest; Primary journal metadata and arXiv history | arXivPDFp11 Lemma1.5 covering calculation; pp13-14 Lemmas1.10,1.11(2),(3), statements and nearest proofs. | **VERIFIED_DIRECT_STATEMENT_AND_NEAREST_PROOF**. Both integer one-puncture threshold cases follow: inertia commensurability gives F_2-prime at depth2 via the abelian-cover cusp and cyclic peripheral centralizer/normalizer at depth at least3. The arbitrary nonzero/regular infinite-Sigma exponent formulations require an additional argument. **Use:** ADDED_REQUIRED_PRIORITY_CREDIT_FOR_BOTH_INTEGER_DEPTH_CASES. Proof read in current arXivPDF, journal metadata verified but exact journal page mapping not claimed. Source uses earlier free-basis input, whose proof is corrected in Yamaguchi2026a. |
| `QuadrelliWeigel` — Quadrelli, Claudio and Weigel, Thomas S.. [Profinite Groups with a Cyclotomic p-Orientation](https://doi.org/10.4171/DM/788) | 2020; Published DocumentaMathematica article; Publisher publication year; no exact publication day inferred | Printedpp1882,1885-1886 Proposition2.1; pp1899-1900 dualitydefinition,Proposition5.2 and proof; pp1902-1903 Theorem5.5,Corollary5.7. PDFpp2,5-6,19-20,22-23. | **VERIFIED_DIRECT_STATEMENT_WITH_RECORDED_CORRECTIONS**. Degree-one cohomological lifting comparison and valid pro-p duality-orientation uniqueness. General-profinite Proposition5.2 has a residual-twist defect: G=Z3^2×C2 with sign orientation is a counterexample. Corrected ratio theta^(d-1)/dualizing has finite image of order dividing p-1 for d>=2. **Use:** USE_ONLY_VALID_PRO_P_SCOPE; RECORD_EXTERNAL_CORRECTION. Counterexample and corrected proposition independently checked by root and compiler. No defect in the manuscript explicit pro-Sigma proof. See record/QW_ORIENTATION_SCOPE_CORRECTION.md; do not import the printed unrestricted equality. |
| `QuadrelliWeigelBP` — Quadrelli, Claudio and Weigel, Thomas S.. [Oriented pro-ell groups with the Bogomolov–Positselski property](https://doi.org/10.1007/s40993-022-00318-9) | 2022-03-02; Published ResearchinNumberTheory article; Primary publisher publication date | §5.1 PDFp15, paragraph beforeTheorem5.1; publisherHTML same passage and publication metadata. | **VERIFIED_DIRECT_STATEMENT**. Explicit prior statement: the canonical orientation is the unique Kummerian orientation on a Demushkin pro-ell group. This supplies precise background credit for the surface Hilbert90 obstruction. **Use:** ADDED_PRIOR_DEMUSHKIN_ORIENTATION_CREDIT. Selected statement personally read in publisherPDF and HTML; its cited2020 argument checked in the valid pro-p scope. Full Bogomolov–Positselski paper not independently audited. |

### Search coverage and version limits

Queries combined centralizer/centraliser, normalizer/inertia/commensurability, solvable/soluble/finite-derived, surface/geometric fundamental groups, one-puncture/peripheral, slimness/ab-faithfulness, regular or non-zero-divisor profinite exponents, and formalHilbert90/Kummerian/1-cyclotomic/1-smooth/Demuškin. Both available indexes, arXiv, journal publishers and the author publication page were used, with recent and unrestricted older searches. This found the substantive earlier attributions above. No inspected source or returned lead supplied the full regular-exponent closed-surface theorem; that is a bounded not-located conclusion, not proof of absolute priority. Native Hexagon searches failed and direct landing requests returned403; indexed queries and the explicit v2 page/PDF were available.

Yamaguchi2601.07112v4 has three distinct observed dates: arXiv24May2026, PDF26May2026, HTML24August2026. The proof audit uses the pinnedPDF. Hexagon2611.01024v2 has header25November, history2December and PDF1December2026. These differences are preserved, not silently harmonized. Older Yamaguchi journal metadata is verified; theorem page locators refer to the read arXivPDFs. Search leads on other profinite centralizer hypotheses or mapping-class groups were not promoted to checked theorem inputs. The supplied RH/GT index and closest Anderson–Ihara passages were checked for overlap only; no RH/GRH input is used for paper07.

### Paper07 source bytes

| Work | Local primary object | Bytes | SHA-256 |
|---|---|---:|---|
| `Grothendieck` | `/tmp/audit_geometry_inputs/sources/Grothendieck_Longue_Marche_140_2.pdf` | 204612183 | `bfb3d086f4399eeaf85eaf021cbf6cfed0a0d412b1e45a33cda1fe9590a73264` |
| `YamaguchiCenter` | `/tmp/audit_geometry_inputs/sources/Yamaguchi_center_2601_07112_v4.pdf` | 444846 | `8d30dae8d9dda378501c7962afe4740402dea691fdc8c04b6e3bae7cec2f3ac4` |
| `YamaguchiCenter` | `/tmp/audit_geometry_inputs/sources/Yamaguchi_center_landing.html` | 39799 | `987cf8c30dfbf36cb574f75b98b00d87e979cdffc3a08ca04a83f56752fc5a4f` |
| `YamaguchiCenter` | `/tmp/audit_geometry_inputs/sources/Yamaguchi_center_v4_html.html` | 633084 | `72ea4c88f7ece0aa13fa415bae66ca4a987acd9c20bcd16571ed43daa4ca2a79` |
| `YamaguchiFaithful` | `/tmp/audit_geometry_inputs/sources/Yamaguchi_abfaithful_2610_05634_v1.pdf` | 374753 | `b064fa8589facfd64286c596087786ad2851c72e24502f793ff2e6e124f8f68e` |
| `YamaguchiFaithful` | `/tmp/audit_geometry_inputs/sources/Yamaguchi_abfaithful_landing.html` | 38037 | `390503b25e2c82d42785da68ecf260c0ce11d85adacaa5bb91073cf23d7bbd79` |
| `Monoid` | `/tmp/audit_geometry_inputs/sources/GT_monoid_2611_01024_v2.pdf` | 448040 | `566648e3753d946ad351d428cf53e1a29306600f67a3a2f37b12af2620838237` |
| `YamaguchiGenusZero` | `/tmp/audit_geometry_inputs/sources/Yamaguchi_genus0_2010_00290.pdf` | 417294 | `6dfbf40a2e9aa298f4271f45f78e68ad21818183222af1634bbbc4ee223f8840` |
| `YamaguchiAffine` | `/tmp/audit_geometry_inputs/sources/Yamaguchi_affine_2302_09253.pdf` | 705394 | `5de10687a454bc4139be048736df01990c02c787fe28f375d424e4a10db20182` |
| `QuadrelliWeigel` | `/tmp/audit_geometry_inputs/sources/Quadrelli_Weigel_cyclotomic_2020.pdf` | 424419 | `1cba362995c37ab442913b4fe7d639827298f588eac8b43f2f59e9563bf1c9bc` |
| `QuadrelliWeigelBP` | `/tmp/audit_geometry_inputs/sources/Quadrelli_Weigel_BP_2022.pdf` | 496113 | `ef723e864ee3a064bc53465aca2e4c0fd523bd6ffe39b3ac34ce20cda22edb1a` |

### Paper07 audit-record snapshots

- `WAITING/papers/07_solvable_surface_groups/CITATION_AUDIT.md`: 25353 bytes; SHA-256 `4ab70957dffd9692ca6630d9e5b1b72a59ecefa7934eec40b0ec3877fd94fca3`. This is a snapshot of the audit record, not an external proof artifact.
- `WAITING/papers/07_solvable_surface_groups/SOURCE_PROVENANCE.json`: 12795 bytes; SHA-256 `70a4f2c0aaeeaef8753571b5df75d15c5f10e9cf4e734ef8cfc24836d12a41c5`. This is a snapshot of the audit record, not an external proof artifact.
- `WAITING/papers/07_solvable_surface_groups/record/REGULAR_EXPONENT_CITATION_CHECK.md`: 9592 bytes; SHA-256 `e3de1376e31fe1adedcb082d02bf5e842f752bb4977a6f17ffac39c9c80245af`. This is a snapshot of the audit record, not an external proof artifact.
- `WAITING/papers/07_solvable_surface_groups/record/QW_ORIENTATION_SCOPE_CORRECTION.md`: 5874 bytes; SHA-256 `0dbea6c8b2c5f36f4776da43e1a26d9610e7f11d028fbe9f6e256a81bfb44970`. This is a snapshot of the audit record, not an external proof artifact.
<!-- PAPER07_APPEND_END -->

<!-- PAPER07_EXTENSION_BEGIN -->
## 11. Paper07 separating-curve extension: primary sources and final citation acceptance

**Added 7 December 2026.** Five additional primary PDFs were personally opened at the listed locators. The three first works supply prior method/result/context credit; the remaining two are bounded scope comparisons, not theorem inputs. The prior 44 entries and frozen c54 audit records are preserved. This section and its separate provenance record supersede only the extension status, not the historical checks.

**Final targeted citation/scope PASS:** manuscript SHA-256 `3fdd1590612048deeca94de70bcf38746ffa4551ab9ae454faf7b5c38b534150` (63819 bytes). Boggi’s earlier covering method is credited, BZ’s full prosolvable result is distinguished from every fixed derived quotient, and CPY’s centre-freeness result is not described as a curve-centralizer calculation. The independently checked endpoint refinements are d=1 in the QW residual-character correction and genus one in the orientation obstruction.

**External-source defect:** Boggi Lemma3.10’s printed proof claims at least two edges for each adjacent vertex pair. The closed one-curve graph is instead the simple complete bipartite graph K_{q^(2h),q^(2(g−h))}; K4,4 already contradicts that intermediate count. Its parts have size at least four, which supplies the needed no-bridge/no-cut-pair conclusion. The manuscript gives the one-curve proof directly. No general punctured-case source proof certification is claimed.

| Key and primary work | Date/version | Actual inspected locators | Status, use and limits |
|---|---|---|---|
| `BoggiCover` — Boggi, Marco. [Galois coverings of moduli spaces of curves and loci of curves with symmetry](https://doi.org/10.1007/s10711-012-9821-2) | 2013-01-12 online; 2014-02 issue; Journal 2014; personally inspected arXiv1111.2372v4 | Lemma 3.10 statement and proof, physical PDF p.14; preceding reduction pp.13-14; publisher metadata and arXiv submission history | **VERIFIED_DIRECT_STATEMENT_WITH_RECORDED_PROOF_DEFECT_AND_USED_CASE_REPAIR**. Earlier full abelian-cover construction; the closed one-separating-curve conclusion holds. Its proof has a false adjacent-vertex multiplicity assertion, corrected by the exact complete bipartite graph for the used case. **Use:** EARLIER_METHOD_CREDIT_AND_EXPLICIT_USED_CASE_PROOF; EXTERNAL_COUNTING_DEFECT_RECORDED. The printed claim of at least two edges per adjacent vertex pair is false for a separating curve. The required closed one-curve conclusion is independently proved by the complete bipartite graph. No general punctured-case certification. Current arXiv v4 dated 18 January 2013, internal PDF date 23 October 2018; journal online 12 January 2013 and issue February 2014. Journal PDF not inspected. |
| `BoggiZalesskii` — Boggi, Marco and Zalesskii, Pavel. [A restricted Magnus property for profinite surface groups](https://doi.org/10.1090/tran/7311) | 2019 journal; 2017-06-28 arXiv v2 header; Published 2019; personally inspected arXiv1408.5419v2 | Definition1.1 PDF1; examples PDF2; Definition1.3 PDF3; Lemmas3.1,3.5 and nearest proofs PDF7-10; proof of Theorem1.5 PDF10-11; Proposition3.6 and proof PDF11 | **VERIFIED_DIRECT_STATEMENT_AND_NEAREST_PROOF_WITH_EARLIER_INPUT_CORRECTION**. Cyclic normalizers of every nonzero profinite power of an algebraically simple curve in pro-S surface groups for extension-closed classes S, including full prosolvable completions. Separating-to-nonseparating abelian-cover method explicitly credits Boggi Lemma3.10. Fixed bounded derived length is not extension-closed. **Use:** DIRECT_PRIOR_FULL_COMPLETION_RESULT_AND_METHOD_CREDIT; NOT_A_FIXED_DEPTH_SUBSTITUTE. ArXiv header v2 dated28June2017 and internal date27March2021 differ. Journal371(1),729-753(2019) and DOI supported by a primary AMS reference entry; target journal and arXiv landing unavailable, so journal-page mapping/current full version history not claimed. Source nearest proofs checked, deeper imported profinite-tree inputs not recursively re-proved. Earlier Boggi count defect separately recorded; required closed one-curve input repaired. |
| `CollasPhilipYamaguchi` — Collas, Benjamin and Philip, Séverin and Yamaguchi, Naganori. [Anabelian geometry for Deligne–Mumford curves](https://arxiv.org/abs/2605.02577v1) | 2026-05-04; arXiv2605.02577v1; only v1 listed at inspection | Introduction PDF1,3; §2.3.4 Proposition2.21 PDF15; Lemma2.22,Proposition2.23 and proof PDF16 | **VERIFIED_DIRECT_STATEMENT_AND_NEAREST_PROOF**. Full hyperbolic profinite F-group slimness and finite-derived centre-freeness for m at least m(Delta)+2. Torsion-free closed case has m(Delta)=0. These statements do not calculate fixed-derived separating-curve centralizers. **Use:** NEIGHBORING_PRIOR_SLIMNESS_AND_CENTRE_FREENESS_CONTEXT. Compiler personally read selected primary PDF statements/proofs; root and referee separately read primary HTML. Not a complete-work proof audit or a source for the new fixed-depth curve classification. |
| `JaikinZapirainMorales` — Jaikin-Zapirain, Andrei and Morales, Ismael. [Prosolvable rigidity of surface groups](https://doi.org/10.1007/s00029-025-01082-1) | 2025-09-18; Published Selecta Mathematica31:86(2025); arXiv2312.12293v2 dated1March2024 separately observed | JournalPDF1-5, TheoremsA-D and introductory method discussion; publisher metadata and arXiv landing history | **VERIFIED_DIRECT_STATEMENT_SCOPE_ONLY**. Recognition/rigidity of discrete surface groups and surface words from finite solvable quotient information, under stated residual/cohomological hypotheses. Not a fixed-derived geometric centralizer formula. **Use:** BOUNDED_PRIORITY_COMPARISON_ONLY; NOT_THEOREM_INPUT. Selected introductory statements and scope personally read. Full proofs not audited. Later journal PDF not assumed byte-identical to arXiv v2. No inference that this paper settles the present fixed-depth problem. |
| `WangXu` — Wang, Zhongzi and Xu, Xiaoyu. [Profinite rigidity of simple closed curves in surface groups](https://arxiv.org/abs/2607.16147v1) | 2026-07-17 PDF version header; internal 2026-07-20; Served PDF header arXiv2607.16147v1; full current version history unverified | PDF1; §4.1-4.3 PDF7-9 (Proposition4.2,Lemma4.4,Corollary4.5,Lemma4.6); §8 PDF21-23 | **VERIFIED_DIRECT_SELECTED_STATEMENTS_AND_CENTRALIZER_DEDUCTION**. Full profinite centralizers of closures of discrete surface-group elements obtained from hereditary conjugacy separability; simple-curve rigidity and pro-p flexibility context. No fixed-derived separating classification in inspected passages. **Use:** BOUNDED_PRIORITY_COMPARISON_ONLY; NOT_THEOREM_INPUT. Selected centralizer statements and immediate deduction personally read. Entire rigidity proof not certified. arXiv landing and HTML access failed; only the served PDF version/header is pinned, and complete current version history is unverified. |

### Bounded search and provenance limits

The searches covered separating/nonseparating simple curves, algebraically simple elements, Magnus properties, centralizers/normalizers, finite-derived/metabelian/prosolvable/prosoluble surface groups, inertia and vanishing cycles. Both available indexes and primary arXiv, journal and author routes were used. The inspected sources and returned leads did not supply the stated classification at every fixed derived depth; this is a bounded not-located conclusion, not proof of absolute priority. Native Hexagon search remained unavailable. BZ and Wang–Xu landing access failed, so complete current-version histories are not certified; served PDFs, header/internal dates and failed routes are recorded. Boggi’s v4 submission date differs from its internal PDF date, and its journal issue year differs from online publication. All distinctions remain explicit. No computation or formal kernel replay by this compiler is claimed.

The separate records are `WAITING/papers/07_solvable_surface_groups/record/SEPARATING_CURVE_LITERATURE_CHECK.md` and `SEPARATING_CURVE_SOURCE_PROVENANCE.json`. The latter appends new evidence without rewriting the frozen baseline `SOURCE_PROVENANCE.json`. Root and referee independently opened BZ/CPY and the Boggi count; their inspections are not presented as this worker’s own.

### Additional primary bytes

| Key | Local PDF | Bytes | SHA-256 |
|---|---|---:|---|
| `BoggiCover` | `/tmp/audit_geometry_inputs/sources/Boggi_coverings_1111_2372_v4.pdf` | 418695 | `3d14b219861dc2b985bab1854468832d1790b36365081b997d2f431f8c6defc6` |
| `BoggiZalesskii` | `/tmp/audit_geometry_inputs/sources/Boggi_Zalesskii_Magnus_1408_5419_v2.pdf` | 336991 | `bf233af7d4396cca46fe7a3c2667b905e81c6a073c3291ed56ac61896a190b8a` |
| `CollasPhilipYamaguchi` | `/tmp/audit_geometry_inputs/sources/Collas_Philip_Yamaguchi_2605_02577_v1.pdf` | 949326 | `a6f392379f1b5cab945ac785ec4dbd2377a729c60dcadd0c947fe0e8cfce087a` |
| `JaikinZapirainMorales` | `/tmp/audit_geometry_inputs/sources/Jaikin_Zapirain_Morales_2025.pdf` | 692508 | `504079bac6b2cda5df53baffe2c278ecfb17efb2d7aab6eb105f42af726daf00` |
| `WangXu` | `/tmp/audit_geometry_inputs/sources/Wang_Xu_2607_16147.pdf` | 480487 | `056d8207604cc9835207eee20f1323439fba5a2fb49f8b69fd546e8fe84f0d02` |

### Scoped record snapshots

- `WAITING/papers/07_solvable_surface_groups/record/SEPARATING_CURVE_LITERATURE_CHECK.md`: 19645 bytes; SHA-256 `110249b2e868266fcb8d91f868f9a51ea4ea53e4c125ee05667dffd3e2911edc`.
- `WAITING/papers/07_solvable_surface_groups/record/SEPARATING_CURVE_SOURCE_PROVENANCE.json`: 8888 bytes; SHA-256 `5bfc13a9d6ff873d8454d2f8b756339b7441c1c609fed05029a4484fde765f05`.
<!-- PAPER07_EXTENSION_END -->

<!-- PAPER07_FINAL_SCOPE_BEGIN -->
## 12. Paper07 final production scope and opened referee comparisons

**Final targeted PASS:** manuscript SHA-256 `f1083df83c4a6e06eb85324444483bad0dd1390efd5dc72e7de727a46ac807ff`, 64196 bytes. The automorphism sentence agrees with BZ Definition1.3(iii), PDFp3: it concerns original-group continuous automorphisms, with no arbitrary quotient-automorphism lifting assertion. Characteristic derived quotients and continuous powers transport the formulas. The d1 bracketing is a notation clarification; TOC compaction has no source-scope effect. Earlier checks and hashes remain historical records.

Three previously opened referee comparison sources were reopened directly and added below. They are not substantive proof inputs. No broader search, Lean compilation or kernel verification was performed. Publication dates for the NYLL pages are unverified and remain n.d.; the exact displayed source revision is pinned.

| Key and primary work | Date/version | Actual inspected scope | Status and limits |
|---|---|---|---|
| `BoggiZalesskiiCurves` — Boggi, Marco and Zalesskii, Pavel. [Characterizing closed curves on Riemann surfaces via homology groups of coverings](https://arxiv.org/pdf/1111.2373) | 2024-06-13 PDF v5 header; internal 2024-06-14; Served arXiv1111.2373v5 | PDFp1 metadata; Theorem2.3 and Corollary2.4 PDFp4; Theorem5.1 proof earlier-cover citation PDFp13. Curve-intersection and simple-curve detection via homology of coverings. The selected statements do not calculate centralizers in each fixed derived quotient. Earlier separating-cover method is credited to BoggiLemma3.10. | **VERIFIED_DIRECT_STATEMENT_SCOPE_ONLY**. Full proofs not audited. Journal metadata and complete current version history not certified. Scope-only prior-work comparison, not a manuscript proof input. |
| `NYLLProPGeneratorCentralizer` — NYLL contributors. [ProPGeneratorCentralizer.lean](https://n-yamaguchi-0729.github.io/NYLL/modules/Nyll.ProCGroups.CrowellExactSequence.Applications.ProPGeneratorCentralizer/) | n.d.; inspected2026-12-07; NYLL source revision 8c4c1d95c2e528e8d8e68f3a40494a3bfff21d01 | Displayed variable context and theorem exists_padicPower_eq_of_commute_freeProPMetabelian_generator, linked sourceL76; preceding Fox-coordinate theoremL59. Displayed theorem for a chosen generator in the metabelian quotient of finite-rank free pro-p data: commuting elements are continuous p-adic powers. Not a stated closed-surface/mixed-prime/all-derived-depth result. | **VERIFIED_DIRECT_DISPLAYED_DECLARATION_SCOPE_ONLY; KERNEL_UNVERIFIED**. Only displayed declaration and context personally read. No source proof-body or dependency/axiom audit, compilation, kernel replay or exhaustive current history. n.d. is intentional. |
| `NYLLBoundaryInertiaCentralizer` — NYLL contributors. [BoundaryInertiaCentralizer.lean](https://n-yamaguchi-0729.github.io/NYLL/modules/Nyll.AnabelianGeometry.CuspidalInertia.BoundaryInertiaCentralizer/) | n.d.; inspected2026-12-07; NYLL source revision 8c4c1d95c2e528e8d8e68f3a40494a3bfff21d01 | Displayed theorem boundaryInertia_centralizer_eq, linked sourceL29, including characteristic-zero/algebraically closed and at-least-three-boundary-place hypotheses. Displayed centralizer statement for a nontrivial actual inertia element in the full geometric fundamental group. The stated ambient group and boundary hypotheses differ from the finite-derived closed/one-puncture setting. | **VERIFIED_DIRECT_DISPLAYED_DECLARATION_SCOPE_ONLY; KERNEL_UNVERIFIED**. Only displayed declaration and context personally read. No source proof-body or dependency/axiom audit, compilation, kernel replay or exhaustive current history. n.d. is intentional. |

### New primary bytes

| Key | Local artifact | Bytes | SHA-256 |
|---|---|---:|---|
| `BoggiZalesskiiCurves` | `/tmp/audit_geometry_inputs/sources/Boggi_Zalesskii_curves_1111_2373_v5.pdf` | 247786 | `578428abc622928b2c9bf50a994e4898b722789fb0d07d236b6ceeaa18cb8d54` |
| `NYLLProPGeneratorCentralizer` | `/tmp/audit_geometry_inputs/sources/NYLL_ProPGeneratorCentralizer.html` | 20552 | `cd0dfd47127d0ea8a75480bb63131898671fb1d11f73a3ea4f380f7efa503b31` |
| `NYLLBoundaryInertiaCentralizer` | `/tmp/audit_geometry_inputs/sources/NYLL_BoundaryInertiaCentralizer.html` | 12300 | `a78c5dcf911a6809114388d090db76e2d8fb08d92dfec4e233c8eb32151ad4ff` |

### Final scoped evidence

- `WAITING/papers/07_solvable_surface_groups/record/FINAL_PRODUCTION_CITATION_CHECK.md`: 5577 bytes; SHA-256 `04d8b91eb26b835558a8e95bd65a56b778f43a3800443b10c1585960e33524ca`.
- `WAITING/papers/07_solvable_surface_groups/record/FINAL_PRODUCTION_SOURCE_PROVENANCE.json`: 4132 bytes; SHA-256 `db534f6acf4b7bc413a9b4ebf54c0c1c74908e6464ad6481d35fc3b55adadc7f`.
<!-- PAPER07_FINAL_SCOPE_END -->


<!-- PAPER08_CITATIONS_BEGIN -->
## Paper08: Albanese equivalence

Compiled 2026-12-07T01:28:34.568667+00:00. 27 additional works:23 manuscript citations and4 inspected scope comparisons.22 cited originals opened at their locators; Bloch–SrinivasProposition1 remains the expressly disclosed original-text access exception. Source-proof and version limits are individual, not hidden under a blanket verification label.

| Register ID / manuscript key | Work | Status and inspected locator | Use and limits |
|---|---|---|---|
| AlbaneseBloch1979 / bloch | Bloch, Spencer (1979). [Torsion algebraic cycles and a theorem of Roitman](https://www.numdam.org/item/CM_1979__39_1_107_0/) | VERIFIED_WITH_LOCAL_SOURCE_FORMULA_CORRECTION; Propositions3.5,3.8,3.9 pp.115,117–119; Theorem4.2 and proof pp.119–125; underlying §§3.3–3.4 also read. Physical PDF10,12–20. Exact displays on pp.115,117–119,125 visually checked. | Correspondence functoriality and smooth-proper specialization of the prime-to-characteristic torsion map; zero-cycle Albanese compatibility; torsion surjectivity in all characteristics and injectivity away from the characteristic. The proof's p.125 pairing index must be corrected as recorded. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| GrothendieckMotifsII14 / groth | Grothendieck, Alexander (n.d.). [Théorie des motifs II, cote 14](https://grothendieck.umontpellier.fr/14.pdf) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Physical scans024,038–039,126; manuscript folios23,37–38,125. Definition1.1 and Proposition1.2; proposed Theorem3.1 with marginal converse question; numbered product/rectangle questions1°–6°. All these scans personally viewed. | The generated Albanese relation is defined with bracketed projectivity; the cohomological recognition proposal and its requested converse are historical questions, not established theorems. The product/rectangle assertions are also questions. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| FultonIntersection1998 / ful | Fulton, William (1998). [Intersection Theory](https://doi.org/10.1007/978-1-4612-1700-8) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Second-edition title/copyright images003–004; Theorem3.3 and complete proof pp.64–65 (images078–079); Proposition6.7(e) and complete proof pp.114–116 (128–130); §20.3, Proposition/Corollary20.3 and Examples20.3.3,20.3.5 pp.398–400 (412–414). All images viewed. | Integral projective-bundle decomposition, split exact blow-up sequence, and specialization compatibilities used in the paper. The decomposition locator is Proposition6.7(e); Theorem6.7 is a distinct proper-transform/Segre-class identity. The cited original book text was verified in page images hosted at djvu.online, with title and copyright pages checked; this was not a publisher PDF download. Publisher metadata independently matches. Only the listed pages were obtained. |
| IllusieTemkinGabber2014 / alt | Illusie, Luc and Temkin, Michael (2014). [Exposé X: Gabber's modification theorem (log smooth case)](https://www.numdam.org/item/AST_2014__363-364__167_0/) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Theorem3.5(ii),(iii), printedp.202/PDF37; surrounding proof pp.202–205; published corrections on p.212/PDF47. | For the perfect field application, the base field need not be changed and a generically separable, hence generically étale, projective alteration of prime-to-prescribed-ell degree can be chosen. The source's existing end-of-chapter correction is recorded; it does not obstruct the application. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| KatzAffine1993 / katz | Katz, Nicholas M. (1993). [Affine cohomological transforms, perversity, and monodromy](https://web.math.princeton.edu/~nmk/old/ACT.pdf) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Corollary3.4.3, p.182/PDF35, with hypotheses and proof chain §§3.0–3.5; characteristic scope at the §II/§III transition also checked. | For an unramified map of a smooth affine variety to affine space, suitable hyperplanes preserve irreducibility of a specified finite étale cover. The paper's f=0 and closed immersion fit. Only one cover per integer n is kept connected; no infinite simultaneous Bertini assertion is imported. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| MilneAlgebraicGroups2017 / milne | Milne, James S. (2017). [Algebraic Groups](https://www.jmilne.org/math/CourseNotes/iAG200.pdf) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Author manuscript version2.00, Theorem7.35 and proof, printed/PDFpp.123–124. | Representability of the fppf quotient by an algebraic subgroup of a quasi-projective algebraic group and faithful flatness of the quotient map apply to the possibly nonreduced subgroup A[n]^0. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| SpiessSzamuelyAlbanese2003 / ss | Spieß, Michael and Szamuely, Tamás (2003). [On the Albanese map for smooth quasi-projective varieties](https://arxiv.org/abs/math/0009017) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; §§3–4, generalized Albanese/transfers and the boundary divisor character lattice; Theorem1.2 and §6 proof; Remark5.3. | Semiabelian Albanese and Suslin compatibility, the torus character lattice of algebraically trivial boundary divisors, and the full torsion isomorphism over an algebraic closure of a finite field under the stated compactification assumptions. Proper targets meet those assumptions. Remark5.3 gives an earlier prime-to-p torsion-surjectivity method. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| StacksBertini0FD50G4F / stacks | The Stacks Project Authors (2026). [The Stacks Project: Tags 0FD5 and 0G4F](https://stacks.math.columbia.edu/tag/0FD5) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Tags0FD5 and0G4F, complete statements and supplied proofs in downloaded HTML. | High-degree linear systems through a finite subscheme and irreducibility of general sections. The paper checks finite-base and codimension conditions and the required nonvanishing differentials at the marked points. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| SuslinVoevodskySingular1996 / sv | Suslin, Andrei and Voevodsky, Vladimir (1996). [Singular homology of abstract algebraic varieties](https://www.math.ias.edu/vladimir/sites/math.ias.edu.vladimir/files/singular_homology_published.pdf) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Theorem3.1 and complete local proof, printedpp.65–66/PDF5–6; reduced boundary and normal-base/good-compactification hypotheses checked. | The zeroth Suslin homology of the smooth affine curve used here is the relative Picard group with reduced boundary. The curve completion over the algebraically closed field satisfies the stated hypotheses. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| WalkerMorphic2007 / walker | Walker, Mark E. (2007). [The morphic Abel–Jacobi map](https://doi.org/10.1112/S0010437X07002278) | VERIFIED_WITH_RECORDED_SOURCE_CITATION_AND_VARIABLE_CORRECTIONS; Example5.5, Theorem5.7 including proof and correspondence functoriality, Corollary5.9, Theorems6.1–6.2 and entire nearest proof, Corollary6.3; printedpp.928–934/PDF20–26. | The Lawson/morphic Jacobian map factors through rational equivalence, is functorial for Chow correspondences, and equals Albanese on zero-cycles. Walker's existing elliptic product construction detects a homologically invisible Friedlander cycle. It is distinct from the coniveau Walker map. The Fri00b locator and Corollary6.3 variable slip are recorded. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| SuzukiFactorization2021 / suz-fac | Suzuki, Fumiaki (2021). [Factorization of the Abel–Jacobi maps](https://epiga.episciences.org/8881) | VERIFIED_WITH_LOCAL_SOURCE_FORMULA_CORRECTIONS; Theorem1.1, §2 complete proof through Corollaries2.5–2.6/PDF4–8, Remark2.7; proof-of-Lemma2.2 diagrams on p.6 visually inspected. | Hodge-theoretic construction of the regular surjective coniveau Walker map and its finite isogeny to the algebraic intermediate Jacobian. Corrections of a Tate twist and two cycle codimensions on p.6 are explicit in the audit. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| ACMVWalkerDescends2022 / acmv-w | Achter, Jeffrey D. and Casalaina-Martin, Sebastian and Vial, Charles (2022). [The Walker Abel–Jacobi map descends](https://doi.org/10.1007/s00209-021-02833-4) | VERIFIED_USED_LOCATORS; ADJACENT_SOURCE_INEQUALITY_CORRECTED; Introduction p.1801/PDF3; Theorem2.3 (credited there to Suzuki) and proof, p.1811/PDF13; adjacent Lemma3.1 proof p.1812/PDF14 inspected for source-scope comparison. | The kernel of the coniveau Walker map is divisible; in codimensions1,2 and top degree the relevant maps agree with the classical ones. The manuscript correctly uses Theorem2.3. An adjacent coniveau-support inequality typo is recorded separately and is not a proof input. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| OttemSuzukiEnriques2020 / os | Ottem, John Christian and Suzuki, Fumiaki (2020). [A pencil of Enriques surfaces with non-algebraic integral Hodge classes](https://arxiv.org/abs/1906.08994) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Lemmas2.3–2.7 and Theorem3.1 with proof, PDF4–8; Corollary4.2 and proof, PDF10. | The rational-coefficient Enriques-pencil member has CH0=Z, the required cohomology, a parity obstruction for algebraic one-cycles and an integral class with odd parity. The paper supplies its own Hilbert-scheme/parallel-transport passage to the geometric generic72-coefficient member; this additional passage was checked. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| SuzukiRemark2020 / suz-remark | Suzuki, Fumiaki (2020). [A remark on a 3-fold constructed by Colliot-Thélène and Voisin](https://arxiv.org/abs/1805.01067) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Theorem1.1, Proposition3.1, Lemma4.1, Corollary4.3 and nearest proofs PDF2–7; Remark4.5 on established stable birationality of Z4. | Torsion injectivity/universality of the Walker map with CH0-support at most3; nonprimitive Hodge-lattice exterior-product obstruction; prior stable invariance of the finite isogeny and torsion Abel–Jacobi kernels; Z4 stable invariance is recalled as known. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| SchoenExterior2000 / schoen-w | Schoen, Chad (2000). [On certain exterior product maps of Chow groups](https://doi.org/10.4310/MRL.2000.v7.n2.a4) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Theorem(0.2), complete hypotheses; §2 proof, printedpp.181–184/PDF5–8. | The exterior-product injection applies to a variety over the algebraically closed smaller field and an elliptic curve with j-invariant transcendental over it. The prescribed order-two point lies in a Q/Z direct summand, as required for the chosen element. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| AKMWFactorization2002 / akmw | Abramovich, Dan and Karu, Kalle and Matsuki, Kenji and Włodarczyk, Jarosław (2002). [Torification and factorization of birational maps](https://arxiv.org/abs/math/9904135) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Theorem0.1.1 and hypotheses, PDF1–2; final proof assembly in §4.3. | Weak factorization over an algebraically closed characteristic-zero field through blow-ups/down along smooth centres, with projective intermediate varieties when the endpoints are projective. This is the scope needed for the birational-invariance deductions. Statement and final proof assembly read; the complete toroidal factorization machinery was not independently reconstructed. The servedPDF's internal2024 date is recorded as a recompilation discrepancy, not a new arXiv research version. |
| BlochSrinivasCorrespondences1983 / bsdiag | Bloch, Spencer and Srinivas, Vasudevan (1983). [Remarks on correspondences and algebraic cycles](https://doi.org/10.2307/2374341) | ORIGINAL_LOCATOR_UNREAD_ACCESS_EXCEPTION; USED_FORM_REPROVED_AND_CHECKED; Proposition1 is the claimed original locator; original full text could not be opened. Publisher/JSTOR and IAS repository metadata inspected; the IAS record explicitly has no full text. | The needed decomposition MΔ=Z1+Z2, with supports D×X and X×S, was checked mathematically in the manuscript's full generic-point, finite-extension/norm, localization and support-resolution argument. No claim is made to have read the original proposition. Only original metadata is directly verified. Multiple publisher, author/institutional and focused source searches did not provide accessible original pages. The explicit user-authorized inaccessible-source exception applies; this must remain disclosed in REVIEW.md. |
| AyoubBarbieriViale2009 / abv-sheaf | Ayoub, Joseph and Barbieri-Viale, Luca (2009). [1-motivic sheaves and the Albanese functor](https://arxiv.org/abs/math/0607738) | VERIFIED_WITH_PREDECESSOR_CREDIT_AND_LOCAL_SOURCE_FORMULA_CORRECTIONS; Entire §1.3/PDF16–25, especially Lemma1.3.3, Corollary1.3.5, Proposition1.3.11 and Lemma1.3.12; §3.1/PDF47–49, especially Theorem3.1.4(a),(b); Remark3.3.6/PDF52. Proof formulas on PDF48–49 visually checked. | The large one-motivic étale category and Albanese reflection exist with the characteristic exponent inverted; π0 of the Chow sheaf is the Néron–Severi sheaf. Remark3.3.6 already defines the Chow-sheaf reflection and suggests its relation to Walker's morphic map. Two local proof formula slips are corrected in the audit. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| SaitoAbel1992 / saito-product | Saito, Hiroshi (1992). [Generalization of Abel's theorem and some finiteness property of zero-cycles on surfaces](https://www.numdam.org/item/CM_1992__84_3_289_0/) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Coefficient/product conventions p.296; Example1.11 pp.297–298; Lemma6.2.1, proof of Theorem6.2, Corollary6.3 and Remark6.4 pp.321–325; Lemma7.1.1 and full proof pp.326–328. Physical PDF8–11,34–41. | Earlier surface generation for the top-degree product relation in characteristic zero; connected-kernel family method; finiteness of the Abel–Jacobi kernel modulo A*H; endpoint identity for zero-cycles. Its Gr1 denominator is an intersection with H*H, so it does not by itself prove the paper's P=Walker assertion. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| FriedlanderRelative2000 / friedlander | Friedlander, Eric M. (2000). [Relative Chow correspondences and the Griffiths group](https://www.numdam.org/item/AIF_2000__50_4_1073_0/) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Conventions1.2 p.1075/PDF4; Theorem3.4 p.1082/PDF11; entire §5 proof pp.1093–1097/PDF22–26, including Proposition5.1. | Existence of a smooth sufficiently high-degree hypersurface with the required nonzero Lawson filtration quotient. The manuscript needs only existence, not an asserted numerical bound or a stronger general-member quantifier. This is the correct published locator behind Walker's Fri00b citation. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| MumfordZeroCycles1969 / mumford | Mumford, David (1969). [Rational equivalence of 0-cycles on surfaces](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1969e--0-cycles-Euclid.pdf) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; §2 theorem p.200/PDF6; Lemma3 p.201/PDF7; full differential-form argument pp.202–203/PDF8–9; title/received information inspected. | A family of rationally equivalent zero-cycles annihilates the induced holomorphic two-form. The manuscript writes the generic-point/supported-correspondence form for its elliptic rectangle. The journal year is1969;28November1968 is the communication date, not the publication year. The cited statement and its nearest argument were inspected; this is not a recursive verification of every theorem imported by that source. |
| MilneAbelianVarieties1986 / milne-av | Milne, James S. (1986). [Abelian varieties](https://www.jmilne.org/math/articles/1986b.pdf) | VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT; Theorem3.1 and Lemmas3.2–3.3, printedp.106/PDF4, personally viewed; nearby Corollaries3.6–3.9 pp.107–108 also inspected. | A rational map from a nonsingular variety to an abelian variety extends everywhere. Lemma3.2 supplies the properness/codimension-two part; Lemma3.3 supplies purity of the indeterminacy locus and cites Lang. Smooth source and abelian target in the manuscript fit exactly. The exact theorem and its nearest proof were visually read; the proof's imported Lang lemma was not separately reopened. |
| PetersIncidence2026 / peters-scope | Peters, Chris (2026). [Incidence equivalence, a survey](https://arxiv.org/abs/2607.22233) | VERIFIED_SCOPE_AND_DEFINITION_ONLY; Abstract/introduction, Definition3.2/PDF6, §§5.3–5.4/PDF9–11 and definition of the incidence quotient. arXiv version history opened. | Current scope comparison: incidence equivalence tests a cycle by all correspondences into Picard groups. It differs from the subgroup generated by images of Albanese kernels in paper08. No prior version of the rational-family counterexample was found in the inspected locators. Not a full audit of the survey's results or proof corrections; only the named definition and scope comparison were inspected. The arXiv submission date and internal document date differ and are both recorded. |
| BindaMericiSaitoLog2023 / bms-scope | Binda, Federico and Merici, Alberto and Saito, Shuji (2023). [Derived log Albanese sheaves](https://doi.org/10.1016/j.aim.2023.108936) | VERIFIED_SCOPE_AND_NAMED_LOCATORS_ONLY; Abstract/introduction PDF1–2; §3.6, Proposition3.23/PDF22; adjacent Proposition3.24 and its proof/PDF23; arXiv history opened. | Scope comparison: characteristic-zero log/modulus Albanese objects and their maximal semiabelian quotient. This does not identify the integral all-characteristic subgroup generated by Albanese-kernel correspondences or supply the rational counterexample of paper08. No claim to have audited the full61-page construction or derived-category proofs. |
| SaitoIntermediate1979 / saito1979-scope | Saito, Hiroshi (1979). [Abelian varieties attached to cycles of intermediate dimension](https://doi.org/10.1017/S0027763000024855) | VERIFIED_SCOPE_AND_NAMED_LOCATORS_ONLY; Introduction pp.95–96; Definition1.1, Proposition1.2 and proof, §1.3 pp.97–101; Definition3.1, Proposition3.4 and Theorem3.6 with local arguments pp.108–111. | Earlier regular-homomorphism and Picard/incidence-quotient framework in arbitrary characteristic. The incidence kernel is defined by all correspondences into divisor groups, not by the paper's generating family relation. This is a scope and credit comparison only. No full audit of all25pages; the quoted framework and incidence definition, with the local arguments, were inspected. |
| GhoshKrishnaNormal2023 / ghosh-krishna | Ghosh, Mainak and Krishna, Amalendu (2023). [Zero-cycles on normal projective varieties](https://doi.org/10.1017/S1474748022000032) | VERIFIED_EXACT_SCOPE_AND_NEAREST_ARGUMENT; arXiv2012.11249v3, Theorem1.7/PDF4 and full nearest argument §§9.1–9.2/PDF38–42, including Lemmas9.1–9.3; version history and publisher metadata opened. The arXiv title is Zero-cycles on normal varieties. | Full torsion, including the p-primary part, of Suslin homology maps isomorphically to the Serre semiabelian Albanese when U embeds in a smooth projective X. The candidate accurately identifies this compactifiable predecessor; it does not replace the proof for arbitrary smooth affine or separated parameter spaces. Downloaded by the fresh referee /root/recover_archive; independently read and rehashed by this citation worker. Imported Theorem7.3 and deeper surface results were not independently reproved. The smooth projective compactification and semiabelian target are essential to this scope comparison. |
| BindaKrishnaSuslin2023 / binda-krishna-scope | Binda, Federico and Krishna, Amalendu (2023). [Suslin homology via cycles with modulus and applications](https://doi.org/10.1090/tran/8815) | VERIFIED_SCOPE_AND_NAMED_ARGUMENT; PUBLISHER_METADATA_VERIFIED; arXiv2202.06808v2, §1.1 definition of reduced modulus pair, Theorem1.4/PDF3, and complete §3.6 proof/PDF19; arXiv history opened. AMS publisher search result supplies journal metadata; direct DOI open returned an internal error. | Full-torsion Suslin–Albanese isomorphism is stated for U=X minus D, where X is smooth projective and D is a reduced effective Cartier divisor. The target is the Serre semiabelian Albanese. The positive-characteristic proof uses the reduced-modulus comparison, so the compactification hypothesis remains and does not subsume arbitrary affine parameters. Downloaded by /root/recover_archive; independently read and rehashed here. This is a scope comparison, not a proof input or a complete audit of the paper. Journal metadata is verified from the AMS primary search extract and author institutional record; the locally inspected mathematical text is arXivv2. |

### Search and provenance limits

Among the inspected sources, the starting elliptic Lawson obstruction, the one-motivic Chow-sheaf object, Saito's characteristic-zero surface/connected-kernel methods, and Suzuki's finite torsion obstructions are prior work. The exact integral parameter comparison, the generated-quotient interpretation, the rational exceptional-divisor realization and its full stated range, and the specified full-defect deductions were not located as already stated in the bounded search. This is a literature comparison, not proof of global novelty.

Web open returned inaccessible/internal-error. Domain-restricted indexed searches surfaced an all-works listing and unrelated Albanese-geometry material, but no matching rational-family or integral-parameter theorem. Native full-index query not completed; absence of indexed hits is not evidence that no matching work exists.

Source copies are outside deliverables. SHA256/page provenance and exact versions: WAITING/papers/08_albanese_equivalence/SOURCE_PROVENANCE.json. Source slips and their corrected formulas: the same paper's CITATION_AUDIT.md and record/EXTERNAL_SOURCE_CORRECTIONS.json. Uploaded same-project index overlaps are provenance leads, not independent proofs or RH inputs.

<!-- PAPER08_CITATIONS_END -->


## Paper08: post-freeze stronger-range and independent-proof sources

Recorded 2026-12-07T02:10:43+00:00. The preceding79 TSV rows and all preceding Markdown/BibTeX bytes are preserved. This block adds17 records. These checks supplement the accepted manuscript hash5fe08fab7cb0a2bb096ce5b359a38c73373d197c4fb0da4d04a07c1cfb766752; a later strengthened manuscript needs its own literal-citation check. No second protected worker received proof or source hints.

The global catalog includes direct inputs, historical alternatives, and actual inspected comparison sources. “Verified” applies only to the named locators. The MS web text was read but no local PDF is available; Schoen2002 original mathematics remains uninspected, with explicit restatement credit through Scavia. Native Hexagon access remains unavailable, so indexed results do not prove absence.


### TotaroInfiniteChow2016 — Complex varieties with infinite Chow groups modulo 2

- **Citation:** Totaro, Burt (2016). Complex varieties with infinite Chow groups modulo 2. https://doi.org/10.4007/annals.2016.183.1.7
- **Version/date:** Published2016; arXiv1502.02071v1 only,6February2015; history opened; 2015-11-25 (online); 2016 (volume).
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Complete mathematical §§1–3, printed pp364–374; Corollary0.2 p364; countable function-field setup §1 p365; Proposition2.2, Lemma2.3, Theorem3.1, Lemmas3.2–3.3. Actual page images369,371–373 additionally inspected.
- **Claim/use:** Infinite CH²(A)/ell for the generic principally polarized abelian threefold, including over a countable algebraic closure of the level-moduli function field. Cor0.2 already supplies the fourfold ordinary-Chow torsion exterior-product construction. It does not assert survival modulo every Albanese-kernel relation. Decision: MAIN_SEED_INPUT_WITH_EXPLICIT_PRIOR_CREDIT.
- **Limits:** Local formula and descent defects have exact repairs in TOTARO_SOURCE_PROOF_REPAIR_v3.md (845a5925...). Referee accepted v3; v1 and v2 remain preserved. Bloch–Esnault, Hain, Borel, and the Lefschetz-standard-conjecture input are imported, not independently re-proved. No erratum found in bounded publisher/author search.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - Totaro_infinite_Chow_2016.pdf: 366417 bytes; SHA256 935c2781799c9b9243ff69ca528061990abf6ffd1f2e55ae61682c94c86b9341; fresh_download; https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n1-p07-p.pdf.
  - Totaro_infinite_Chow_2016.txt: 33823 bytes; SHA256 36b48da4b50b1f50d1b2f3073d313d2730dbd1b6700813adb4c3d80133e46498; derived_text_from_named_primary; https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n1-p07-p.pdf.

### MerkurjevSuslinK1983 — K-cohomology of Severi–Brauer varieties and the norm residue homomorphism

- **Citation:** Merkurjev, Alexander S. and Suslin, Andrei A. (1983). K-cohomology of Severi–Brauer varieties and the norm residue homomorphism. https://doi.org/10.1070/IM1983v021n02ABEH001793
- **Version/date:** English translation1983; Russian original1982; 1983.
- **Actual check:** VERIFIED_PRIMARY_WEB_STATEMENT_AND_SECTION_TEXT; LOCAL_PDF_UNAVAILABLE. English primary PDF, §18, printed pp338–339 / physicalPDF32–33; Corollary18.1 and §§18.2–18.4 primary text actually read through web retrieval.
- **Claim/use:** For a smooth projective variety over an algebraically closed or finite field and an invertible integer n, CH²[n] is finite. Thus CH²(A_Qbar)[ell] is finite for the characteristic-zero threefold used here. §18.4 supplies the coefficient/coniveau description used in the Totaro repair. Decision: MAIN_FINITE_TORSION_INPUT.
- **Limits:** Local PDF download failed (HTML or503), and screenshot calls returned only text placeholders. No PDF hash or visual formula check is claimed. The hashed artifact is an actual primary-web text retrieval, not a PDF. Cor18.1 wording was directly read; OCR incompleteness limits some §18 formulas. The norm-residue theorem is imported, not re-proved.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - Merkurjev_Suslin_1983_web_primary_extract.json: 24549 bytes; SHA256 6ce5d34dd9ac594d643b05037f3d6a41d3093dbfb28340a3dda29f43dac05e3e; PRIMARY_WEB_TEXT_EXTRACT_NOT_A_PDF; https://www.mathnet.ru/links/200c3da5ab8bec1f54d746fe993ce400/im1657_eng.pdf.

### WlodarczykResolution2005 — Simple Hironaka resolution in characteristic zero

- **Citation:** Włodarczyk, Jarosław (2005). Simple Hironaka resolution in characteristic zero. https://doi.org/10.1090/S0894-0347-05-00493-5
- **Version/date:** Published2005; additional author manuscript dated27January2010; 2005-07-13 (online).
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Published Theorem1.0.2 p781/PDF3 and Theorem1.0.3 p782/PDF4; §2.4 and Proposition2.5.1 pp786–788/PDF8–10; final assembly §§5.5–5.6 p818/PDF40, opening §§5.7–5.8 p819/PDF41. Author2010 version title and Theorems1.0.2–1.0.3 PDF2–3 checked separately.
- **Claim/use:** Embedded resolution in a smooth characteristic-zero ambient variety uses smooth centers, is unchanged on the original smooth locus, and makes the strict transform smooth. Applied in projective space, the ambient remains smooth projective and rational. Decision: RATIONALIZATION_AND_COMPACTIFICATION_INPUT.
- **Limits:** Published PDF downloaded earlier by referee, independently read and rehashed here. The detailed resolution algorithm in §§3–4 is imported rather than independently reconstructed. The2010 author version is an additional version of the same work, not a second published theorem.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - Wlodarczyk_embedded_resolution_2005.pdf: 544827 bytes; SHA256 bb2d56aa9b250c1aecaabbd053efa0f49ffa315d88e414fc4fbed0a2d65abf2f; downloaded_primary; https://www.math.purdue.edu/~wlodarcz/singularities/Resolution.pdf.
  - Wlodarczyk_embedded_resolution_2005.txt: 129959 bytes; SHA256 9520627f203017c78976759e72f379073b4de959768f181241440fe68b4a2aaa; derived_text_from_named_primary; https://www.math.purdue.edu/~wlodarcz/singularities/Resolution.pdf.
  - Wlodarczyk_simple_Hironaka_2010.pdf: 329184 bytes; SHA256 db5e2913958918ec648af16227943fd8079c0448bc03ed8c59550aacef9c2421; fresh_download; https://www.math.purdue.edu/~wlodarcz/Hiron-Complexity/complexity.pdf.
  - Wlodarczyk_simple_Hironaka_2010.txt: 103601 bytes; SHA256 482104a09332e2fbae0006e43d7c15aebc00c99a2d44b970ab00928220402cfe; derived_text_from_named_primary; https://www.math.purdue.edu/~wlodarcz/Hiron-Complexity/complexity.pdf.

### DeJongAlterations1996 — Smoothness, semi-stability and alterations

- **Citation:** de Jong, Aise Johan (1996). Smoothness, semi-stability and alterations. https://www.numdam.org/item/PMIHES_1996__83__51_0.pdf
- **Version/date:** Published primary facsimile; 1996.
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Theorem4.1 and Remark4.2 printedp66/PDF17; opening proof/reductions4.3–4.10 pp66–67.
- **Claim/use:** Over a perfect field the alteration can be generically étale; its source has a regular projective compactification, which is smooth over the perfect field. This matches the imported input in the independent proof of integral Albanese descent. Decision: FROZEN_INDEPENDENT_PROOF_INPUT.
- **Limits:** The cited statement and opening proof reductions were personally read after the independent proof froze. The complete alteration construction is not re-proved or claimed fully audited.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - deJong_alterations_1996.pdf: 5538966 bytes; SHA256 9e4e7dab2525e9a0fb0820752434c5a168914873b6118f5a967fcccae257ffb7; fresh_download; https://www.numdam.org/item/PMIHES_1996__83__51_0.pdf.
  - deJong_alterations_1996.txt: 113662 bytes; SHA256 2e5161854dbc4d7d20175ae5b03f5dd8dee9a842748bfa3c738ea01fc045f612; derived_text_from_named_primary; https://www.numdam.org/item/PMIHES_1996__83__51_0.pdf.

### MilneAbelianVarieties1998 — Abelian varieties

- **Citation:** Milne, James S. (1998). Abelian varieties. https://www.jmilne.org/math/CourseNotes/AV110.pdf
- **Version/date:** Version1.1,27July1998; 1998-07-27.
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Version1.1 title/date; Theorem3.2 and Lemma3.3 complete proofs, printedpp16–17/PDF18–19; Lemma3.9 and Proposition3.10 complete proofs printedpp18–19/PDF20–21.
- **Claim/use:** Extension of rational maps to abelian varieties and rigidity/factorization used in the independent proof. The correct physical pages for Lemma3.9/Prop3.10 are20–21; the frozen independent report says19–20. Decision: FROZEN_INDEPENDENT_PROOF_INPUT.
- **Limits:** Author course notes, distinct from the already registered1986 chapter. The frozen report is not edited; its one-page physical-locator discrepancy is disclosed here.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - Milne_AV110_1998.pdf: 1143426 bytes; SHA256 d67f407faffaea329565f000ba33923a29778d28c29a4fd0e0d808a8fa816e4c; fresh_download; https://www.jmilne.org/math/CourseNotes/AV110.pdf.
  - Milne_AV110_1998.txt: 276762 bytes; SHA256 ff2869bed43075e279219c838f01848f786a344c92391cc66a03f0e85af72c52; derived_text_from_named_primary; https://www.jmilne.org/math/CourseNotes/AV110.pdf.

### StacksProjectiveBlowup02TX0FVA — The Stacks Project: projective bundle and blow-up formulas

- **Citation:** The Stacks Project Authors (2026). The Stacks Project: projective bundle and blow-up formulas. https://stacks.math.columbia.edu/tag/02TX
- **Version/date:** Live primary HTML pinned by hashes; 2026-12-07 (access).
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Tag02TX/Lemma42.36.2 and Tag0FVA/Lemma42.59.11, complete statements and proofs as served during this run.
- **Claim/use:** Integral projective-bundle decomposition and the precise blow-up excess/intersection identity. Tag0FVA is not mislabelled as the entire Chow-group blow-up decomposition. Decision: FROZEN_INDEPENDENT_PROOF_INPUT.
- **Limits:** Live text pinned by hashes. Tag02TX localization paragraph incorrectly says k-cycle; the class has dimension k+r−1. This local dimension correction leaves the formula and induction valid. Numbering is access-version dependent; tags are stable locators.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - Stacks_02TX.html: 19175 bytes; SHA256 cae2c878ac1e2e5c1e0b6d8b63d3d15c5a260f9911ca1afede7e4be32488f59f; fresh_download; https://stacks.math.columbia.edu/tag/02TX.
  - Stacks_0FVA.html: 16331 bytes; SHA256 72f72fc5d19872db2ac10b6a98d05683b6088874c609f2619179ccb694f1db1b; fresh_download; https://stacks.math.columbia.edu/tag/0FVA.

### ACMVRegular2023 — A functorial approach to regular homomorphisms

- **Citation:** Achter, Jeffrey D. and Casalaina-Martin, Sebastian and Vial, Charles (2023). A functorial approach to regular homomorphisms. https://doi.org/10.14231/AG-2023-003
- **Version/date:** Author final version; arXiv1911.09911v2,12October2022; first22November2019; 2023.
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Author final version §§7.2–8.2, PDF28–31: Lemma7.6, Theorems7.7/7.9, Proposition7.13, Theorem8.1 and Proposition8.2, with nearby proofs; arXiv history opened.
- **Claim/use:** Relative regular homomorphisms/algebraic representatives and codimension-two torsion/Tate-module results are relevant background, but do not identify the manuscript quotient P with an algebraic representative. Decision: SCOPE_COMPARISON_IN_FROZEN_INDEPENDENT_PROOF.
- **Limits:** Only the named sections and arguments were personally read, not all40 pages or every imported comparison theorem.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - ACMV_regular_2023.pdf: 384810 bytes; SHA256 5d290d53221c243434624865deeb545faf228e395b364ba3e15f7484ce708f23; fresh_download; https://www.math.colostate.edu/~achter/math/algrep1022.pdf.
  - ACMV_regular_2023.txt: 131210 bytes; SHA256 7dbff7402c1f35f999465f213e5370716bd1b6de50e7160f5a7760097642b5f0; derived_text_from_named_primary; https://www.math.colostate.edu/~achter/math/algrep1022.pdf.

### SchoenNonrepresentability1993 — On Hodge structures and non-representability of Chow groups

- **Citation:** Schoen, Chad (1993). On Hodge structures and non-representability of Chow groups. https://www.numdam.org/article/CM_1993__88_3_285_0.pdf
- **Version/date:** Published primary facsimile; 1993.
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Introduction/Theorems0.3–0.8 pp285–289/PDF2–6; Definitions1.5–1.6 p291/PDF8; Lemma1.8, Proposition1.10 and Lemma1.11 with proofs pp291–294/PDF8–11; Corollary1.17 p295/PDF12.
- **Claim/use:** Prior non-representability/weak-representability results and generic-point methods. Some stated consequences depend on generalized Hodge conjectures. No theorem identifying the present quotient by all generated Albanese relations was found in the inspected passages. Decision: BOUNDED_PRIORITY_COMPARISON.
- **Limits:** The named early sections were read; no complete-paper or exhaustive-priority claim is made. Conditional results remain conditional.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - Schoen_nonrepresentability_1993.pdf: 2572989 bytes; SHA256 fb312aae14dbdb6cef4086137a0fd5af9e7c8c1f43b4960cad13ae8387c17344; fresh_download; https://www.numdam.org/article/CM_1993__88_3_285_0.pdf.
  - Schoen_nonrepresentability_1993.txt: 60861 bytes; SHA256 11c2e90e8386bc01efec15e5f4240dc11a28c3db89fe7b9e72cc3ea3939c2a67; derived_text_from_named_primary; https://www.numdam.org/article/CM_1993__88_3_285_0.pdf.

### KahnRegular2021 — On the universal regular homomorphism in codimension 2

- **Citation:** Kahn, Bruno (2021). On the universal regular homomorphism in codimension 2. https://doi.org/10.5802/aif.3408
- **Version/date:** Author manuscript; arXiv2007.07592v1,15July2020; 2021.
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Entire five-page author manuscript, including Lemmas1–2 and proofs, Remarks2–3, and Conjecture1 on authorPDF4; arXiv history opened.
- **Claim/use:** Universal regular homomorphisms in codimension2 and the generic-abelian-threefold times elliptic-curve example are explicit prior context. Conjecture1 asks for failure of a universal regular homomorphism in codimension3; the paper08 quotient-survival argument neither assumes nor settles that conjecture. Decision: BOUNDED_PRIORITY_AND_TERMINOLOGY_COMPARISON.
- **Limits:** Published metadata verified; mathematical text read is the author manuscript. Universal regular homomorphisms are not silently identified with P.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - Kahn_regular_2021.pdf: 365536 bytes; SHA256 bdc03c48fc224b45dcc17f55be849fc0304f30bb70faeaebbf531efe111f3460; fresh_download; https://webusers.imj-prg.fr/~bruno.kahn/preprints/Murre-regular3.pdf.
  - Kahn_regular_2021.txt: 10887 bytes; SHA256 f76ddeec547031067074f136889e9c343ba9d9a895173cc1940cad27472037ef; derived_text_from_named_primary; https://webusers.imj-prg.fr/~bruno.kahn/preprints/Murre-regular3.pdf.

### ACMVAlbaneseBaseChange2026 — A complete answer to Albanese base change for incomplete varieties

- **Citation:** Achter, Jeffrey D. and Casalaina-Martin, Sebastian and Vial, Charles (2026). A complete answer to Albanese base change for incomplete varieties. https://doi.org/10.5802/aif.3721
- **Version/date:** Published2026; arXiv2210.05017v3,25June2024; first10October2022; 2026-03-26 (issue publication); 2025-06-17 (online first).
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Published introduction pp789–793/PDF2–6, main statements(A)/(B)/(C) referencing Theorems5.1,5.6,6.3; publisher dates and arXiv history.
- **Claim/use:** Separable base change, the L/K-image in purely inseparable base change, and smooth relative base change for incomplete varieties provide modern scope context. Decision: SCOPE_ONLY_NOT_A_MANUSCRIPT_PROOF_INPUT.
- **Limits:** Referee originally supplied a discovery-only lead. This worker subsequently downloaded and personally read the named primary introduction, but has not read complete proofs5.1/5.6/6.3. No inherited discovery is relabelled as a full proof check.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - ACMV_Albanese_base_change_2026.pdf: 1572818 bytes; SHA256 275d7fa1700b7cfa0c231054487a41eb0f6fe4208e592364c809da459be9a71f; fresh_download; https://aif.centre-mersenne.org/item/10.5802/aif.3721.pdf.
  - ACMV_Albanese_base_change_2026.txt: 91203 bytes; SHA256 fe74e32c504b579474352cd7654c52a6690cfea8a4ae72edc265d8b3816ccf18; derived_text_from_named_primary; https://aif.centre-mersenne.org/item/10.5802/aif.3721.pdf.

### PeskineGrusonSecant2010 — The k-secant lemma

- **Citation:** Peskine, Christian (2010). The k-secant lemma. https://doi.org/10.4171/OWR/2010/27
- **Version/date:** Published workshop report; 2010.
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Joint-work attribution to Laurent Gruson and opening statement, printedp1593/PDF21 of the complete Oberwolfach report.
- **Claim/use:** A general projection of a smooth complex n-fold in P^(2n+1) to P^(2n) has only finitely many ordinary double points, defined as two transverse branches. This supports the frozen independent eightfold construction. Decision: HISTORICAL_INDEPENDENT_ROUTE_SUPERSEDED_BY_N_PLUS_2_CONSTRUCTION.
- **Limits:** The primary research report states this classical fact without a complete proof. No full proof is claimed here; the later root rationalization uses the fully inspected Stacks finite-projection lemmas instead.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - Peskine_Gruson_k_secant_2010.pdf: 446722 bytes; SHA256 323aeb36e0ab4972e86825b984ecf5c0ca5bf9844306fce70a68d1a16888dfcb; downloaded_primary; https://publications.mfo.de/bitstream/handle/mfo/3185/OWR_2010_27.pdf?isAllowed=y&sequence=1.
  - Peskine_Gruson_k_secant_2010.txt: 122684 bytes; SHA256 d69d3a6d865951a1ccc2d3bf72770722db98850794dea894b773005a65d38b30; derived_text_from_named_primary; https://publications.mfo.de/bitstream/handle/mfo/3185/OWR_2010_27.pdf?isAllowed=y&sequence=1.

### EncinasHauserResolution2002 — Strong resolution of singularities in characteristic zero

- **Citation:** Encinas, Santiago and Hauser, Herwig (2002). Strong resolution of singularities in characteristic zero. https://doi.org/10.1007/PL00012443
- **Version/date:** arXivmath/0211423v1 only,27November2002; 2002-12-31 (publisher date).
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. arXivmath/0211423v1 pp1–3: complete strong-resolution formulation and proof overview; publisher metadata and arXiv history opened.
- **Claim/use:** An alternative embedded-resolution statement with smooth/regular centers and unchanged smooth locus in characteristic zero. Decision: ALTERNATIVE_BACKGROUND_IN_FROZEN_INDEPENDENT_PROOF.
- **Limits:** No full resolution-algorithm verification is claimed. Włodarczyk2005 is the direct rationalization input. Publisher metadata verified, local mathematical text is arXivv1.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - Encinas_Hauser_strong_resolution_2002.pdf: 241739 bytes; SHA256 b6c3b43058a6ccf62ee2053094d5b2d2d34a9418132650ac7c0c8ced5173963e; downloaded_primary; https://arxiv.org/pdf/math/0211423v1.
  - Encinas_Hauser_strong_resolution_2002.txt: 74475 bytes; SHA256 790a817d308d9c0cf55c7ce3d07546854e278a93d0c3a2381c102d54ec850c03; derived_text_from_named_primary; https://arxiv.org/pdf/math/0211423v1.

### StacksFiniteProjectionNormalization — The Stacks Project: finite projection and normalization

- **Citation:** The Stacks Project Authors (2026). The Stacks Project: finite projection and normalization. https://stacks.math.columbia.edu/tag/0B1P
- **Version/date:** Live primary HTML pinned by hashes; 2026-12-07 (access).
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Complete proofs of Tags0B1P/Lemma43.23.1,0B1Q/Lemma43.23.2(1), and035Q/Lemma29.55.5(4).
- **Claim/use:** Projection from a point outside a projective variety is finite; if dimX<N−1, a suitable general projection is an isomorphism near a chosen smooth point and hence birational. Iteration gives a finite birational hypersurface image. A dominant morphism from a normal variety uniquely factors through normalization. Decision: EXACT_PRIMARY_SUPPORT_FOR_N_PLUS_2_RATIONALIZATION.
- **Limits:** All dimensional hypotheses are explicitly applied at each projection. Live primary HTML is pinned by hashes. No exhaustive novelty claim follows from these standard lemmas.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - Stacks_0B1P.html: 14585 bytes; SHA256 0436150f0073a11090982e4f90f0c05292745ba0563e7e9125d749f36dded46e; downloaded_primary; https://stacks.math.columbia.edu/tag/0B1P.
  - Stacks_0B1Q.html: 16396 bytes; SHA256 342a6f32755431f5dbffef9741f15b943999302e1dd47862863d5d1a7a74f471; downloaded_primary; https://stacks.math.columbia.edu/tag/0B1Q.
  - Stacks_035Q.html: 26531 bytes; SHA256 5e61b2665633f37a030a1848e08311c12ac0cc65f29292be7120c95cc56b86d1; downloaded_primary; https://stacks.math.columbia.edu/tag/035Q.

### ScaviaChowPrimes2024 — Varieties over Qbar with infinite Chow groups modulo almost all primes

- **Citation:** Scavia, Federico (2024). Varieties over Qbar with infinite Chow groups modulo almost all primes. https://doi.org/10.1112/jlms.12994
- **Version/date:** arXiv2307.05729v2,28January2024; first11July2023; published2024; 2024-09-20 (online); 2024-10 (issue).
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Full mathematical arXivv2 §§1–7/PDF1–16 and references; Theorem1.1 (Schoen), Theorem1.2 and Corollary1.4/PDF1–2; full final proof/PDF15–16. Actual page images2,5,11,13 additionally viewed; arXiv history and publisher metadata opened.
- **Claim/use:** For the Fermat cubic E/Q and any algebraically closed characteristic-zero F, CH²(E_F³)/ell is infinite for every prime ell>5. The ell≡1 mod3 case, includingell7, is credited to Schoen2002 and explicitly restated as Theorem1.1. Cor1.4 is prior ordinary-Chow exterior-product context. Decision: VERIFIED_EXPLICIT_FERMAT_ALTERNATIVE_AND_PRIORITY_CREDIT.
- **Limits:** Local mathematical source is arXivv2; journal PDF returned403. Local source-formulation corrections are separated in SCAVIA_SOURCE_CHECK.md. The new ell≡2 mod3 case imports Farb–Kisin–Wolfson and Schoen; these deep inputs are not independently re-proved. The proof of Cor1.4 asserts a stronger natural mod-ell injection than follows formally from Schoen0.2 alone; its necessity/possible extra torsion input remains separately scoped, and the manuscript uses its own finite-torsion tensor argument.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - Scavia_Chow_mod_primes_2024.pdf: 300559 bytes; SHA256 d0853e4e4592c733b23f59378a4fe7776b27c8f76b0152a9e8225fdfa537b1e6; downloaded_primary; https://arxiv.org/pdf/2307.05729v2.
  - Scavia_Chow_mod_primes_2024.txt: 48159 bytes; SHA256 3a1cc2ee12839bd4dac7996793760a534006202d5de849b80b54110e8a2633b7; derived_text_from_named_primary; https://arxiv.org/pdf/2307.05729v2.

### SchreiederGriffithsTorsion2025 — Infinite torsion in Griffiths groups

- **Citation:** Schreieder, Stefan (2025). Infinite torsion in Griffiths groups. https://doi.org/10.4171/JEMS/1419
- **Version/date:** Published2025; arXiv2011.15047v4,28January2022; first30November2020; 2024-01-15 (online); 2025 (volume).
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Published introduction §§1.1–1.4 pp2571–2575/PDF1–5, Theorems1.1/1.3, Corollaries1.2/1.4 and proof outline; arXiv history.
- **Claim/use:** Infinite2-torsion in the third Griffiths group of an Enriques surface times a very general genus3 Jacobian, and an exterior-product injection modulo algebraic equivalence. The quotient is explicitly Griff or CH/algebraic equivalence, not the manuscript quotient by generated Albanese relations. Decision: BOUNDED_CURRENT_LITERATURE_COMPARISON.
- **Limits:** Introduction and argument outline only; the complete refined-unramified-cohomology proof was not audited and is not an input.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - Schreieder_Griffiths_torsion_2025.pdf: 438439 bytes; SHA256 1aec2eb3941265e3df30f78779eb3fc65ccc6f7fb655f83bccab3b11dd089d53; downloaded_primary; https://ems.press/content/serial-article-files/50379?nt=1.
  - Schreieder_Griffiths_torsion_2025.txt: 75145 bytes; SHA256 94624b2bdca1ab6d7d0ef10605e7a03eca936b2f59b5ecf5896b86ce4ff625ed; derived_text_from_named_primary; https://ems.press/content/serial-article-files/50379?nt=1.

### ScaviaSuzukiCycleClass2023 — Noninjectivity of the cycle class map in continuous ell-adic cohomology

- **Citation:** Scavia, Federico and Suzuki, Fumiaki (2023). Noninjectivity of the cycle class map in continuous ell-adic cohomology. https://doi.org/10.1017/fms.2023.1
- **Version/date:** Published2023; arXiv2208.06713v2,14April2023; first13August2022; 2023.
- **Actual check:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT. Published introduction pp1–3; Lemma5.1 and full proof pp13–14; arXiv history.
- **Claim/use:** A prior fourfold product construction detects torsion in kernels of integral continuous ell-adic cycle maps. Lemma5.1 uses Schoen0.2 on the tensor product G⊗Qell/Zell. It does not prove the new quotient-survival statement. Decision: BOUNDED_CURRENT_LITERATURE_COMPARISON.
- **Limits:** The named theorem statements and Lemma5.1 argument were read, not the entire paper. In Lemma5.1 the intermediate coefficient/base-change paragraph writes X where Y is required, before defining X=Y×E; the correction is recorded separately and has no effect on the tensor construction.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.
  - Scavia_Suzuki_cycle_class_2023.pdf: 501493 bytes; SHA256 4d198716fe3ca00e2370c83715f07ee8efae2c2a01293d54c0b26ed96eca0ad6; downloaded_primary; https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C4896E533EC0105713815D0195C48A3B/S2050509423000014a.pdf/noninjectivity_of_the_cycle_class_map_in_continuous_ell_adic_cohomology.pdf.
  - Scavia_Suzuki_cycle_class_2023.txt: 69867 bytes; SHA256 639e38f21b28195075e32c40f8cbe7704e706083f9223e3bee1aca8b55bc99c2; derived_text_from_named_primary; https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C4896E533EC0105713815D0195C48A3B/S2050509423000014a.pdf/noninjectivity_of_the_cycle_class_map_in_continuous_ell_adic_cohomology.pdf.

### SchoenChowModN2002 — Complex varieties for which the Chow group mod n is not finite

- **Citation:** Schoen, Chad (2002). Complex varieties for which the Chow group mod n is not finite. https://doi.org/10.1090/S1056-3911-01-00291-0
- **Version/date:** Published2002; original mathematical text unavailable in this run; 2002.
- **Actual check:** VERIFIED_PRIMARY_METADATA; ORIGINAL_MATHEMATICAL_LOCATOR_UNINSPECTED; RESTATEMENT_INSPECTED. Original theorem locator0.2(i) inherited through Scavia2024 Theorem1.1 and its references. Author institutional metadata actually opened; original mathematical PDF access failed.
- **Claim/use:** The explicit Fermat-cubic triple-product result for primes ell≡1 mod3 is expressly credited to Schoen in both independently inspected Totaro2016 introduction and Scavia2024 Theorem1.1. Decision: PRIORITY_CREDIT_WITH_EXPLICIT_ORIGINAL_ACCESS_LIMIT.
- **Limits:** Original proof and theorem page were NOT personally inspected. AMS local request403 and primary web open internal error; the dated Duke author list has no PDF. Do not label this an original-source proof check or infer a PDF hash. The directly inspected mathematical source is Scavia Theorem1.1.
- **Evidence:** WAITING/papers/08_albanese_equivalence/record/STRONGER_RANGE_CITATION_ADDENDUM.md; checked 2026-12-07T02:10:43+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.


### ColliotTheleneSchreiederDivisibility2026 — Divisibility phenomena in motivic Bloch–Ogus theory

- **authors:** Colliot-Thélène, Jean-Louis and Schreieder, Stefan
- **publication_date:** 2026-05-21 (arXiv); 2026-05-22 (PDF date)
- **version:** arXiv2605.22494v1 only; author PDF dated22May2026
- **canonical_url:** https://arxiv.org/abs/2605.22494
- **status:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT
- **inspected_locators:** Introduction pp1–6, Lemma2.1 with proof pp6–7, AppendixA TheoremA.1 and complete proof pp30–31, CorollaryA.2 p32. Actual page31 image viewed. arXiv history opened.
- **verified_claim:** TheoremA.1 already proves nonvanishing of M⊗Qell/Zell for every subgroup of the generic genus3 Jacobian Chow group with finitely generated cokernel. Taking M to be the integral homological kernel gives an exact prior source for the homologically trivial tensor seed. It does not assert survival modulo all generated Albanese relations or the rational(n+2)-fold realization.
- **use_decision:** EXACT_RECENT_PRIORITY_FOR_TENSOR_EXTRACTION
- **limits:** Downloaded by referee and independently read/rehashed here. Source date22May2026 differs from URL21May and arXivsubmission21May; all are recorded. The proof incorrectly says Griff² has finite index in CH²/algebraic equivalence; the quotient is instead the finitely generated free cycle-class image, nonzero for a theta-square class. Deleting the unused finite-index claim repairs the proof. Only named sections were inspected, not the complete40-page motivic paper. No result settling the Fermat torsion-divisibility question is claimed.
- **Checker/date:** /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed; 2026-12-07T02:13:55+00:00.
- **Artifact:** ColliotThelene_Schreieder_divisibility_2026.pdf; 706260 bytes; SHA256 b5bee6f48365dbb903ec9acd12d78475bd9284062a51bbcde632fe0f150762c9.
- **Artifact:** ColliotThelene_Schreieder_divisibility_2026.txt; 161923 bytes; SHA256 fc44859712945e588baf7dac9ddd99f8abb80ccb9aac251fccf6a173f9cfe1c1.

**Additional existing-source credit, personally inspected:** Schoen2000, printedp185/PDF9, Proposition3.1, Lemma3.2 and complete proofs, Corollaries3.3–3.4 and their proofs. These already give the finite-torsion tensor extraction, projective-bundle propagation, and the explicit abelian-fourfold product. The p185 image was viewed. The new manuscript contribution is the all-relations quotient-survival step and the rational(n+2)-fold transfer. No Fermat-specific torsion-divisibility theorem was established; finite kernel is sufficient for the required infinitude. The prior96 TSV rows remain byte-for-byte unchanged.


# Paper09 source audit — appended7December2026 UTC
Existing97 entries are preserved byte-for-byte as the prefix. This append adds 39 sources. De Jong1996 reuses existing `DeJongAlterations1996`/`alb-dejong`; its new paper09 reading is recorded in the provenance file without changing that old row.
Current citation target: candidate03 SHA-256 `c95c540d2a82df99bd76de201bc2518f86899255cae7bb89b501ac2f122f4713`; all28 active keys covered. The final source inventory has44 scoped findings, including37 external-source corrections; known Demazure/Knop repairs and BMM paired-parameter ambiguity are not claimed as new errors.
The primary CM-Hodge chain is credited to OpenAI, van Hoften–Sempliner and Milne. Current Hexagon access succeeded for2610.00259v2. ArXiv/journal/current comparisons are bounded searches, not a proof of absence. Broe–Jiang is abstract-only context. AZ and VDB findings are version-specific. The original SGA6 rational specialization formulas were image-checked; its missing page580 is disclosed.

## Kleiman1969 — Steven L. Kleiman (1969)

**Geometry on Grassmannians and applications to splitting bundles and smoothing cycles**. [Primary source](https://www.numdam.org/item/PMIHES_1969__36__281_0/). Status: **VERIFIED_WITH_LOCAL_SOURCE_CORRECTION**.

**Inspected:** §§3–5,printed289–297/PDF10–18; Theorem5.2,Lemmas5.3–5.5,Theorem5.8 and proofs; pp296–297 and sign image viewed.

**Supported use:** Integral signed-cycle preparation with positive factorial, lower Chern classes hyperplane multiples, rank/global generation and all-characteristic smoothing in the needed dimension range. Lemma5.4 sign repaired in P09-EXT-01.

**Limits and attribution:** Cited passages and nearest arguments were read; no recursive verification of every imported theorem is claimed. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Kleiman_smoothing_1969.pdf — SHA-256 `4c4821e26183e640f9139184de7df69ef0cb744179091ee683d806d254386d6e`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## MilneHTS2026 — James S. Milne (2026)

**On the Hodge, Tate, and standard conjectures for abelian varieties**. [Author PDF dated5December2026](https://www.jmilne.org/math/xnotes/HTS.pdf). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** Theorem3.1 and §§3.4–3.5,PDF7–9; surrounding pp1–9 read.

**Supported use:** Full Tate algebraicity over finite fields deduced from CM Hodge and the corrected older Milne reduction; current§3.3 is applications, not the proof.

**Limits and attribution:** Pinned served PDF is5December2026, superseding the supplied29November locator. The dependence on the new CM-Hodge theorem is explicit; no zeta-zero hypothesis is imported. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Milne_HTS_20261205.pdf — SHA-256 `48ec29354695e1188bb16efbe10065dd132228709f7d80851e9b8c1a96de07b7`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## VanHoftenSempliner2026 — Pol van Hoften and Jack Sempliner (2026)

**The Hodge conjecture for CM abelian varieties**. [Hexagon2610.00259v2; history18October2026, banner15October](https://hexagonmath.org/2610.00259v2). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** TheoremI; complete25-page proof read, including the trace-field lemma, unitary Shimura arguments and Hazama reduction; title/provenance and version history opened.

**Supported use:** Rational Hodge conjecture for CM abelian varieties. Authors explicitly follow the OpenAI theorem. Nearest BMM,Liu,Hazama source arguments checked with recorded local repairs.

**Limits and attribution:** Native Hexagon access succeeded. Landing banner15October and v2 history18October are distinct; the initial audit date conflation is corrected. Imported deep results are checked at the relevant locators, not all recursively reproved. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/VanHoften_Sempliner_CM_2610_00259_v2.pdf — SHA-256 `9be30b902500875b75a47fc828e15f58291a1ea18b55fbeae8da9cc15a3005f9`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## OpenAICM2026 — OpenAI (2026)

**The rational Hodge conjecture for CM abelian varieties**. [6October2026 primary preprint](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026/paper.pdf). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** Theorem1.1 and pp1–4; Corollary6.7 and concluding§7,pp45–47 personally read. File downloaded by the independent worker and personally rehashed.

**Supported use:** Original CM-Hodge theorem and author credit. The alternative complete van Hoften–Sempliner proof supplies the audited argument used in the chain.

**Limits and attribution:** The entire53-page OpenAI proof was not independently replayed by this checker. Reading is limited to the exact stated pages; no kernel/formal replay claimed. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/independent_newton/OpenAI_CM_Hodge_Oct6_2026.pdf — SHA-256 `6e3e66a407773ad5091d4cb48d9b4dc55a69c58fb0948a88daf19f3bb21bf27b`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## MilneLefschetz1999 — James S. Milne (1999)

**Lefschetz motives and the Tate conjecture**. [Primary source](https://www.jmilne.org/math/articles/1999b.html). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** §6 printed66–72 and§7 printed72–76, including Theorem7.1 and complete deduction; primary author erratum also read.

**Supported use:** CM Hodge algebraicity implies Tate algebraicity for finite-field abelian varieties. The author correction requires a cofinal CM field containing an inert-at-p totally real extension of degree>2, giving d≥3 in Lemmas6.7/6.9.

**Limits and attribution:** Use the author’s existing corrections; they are not new findings here. A real inert cubic and compositum preserve the needed cofinality. Publisher pagination45–76 is used. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Milne_Lefschetz_motives_1999.pdf — SHA-256 `e2a6f3442051d7829d202c52e80f2d3f93bfb43eca38c06909df85e8eff24909`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## BroeFourfold2026 — Matt Broe (2026)

**The Tate conjecture for abelian fourfolds over finite fields**. [arXiv2608.28651v1](https://arxiv.org/abs/2608.28651v1). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** Theorem1.1 and complete25-page proof read, especially§§5–7; exceptional rank-three motive and cancellation checked.

**Supported use:** Codimension-two rational ℓ-adic Tate algebraicity for all abelian fourfolds over finite fields,ℓ≠p. The rank-three exceptional case uses a six-dimensional Weil-type lift with discriminant−1 and Markman.

**Limits and attribution:** No stronger fivefold Tate theorem is inferred; paper09 pulls its exceptional classes from fourfold factors. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Broe_Tate_fourfolds_2608_28651_v1.pdf — SHA-256 `43d4632d64ef53504665e944986894ab3cdb99dedcd7725ff8e49b2f2afd8dbd`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## BroeJiang2026 — Matt Broe and Ruofan Jiang (2026)

**The Tate conjecture for abelian fourfolds**. [arXiv2611.30237v1](https://arxiv.org/abs/2611.30237v1). Status: **ABSTRACT_AND_METADATA_ONLY**.

**Inspected:** Primary abstract and metadata only.

**Supported use:** The announced extension covers abelian fourfolds over finitely generated fields; it is newer context than the finite-field theorem needed here.

**Limits and attribution:** Full48-page proof not inspected; no main theorem relies on this source. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Broe_Jiang_Tate_2611_30237_v1.pdf — SHA-256 `2df366eb08319484d5c912f5f868715edc290f28cfff8b8ce12ab7d5bac33b8a`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## MarkmanWeil2025 — Eyal Markman (2025)

**Cycles on abelian 2n-folds of Weil type from secant sheaves on abelian n-folds**. [arXiv2502.03415v2,8June2025](https://arxiv.org/abs/2502.03415v2). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** Theorem1.5.1,Corollary1.6.1;§9.3 final proof and Lemmas9.3.8–11;§7.4.2,pp47–49,all six steps.

**Supported use:** The sixfold/discriminant−1/all imaginary-quadratic-field case used by Broe is covered. The deformation input is proved for abelian families in§7.4.2, rather than merely imported as general Conjecture7.3.9.

**Limits and attribution:** Not a full audit of all96 pages or every subsidiary derived-category calculation. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Markman_Weil_2502_03415_v2.pdf — SHA-256 `8155aa33870069b8381efe9a53adf091ce28a6a518311d768e0248abb2e675ba`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## Agugliaro2026 — Thomas Agugliaro (2026)

**Examples for the standard conjecture of Hodge type**. [Published version](https://ems.press/journals/dm/articles/14299434). Status: **VERIFIED_WITH_LOCAL_SOURCE_CORRECTIONS**.

**Inspected:** Theorems1.1/1.3,pp1–7;Proposition3.2 and proof,pp14–16;CM-type construction§5,pp19–27;imagesPDF2,15,23 viewed.

**Supported use:** Simple finite-field abelian examples with Tate classes not arising from Hodge classes on any CM lift; this is a class-lifting obstruction, not automatically an abstract variety-lifting obstruction. Full group-field and Hodge/valuation index repairs are recorded.

**Limits and attribution:** Submitted23February2024,accepted21August2025,published19January2026 according to publisher. Repaired local passages do not justify rejecting the construction. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Agugliaro_Hodge_type_2026.pdf — SHA-256 `2df0c9380e037c977b8efed2f764456c490d1e89e5f81a088741e086b93eaa81`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## HuZhang2026 — Runjie Hu and Siqing Zhang (2026)

**Non-liftable varieties via étale cohomology rings**. [arXiv2607.18588v1,20July2026](https://arxiv.org/abs/2607.18588v1). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** Theorem0.1,Proposition2.5 and all14 pages; first-page and p5 images personally viewed.

**Supported use:** Simply connected examples over the algebraic closure of F_p whose rational ℓ-adic cohomology rings have no Q-form; graph/quaternion configuration and recovery from the blow-up ring checked.

**Limits and attribution:** The rejected p≥17 objection confuses the algebraic closure with F_p. No defect found in the cited proof. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Hu_Zhang_nonliftable_2607_18588_v1.pdf — SHA-256 `070410c083054abf72c3fa1496825591ac6898205295d492b615dff8c15ed791`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## AchingerZdanowicz2016 — Piotr Achinger and Maciej Zdanowicz (2017)

**Some elementary examples of non-liftable varieties**. [Inspected arXiv1606.04027v1; published2017 metadata](https://arxiv.org/abs/1606.04027v1). Status: **VERIFIED_ARXIV_LOCATORS_WITH_SCOPED_REPAIRS**.

**Inspected:** Theorems2.1/3.1 and nearest proofs,§§1–4; all10 pages read. Exact images of§§2–3 inspected. Product-deformation and blow-up arguments pp6–9 read.

**Supported use:** Configuration/Frobenius blow-up predecessors; actual restricted homogeneous examples and nondegenerate incidence lifts are valid after the local corrections. General-ring frame proof and proper singular product-deformation repair are supplied.

**Limits and attribution:** Inspected proof version is arXivv1,13June2016. Published PAMS metadata is verified but journal PDF access failed403; do not extend v1 error findings to uninspected journal bytes. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Achinger_Zdanowicz_nonliftable_1606_04027.pdf — SHA-256 `576886e5f1f02460157a93eee379acc227b1791a3a183a57446e8845378374ea`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## BTLM1997 — Anders S. Buch and Jesper F. Thomsen and Niels Lauritzen and Vikram B. Mehta (1997)

**The Frobenius morphism on a toric variety**. [Primary source](https://sites.math.rutgers.edu/~asbuch/papers/frobtor.pdf). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** Theorem6 and the listed§4.3 alternatives; actual PDF9–10 images inspected.

**Supported use:** Exact non-Frobenius-liftability scope behind Achinger–Zdanowicz: listed maximal-parabolic cases and the simple type-A alternatives; no assertion for arbitrary products of projective spaces.

**Limits and attribution:** Only invoked scope and nearest stated deductions inspected, not every toric computation in the paper. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/BTLM_frobenius_1997.pdf — SHA-256 `1cbd3dda40410181b4a263e33a550fd26c75cca0d8a7505ea28aea37bae75a74`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## Demazure1977 — Michel Demazure (1977)

**Automorphismes et déformations des variétés de Borel**. [Primary source](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0039/LOG_0014.pdf). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** All eight original article pages179–186 personally viewed;Theorem2 printed182/PDF5,proof§§4–5.

**Supported use:** Rigidity of flag varieties in the relevant arbitrary-characteristic setting; exceptional-characteristic proof issues are addressed by Knop’s existing correction.

**Limits and attribution:** Archive PDF has a cover page. A different guessed GDZ article LOG0016 was rejected and is excluded from evidence. No first-discovery claim for the known correction. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Demazure_Borel_1977.pdf — SHA-256 `e3c7ca6580251ecb83671a58d1a1557226fd740355bbf8cbcf4e08df608b8ba1`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## KnopFlagCorrection — Friedrich Knop (1987)

**Über die Automorphismengruppe von Fahnenvarietäten**. [Two-page author-uploaded note; January1987 metadata](https://www.researchgate.net/profile/Friedrich-Knop/publication/238697565_Uber_die_Automorphismengruppe_von_Fahnenvarietaten/links/02e7e5262d8f48320d000000/Ueber-die-Automorphismengruppe-von-Fahnenvarietaeten.pdf). Status: **PRIMARY_WEB_READ_NO_LOCAL_BYTES**.

**Inspected:** Both pages of primary author-uploaded correction read through web PDF.

**Supported use:** Corrects the G2 short-root entry and the exceptional-characteristic representation argument in Demazure, preserving his all-characteristic conclusion.

**Limits and attribution:** Local download blocked403; no local PDF hash. January1987 is upload metadata, not independently established publication venue/date. Existing correction, not a new audit discovery. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** No local source hash claimed.

## RosslerSchroer2022 — Damian Rössler and Stefan Schröer (2022)

**Moret-Bailly families and non-liftable schemes**. [Published2022;author revision5July2021 separately inspected](https://content.algebraicgeometry.nl/2022-1/2022-1-004.pdf). Status: **VERIFIED_PUBLISHED_PROOF_WITH_LOCAL_CORRECTIONS**.

**Inspected:** TheoremA p94;Theorem5.1 and full proof pp104–106;Props5.2/5.3. Actual pp105–106 images viewed. Earlier5July2021author version pp13–15 also fully read.

**Supported use:** Albanese geometry excludes projective lifts for p≥3,d(p−1)≤g. Sign-equivariant formal lifting is a separate assertion. The two already detected proof slips persist in the published PDF and have complete repairs; adjacent Euler/binomial literals are also recorded.

**Limits and attribution:** Do not replace projective nonliftability by unrestricted smooth proper or formal nonliftability. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Roessler_Schroeer_MoretBailly_published_2022.pdf — SHA-256 `be7bf462bd2721895b2f15ed48e9751346ef2316cbb4b3853394e26ddc5548b7`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## VanDobbenDeBruyn2019 — Remy van Dobben de Bruyn (2021)

**A variety that cannot be dominated by one that lifts**. [Inspected arXiv1902.07885v2;published2021 metadata](https://arxiv.org/abs/1902.07885v2). Status: **VERIFIED_ARXIV_LOCATORS_WITH_SCOPED_REPAIRS**.

**Inspected:** Introduction;Theorem2.1 and proof pp11–13;§3 pp13–17;Theorem4.1/§4 pp17–19;§§5–6 pp20–24,Construction6.1 and Theorem6.3 complete nearest proof. Images16–19,21,24 checked by this checker or independently root as recorded.

**Supported use:** Every-prime smooth projective surface with no liftable smooth proper dominant rational source, geometrically after field extension. Main predecessor for paper09. Polarization, matrix-sign, line-bundle domain, ample-power and cover-index corrections are recorded.

**Limits and attribution:** All defect claims are restricted to arXivv2,12March2019. Duke journal metadata verified; journal proof bytes not inspected. Earlier Siu–Beauville imported foundations are not recursively reproved. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/VanDobbenDeBruyn_nonliftable_1902_07885.pdf — SHA-256 `c94d84d7e15e2c573ca69f2f288e7c6d27c1417a99a8d20a095690fee19f988f`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## BMM2016 — Nicolas Bergeron and John J. Millson and Colette Mœglin (2016)

**The Hodge conjecture and arithmetic quotients of complex balls**. [Primary source](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6812-11511_2016_Article_136.pdf). Status: **VERIFIED_PUBLISHED_LOCATORS_WITH_LOCAL_REPAIRS**.

**Inspected:** Published pp1–3,9,65–66,72–76,79–80,87–91,97–106,111–113;Theorem9.1,10.1,Lemma11.3,Props13.2–13.4 and nearest proofs;key display images inspected.

**Supported use:** Unconditional published unitary-Shimura-cycle input used in CM-Hodge proof; normalization of unshifted L pole, source dimension and parameter bounds repaired explicitly. Local lower bound is printed76.

**Limits and attribution:** Not a full audit of all125 pages or recursive proof of Arthur theory. Equation13.2 paired W_R notation is not certified as an error; reciprocal bar in Prop13.3 is present. Older2014author revision is not substituted for the unconditional published text. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/BMM_complex_balls_published_2016.pdf — SHA-256 `b2e1c5aa12ec3b8e97112160e0f1c12a959c9eb1fe4e8cec5fe13956e996a5c6`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## Hazama2003 — Fumio Hazama (2003)

**On the general Hodge conjecture for abelian varieties of CM-type**. [Primary source](https://www.jstage.jst.go.jp/article/kyotoms1969/39/4/39_4_625/_pdf/-char/en). Status: **VERIFIED_WITH_CREDITED_KNOWN_DEFECT_AND_REPAIR**.

**Inspected:** §7,especially7.3–7.14 andCor7.14.1;physical21–31/printed645–655 read;images25–26 inspected. Rational arrangement transfer used in the CM reduction checked.

**Supported use:** The rational reduction needed for CM Hodge is recovered by the explicit even/odd-character Fourier argument. Errors in7.11/7.12 are already noted by van Hoften–Sempliner footnote1 and are credited accordingly.

**Limits and attribution:** No claim to have repaired or independently proved every general-Hodge assertion in§8. The direct repair is scoped to the rational kernel and reduction actually used. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Hazama_2003.pdf — SHA-256 `9d51bf73a5467b5ef6aea9d47e913fc3c26dd0d49795a3fa96ecf61c61708579`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## Liu2021 — Yifeng Liu (2021)

**Fourier–Jacobi cycles and arithmetic relative trace formula (with an appendix by Chao Li and Yihang Zhu)**. [Primary source](https://yhzhumath.github.io/FJ.pdf). Status: **VERIFIED_WITH_LOCAL_SOURCE_CORRECTIONS**.

**Inspected:** Proposition4.13 and proof pp47–49;Theorem4.15 and proof pp50–51;Theorem4.18 and proof pp52–54;images49,53.

**Supported use:** Compact unitary-Shimura Albanese/CM description needed by van Hoften–Sempliner; the F≠Q setting avoids the residual multiplicity issue. Two cohomological Hom targets are corrected by contravariance.

**Limits and attribution:** Only invoked passages and nearest proofs in the147-page work were inspected. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Liu_Fourier_Jacobi_2021.pdf — SHA-256 `09e199fb4cfe0ea25fa274790a57c85557d90cabb92054e2e85985423effd4a8`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## GanQiuTakeda2014 — Wee Teck Gan and Yannan Qiu and Shuichiro Takeda (2014)

**The regularized Siegel–Weil formula (the second term identity) and the Rallis inner product formula**. [Inspected arXiv1207.4709v3,21January2014](https://arxiv.org/abs/1207.4709v3). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** §7.1,Theorem7.1 and Proposition7.2,complete invoked constant-term proof read in primary text.

**Supported use:** The anisotropic constant-term/cuspidality input used in the nearest theta-correspondence argument.

**Limits and attribution:** Not a complete audit of the full long article or every Rallis identity; no additional unverified formula defect asserted. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Gan_Qiu_Takeda_1207_4709_v3.pdf — SHA-256 `cde6b7ad22b974d4159f8cedd1e14a00bf4b05ec977ab750b54fdceb067adac5`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## MilneAV2008 — James S. Milne (2008)

**Abelian Varieties**. [v2.00;title16March2008,colophon17March2008](https://www.jmilne.org/math/CourseNotes/AV.pdf). Status: **VERIFIED_WITH_LOCAL_SOURCE_CORRECTIONS**.

**Inspected:** I3.1–3.3 proof,printed16–18/PDF22–24;Theorem10.15,Lemma10.16 proof pp49–50;11.1(c)statementp54;12.1/Lemma12.2 proofpp55–56;Remark12.3 imagep56/PDF62.

**Supported use:** Weil extension, Tate-module faithfulness, ample cohomology vanishing and exterior-algebra cohomology in the prime-to-characteristic setting. Local proof-target and adjacent fundamental-group errors are recorded and not imported.

**Limits and attribution:** Theorem11.1(c) explicitly refers to Mumford’s proof rather than supplying a full proof in these notes; that imported proof was not separately reopened. Remark12.3 corrections do not alter the valid ℓ≠p theorem. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Milne_AV_2008_v200.pdf — SHA-256 `f5ca4e63e5092a4b102daad1470e4cbed5fe8f82115e3a28c8881e3f67f6aaef`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## MilneEtale2013 — James S. Milne (2013)

**Lectures on Étale Cohomology**. [v2.21,22March2013](https://www.jmilne.org/math/CourseNotes/LEC.pdf). Status: **VERIFIED_WITH_LOCAL_SOURCE_CORRECTIONS**.

**Inspected:** Theorems20.1–20.5 and applications pp127–129;entire§21 pp130–134;Theorem21.3 graph paragraph imagep131.

**Supported use:** Prime-to-characteristic smooth proper specialization, comparison, and algebraically closed extension invariance. Missing prime-to-p condition and two graph-description slips are repaired.

**Limits and attribution:** Unrestricted p-primary specialization is false; paper09 already fixes ℓ≠p. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Milne_LEC_221.pdf — SHA-256 `ac4f122f371d38a44c58c296b7dbf88081d89d2de2334070bff3606771c01077`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## DeligneHodgeII1971 — Pierre Deligne (1971)

**Théorie de Hodge II**. [Primary source](https://www.numdam.org/item/PMIHES_1971__40__5_0/). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** §3.2.5–15 and proofs,printed35–39;Corollary3.2.15(i).

**Supported use:** Purity for smooth complete varieties, without requiring projectivity; this supports the possibly nonprojective smooth proper characteristic-zero lifting argument.

**Limits and attribution:** Cited passages and nearest arguments were read; no recursive verification of every imported theorem is claimed. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Deligne_Hodge_II_1971.pdf — SHA-256 `748edefb44fded8af67869abfed87062d66977d25b5d12f7d014f1810a063c3f`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## SGA6Specialization1971 — Alexander Grothendieck (1971)

**Spécialisation en théorie des intersections**. [Original1971scan;local archive copy](https://library.slmath.org/books/sga/sga/pdf/sga6.pdf). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** ExposéX Appendix§7.13.0–10;physical583–587 are printed576–579,581. Original French images personally viewed. Exact(7.13.5),(7.13.10),printed578–579.

**Supported use:** For smooth proper families and ℓ invertible on the base, rational geometric cycle classes commute with specialization and form sections of the cohomology sheaf. Chern-class naturality and proper base change supply the proof.

**Limits and attribution:** The original scan omits printed580, containing7.13.12; no original-image reading of that display is claimed. The two inspected formulas suffice for the manuscript’s rational classes. An online working translation was only a lead. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/SGA6_MSRI_scan.pdf — SHA-256 `5194436e290b8fca54bacd5ff672588335408f1aad3ae07d62bba68df35e3d76`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## SGA4XIV1973 — Michael Artin and Alexander Grothendieck and Jean-Louis Verdier (1973)

**Théorie des topos et cohomologie étale des schémas, Tome3 (SGA4)**. [30July2024retypesetting of original1973work](https://www.normalesup.org/~forgogozo/SGA4/tomes/tome3.pdf). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** ExposéXIV,Corollary3.3 and subsequent purity/Gysin discussion;originalp160,retypep99,PDF105.

**Supported use:** The original manuscript’s unused SGA bibliography locator is valid. Its removal is editorial, not correction of a nonexistent statement.

**Limits and attribution:** Inspected30July2024retypesetting, not a claim of direct1973scan inspection; no active final key relies on it. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/SGA4_tome3_retypeset_2024.pdf — SHA-256 `b361694c81c2b4c203f18420cca41d99a3a6efe147a37342b2230965818b4a31`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## StacksBertini09 — The Stacks Project Authors (2026)

**The Stacks Project: Bertini and connected ample divisors**. [Primary live tags accessed7December2026](https://stacks.math.columbia.edu/tag/0G4G). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** Tag0G4G Remark37.32.4;Tag0FD6 Lemma33.47.3 complete tangent-incidence proof;Tag0FD9 Lemma33.48.3 complete connectedness proof.

**Supported use:** All-characteristic general-hyperplane smoothness and geometric irreducibility/connectedness in the dimension range used by the surface construction.

**Limits and attribution:** Live primary HTML read; no local HTML/PDF hash. Version fixed by access date, not by a claim of frozen Stacks release. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** No local source hash claimed.

## Tate1966 — John Tate (1966)

**Endomorphisms of abelian varieties over finite fields**. [Primary source](https://pazuki.perso.math.cnrs.fr/index_fichiers/Tate66.pdf). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** Main theorem and§2 proof;Theorems3/4 and divisor deduction,printed134–144,especially143–144.

**Supported use:** Rational endomorphism/Tate-module comparison and divisor Tate algebraicity; pullback along addition minus pure-factor terms and diagonal factor2 give the needed divisor argument.

**Limits and attribution:** Cited passages and nearest arguments were read; no recursive verification of every imported theorem is claimed. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Tate_endomorphisms_1966.pdf — SHA-256 `47f284526522fb48840e1a1383b9bfc0bfc3f6aded39db6119a34a6e02214b87`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## Waterhouse1969 — William C. Waterhouse (1969)

**Abelian varieties over finite fields**. [Primary source](https://www.numdam.org/item/ASENS_1969_4_2_4_521_0/). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** §2,printed526–528/PDF7–9,complete invoked Honda–Tate classification/index/dimension discussion.

**Supported use:** Existence and dimension of the simple finite-field isogeny class specified by a Weil number; local invariants justify the division index3 and dimension3 used in paper09.

**Limits and attribution:** Honda’s existence theorem is an explicit imported theorem; its original proof was not recursively reopened. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Waterhouse_1969.pdf — SHA-256 `7be2bf9dde45454afa3dd9a0ea1ba05acbe952b6b573a0c37c2b1b8f0cccbb47`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## KatzSlope1979 — Nicholas M. Katz (1979)

**Slope filtration of F-crystals**. [Primary source](https://www.numdam.org/item/AST_1979__63__113_0/). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** §1.3,printed119–123/PDF8–12;Theorem2.3.1 and Corollary2.3.2,printed143–144/PDF32–33,proofs.

**Supported use:** Simple-isocrystal denominator divisibility and Newton-polygon specialization/constant generic polygon on an open; Frobenius-power normalization checked.

**Limits and attribution:** Cited passages and nearest arguments were read; no recursive verification of every imported theorem is claimed. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Katz_slope_1979.pdf — SHA-256 `dccaa89efa4a65410d9d8d54e45dbd7d72b2f68d7fb86f5f9b834b6f363ebcf5`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## OortModuli2013 — Frans Oort (2013)

**Moduli of abelian varieties in mixed and in positive characteristic**. [Primary source](https://webspace.science.uu.nl/~oort0109/OortFinalEdited.pdf). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** §§6.8–6.11,physical24–26,including6.9 endomorphism dimension and6.11 classification.

**Supported use:** Supersingular abelian varieties are isogenous over the algebraic closure to powers of supersingular elliptic curves; elliptic endomorphism algebra has dimension4.

**Limits and attribution:** Cited passages and nearest arguments were read; no recursive verification of every imported theorem is claimed. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Oort_moduli_2013.pdf — SHA-256 `af96b2322266d7cb706af56fb3580a410f1aaf2c232bfd357c01f8af05929bf2`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## OortFiniteFields2007 — Frans Oort (2007)

**Abelian varieties over finite fields**. [Author course manuscript](https://math.nyu.edu/~tschinke/books/finite-fields/final/05_oort.pdf). Status: **VERIFIED_BY_OTHER_AGENT_WITH_SOURCE_CORRECTION**.

**Inspected:** Theorem5.4,physical12–13;§15.9TypeIV(C),physical41;§17.4(4),physical48. Root/recover_archive personally read/viewed as recorded.

**Supported use:** Honda–Tate local invariants/dimension and least-common-multiple denominator rule. The false gcd wording in15.9 has an explicit Weil25-number counterexample.

**Limits and attribution:** Primary verification is inherited from recover_archive and root; compiler personally read the full proof record and rehashed bytes, not the primary image. This is a newton-proof background source, not a final manuscript key. Checker: /root/recover_archive; independently checked /root; register compiler /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/independent_newton/Oort_Abelian_varieties_finite_fields_2007.pdf — SHA-256 `8fb982471d22760a771ef1f88801fe69737c6244369df810401956ad52f265de`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## EdidinGraham1998 — Dan Edidin and William Graham (1998)

**Localization in equivariant intersection theory and the Bott residue formula**. [Inspected author arXiv text;published metadata](https://arxiv.org/abs/alg-geom/9508001). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** Theorems1–3 and complete localization/residue proof,PDF7–10;split-torus and weight conventions.

**Supported use:** Fixed-point integral formula for the Grassmannian computation over arbitrary characteristic under the stated split-torus hypotheses.

**Limits and attribution:** Cited passages and nearest arguments were read; no recursive verification of every imported theorem is claimed. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Edidin_Graham_Bott_alggeom9508001.pdf — SHA-256 `ca72ffd7a41b79ca07ec7cd819fbd4c1e55bb55a1fb4b43ae38f41b7a33d9155`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## DarondeauPragacz2017 — Lionel Darondeau and Piotr Pragacz (2017)

**Universal Gysin formulas for flag bundles**. [Inspected arXivv4,19July2016;published2017](https://arxiv.org/abs/1510.07852v4). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** Theorem1.1 and full proof,PDF1–6;ξ_i=−c1(U_i/U_(i−1)),Segre and flag-bundle conventions.

**Supported use:** Coefficient formula underlying the independently checked Grassmannian integration; dual-tautological sign convention matched.

**Limits and attribution:** Cited passages and nearest arguments were read; no recursive verification of every imported theorem is claimed. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Darondeau_Pragacz_Gysin_1510_07852.pdf — SHA-256 `a1903ee824f3bcd9f1359c2c5d58b647094ca3a3516b612c522afd5110feb257`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## FlorenceIzquierdoLucchiniArteche2023 — Mathieu Florence and Diego Izquierdo and Giancarlo Lucchini Arteche (2023)

**On composition of torsors**. [arXiv2206.14119v3,6March2023](https://arxiv.org/abs/2206.14119v3). Status: **VERIFIED_SCOPE_WITH_BOUNDED_SOURCE_REPAIRS**.

**Inspected:** Theorems1.2/4.1;§§1–4,PDF1–13;Props2.6/4.2 and nearest proofs.

**Supported use:** General composition of torsors requires additional hypotheses; paper09 uses a single smooth connected abelian-kernel torsor and base change. The finite-group filtration and connected-reductive outer-automorphism sentences have explicit bounded repairs.

**Limits and attribution:** No blanket repaired theorem for disconnected smooth H is claimed. The main construction does not import either defective sentence. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Florence_Izquierdo_LucchiniArteche_2206_14119.pdf — SHA-256 `d25212b0e10f59d31ef059a8920ebdb9ddfb04a1ab2028ef91be0dd4c38c0892`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## AnteiBiswasEmsalemWithdrawn2016 — Marco Antei and Indranil Biswas and Michel Emsalem (2016)

**Towers of torsors over a field**. [Availablev1,28June2016;withdrawalv2,6June2017](https://arxiv.org/abs/1606.08671). Status: **WITHDRAWN_NOT_USED**.

**Inspected:** Primary arXiv withdrawal/version record;availablev1 title and history. Replacement identified directly.

**Supported use:** Version2 was withdrawn6June2017 because of a mistake and replaced by arXiv1706.00739. The old text is not an accepted theorem input.

**Limits and attribution:** No theorem-level reliance or claim of corrected v1 proof. Withdrawal history is the verified fact. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Antei_Biswas_Emsalem_1606_08671_v1.pdf — SHA-256 `d1e1b5afa019de5d1ccb8056cc2e937a769855de6eb85d2047e14c926e0649ca`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## AnteiEtAl2019 — Marco Antei and Indranil Biswas and Michel Emsalem and Fabio Tonini and Lei Zhang (2019)

**Nori fundamental gerbe of essentially finite covers and Galois closure of towers of torsors**. [Inspected arXivv2,19November2018 banner/20November colophon](https://arxiv.org/abs/1706.00739v2). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** TheoremsI–III pp1–5;Lemma3.4p24;Theorem3.10 and complete TheoremIII proof pp27–28. Publisher metadata independently opened.

**Supported use:** Galois closure/domination for towers under finite group schemes under the actual proper/pseudoproper,inflexibility and finiteness hypotheses; this does not assert every composite is itself a torsor.

**Limits and attribution:** Proof inspection is arXivv2; journal PDF uninspected. Publisher confirms article18 and23February2019. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Antei_et_al_Nori_1706_00739.pdf — SHA-256 `e8a5ec4e1d02421a7d50f8a77b10eef62315fe0969953254f80aa9ec24146e29`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## AntonyanOeding2022 — L. V. Antonyan (1981)

**Classification of four-vectors of an eight-dimensional space**. [Original1981;English translation by Luke Oeding,29June2022](https://webhome.auburn.edu/~lao0004/antonyan_translation.pdf). Status: **VERIFIED_CITED_LOCATORS_AND_NEAREST_ARGUMENT**.

**Inspected:** §§1.2–3.2,physical1–7;Cartan-subspace and regular centralizer description;physical5image.

**Supported use:** Classical generic zero infinitesimal stabilizer for four-forms on an eight-space. The current paper’s contribution is the specified integral witness/certificate and geometric application.

**Limits and attribution:** Inspected Oeding29June2022English translation, not a personally read Russian original. Original1981metadata and translation arXiv2205.09741 identified. Checker: /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** /tmp/paper09_operational_20261207_0417_sources/literature/Antonyan_Oeding_translation_2022.pdf — SHA-256 `6558227b5ea1b688f0892d4e6accbd75972f3de6e90e27f4209b7b668ec6cea4`; HISTORICAL_RECORDED_HASH_SOURCE_BYTES_ABSENT

## GoldsteinGuralnick2007 — Daniel Goldstein and Robert M. Guralnick (2007)

**Alternating forms and self-adjoint operators**. [Primary source](https://doi.org/10.1016/j.jalgebra.2006.06.009). Status: **VERIFIED_BY_ROOT_PRIMARY_WEB**.

**Inspected:** Corollary2.13,printed335;Lemma5.1 and complete proof,printed341. Primary facsimile on Academia opened by root; independently found/read by albanese_cd_independent.

**Supported use:** Classical common-isotropic-subspace ingredients; paper09 gives the special arguments needed for the four-form and split-degeneration conditions.

**Limits and attribution:** Inherited source verification: compiler has not personally opened this primary. Root read https://www.academia.edu/164985281/Alternating_forms_and_self_adjoint_operators . No local PDF hash is claimed. Checker: /root/albanese_cd_independent and /root; compiled by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** No local source hash claimed.

## CardinaliGiuzziPasini2017 — Ilaria Cardinali and Luca Giuzzi and Antonio Pasini (2017)

**A geometric approach to alternating k-linear forms**. [Primary source](https://arxiv.org/abs/1601.08115). Status: **VERIFIED_BY_ROOT_PRIMARY_WEB**.

**Inspected:** arXiv1601.08115v1,§§1.2,2.3,equation(3),Note7;root primary HTML reading and independent worker discovery.

**Supported use:** The three-planes annihilated by t(Λ³P,V) are the established upper radical. Paper09 additionally imposes containment in every prescribed codimension-three subspace and the disjoint conjugate pair.

**Limits and attribution:** Inherited source verification: compiler has not personally opened this primary. Root read https://arxiv.org/html/1601.08115v1 . No local source hash claimed. Checker: /root/albanese_cd_independent and /root; compiled by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

**Local provenance:** No local source hash claimed.
