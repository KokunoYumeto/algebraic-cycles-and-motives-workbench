# Paper 08: explicit Fermat fourfold — protected statement-only re-proof

## 1. Provenance and verdict

**Checker:** GPT-6 Astra Pro. **Effort:** inherited; exact value not exposed by the runtime. **Date:** 2026-12-07 UTC. **Check type:** independent literature-assisted proof, reusing only the permitted earlier frozen generic-survival and tensor arguments.

The parent supplied the following new statement, without a proposed proof or source hint:

> Let F/Qbar be the Fermat cubic x0^3+x1^3+x2^3=0. For every elliptic E/C whose j-invariant is transcendental over Qbar, the abelian fourfold X=E×F_C^3 admits a normalized Z∈CH³(E×X) with entire integral cycle class cl(Z)=0 and u_Z⊗Q≠0 in the same full quotient P³(X).

**Verdict: proved in precisely this scope, including “for every E.”** One can choose the fixed cycle on F³ over Qbar independently of E. The resulting family is described in §3 below. Its construction is existential in that fixed cycle; this report does not claim an explicit equation for that cycle.

No paper08 manuscript, root proof, other-worker report, or other-worker notes were opened. No new proof hint was received. The candidate argument was communicated to the parent after independent source discovery and before this freeze. No manuscript edit, mathematical code, numerical experiment, or formal-prover check was performed.

The permitted earlier proof is `INDEPENDENT_REPROOF.md`, frozen at 2026-12-07 01:41:14.072068 UTC, SHA256 `257fd11f30527546681058be90d287a622dd8ef3f2bd86c611015285b78196e9`. Only its §6.2 generic-point lemma and §6.3 elementary tensor argument are reused as prior independent results. The published arithmetic and exterior-product inputs below were independently checked. Earlier frozen artifacts remain unchanged.

## 2. A homologically zero cycle on the explicit threefold

Put k = Qbar ⊂ C and A = F³ over k. The Fermat cubic is smooth in characteristic zero and has a k-point, for example [1:−1:0], so A_C is an abelian threefold. Fix ℓ = 11.

The required arithmetic input is available directly in a modern primary source: Scavia (2024), *Varieties over Qbar with infinite Chow groups modulo almost all primes*, Theorem 1.2 in the author version arXiv:2307.05729v2, p. 2, proves

\[
 \mathrm{CH}^2(F^3_k)/\ell\text{ is infinite}
 \quad\text{for every prime }\ell>5.                     \tag{2.1}
\]

The theorem applies to every algebraically closed characteristic-zero field, and its proof on p. 16 explicitly reduces to k = Qbar. Thus there is no hidden transcendental field-of-definition requirement on A. The published journal abstract confirms the Fermat variety, base field, and prime range. Taking ℓ = 11 uses a case of Scavia's theorem and does not require successful access to Schoen's older 2002 original PDF.

Let G = CH²(A). By Merkurjev–Suslin (1983), Corollary 18.1, printed p. 338, G[11] is finite. Define

\[
 K=\ker\bigl(G\xrightarrow{\mathrm{cl}}
                    H^4(A_{\mathbf C},\mathbf Z)\bigr).
\]

Integral cohomology of a complex abelian variety is torsion-free and finitely generated. Hence the image L of cl is a finite-rank free abelian group, and 0 → K → G → L → 0 splits as a sequence of abelian groups. It follows that K/11K is infinite and K[11] is finite.

Apply the previously proved elementary tensor argument. For completeness, if T = K[11^∞], the map

\[
 \theta:K/11K\longrightarrow K\otimes\mathbf Q_{11}/\mathbf Z_{11},
 \qquad \overline z\longmapsto z\otimes(1/11)
\]

has kernel (11K + T)/11K, a quotient of T/11T. The latter is finite because its 11-rank is bounded by the finite rank of T[11] ⊂ K[11]. The kernel formula follows directly from the colimit: θ(z) = 0 precisely when 11^{r−1}z belongs to 11^rK for some r. Therefore θ has finite kernel and infinite domain. Since K is a direct summand of G, there exists an integral cycle class z in CH²(A) such that

\[
 \mathrm{cl}(z)=0\in H^4(A_{\mathbf C},\mathbf Z),
 \qquad
 z\otimes(1/11)\ne0
       \quad\text{in }G\otimes\mathbf Q_{11}/\mathbf Z_{11}.
                                                               \tag{2.2}
\]

This z is defined over Qbar and is chosen before E. It is not being inferred merely from a nonzero mod-11 class: the finite-torsion kernel calculation is what ensures the nonzero tensor.

## 3. Every elliptic E with transcendental j-invariant

Let E/C be any elliptic curve in the supplied statement. Schoen (2000), Theorem 0.2, applies with k = Qbar, K = C, W = A, and the given E. Its hypotheses are exactly that the two fields are algebraically closed, W is smooth proper, and j(E) is transcendental over k. It gives the injective exterior-product map

\[
 \mathrm{CH}(A)\otimes\mathrm{CH}(E)_{\mathrm{tors}}
       \longrightarrow\mathrm{CH}(A\times_k E).          \tag{3.1}
\]

Choose a direct summand Q₁₁/Z₁₁ of E[11^∞] and a point a corresponding to 1/11. Since this is a split summand, (2.2) is still nonzero after tensoring into CH(E)_tors. Equation (3.1) therefore gives

\[
 ([a]-[0])\times z\ne0
       \quad\text{in }\mathrm{CH}^3(E\times A_{\mathbf C}).
                                                               \tag{3.2}
\]

Set X = E_target × A_C and use a second copy E_param of E as the parameter. Define

\[
 Z=(\Delta_E-E_{\rm param}\times\{0\})\times z
          \in\mathrm{CH}^3(E_{\rm param}\times X).        \tag{3.3}
\]

The cycle is integral. Its fiber at e is

\[
 Z_e=([e]-[0])\times z,
\]

so Z₀ = 0 exactly in the integral Chow group. Since cl(z) = 0, the entire integral singular cycle class vanishes:

\[
 \mathrm{cl}(Z)=0\in H^6(E\times X,\mathbf Z).           \tag{3.4}
\]

In particular every cohomological cylinder or transpose component vanishes, but the assertion proved is the stronger full-class vanishing.

It remains to pass from (3.2) to the quotient by the full N. This is precisely where the earlier independently proved generic-point lemma is needed. The actual Chow homomorphism

\[
 w:E(\mathbf C)=\mathrm{CH}_0(E)^0\longrightarrow
       \mathrm{CH}^3(X),\qquad e\longmapsto([e]-[0])\times z
\]

has w(a) ≠ 0 at the torsion point in (3.2). Choose a countable algebraically closed field k₀ ⊂ C containing the finite data defining E, X, and Z. The frozen lemma says that if a k₀-generic point e satisfied n w(e) ∈ N³(X) for some n > 0, then w would vanish on all torsion points of E. This contradicts w(a) ≠ 0. Hence u_Z(e) has infinite order in P³(X), and

\[
 u_Z\otimes\mathbf Q\ne0.                               \tag{3.5}
\]

The genericity here is a choice of parameter point on the already fixed E. It imposes no extra “very general” condition on E itself. The elliptic curve was arbitrary subject only to its stated transcendental j-invariant. This proves the claimed quantifier and the explicit fourfold X = E × F_C³. ∎

## 4. Controls and exact limitations

- **Base field:** (2.1) holds over Qbar itself, not just over a moduli function field. This was checked in the theorem statement and its proof reduction.
- **Fixed factor:** z is homologically trivial and has nonzero tensor; it is not chosen to be torsion or algebraically trivial. Such choices would fail by the divisibility/rectangle controls in the frozen proof.
- **Integral versus rational homology:** z lies in the kernel of the integral cycle map. No denominator is introduced in (3.3), and (3.4) is integral.
- **Every E:** Schoen's injection has the stated transcendence hypothesis without additional exclusions. The parameter point later chosen generic is not an extra restriction on the isomorphism class of E.
- **Full N and rational survival:** nonzero torsion in the Chow group alone is not used as a substitute for (3.5). The permitted generic-point lemma treats all finitely many projective parameters in a hypothetical N-relation and proves infinite order in the full quotient.
- **No false uniformity:** the argument proves existence of a suitable z and family. It does not specify a concrete cycle representative by equations or claim the statement for j(E) algebraic over Qbar.

The prime 11 is a convenient fixed choice. No assertion for the excluded small primes is necessary. Scavia's theorem, Merkurjev–Suslin's theorem, and Schoen's injection are imported published inputs; the full proofs of those deep results are not independently re-proved in this short check.

## 5. Primary sources and actual reads

1. **Scavia, F. (2024).** Varieties over Qbar with infinite Chow groups modulo almost all primes. *Journal of the London Mathematical Society, 110*(4), e12994. <https://doi.org/10.1112/jlms.12994>. Author version: <https://arxiv.org/pdf/2307.05729v2>, dated January 28, 2024 in the arXiv header. Directly opened; read Theorem 1.2 on p. 2, the introductory field discussion, and the proof of Theorem 1.2 on p. 16. The publisher page and abstract were also opened. Theorem 1.1 on p. 1 attributes the earlier ℓ ≡ 1 mod 3 result to Schoen; this proof instead imports Theorem 1.2 and chooses ℓ = 11. The proof's earlier deep ingredients were not re-audited in full.
2. **Merkurjev, A. S., & Suslin, A. A. (1983).** K-cohomology of Severi–Brauer varieties and the norm residue homomorphism. *Mathematics of the USSR-Izvestiya, 21*(2), 307–340. <https://doi.org/10.1070/IM1983v021n02ABEH001793>. Primary English PDF reopened through <https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=1657&what=fullteng>. Corollary 18.1, printed p. 338/PDF page 32, was re-read for finite CH²[11] over an algebraically closed field.
3. **Schoen, C. (2000).** On certain exterior product maps of Chow groups. *Mathematical Research Letters, 7*(2–3), 177–194. <https://doi.org/10.4310/MRL.2000.v7.n2.a4>. Primary publisher PDF URL: <https://intlpress.com/site/pub/files/_fulltext/journals/mrl/2000/0007/0002/MRL-2000-0007-0002-a004.pdf>. The publisher-indexed Theorem 0.2 on printed p. 177 was re-read in this assignment, including all hypotheses. Direct full-PDF access remained unavailable in the earlier attempt; this is a verified source-statement import, not a complete independent proof check of Schoen's theorem.
4. **Earlier own protected proof.** `INDEPENDENT_REPROOF.md`, exact hash in §1: generic-point quotient-survival lemma §6.2 and elementary tensor argument §6.3. Their reuse was explicitly permitted. No other-worker proof is used.

An attempted direct open of Schoen's 2002 *Journal of Algebraic Geometry* paper failed. Bibliographic metadata and later citations were found, but I do not claim to have read that original theorem or proof in this assignment. The successful Scavia primary source supplies the needed input, so this access failure leaves no unproved clause in the present argument.

## 6. Freeze rule

Freeze this report and `record/EXPLICIT_FERMAT_STATEMENT_ONLY_FREEZE.json` before any draft comparison. Preserve their bytes and all earlier independent freeze files. Later exposure, comparison, or correction belongs in a separate record.
