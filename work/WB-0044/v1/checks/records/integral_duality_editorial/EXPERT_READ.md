# Full expert reading: integral incidence autoduality

## 1. Review status, exposure, and hashes

**Review date:** 30 November 2026 (UTC).

**Checker:** GPT-6 Astra Pro (OpenAI); parent-supplied mode label “ChatGPT Pro”; numerical reasoning effort not exposed.

**Check type:** exposed, targeted, full-text expert mathematical reading. This is a same-model AI review, not a human review, formal verification, or a second statement-only attempt. I read the complete original TeX draft, including all six formal statements, all proof text, the alternative dimension argument, scope statements, method declaration, and bibliography. I then read and checked the specific revisions described below.

**Verdict for the revised TeX:** all six formal statements and their proofs are mathematically sound; no unresolved proof gap or required mathematical correction was identified. One inaccurate sentence in the first draft was corrected, and one proper-intersection justification was strengthened, during this review. The unconditional dimension bound is supported by the exact chosen-miniversal-cycle injection in ACMV Proposition 8.2; it does not need the positive-characteristic standard torsion assumption.

### Artifacts reviewed

The paper is `VOL_III_A_MOTIVES_output/papers/03_integral_incidence/VOL_III_A_MOTIVES_03_integral_incidence.tex`.

- Initial TeX SHA256: `c6d5466335f4509c6019668322124f080f5da343dbba9fcf40743c91d962ec37`.
- Intermediate corrected TeX SHA256: `fb0862252ae7e7e71a23b6737ba43a02f9641e8af479f06231a14d6cf3f36582`.
- **Final-candidate TeX SHA256 covered by the final verdict:** `fab241b9e38acfab3d9b7f4c2e3a3dbb8e52643309f5887196abe23b3237921f`.
- Initial PDF SHA256, checked against the supplied artifact: `143c1660b5f2131551c157d5bd34c3a5be1d7d0d5259eb2d4e204d143de945ad`.
- Final-candidate PDF SHA256, verified after the parent rebuilt it: `9a8dd8c935ed6473f4b617c144552733c87640615777e0cb3f7a4f0131ed4ae7`.

The mathematical verdict binds the final-candidate TeX, which I read in full after the source edits as well as reading the initial draft in full. The PDF hash identifies the corresponding build supplied by the parent. This review was a full mathematical text reading, not an independent visual-layout audit; the parent handles that audit. Later changes are outside this exact hash unless separately recorded.

The earlier statement-only record was preserved. Its proof file remains at SHA256 `a3efda8efcbfbc9a2e8d025f557e948ae74661d50efc43f4a0097a9e5cbf1c96`. The earlier independent exposure boundary has not been retroactively altered. This current record begins after the parent explicitly authorized exposure to the paper.

## 2. Statement-by-statement verdict

| Formal statement | Verdict | Decisive checks |
|---|---|---|
| Theorem A, failure of integral incidence autoduality | Pass | The compatibility equation forces a degree-eight isogeny defined over the original field. Its three-dimensional kernel inside two-torsion contradicts the generic S7 module. The hypothetical geometric isomorphism itself need not descend. |
| Lemma 2.1, monodromy of the coefficient family | Pass | The marked hyperelliptic stack is presented by the stated connected group quotient. Its atlas induces surjection on geometric fundamental groups. Finite separable and purely inseparable changes preserve the connected algebraic monodromy in the stated ways. |
| Lemma 2.2, primitive symplectic summand | Pass | Contraction splits wedge multiplication with coefficient two. The fourteen displayed one-dimensional weight spaces exhaust the primitive representation. The two root operators connect its two Weyl-group weight orbits with nonzero coefficient. |
| Proposition 2.3, unconditional dimension bound | Pass after the recorded wording correction | ACMV gives the selected miniversal Tate-module injection. It is induced by the cycle on cohomology and can be spread. If the primitive summand survives, its restriction is injective on every fiber. An ordinary fiber supplies a negative-valuation Frobenius eigenvalue, impossible in H1 of an abelian variety. |
| Lemma 3.1, doubled incidence | Pass | The revised coordinate automorphism makes the total intersection transverse with multiplicity one. Proper pushforward and flat pullback give the integral factor two, including the constant-family normalization and the stated sign. |
| Lemma 4.1, irreducible two-torsion | Pass | Generic S7 Galois group survives perfection. The only relation among the seven ramification classes is the full-set relation. The even-sum representation has no nonzero proper invariant subspace. |

The alternative dimension argument under the compatibility hypothesis also passes. It correctly uses nondegeneracy of the incidence form of a normalized integral miniversal family to get the cylinder injection, then repeats the same monodromy and ordinary-specialization argument. It does not rely circularly on the unconditional proposition.

## 3. Corrections identified and checked

### 3.1. Corrected lisse-sheaf assertion

The first draft said that the quotient's kernel was the same Lefschetz summand on every fiber. That sentence was not literally valid for every possible quotient: the kernel can be zero when both irreducible summands survive, or the primitive summand when only the standard summand survives.

I requested the more precise argument now in the revised TeX: the Lefschetz/primitive decomposition spreads; if the restriction of the quotient map to P(1) is nonzero generically, irreducibility makes it injective there; because it is a morphism of lisse sheaves, its rank is locally constant, so it stays injective on every fiber. This is enough to carry the problematic Frobenius eigenvalue to H1(B_s). The revised wording correctly resolves the issue.

This was a repair to a sentence inside a valid proof strategy, not a counterexample to the proposition.

### 3.2. Strengthened proper-intersection proof

The first draft invoked expected codimension and generic finiteness. Those facts were true, but the actual properness and multiplicity are clearer from the automorphism

\[
(t,s,x)\longmapsto(x-t,x-s,x)
\]

of A³. It takes the two pulled-back translating-curve conditions to D×A×A and A×D×A. Their scheme-theoretic intersection is D×D×A, smooth of dimension five. The two regular embeddings meet independently in separate coordinates, so the intersection product is its fundamental cycle with coefficient one. There is no excess component in the total incidence space above t=s, even though an individual diagonal fiber has larger dimension.

The revised TeX includes this argument correctly. It makes the cycle-theoretic normalization fully explicit.

### 3.3. Optional cohomological paragraph removed

The parent removed the optional exterior-algebra/Poincare-pairing paragraph after Lemma 3.1. I had checked its factor and sign, but it was unnecessary to the proof. Its deletion does not remove any premise used later. The integral calculation now carries the normalization by itself. The accompanying method sentence accurately describes the exterior calculation as an arithmetic consistency check remaining in the program.

### 3.4. Suggested source locator

The sentence identifying the chosen Tate injection with the cycle's cohomological action is mathematically correct. For a more explicit source, I recommended ACMV, *On the image of the second l-adic Bloch map*, Proposition A.23, printed pp. 40–41 in the opened author PDF. This proposition states compatibility of Bloch realizations with correspondences. The citation is a verification improvement, not an unresolved hypothesis. I supplied the source URL and hash to the separate source checker at the parent's request.

### 3.5. Final-candidate source and explanatory changes

The final candidate adds the Proposition A.23 citation, adds Stacks Tag 04DZ to the purely inseparable invariance statement, expands the matrix argument into unit roots followed by Frobenius reciprocity, and adds exact isogeny-degree citations. It also refines bibliography metadata and locators. I read the whole final-candidate TeX and checked these changes. No formal statement changed, and the added explanations are correct.

In particular, the nonzero degree-three reduction of the reciprocal Frobenius polynomial gives exactly three unit roots at the F5 point. The polarization relation for Frobenius supplies the reciprocal eigenvalues q/alpha, so the other three slopes are one. The cited Milne Lemma 19.2 states the polarization/Rosati relation from which this reciprocity follows. The newly cited degree results give degree n^(2g) for multiplication and equal degrees for an isogeny and its dual. Stacks Tag 04DZ supplies invariance of the etale site under a universal homeomorphism, including a purely inseparable field extension. These source additions were directly checked.

## 4. Detailed examination of the delicate steps

### 4.1. Exact type of the miniversal map

For a miniversal cycle Γ on B×A with induced regular family map [r], the cited proposition gives an injection

\[
T_\ell B\hookrightarrow H^3(A_k,\mathbf Z_\ell(2))_\tau
\]

for a prime ℓ different from 5 and prime to r. Such an odd prime exists. Tensoring with Qℓ gives the displayed rational injection. No conclusion is inferred about every torsion prime, nor about the algebraic representative map being injective on all torsion.

The action is geometric. With b=dim B, the dimension-zero Bloch/Albanese identification and compatibility with the correspondence Γ identify the source with H^{2b−1}(B,Qℓ(b)). Thus the injection is induced by a cycle, rather than merely being an abstract Galois embedding. Its dual has exactly the types displayed in the paper:

\[
H^3(A,Q_\ell(2))^\vee=H^3(A,Q_\ell(1)),
\qquad (V_\ell B)^\vee=H^1(B,Q_\ell).
\]

The first equality uses Poincare duality in dimension three; the second is the canonical Tate-module description of H1. No polarization of B is needed for this dualization.

### 4.2. Field stages and spreading

B and the selected cycle are defined over K, and each uses only finitely many coefficients. They therefore descend to some F^{1/5^m}. A model of this finite stage is a finite Frobenius pullback of the coefficient scheme. Shrinking permits an abelian-scheme model of B and a cycle on the product of the two smooth proper families. Correspondence operations then give a map between the appropriate lisse sheaves. Its generic rank and the rank of its restriction to the primitive summand persist on a connected open.

The proof does not identify B_s with the algebraic representative of A_s. That identification can fail in specialization and is not required: B_s only needs to remain an abelian variety. Likewise, the finite extensions used in the alternative argument do not replace the original field K when the final two-torsion kernel is considered.

### 4.3. The stack-to-coefficient monodromy transfer

Marking a Weierstrass point is a finite etale operation in characteristic different from two. A coordinate on the quotient line placing that point at infinity and an anti-invariant coordinate for the double cover give a monic septic locally. Their transformations are exactly affine changes in x together with y scaling satisfying c²=a⁷.

The multiplicative factor has the explicit parameterization a=s², c=s⁷ and inverse s=c/a³; it is connected and smooth. Together with translation this gives the stated two-dimensional connected group G. Therefore the atlas S→[S/G] is a smooth surjection with geometrically connected fibers. Pulling a connected finite etale cover back along it remains connected, which proves the needed surjectivity of geometric fundamental groups. This justifies using the moduli monodromy theorem for the exact coefficient family, rather than assuming that arbitrary dominance preserves monodromy.

### 4.4. Primitive irreducibility and its use

The decomposition has multiplicity one. In the explicit proof, the root operator taking e2 to e3 and f3 to −f2 sends e1∧e2∧f3 to e1∧(e3∧f3−e2∧f2). The opposite operator returns a nonzero multiple, namely two times the original vector with the stated choices. Weyl-group operations move within each of the two weight sets. Hence a nonzero invariant subspace contains all fourteen weight lines.

This argument is over Qℓ, a characteristic-zero field; no reduction modulo ℓ is being used. The standard and primitive summands are stable under similitudes, so arithmetic Frobenius preserves them as well. Consequently a quotient containing the primitive representation cannot retain only a benign subset of its Frobenius eigenvalues at specialization.

### 4.5. The ordinary specialization

For f=x⁷−x over F5, the derivative is nonzero at every root: it is −1 at zero and 7−1=1 at a nonzero root. Expanding f² gives x14−2x8+x2. The coefficients indexed by 5i−j produce the displayed matrix with middle entry 3 and determinant −3=2 in F5. Thus the ordinary locus is nonempty, and its open condition is dense in the integral coefficient scheme and its Frobenius pullbacks.

At an ordinary closed point, H1(A) has three slope-zero and three slope-one eigenvalues. Wedge degree three and twist one produce a slope −1 eigenvalue and a slope 2 eigenvalue. The Lefschetz standard summand has only slopes zero and one; therefore the exceptional eigenvalues lie in P(1). If that summand survived in H1(B_s), the latter would have an eigenvalue with negative 5-adic valuation, contradicting integrality of its Frobenius characteristic polynomial. This is a comparison of eigenvalues of the same cohomological correspondence at an actual finite-field point; it is not an unsupported specialization assertion about algebraic representatives.

### 4.6. Integral incidence and the final arithmetic obstruction

The degree-two map from ordered pairs on C to W2 gives [D]*[−D]=2[Θ] in the integral Chow group. Proper pushforward commutes with the flat pullback along d(t,s)=s−t. The constant-family cross terms subtract the two axis restrictions, and the constant/constant term vanishes because it is pulled back from CH4(A)=0. Thus the normalized divisor correspondence is precisely the displayed doubled difference-pullback class. Restriction to {t}×A gives −2λA in the paper's convention.

The compatibility equation implies finite kernel for u before invoking the dimension bound. Once dim B≤3 is known, u is an isogeny. Degrees give (deg u)²=64, so deg u=8, and the same equation implies ker u⊂A[2]. The family and its regular map are defined over K, so this subgroup is Galois stable over K even if ρ is only geometric.

The odd-degree hyperelliptic presentation of two-torsion is verified directly in the paper, including the absence of additional relations. A generic septic has full S7 splitting group even in characteristic five; the elementary invariant-field argument does not require the group order to be prime to the characteristic. Perfection leaves the separable splitting group unchanged. Finally, the transposition argument proves irreducibility of the six-dimensional even-sum module, excluding a rank-three kernel.

## 5. Primary-source checks performed for this reading

I reused primary papers independently opened in the earlier check and opened the exact published/source versions newly relevant to the draft. I did not rely on a root or other worker's proof report. The later exchange with the source checker supplied only the requested primary locator and cached bytes.

| Source | Exact locator checked | Role |
|---|---|---|
| ACMV, *A functorial approach to regular homomorphisms*, published PDF, DOI 10.14231/AG-2023-003 | Section 8.1, Theorem 8.1, Section 8.2 and Proposition 8.2, pp. 119–120; miniversal discussion leading to it | Confirms the unconditional selected-cycle injection, hypotheses, target torsion-free quotient, and Galois equivariance. Earlier primary checks cover Lemma 4.7 and the base-change results. |
| ACMV, *On the image of the second l-adic Bloch map*, author PDF | Proposition A.23, printed pp. 40–41 | Confirms compatibility of Bloch and l-adic Bloch maps with correspondences. |
| Achter–Pries, *The integral monodromy of hyperelliptic and trielliptic curves* | Theorem 3.4 and Corollary 3.5, author pp. 13–14 | Full symplectic monodromy at the relevant odd prime, already directly checked in the frozen independent attempt. |
| Achter–Howe, *Hasse–Witt and Cartier–Manin matrices: a warning and a request* | Sections 2.5 and 3.1 | Matrix convention, coefficient calculation, and Frobenius connection. The explicit arithmetic is independently checked above. |
| Milne, *Abelian Varieties*, 2 January 2022 author version | Theorems 8.2, 11.1, 15.1, 19.1 and Lemma 19.2 | Multiplication degrees, dual-isogeny kernels, exterior cohomology, canonical duality with Tate modules, Frobenius integrality and the polarization relation giving reciprocity. |
| Milne, *Jacobian Varieties*, 12 June 2021 author version | Theorem 5.1; Section 6 and Summary 6.11 | Birationality of C^(2)→W2 and the theta principal polarization. |
| ACMV, Astérisque 455 (2025) | Section 12.3.1, diagram (12.3) | The incidence/cylinder pairing identity for the alternative argument, directly checked earlier. |
| Stacks Project | Tag 04DZ, Theorem 59.45.2 | Invariance of the small etale site under a universal homeomorphism. |

The additional primary URLs opened during this exposed review were:

- https://api.algebraicgeometry.nl/Article/19846/2023-1-003.pdf
- https://www.math.uni-bielefeld.de/~vial/algrep-functor.pdf
- https://www.math.colostate.edu/~achter/math/hwcm0618.pdf
- https://www.jmilne.org/math/xnotes/AVs.pdf
- https://www.jmilne.org/math/xnotes/JVs.pdf
- https://stacks.math.columbia.edu/tag/04DZ

Relevant retrieval identifiers: `turn457243322view0`, `turn463581808view0` (published ACMV); `turn639869021view1`, `turn331739867view0` (author ACMV); `turn639869021view2`, `turn331739867view1`, `turn331739867view2` (Achter–Howe); `turn457243322view1`, `turn463581808view1`, `turn463581808view2` (Milne AVs); `turn457243322view2`, `turn463581808view3`, `turn463581808view4` (Milne JVs). The Bloch-map Proposition A.23 was read from the previously downloaded primary PDF and its freshly extracted text.

Final-delta retrieval identifiers: `turn989752313view0` (Stacks Tag 04DZ); `turn989752313view1` (Milne Lemma 19.2); `turn989752313view2` (Milne Theorem 11.1); `turn989752313view3` (Milne Theorem 8.2).

### Byte hashes obtainable in this reading

- Published ACMV functorial paper: 618255 bytes, SHA256 `73ac8f1dcc35734d880e311abc5b9b691fc47c87e1c6273512700022f7e3f3af`, cached at `/tmp/integral_duality_editorial_sources/acmv_functor_published.pdf`.
- Achter–Howe author PDF: 521774 bytes, SHA256 `8d6b71dc32c4b6cf83f0158c3c1bfd5bdc427762ec61cc155c7751c2647ede17`, cached at `/tmp/integral_duality_editorial_sources/achter_howe.pdf`.
- ACMV Bloch-map author PDF, reused: 438791 bytes, SHA256 `9b6950b3d8e9010b9a966f58fc221d5f94779a5e9d356cea4dff6f1af43e0dff`, cached at `/tmp/integral_duality_blind_sources/acv_bloch.pdf`.

The two current Milne PDFs were opened successfully through web retrieval, but direct byte-download attempts returned HTTP 406, so this report does not invent hashes for them. Earlier source hashes remain in the frozen independent ledger and are not overwritten.

## 6. Limits and disposition

No paper file was modified by this checker. Corrections were sent to the parent, who implemented them; the resulting TeX hash was verified. No new theorem or broader quantifier is recommended. The claim continues to exclude only an isomorphism compatible with the exact integral incidence condition, not abstract self-duality or rational duality.

The historical/model provenance declarations in the method section were read as author-supplied records, not independently authenticated by this mathematical review. The review does not certify priority, journal suitability, repository publication state, or the absence of an existing exact containing theorem. PDF rendering and the final visual audit are the parent's separate task.

**Disposition: PASS.** The final-candidate mathematical text at TeX SHA256 `fab241b9e38acfab3d9b7f4c2e3a3dbb8e52643309f5887196abe23b3237921f` passes this full exposed expert reading and final-delta check. There are no unresolved mandatory mathematical corrections. The Proposition A.23 locator and the additional exact source citations have been incorporated and checked. The frozen statement-only proof remains a distinct earlier record.
