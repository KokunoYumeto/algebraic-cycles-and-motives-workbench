# Paper 01 — authorized comparison of Theorem J with the frozen independent reconstruction

## 1. Identification, authorization, and exposure history

**Checker:** /root/p01_elliptic_fresh. Model identity supplied for this audit: GPT-6 Astra, ChatGPT Pro mode. The runtime does not expose a reasoning-effort setting; none is asserted.

**Verdict:** PASS for Theorem J and the dependencies required for its stated elliptic classification. The current manuscript and the independently frozen reconstruction prove the same full abstract-group result. I found no substantive mathematical gap, counterexample, missing finite cyclic multiplicity, dimension restriction, or characteristic restriction within this scope.

The comparison was authorized only after root independently verified the saved independent-record manifest at **2026-12-06 23:20:02 UTC**. The first manuscript exposure in this comparison began at **2026-12-06 23:20:13 UTC**, when the version hash was recorded and the relevant theorem/dependency search was run.

The manuscript compared is:

    /workspace/scratch/26bba572f9b0/audit_work/drafts/01_2612.00004v4/AUDIT_WAITING_PAPERS_20261206_2612.00004v4.tex

Its comparison-version identifiers are:

- Size: **581,730 bytes**.
- SHA256: **6302fe72339904fb235f3676a5de54a2b52f3932f560cc93b7a863d6ed6977b4**.
- All source-line locators below refer to this exact version.

The independent reconstruction is:

    /workspace/scratch/26bba572f9b0/audit_work/records/p01_elliptic_fresh_independent.md

Its identifiers and chronology are:

- Logical freeze: **2026-12-06 23:02:00 UTC**.
- Saved and verified: **2026-12-06 23:19:37 UTC**.
- Size: **48,653 UTF-8 bytes**.
- SHA256: **9803e7b5f9bbb118ba68f82ad2848b8b887e4a3169d56e8f5bd1a4a1e51af72d**.
- Filesystem mode: **0444**.
- The previous incomplete attempt is retained verbatim under the explicitly superseded filename recorded in the freeze receipt.

The sole manuscript input before that freeze was the statement-only TeX, SHA256 **e690971758ea9ed79cd45567eabce135ce4e459d7d063b6f26bcd90674139a28**. Public-source leads and checks communicated by root before freeze are disclosed in the frozen reconstruction. No manuscript proof or other agent reconstruction was read before freeze. During this authorized comparison I read the current manuscript and public primary sources; I did not read another agent's reconstruction or comparison record. The frozen independent proof was not edited.

## 2. Scope actually read and tested

I read the following complete relevant proofs, rather than only theorem statements or search hits:

| Manuscript locator | Content read | Role in Theorem J |
|---|---|---|
| Lines 303–320, label thm-brauer-elliptic-cylinder-classification | Theorem J statement | Exact classification and quantifiers |
| Lines 4263–4466, especially the full proof at 4267–4466 | “The individual periods for a varying elliptic scheme” | All finite multiplicities, absence of infinite height, constant cases, supersingular fibres, several coordinates |
| Lines 3782–3917, full proof at 3800–3917, label thm-brauer-elliptic-cylinder-periods | Arbitrarily large periods; generic torsors, transfer, dilation | Supplies normalized torsors and infinite rank used by J |
| Lines 3949–4039, full proof at 3984–4039, label thm-brauer-ordinary-cartier | Logarithmic Cartier criterion | Detects the boundary obstruction central to J |
| Lines 2145–2185 | Finite-flat cohomology and constant affine-line torsors | Normalization, additive/étale/multiplicative calculations, whole-group divisibility |
| Line 2833 and the generic-injection passages at 2461 and 4268–4275 | Regular-base section extension and generic restriction | Torsion and injection in arbitrary base dimension |
| Bibliographic entries at 5146–5147, 5283, 5287, and 5289 | Keller, Illusie, Fuchs, Katz locators | Source and hypothesis checking |

The full periods proof contains assertions for more general, possibly singular affine bases and relative Brauer groups. It was read in full, but this comparison certifies the parts required for J on a smooth integral affine base. It is not a new independent audit of every broader application of that theorem.

Likewise, the full Cartier criterion was read, including its vector-valued formula. The conclusion here concerns its use for the elliptic classification. The later universal higher-dimensional-family construction, seminormal-curve extension, and relative-Brauer corollaries are not silently included in this verdict.

## 3. Exact agreement of the conclusions

Write
\[
M_r=\ker\!\left(H^1(U\times\mathbb A^r,E)\longrightarrow H^1(U,E)\right),
\qquad r\ge1.
\]
Both proofs establish that \(M_r\) is countable and \(p\)-primary.

For constant \(j\), both establish divisibility and countably infinite \(p\)-rank, hence
\[
M_r\simeq(\mathbb Q_p/\mathbb Z_p)^{(\aleph_0)}.
\]

For nonconstant \(j\), put
\[
s=\max\{a\ge0:j\in K^{p^a}\}.
\]
Both establish that this maximum is finite, that \(p^\omega M_r=\bigcap_{n\ge0}p^nM_r=0\), and that \(M_r\) is a direct sum of finite cyclic \(p\)-groups. If every fibre is ordinary, the result is
\[
M_r\simeq\bigoplus_{h\ge\max(1,s)}
                 (\mathbb Z/p^h)^{(\aleph_0)}.
\]
If any supersingular fibre occurs, the result is
\[
M_r\simeq\bigoplus_{h\ge1}
                 (\mathbb Z/p^h)^{(\aleph_0)}.
\]

Thus the reduced quotient is bounded exactly in the constant-\(j\) case, where it is zero. No conclusion has been inferred merely from the dimension of \(M[p]\), from the existence of arbitrarily long cyclic subgroups, or from the absence of a divisible summand. The stronger group-theoretic requirements are addressed in both proofs.

## 4. Foundation checks: normalization, torsion, and generic restriction

### 4.1 Normalized Kummer theory

The manuscript's use of normalization at zero is exact: evaluation has the pullback section, so the normalized groups are complementary summands of the ordinary cohomology sequences. This is stated at line 2146 and used at lines 3824–3828 and 3984–3988.

For an abelian variety over any field, a section on the affine line extends to the projective line and is constant. Over the integral base, equality with the section pulled back from zero follows from equality on the generic fibre and separatedness. Therefore the section terms cancel in normalized Kummer theory:
\[
N_tH^1(U[t],E[n])\simeq M[n].
\]
This holds at \(p\), including inseparable isogenies. It is not a prime-to-\(p\) Kummer substitution.

### 4.2 Arbitrary-dimensional regular-base injection

The regularity hypothesis used at lines 4268–4270 and 4332–4334 is sufficient in every dimension. The explicit Picard extension argument at line 2833 supplies more than a bare appeal to a curve-valuative criterion.

After étale-local trivialization of the torsor, a generic section is represented in the dual-abelian Picard functor. The generic line bundle extends on the regular total space by closing a divisor. The inversion discrepancy, trivial generically, is a vertical line bundle and hence a pullback from the regular base; rigidification removes it. On each abelian fibre the Néron–Severi group is torsion-free, so the resulting anti-invariant line bundle lies in \(\operatorname{Pic}^0\). Unique extensions glue.

This agrees with the frozen proof's elliptic degree-zero extension argument and with Stacks Project, Remark 110.74.2, Tag 0H8E. I also read Keller's Theorem 4.4 and its proof in the supplied primary author version: its hypotheses are regular, noetherian, integral, and separated, without a dimension-two limitation. The smooth affine base here and its polynomial extensions satisfy them. No extension theorem on a merely normal arbitrary base is being substituted.

### 4.3 Torsion, countability, and the other primes

Generic restriction injects into a field Weil–Châtelet group. A field torsor under a smooth abelian variety splits after a finite separable extension, and restriction followed by corestriction makes its class torsion. Finite-presentation data over the countable base ring give countability.

The phrase “étale homotopy invariance” at lines 4268–4271 is used for the prime-to-characteristic part. With finite locally constant coefficients of order invertible on the base, and the constant section term just discussed, it gives zero normalized prime-to-\(p\) Kummer cohomology. It is not being applied to \(p\)-torsion local systems. The frozen reconstruction proves this part instead by geometric affine-line covers and Hochschild–Serre. The conclusions coincide.

For nonconstant \(j\), a nonzero valuation of \(j\) on a normal projective model bounds its divisibility by powers of \(p\). This validates the finiteness of \(s\) at lines 4271–4273. The generic fibre is ordinary because the supersingular \(j\)-values are algebraic over the prime field.

## 5. The generic construction and its globalization

The required part of the periods proof, lines 3805–3882, agrees closely with the independently reconstructed construction, although the vanishing symbol is justified by different sources.

### 5.1 The Witt symbol

The manuscript proves
\[
[[u],u)_{p^n}=0
\]
for a transcendental \(u\) by first working over \(\mathbb F_p(u)\): the Witt character is unramified at finite places, is split at zero, and its symbol with the unit \(u\) has zero invariant at the other finite places. Global reciprocity then gives zero at infinity and globally. Pullback gives the required identity over the marking field with the polynomial parameter.

This proof is valid. In particular, the characteristic may be two, and the argument does not require the degree of the marking extension to be prime to \(p\). The frozen proof uses Beli's explicit Lemma 2.2(i), with the same identity, instead.

The obstruction is tested on the affine line, not only in its function field: \(\operatorname{Pic}(F[t])=0\), and the regular affine-line Brauer group injects into that of \(F(t)\). Consequently a zero field symbol kills the entire finite-flat lifting obstruction.

### 5.2 Transfer despite a marking degree divisible by \(p\)

The transfer in lines 3863–3882 is justified by linear independence of field embeddings. When the relevant Kummer coordinate has a nonzero differential, the coefficient
\[
C=\sum_\sigma c_\sigma\,\sigma(y)\,\sigma(b)^{p^n}
\]
can be chosen with \(dC\ne0\). Taking a linear functional on the space of differentials reduces the assertion to independence of the distinct embeddings on \(F^{p^n}\). In the split case the corresponding untwisted coefficient can be chosen nonzero.

This is the same essential protection against a vanishing trace that appears in the frozen proof. Neither argument divides by the degree of the marking extension. Purely separable enlargement preserves a non-\(p\)th-power coefficient.

### 5.3 Dilation with a finite projective Hopf module

Lines 3805–3822 use the finite projective module \(\mathcal O(E[p^n])\), rather than assuming it is free over the base ring. This matches the corrected finite-projective formulation in the frozen proof.

Over \(K[t]\), choose a free-module identification of the torsor algebra with \(\mathcal O(E[p^n])_K[t]\), matching the trivial torsor at zero. The algebra maps, coaction, and torsor isomorphism and its inverse have finitely many coefficients in the appropriate finite projective Hom modules. Their constant terms are integral. Multiplying the parameter by one nonzero base element clears the remaining denominators.

For the integral base needed by J, every torsor identity then follows from its validity after localization, since the finite projective modules are torsion-free. The manuscript's additional dilation to kill errors on other components is needed only for its more general reduced-base statement. Thus globalization in J is valid across supersingular fibres and does not entail shrinking away the supersingular locus.

## 6. The substantive difference: Cartier obstructions versus ramification

The largest methodological difference is the proof of finite heights and every large finite cyclic multiplicity.

The frozen reconstruction first treats the strict height-zero case. It uses a norm obstruction and Spriano's monogenic ramification formula to show \(p^\omega M=0\) and to produce independent socle classes at every order. It then propagates the answer through global Frobenius ancestors.

The manuscript works directly at each level above the \(j\)-height. It passes to a purely inseparable root of the Kummer coordinate and uses a logarithmic Cartier obstruction. I checked this argument on its own terms; agreement with the frozen answer is not the reason for accepting it.

### 6.1 The Cartier criterion itself

At lines 3984–4022, normalized \(H^1(E[p])\) is identified with Artin–Schreier characters whose cups with the multiplicative extension coordinate vanish. Illusie's exact sequence, equation (2.1.23) on printed page 518, gives the relevant quotient by \(1-C\). I directly inspected that page of the supplied primary PDF, as well as the definitions of the iterated exact-form groups on pages 519–521. The absolute situation uses the perfect base \(\mathbb F_p\); passage to the finitely generated fields is by localization.

The manuscript's explicit local preimage is correct. If \(z_j^p-z_j=f_j\) and \(\omega_{ij}=d\log x_{ij}\), then
\[
(1-C)\!\left(\sum_jz_j^p\omega_{ij}\right)
   =\sum_j f_j\omega_{ij}.
\]
The differences of local preimages are the logarithmic unit cocycle for the same Kummer cup. The zero Picard group eliminates the possible Picard ambiguity.

The weight calculation at lines 4024–4038 is also correct. Give \(t\) and \(dt\) weight one. Cartier is zero on a closed form of positive weight not divisible by \(p\), and otherwise divides the weight by \(p\). For a horizontal term \(t^{dp^r}\alpha\), with \(p\nmid d\), the highest-weight component of a closed preimage under \(1-C\) must be that term. Successive components are forced by Cartier. The terminal horizontal component of weight \(d\) can be closed only if it is zero, because of its \(dt\) differential. Hence vanishing is exactly
\[
\alpha\in B_r\Omega^1.
\]
The proof treats different \(p\)-free weight orbits independently and is valid for \(p=2\) as well.

### 6.2 Kummer height and the root field

Lines 4277–4291 take a separable marking field \(F\) at level \(p^{h+1}\) and write its extension coordinate as
\[
x=y^{p^a},\qquad y\notin F^p,\qquad a\le s.
\]
If \(x\) were a \(p^{h+1}\)th power, the split étale subgroup would give, by the dual isogeny, a \(p^{h+1}\)-Frobenius antecedent. This would force \(j\in K^{p^{h+1}}\), contrary to \(h\ge s\). The same argument at the lower split level proves \(a\le s\). A separable extension cannot create the missing purely inseparable root of \(j\).

Writing
\[
\theta=x^{1/p^h},\qquad L=F(\theta),\qquad N=h-a,
\]
gives \(\theta^{p^N}=y\) and \(\theta\notin L^p\). This includes \(N=0\), when \(L=F\) and \(\theta=y\). Thus the nonzero differential required later is available at the boundary case \(h=s=a\).

### 6.3 Every large finite multiplicity

At lines 4293–4327, multiplication of the second symbol argument by \(p^h\) reduces the level-\(p^{h+1}\) obstruction over \(L\) to the level-one cup with \(\theta\). The proposed level-\(p^h\) classes lift, while a further division would have to kill this level-one obstruction.

The transformed coefficient formula
\[
c(b)=\sum_\sigma a_\sigma(\sigma x)^{1/p^h}\sigma(b)
\]
is legitimate. The changes of the two graded bases replace \(x\), modulo \(p^{h+1}\)th powers, by a unit power of \(x\). Hence all the displayed roots lie in \(L\). The embeddings \(F\to L\) remain distinct, so a choice of \(b\) gives \(c(b)\ne0\), without a restriction on the Galois degree.

After Artin–Schreier reduction, the witness is \(c(b)t^d\), where \(p\nmid d\). Its boundary is represented by
\[
c(b)t^d\,d\log\theta.
\]
The weight-zero-index case of the Cartier criterion says this is nonzero. Separate \(p\)-free weights prevent cancellation. A dilation merely multiplies the coefficient of each witness by a nonzero scalar, so globalization preserves the test.

If a nonzero linear combination of the top order-\(p\) multiples belonged to \(p^hM\), its preimage would automatically be killed by \(p^{h+1}\), since the combination is killed by \(p\). The higher-level boundary would then have to vanish. This contradiction establishes independence in the actual quotient
\[
\frac{(p^{h-1}M)[p]}{(p^hM)[p]},
\]
rather than only independence in \(M[p]\). Countability gives dimension exactly \(\aleph_0\) for each \(h\ge\max(1,s)\).

### 6.4 No infinite-height elements

The argument at lines 4330–4363 is valid and supplies the full-group gate.

Fix a nonzero order-\(p\) class. Its normalized étale coordinate remains nonzero after a separable marking extension: the kernel of restriction for the abelian torsor group is constant by Hochschild–Serre and equality of sections on the affine line, and normalization kills that kernel. Choose a nonzero \(p\)-free orbit represented at a fixed level by \(ct^{dp^r}\).

For a proposed \(p^h\)-division, take \(h\ge s+r\), \(h\ge1\), and the higher-level marking field \(F\). Then \(N=h-a\ge r\). Choose a \(p\)-basis of \(F\) containing \(y\). Replacing \(y\) by \(\theta\) gives a \(p\)-basis of \(L\).

The field identity at lines 4343–4350 is correct:
\[
F\cap L^{p^i}=F^{p^i}(y)\qquad(0\le i\le N).
\]
Indeed \(L^{p^i}=F^{p^i}(\theta^{p^i})\) has degree \(p^{N-i}\) over \(F^{p^i}(y)\), and its compositum with \(F\) has the same degree over \(F\). This proves the claimed intersection. Consequently, if a \(p^i\)th root \(c_i\) of \(c\) exists in \(L\), then
\[
c_i\in F(y^{1/p^i}).
\]

For \(i<N\), every differential from this last field has zero \(d\theta\) component. If \(c_i\,d\log\theta\) is closed, then \(dc_i\) is proportional to \(d\theta\); it must therefore be zero. Thus \(c_i=c_{i+1}^p\), and Cartier sends
\[
c_i\,d\log\theta\longmapsto c_{i+1}\,d\log\theta.
\]
Membership in \(B_r\) would force the iteration through step \(r\) to become zero. Its terminal value is nonzero. The endpoint \(r=N\) is allowed, since the differential argument is needed only for \(i<r\); the case \(r=0\) is immediate from \(B_0=0\).

Hence the fixed order-\(p\) class has finite height. A nonzero subgroup of a \(p\)-primary torsion group contains an order-\(p\) element, so \(p^\omega M=0\). This does not confuse reducedness with absence of infinite height.

The countable direct-sum criterion now applies. I had already verified the theorem and its proof in Kulikov's primary paper before the independent freeze. The manuscript cites Fuchs; the source-access qualification concerning that precise secondary locator is recorded in section 10 below. There is no mathematical gap at the group-theoretic passage.

## 7. The small finite orders

### 7.1 Everywhere ordinary families

Lines 4369–4394 show that when \(j\in K^{p^n}\), the generic level \(p^n\) splits after a separable marking. The finite torsor of lifts of an étale generator has a generic section already over the marked generic field: a purely inseparable coordinate with a root in a separable extension has a root in the original field. Normality extends the finite-torsor section.

The descended splitting is unique on reduced étale bases because there are no nonzero maps from the étale quotient to its connected multiplicative counterpart there. Thus it descends. Normalized multiplicative cohomology is zero. The kernel between successive étale levels is an étale group killed by \(p\), whose degree-two cohomology on an affine base vanishes by the descended Artin–Schreier vector-bundle resolution.

Therefore multiplication by \(p\) is onto between the normalized groups at the relevant adjacent split levels. For the cyclic order \(p^h\), this makes
\[
(p^{h-1}M)[p]=(p^hM)[p]
\]
whenever \(h+1\le s\). These are exactly the missing orders \(1\le h<s\). The indexing agrees with the frozen Frobenius-shift computation, including \(s=0\), \(s=1\), and \(s=2\).

### 7.2 Global Frobenius ancestors across supersingular fibres

Lines 4405–4422 globalize the ancestor using an auxiliary full level \(N\ge3\), prime to \(p\). Katz's §1.4, printed page 81, states that the fine full-level modular curve is smooth over \(\mathbb Z[1/N]\), finite flat over the \(j\)-line, and étale where \(j(j-1728)\ne0\). This gives generic separability in characteristics two and three as well.

On every marked component, the nonconstant classifying map is dominant onto a modular component. Its rational functions are separably algebraic over the subfield generated by \(j\). Since \(j\) is a \(p^s\)th power, those images lie in the \(p^s\)th-power subfield: they cannot simultaneously be nontrivially separable over that subfield and lie in the ambient purely inseparable extension. Normality extends the unique roots of regular pullbacks. These roots commute with changes of frame, so the ancestor descends.

This is a sound alternative to the frozen proof's finite Frobenius morphism on the smooth Deligne–Mumford stack of elliptic curves. The manuscript does not require an ordinary locus at this step, and no small-characteristic exception is hidden in the auxiliary-level choice.

### 7.3 Supersingular specialization supplies the missing small orders

Put \(B_i=B_0^{(p^i)}\), with \(B_s=E\), and use the groups \(G_i\) and \(Q_h\) at lines 4424–4460. Their additive-polynomial presentations give affine \(H^2\)-vanishing. The normalized identification
\[
N_tH^1(Q_h)=M[p^h]
\]
for \(h\le s\) follows either from the generic split étale summand and regular injection, as written, or from injectivity of normalized Frobenius and \([p^h]=F^hV^h\). Constancy of sections gives uniqueness of the normalized lift.

The numerator for cyclic order \(p^h\) is
\[
F^{h-1}_*N_tH^1(G_{s-h+1}),
\]
and, for \(h<s\), its denominator is
\[
F^h_*N_tH^1(G_{s-h}).
\]
The iterated Frobenius maps are injective on the normalized cohomology under consideration: generically they are isomorphisms on the étale groups; a finite torsor with a generic section extends that section over the normal integral cylinder.

A nonempty supersingular locus contains a closed point. At that point the relevant Frobenius between \(\alpha_p\)-fibres is zero. Affineness lifts a nonzero vector in the target line's fibre to a global section. Its monomials \(t^d\), \(p\nmid d\), remain independent in the fibre's additive Frobenius quotient, so they remain independent modulo the global Frobenius image. Subsequent injective Frobenius preserves this independence.

This supplies \(\aleph_0\) at every \(1\le h<s\), exactly as required. The argument works in arbitrary base dimension and does not require the supersingular locus to be a divisor or the base to be a curve.

## 8. Constant \(j\) and several affine coordinates

For constant ordinary \(j\), the finite-level splitting argument applies at every level because a finite-field constant has all its \(p\)-power roots. The normalized group is therefore divisible. For constant supersingular \(j\), the two height-one pieces are line forms of \(\alpha_p\); their affine degree-two cohomology vanishes, again giving \(p\)-divisibility. The periods construction supplies infinite \(p\)-rank, while countability gives rank \(\aleph_0\). These conclusions agree with the separate constant-case arguments in the frozen proof.

At lines 4461–4465, successively evaluating one coordinate at zero decomposes the several-variable normalized defect into a finite direct sum of one-variable normalized defects over the bases \(U\times\mathbb A^i\). Those bases satisfy the same hypotheses. A purely transcendental extension does not create a purely inseparable root of an element of \(K\), so the height of \(j\) is unchanged; existence of supersingular fibres is unchanged as well. A finite repetition does not alter any of the displayed countably infinite multiplicities.

This proves the assertion for every finite positive number of coordinates. It does not assert an unexamined infinite-variable version.

## 9. Differences and issue disposition

| Item | Manuscript approach | Frozen reconstruction | Disposition |
|---|---|---|---|
| Central obstruction | Logarithmic Cartier and a purely inseparable root field | Norms and monogenic ramification after a separable closure | Different complete arguments; both checked |
| Absence of infinite height | Fixed character, \(p\)-basis intersection, iterated Cartier | Fixed degree-\(p\) local character, norm-forced monogeneity, ramification divisibility | Both prove \(p^\omega M=0\), not merely reducedness |
| Large finite multiplicities | Direct construction for every \(h\ge\max(1,s)\) | Every order at strict height zero, then Frobenius shifts | Same cyclic multiplicities |
| Witt symbol vanishing | Global reciprocity over \(\mathbb F_p(u)\) | Beli's explicit symbol lemma | Both valid, including \(p=2\) |
| Generic-to-global torsors | Finite-projective dilation; extra step for other components | Finite-projective dilation on the integral base | Same required mechanism; manuscript states a broader version |
| Global Frobenius ancestor | Fine modular curve, separability, unique roots, frame descent | Finite Frobenius on the elliptic moduli stack | Both valid through supersingular fibres |
| Small ordinary orders | Compatible split finite levels and affine \(H^2\)-vanishing | Frobenius shift and additive-polynomial quotients | Same indexing |
| Small orders with supersingular fibres | Specialization of Frobenius to zero on \(\alpha_p\) | Cokernel of the Hasse parameter in the low-Ulm calculation | Same infinite multiplicities |
| Countable-group criterion | Fuchs's stated Prüfer locator | Directly checked Kulikov primary proof | Mathematical condition verified; exact Fuchs theorem-number lookup not independently completed here |
| Arbitrary-dimensional injection | Explicit Picard argument plus Keller | Elliptic Picard argument plus Stacks Tag 0H8E | Correct scope; no dimension-two restriction |

**Substantive mathematical defects found: none.**

**Required corrections to Theorem J's statement or proof found: none.**

The difference in proof method is genuine and was visible only after the independent record had been frozen, saved, and verified. Similarities in the generic Witt-symbol construction, transfer, and dilation are already present in the frozen text; they were not introduced by post-freeze comparison.

## 10. Primary-source checks and honest access limits

The following sources were read specifically during this comparison, in addition to the pre-freeze primary checks already documented in the frozen reconstruction.

1. **Illusie (1979).** Printed page 518, equations (2.1.22)–(2.1.24), directly inspected both as extracted text and as a rendered image of the supplied original PDF. Printed pages 519–521 were read for the iterated \(B_n\) construction and its local-freeness properties. The PDF at /workspace/scratch/26bba572f9b0/tmp/sources/p01_new_variable/illusie_cartier.pdf has SHA256 **bf9b783b4f5f255133c68ccb544aec029f25828aa943a744ccb6958d51f218d8**. Direct web PDF retrieval failed, so that failure was not represented as a successful source read; the supplied primary scan was used.

2. **Katz (1973).** Section 1.4, printed page 81, was opened from the author's Princeton-hosted original PDF. Its stated étaleness away from \(j(j-1728)=0\) validates the generic separability required at manuscript line 4409. The supplied copy has SHA256 **f9c14dc0c8da65bbe355926d149141b548a03e4016b883c4b800b14150cc2b1a**.

3. **Keller (2016).** Theorem 4.4 and its proof were read in the supplied primary author-version text, including the exact regular/noetherian/integral/separated hypotheses and the generic-point Leray argument. The relevant version is the one identified by the manuscript bibliography, with its author PDF at the URL below.

4. **Stacks Project, Tag 0H8E.** Remark 110.74.2 was reopened directly. It explicitly gives the all-dimensional regular-base section-extension and \(H^1\)-injectivity statement and sketches the Picard argument. This is also a source already checked before the independent freeze.

5. **Fuchs (2015).** The official publisher book and Chapter 3 pages were opened. They confirm the book, year, chapter title, and page range 75–129. The publisher preview did **not** expose page 96 or Theorem 5.3. I therefore do not claim to have independently verified that exact secondary theorem-number/page locator in this comparison. The countable/no-infinite-height criterion itself was already checked directly in Kulikov's primary article, Theorems 2–3 and the explicit Prüfer corollary on pages 168–169, before freeze. This is a bibliographic-access qualification, not an unresolved mathematical step.

### References

Beli, C.-N. (2018). *A representation theorem for the \(p^n\)-torsion of the Brauer group in characteristic \(p\)* (arXiv:1711.00980v3), Proposition 1.1 and Lemma 2.2(i). https://arxiv.org/abs/1711.00980

Fuchs, L. (2015). *Abelian groups*. Springer. https://doi.org/10.1007/978-3-319-19422-6. Publisher chapter record: https://doi.org/10.1007/978-3-319-19422-6_3

Illusie, L. (1979). Complexe de de Rham–Witt et cohomologie cristalline. *Annales scientifiques de l'École Normale Supérieure, 12*(4), 501–661. https://doi.org/10.24033/asens.1374

Katz, N. M. (1973). \(p\)-adic properties of modular schemes and modular forms. In *Modular functions of one variable III* (Lecture Notes in Mathematics, Vol. 350, pp. 69–190). Springer. https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf

Keller, T. (2016). On the Tate–Shafarevich group of abelian schemes over higher dimensional bases over finite fields. *Manuscripta Mathematica, 150*, 211–245. Author version: https://www.timo-keller.de/articles/TateShafarevich.pdf

Kulikov, L. Ya. (1941). On the theory of Abelian groups of arbitrary cardinality. *Matematicheskii Sbornik, 9(51)*(1), 165–181. [Russian, with German summary.] Primary scan: https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&option_lang=rus&paperid=6054&what=fullt

Spriano, L. (2000). On ramification theory of monogenic extensions. In I. Fesenko and M. Kurihara (Eds.), *Invitation to higher local fields* (Geometry & Topology Monographs, Vol. 3, pp. 151–164). https://msp.org/gtm/2000/03/gtm-2000-03p.pdf

The Stacks Project Authors. (2026). *The Stacks Project*, Remark 110.74.2, Tag 0H8E. https://stacks.math.columbia.edu/tag/0H8E

## 11. Preservation and final scope conclusion

The manuscript has not been edited. The independent proof retains its original 48,653 bytes, SHA256 **9803e7b5f9bbb118ba68f82ad2848b8b887e4a3169d56e8f5bd1a4a1e51af72d**, and read-only mode. The comparison-version manuscript hash was checked again after the substantive reading and remained **6302fe72339904fb235f3676a5de54a2b52f3932f560cc93b7a863d6ed6977b4**.

This comparison supports the full conclusion of Theorem J for all the stated bases, all primes, every finite positive affine-space dimension, constant and nonconstant \(j\), every inseparability height, both the everywhere ordinary and supersingular-fibre cases, and every finite cyclic multiplicity. There is no remaining mathematical gate within that scope. The one explicitly unverified exact locator is the Fuchs secondary theorem-number/page citation; the needed theorem is independently source-verified in the primary literature.

No finite computation is claimed to certify the geometric or infinite-height arguments. The pre-freeze controls and their false controls retain the narrower role recorded in the immutable independent reconstruction.

## 12. Closing-provenance delta after the substantive comparison

After the mathematical comparison and the initial writing of this record, root changed only the closing “Method and availability” section. I independently checked the full source diff, not merely the description of that change.

The preserved pre-edit source is:

    /workspace/scratch/26bba572f9b0/tmp/p01_pre_release_metadata.tex

Its SHA256 is the comparison version **6302fe72339904fb235f3676a5de54a2b52f3932f560cc93b7a863d6ed6977b4**. The subsequent current TeX has SHA256 **55d8731baa805193e1e26128148dd120efba30b3549b1193693a7a8d68e29962**. The only unified-diff hunk starts at old line 5036 and changes the prose beneath “Method and availability,” beginning at old line 5039. All mathematical statements, proofs, and bibliography entries are byte-identical outside that prose replacement; later bibliography line numbers consequently move.

The change updates the model/audit provenance and finite-control description. It does not alter Theorem J or any dependency checked here. Therefore the mathematical comparison applies unchanged to the later hash, while every line locator in this record remains explicitly tied to the preserved 6302fe72… version.

The delta and preserved-proof hashes were checked at **2026-12-06 23:28:13 UTC**. The frozen independent reconstruction still had its original SHA256 and mode 0444. No manuscript edit was made by this checker.

