# Exposed expert review: simply connected surface criterion

## 1. Identity, exposure, and review state

**Date:** 30 November 2026 (UTC).

**Checker:** GPT-6 Astra Pro (OpenAI); parent-supplied mode label “ChatGPT Pro”; numerical reasoning effort not exposed.

**Check type:** exposed full mathematical expert reading, followed by an explicitly exposed comparison with a separately frozen statement-only construction. This record is not an independent reproof, a human review, or formal verification.

I read the entire initial manuscript, including all six formal statements and all proof text, at:

`VOL_III_A_MOTIVES_output/papers/04_simply_connected_surfaces/VOL_III_A_MOTIVES_04_simply_connected_surfaces.tex`

Its initial SHA256 was:

`4d2a4adfc72eef30fc8facca9121370183269f944c633b25bb29739b6714d77f`.

I also read the relevant primary Yuan source supplied by the parent, including Section 4, the two main reduction/positivity statements, and the convention that varieties are geometrically integral. I did not need to read the supplied original proof files under `base/returns/RESEARCH_SA05`.

The parent subsequently authorized comparison with the independently frozen record `records/surface_blind/independent_check.md`, SHA256:

`38f7d925d659b2d93a2ca923027ec200d2ef94aa41a47cd3bcd3a68db47cb8ce`.

That file was opened only after the parent reported its freeze and after I had completed the first manuscript reading. Its Hilbert-square argument is therefore a later exposed input to this review. No claim of another blind reconstruction is made. The frozen file was not modified.

**Final verdict: PASS, exposed full mathematical expert reading.** No unresolved mathematical gap was identified in either proof or in any of the final manuscript's sixteen formal statements and remarks. This verdict is bound to the final TeX SHA256

`660f451c7e8c4df62537135d047f48ae0f9f3f6c4819100887d0c53361284540`.

The first manuscript's six statements were correct. I requested two precision repairs in the generic pointed-cover paragraph; the printed coherent-base-change and fpqc-descent repairs were subsequently read and accepted. The separately frozen Hilbert-square argument was also correct. I recommended the finite-pullback proof of ampleness, which the expanded manuscript implements.

The complete 721-line post-freeze editorial section `records/surface_editorial/HILBERT_SECOND_PROOF.tex` was read at SHA256

`8cae4fd234d248052241a7f746b8c1e4478102f8518a123251b084e05d23239b`.

The complete 1,029-line merged manuscript, including both theorem proofs, every formal statement and remark, all intervening argument, and the bibliography, was then read at SHA256

`56dde742663ac9c25ce6588dd752e8aa5e67e67c974da018fcd98964573afd6f`.

The final changes from that merged version are the one-level table of contents and the abstract's explicit distinction between the original Astra argument of 19 November and the current Astra Pro text, second proof, and renewed checks of 30 November. I read the changed header and abstract and verified the final hash above. These changes have no mathematical effect. This report does not certify the PDF's visual layout; the parent conducts that separate review.

## 2. Initial manuscript: statement-by-statement checks

| Formal statement | Verdict | Main issue checked |
|---|---|---|
| Theorem A, fixed-field simply connected surface criterion | Correct | The same fixed field and fixed prime are retained through both Tate/BSD transfers; all geometric and numerical requirements hold on one final surface. |
| Lemma 2.1, independence of the auxiliary prime | Correct | The nondegenerate algebraic invariant subspace rules out Jordan blocks at eigenvalue one under Tate surjectivity; no general Frobenius semisimplicity conjecture is assumed. |
| Lemma 3.1, finite fundamental group of the first model | Correct | The section kills the geometric base subgroup. The remaining quotient is abelian; Kummer, finite Néron–Severi torsion, and Artin–Schreier give finiteness and prime-to-p order. |
| Proposition 3.2, rebuilt simply connected model | Correct, with the requested descent clarification | The arithmetic complement gives the required cover over k and lifts the entire section. The generic cover is geometrically connected. The prime-to-p isogeny preserves the Hodge bundle, and the second model restores coherent H1=0. |
| Proposition 4.1, high-degree surface sections | Correct | Simultaneous finite-field Bertini, geometric connectedness, generic smoothness, coherent vanishing, fundamental-group preservation, and the numerical asymptotics can be imposed together. |
| Initial Proposition 6.1, final Proposition 7.1, cyclic quotient examples | Correct | The cyclic action is free in every stated characteristic; trace gives H1=0, Lefschetz computes the nontrivial group, and the surface-cut proposition supplies all extra conditions. |

The proof of Theorem A uses only these statements and the explicitly stated Yuan inputs. The scalar numerical refinements do not silently replace the testing surface by a different one after Tate has been invoked.

## 3. Detailed examination of the first proof

### 3.1. Fixed-prime Tate and Frobenius invariants

The intersection form on the rational Néron–Severi group is nondegenerate. Since the Galois action on that group factors through a finite group, averaging shows that the form remains nondegenerate on its invariant subspace. Norms from finite extensions represent every invariant rational divisor class over the original finite field.

If this subspace equals the full Frobenius-fixed subspace of H2(1), its orthogonal complement is stable under Frobenius and has no eigenvector of eigenvalue one. Frobenius minus one is therefore invertible on the complement. All generalized eigenvectors of eigenvalue one lie in the algebraic fixed space, where Frobenius is the identity. Independence of the characteristic polynomial from the auxiliary prime then gives the claimed fixed-prime equivalence. The argument is adequate and does not require semisimplicity away from eigenvalue one.

### 3.2. Exact use of Yuan's theorem

The source's positivity theorem is stated for K=k(t) with k finite and decomposes the given abelian variety up to K-isogeny into a constant factor and a factor with ample Hodge bundle. Its reduction theorem explicitly fixes k. Section 4 supplies the semistable fibration, the rank-form Artin–Tate/BSD equivalence, and the regular projective model of the same generic abelian variety with the displayed R1(O) identity.

The manuscript does not replace that generic abelian variety or extend the constants when applying the model theorem. For the dual generic variety, the R1(O) sheaf is the dual of the original ample Hodge bundle. On P1 its global sections vanish. Leray therefore gives H1(P,O)=0. The constant factor over k(t) has Mordell–Weil and analytic ranks zero. These are exact uses of the source rather than a blanket invocation of historical precedent.

### 3.3. Why the geometric fundamental group is finite prime to p

After shrinking the base, the generic group law spreads to an abelian scheme. The split proper-smooth homotopy sequence expresses the fundamental group of that open total space using its geometric generic fiber and its base. The section extends over the whole projective line. Its geometric base subgroup maps trivially in the full total space, since the geometric projective line is simply connected. Normality makes the map from the open total space's fundamental group surjective. Thus the full geometric group is a quotient of the abelian fundamental group of the generic abelian variety.

The rest is stronger than merely vanishing rational etale H1. Coherent H1=0 makes the connected Picard scheme trivial, including its infinitesimal structure. Kummer characters of prime-to-p order are then exactly the corresponding torsion in the finitely generated Néron–Severi group. Their union is finite. Artin–Schreier gives no quotient Z/p because the map on the algebraically closed constant field is surjective and coherent H1 vanishes. A nonzero abelian pro-p group would have such a quotient. Finite characters separate points of the remaining abelian profinite group, proving that it is finite of order prime to p.

### 3.4. The arithmetic complement and the lifted section

Choose the rational point coming from the section over a rational point of P1. Its splitting of the arithmetic fundamental-group sequence has closed image H. Because the geometric kernel G is finite, H has index |G| and is open. The connected cover attached to H has degree |G|. Its geometric subgroup is H∩G=1 and its arithmetic image is the whole constant-field Galois group; hence its geometric base change is connected and simply connected.

The lift of the entire section is justified, not merely a lift of one point. With these base points, the image of pi1(P1_k) is precisely H, because pi1(P1_k) is the constant-field Galois group. The lifting criterion for finite etale covers therefore applies to the whole section.

The total cover is connected and smooth, hence integral. Its generic fiber is consequently integral and finite etale over the original generic abelian variety. The lifted section supplies a K-point over zero. The global functions on this proper integral generic fiber form a finite extension field of K; evaluation at the K-point embeds that field into K, so it is K. Coherent cohomology under field extension then gives geometric connectedness. Smoothness upgrades this to geometric integrality.

### 3.5. Descent over the imperfect field K=k(t)

I requested replacing the phrase “proper smooth base change of H0(O)” by the precise coherent field-extension statement. I also requested making the descent of the pointed-cover group law explicit, since K is imperfect and Galois invariance alone over its algebraic closure is not a complete descent argument.

The parent's repair, now printed in the final manuscript and read in place, is valid. Over an algebraic closure, the pointed finite etale cover has its unique abelian-variety structure. On the double fpqc overlap, the two candidate multiplications lift the same multiplication into the original abelian variety. Their equalizer is open and closed, because the target cover is finite etale. Every geometric fiber of the source product is connected and contains the identity section in that equalizer, so the equalizer is the whole source. The same argument applies to inversion. Fpqc descent of morphisms therefore gives the operations over K, and the group identities are checked after the faithfully flat extension. This is an actual descent proof rather than an implicit appeal to perfectness. I directly opened Stacks Tag 023Q and checked that its fpqc sheaf/effective-epimorphism statement supplies exactly the asserted morphism descent.

### 3.6. Isogeny, Hodge bundle, and rebuilding

The new generic abelian variety gives an isogeny f:A→A1 of degree n prime to p. A quasi-inverse g can be chosen with gf=[n] and fg=[n]. Both maps extend to Néron models. On invariant differentials their composites are multiplication by n, an invertible scalar on the base. Thus the two Hodge bundles are isomorphic as vector bundles, not merely of equal rational degree. Semistable reduction is preserved by isogeny.

The second application of Yuan's model theorem is made to the identical generic variety D=A1 dual. It gives coherent H1=0 by the same argument as before. No unsupported assertion that H1=0 survives the initial finite etale cover is used. Both smooth proper models have the same generic function field, so birational invariance of the geometric etale fundamental group applies. Purity supplies that invariance without requiring a positive-characteristic weak-factorization theorem.

### 3.7. Simultaneous Bertini and geometric integrality

The two-density argument is valid over the original finite field. For a smooth proper fiber of dimension m−1 over a residue field of cardinality Q, the smooth-proper family has bounded Betti numbers. With B a bound for their sum, the Weil bounds give

\[
\log\zeta_{V_s}(m)\leq B\sum_{r\geq1}\frac{Q^{-r}}r,
\]

which tends to zero as the residue degree grows. Hence the density of equations cutting that fiber smoothly tends to one. Choosing a fiber with the sum of the two individual densities greater than one gives a positive lower density for simultaneous smoothness. This permits arbitrarily large degrees after every vanishing or numerical threshold has been imposed.

Smoothness of the chosen closed-fiber section implies relative smoothness near that fiber; properness and the openness of smoothness then give generic smoothness. The vanishing H2(V,L^{-d})=0 in ambient dimension at least three makes coherent H1=0 descend to the divisor. The generic-fiber vanishing H1(V_K,L^{-d})=0, in generic dimension at least two, makes the indicated coherent H1 map injective. The analogous H1 vanishing in the divisor sequence gives H0=the constant field after geometric field extensions, proving geometric connectedness. Smoothness then gives geometric integrality.

The Lefschetz isomorphism on fundamental groups is valid for the last cut from dimension three to two as well as for earlier cuts. Padding a surface by P1 preserves the coherent and fundamental-group invariants and the generic Picard identity component. The morphisms to P1 remain dominant; for the final smooth integral surface, dominance over the regular curve also gives flatness, so the Artin–Tate fibered-surface hypotheses hold.

### 3.8. Numerical requirements and the last transfer

For a fixed threefold W and a varying divisor dH, the formulas printed for K² and c2 are correct. Their common cubic term is d³H³ with H³>0. The ratio tends to one, c2 is eventually positive, and K² grows without bound. Adjunction gives a very ample canonical bundle once omega_W tensor L^d is very ample. The Hilbert polynomial gives chi(O_Y)=H³d³/6+O(d²), and coherent H1=0 gives pg=chi−1. All bounds therefore hold on the same final surface.

The generic Picard pullback A1→J has injective tangent map by the constructed coherent H1 injection, hence finite kernel. Poincare reducibility over K makes A1 an isogeny factor. The manuscript correctly notes the nonnegativity of analytic-rank defects needed to infer BSD for each factor from BSD for the product. The fixed-prime lemma and Artin–Tate then give the displayed chain back to the original surface, without a constant extension.

The Fermat examples are also valid. For r=5 or 7 as specified, every nonidentity diagonal group element has four distinct eigenvalues and hence only the four coordinate fixed points; none lies on the surface. The tame quotient is smooth etale, trace proves coherent H1=0, and Lefschetz computes its geometric group. Applying the high-degree construction to its product with P1 supplies all remaining conditions. The explicit qualification about enlarging constants for these strictness examples is retained and does not weaken the fixed-field theorem.

## 4. Exposed comparison: the frozen Hilbert-square proof

### 4.1. Overall verdict and additional value

The second proof is correct and materially different. After Yuan's fixed-field reduction to a surface S with H1(O)=0, it constructs a simply connected cover of Hilb2(S), controls its coherent H1 even in characteristic two, and transfers divisor Tate by an explicit algebraic correspondence. It does not repeat the abelian-fibration/model reconstruction. Its explicit scalar also avoids any unproved implication from Tate on an ample surface section to Tate on an arbitrary higher-dimensional ambient variety.

I directly opened Biswas–Hogadi: Corollary 1.3 applies to Hilbert schemes of at least two points on smooth projective surfaces over an algebraically closed field without a characteristic restriction. Together with the finite prime-to-p abelianization argument, it gives the required finite geometric fundamental group of the Hilbert square.

The descent of its geometric universal cover over k does not require a rational point. Any lift of a topological generator of the procyclic constant-field Galois group extends by profinite powers to a continuous section. Its projection is the identity because it is the identity on a dense cyclic subgroup. With finite geometric kernel, the section image is open of the required index.

### 4.2. Characteristic-two universal-family calculation

The local chart in the frozen proof is correct in every characteristic. The length-two ideal is

\[
(y-cx-d,\ x^2+ax+b),
\]

and its universal family is obtained by eliminating b. On the ordered blowup chart, x2=x1+t and y2=y1+ct, with

\[
a=-2x1-t,\qquad b=x1(x1+t),\qquad d=y1-cx1.
\]

These formulas identify the ordered blowup with the universal finite flat family of degree two. Off the diagonal the identification is the usual ordered-pair cover; the charts handle the diagonal and glue. In characteristic two the involution is still generically nontrivial and the double cover is generically separable, although its behavior along the exceptional divisor is wild.

Defining beta=q_*E is important. The quotient trace identity gives q^*beta=2E. In characteristic two, the map from the exceptional divisor to the reduced Hilbert boundary can be generically purely inseparable of degree two. No claim about the reduced boundary being the same divisor with the same multiplicity in all characteristics is needed.

### 4.3. The residual free action and coherent H1

For the maximal abelian cover T→S over the algebraic closure, the inverse image of the diagonal is the disjoint union of the graphs of G. The blowup is equivariant for W=(G×G) semidirect C2. A non-swap element can fix a geometric point only if it is the identity, because the action on T is free. A swap element (g1,g2)sigma can fix a point only if g1g2=1. Thus every stabilizer lies in H, the kernel of multiplication W→G.

If a residual coset fixes a point on B'/H, a representative moves a point of B' within its H-orbit. Multiplying by a suitable H-element produces a stabilizer, and hence that representative already lies in H. The residual G-action is therefore free, so the quotient map is finite etale. The resulting connected degree-|G| cover is the geometric universal cover of the Hilbert square.

The blowup formula and coherent Kunneth identify H1(B',O) with two copies of H1(T,O). Invariants under the anti-diagonal G vanish because |G| is prime to p and H1(S,O)=0. This alone is not enough for a wild quotient, but the supplied additive-torsor argument fills the gap.

That argument is valid. A Ga-torsor class killed on B' has a trivialization there. Translation of the trivialization by a group element differs by a global function, hence by a constant. The constants form a homomorphism H→Ga. Every generator of the form (g,g^{-1})sigma fixes an exceptional geometric point, so its constant vanishes by evaluation. These elements generate H. The resulting invariant section descends because the torsor is affine over the quotient and the invariant structure sheaf equals the quotient structure sheaf. Thus pullback on coherent H1 is injective even in characteristic two. Its image lies in the already zero invariant subspace.

### 4.4. Ampleness simplification, implemented in the final manuscript

The frozen proof's boundary-degree argument is consistent, but the following proof is simpler and avoids a separate Chow-line-bundle or reduced-boundary discussion. Let b denote the blowup and h a very ample divisor on S. Then

\[
q^*j(h)=h_1+h_2=b^*(h\boxtimes h),\qquad q^*\beta=2E.
\]

For sufficiently large a,

\[
q^*(a j(h)-\beta)=a\,b^*(h\boxtimes h)-2E
\]

is ample, because O(−E) is relatively ample for the blowup. Ampleness descends under a finite surjective morphism, so a j(h)−beta is ample. This works uniformly in characteristic two. Taking a positive multiple to make its pullback to the finite etale cover very ample preserves the inequality c=a²(h²)−2b²>0 after a is initially large enough. This simplification was sent to the parent before merger.

### 4.5. Independent verification of the scalar and correspondence types

I recomputed the pairing. Pulling to the blowup gives factors alpha1+alpha2, gamma1+gamma2 and a(h1+h2)−bE. Terms linear in E vanish after blowdown; E² pushes to −[Delta]. The nonexceptional terms integrate to

\[
2a^2(h^2)(\alpha\gamma)+4a^2(\alpha h)(\gamma h),
\]

and the exceptional-square term is −4b²(alpha gamma). Dividing by the degree two of q gives exactly

\[
\int_M j(\alpha)j(\gamma)A^2
 =\bigl(a^2(h^2)-2b^2\bigr)\int_S\alpha\gamma
  +2a^2\left(\int_S\alpha h\right)\left(\int_S\gamma h\right).
\]

All products have the correct degree and Tate twist. For a surface Y cut by mL and then dL inside the fourfold cover Z, the transpose correspondence has the type

\[
H^2(Y,\mathbf Q_\ell(1))
\xrightarrow{i_*}H^6(Z,\mathbf Q_\ell(3))
\xrightarrow{f_*}H^6(M,\mathbf Q_\ell(3))
\xrightarrow{q^*}H^6(B,\mathbf Q_\ell(3))
\xrightarrow{r_{1*}}H^2(S,\mathbf Q_\ell(1)).
\]

Projection formulas and Poincare duality then give

\[
vu(\alpha)=e m d\bigl[c\alpha+2a^2(\alpha\cdot h)h\bigr],
\qquad c=a^2(h^2)-2b^2>0.
\]

The maps also send divisor classes defined over k to divisor classes defined over k: i_* raises codimension from one to three, the finite maps preserve codimension, and r1_* lowers it by two. For a Frobenius-invariant alpha, Tate on Y makes vu(alpha) algebraic; the rank-one term is already a scalar multiple of the k-divisor h, and the remaining nonzero scalar is invertible in Q_l. No prime-to-ell restriction on that scalar is necessary. The argument is valid for ell=2 when p is odd and for p=2 when ell is odd.

The second cut must grow inside a fixed threefold, as the frozen proof and the final manuscript explicitly require. This yields the same ratio limit one; growing both divisors together would not give that numerical conclusion. Both texts observe and avoid this potential mistake.

### 4.6. Full reading of the expanded section and final merged statements

The expanded proof was read in full, not merely compared through its statement. It provides ten additional formal environments, all of which pass:

| Final formal statement | Verdict | Specific verification |
|---|---|---|
| Proposition 6.1, Hilbert-square surface reduction | Correct | Every cover, divisor class, cut, and correspondence is defined over the original finite field; the final scalar transfers the fixed-prime Tate assertion. |
| Lemma 6.2, universal family and quotient | Correct | The canonical conjugation on a quadratic algebra gives the map to the ordered product; the displayed inverse polynomial charts work over the integers. Etale-local gluing and normality prove the finite flat double quotient, including characteristic two. |
| Lemma 6.3, integral trace and blowup identities | Correct | The finite flat fiber product has precisely the diagonal and involution graph as its top-dimensional cycle, each with multiplicity one. Graph composition is Tor-independent. The exceptional self-intersection pushes to minus the diagonal. |
| Remark 6.4, characteristic-two boundary multiplicity | Correct | In odd characteristic the reduced boundary pulls back to twice E and E has generic degree one over it. In characteristic two the boundary pulls back to E and E has generic inseparable degree two. In both cases q*beta=2E. |
| Lemma 6.5, finite prime-to-p abelianization | Correct | Kummer and finite NS torsion bound all prime-to-p characters, while Artin–Schreier kills the abelian pro-p quotient; Biswas–Hogadi applies without a characteristic restriction. |
| Lemma 6.6, arithmetic cover | Correct | Profinite powers of any lift of Frobenius give a continuous section. Its image has the required open finite index and yields a geometrically connected simply connected cover over k without a rational-point assumption. |
| Lemma 6.7, additive-torsor injection | Correct | Fixed-point generators kill all translation constants. Invariant sections descend on affine quotient patches without any flatness hypothesis on the original wild quotient. |
| Lemma 6.8, coherent H1 on the cover | Correct | The invariant-ring quotient exists as a finite projective scheme. Its residual group action is free, so its map to the Hilbert square is etale. The local two-chart blowup computation, equivariant Kunneth decomposition, tame anti-diagonal invariants, and fixed-point involutions prove coherent H1=0. |
| Lemma 6.9, ample class and pairing | Correct | Integral pushforward defines actual Cartier classes; finite pullback proves ampleness uniformly in the characteristic. Both coefficients in the full-cohomology pairing are correct, and the scalar c is positive. |
| Lemma 6.10, two absolute ample cuts | Correct | Plain Poonen Bertini, Serre vanishing, and Lefschetz apply directly to the fourfold, with no map to P1 assumed. The threefold is fixed before the second degree grows. The lemma claims only the geometric and numerical conditions, with the Tate transfer proved separately. |

The full expanded characteristic-two proof includes details that were previously implicit in the frozen argument. In particular, it constructs the quotient by the coherent invariant algebra, proves the point-orbit description, distinguishes free residual actions from wild intermediate stabilizers, and proves blowup preservation of coherent H1 by a two-affine Cech calculation. Each of these additions was checked and is correct. The trace lemma establishes a correspondence identity on all cohomology, so the pairing is not restricted to already algebraic classes. Dividing by two is permissible in Q_l even at l=2; the integral correspondence itself needs no such division.

The original two-cuts draft said “all the properties” of the reduction proposition, which could be read as including its Tate-transfer assertion. The merged statement correctly says “all the geometric and numerical properties.” The merged geometric-genus proof uses the divisor exact sequence and the Hilbert polynomial, agreeing with the first proof and requiring no new surface Riemann–Roch citation. Both changes were read and accepted.

The merged second proof invokes the existing fixed-prime lemma and Yuan's fixed-field H1(O)=0 reduction instead of reproducing a separate equivalent corollary. Its quantifiers are valid: the assumed fixed-prime test on the final class gives Tate for every irregularity-zero surface at that prime; prime independence then supplies Yuan's every-prime premise surface by surface. No constants are enlarged.

## 5. Primary sources opened and exact source bytes

The following primary mathematical material was read directly in this review:

- Yuan source `/tmp/sa05_primary/Yuan2021/Yuan2021.tex`: Theorem 1.1 near lines 251–255; Theorem 1.6 near lines 372–375; the geometrically integral convention near line 544; Section 4, lines 1897–2155, including the model theorem and all four reduction steps. SHA256 `31a35ddec779c0f217fc444e7cf2a2d69b6ba50121ca82e4599eb06649234b2b`.
- Biswas–Hogadi, *On the fundamental group of a variety with quotient singularities*, arXiv:1311.6086v1: Theorems 1.1–1.2 and Corollary 1.3, especially PDF page 2. Opened https://arxiv.org/pdf/1311.6086, retrieval `turn773808226view0`. The available primary TeX source at `/tmp/VOL_III_A_MOTIVES_surface_blind_sources/Biswas_Hogadi_1311.tex` has SHA256 `0095210f54558f5c484db3185acc6edc40111dcd8cc3a43b0b13defca5cacf14`.
- Fogarty, *Algebraic families on an algebraic surface*, AJM 90 (1968), 511–521: the Hilbert-scheme smoothness and Hilbert–Chow material, with the length-two local description checked independently above. Opened https://pi.math.cornell.edu/~mike/7670-fa20/references/fogarty-1968.pdf, retrieval `turn773808226view1`; cached PDF SHA256 `f1a69853b7e20e1d94e62370e6502c72953dc7174e742f3e63346fe0c76b08bf`.
- Poonen, *Bertini theorems over finite fields*, author version dated 31 August 2004: Theorem 1.1 and the definition of limiting density. Opened https://math.mit.edu/~poonen/papers/bertini.pdf, retrieval `turn686618354view0`; cached PDF SHA256 `52bbee7fc56a181b5c745d729a9125e4bfd702a5a860058043874bfba0d17e9d`.
- SGA 2, recomposed/annotated edition: Expose XII, Corollary 3.5, corrected p. 120, original p. 152. Opened https://www.cmls.polytechnique.fr/perso/laszlo/sga2/sga2-smf.pdf, retrieval `turn686618354view1`; cached PDF SHA256 `1c648d9588367c7ebcaa1b9c7d043642b8ee470e8d4f5e23579448ec3d858da1`.
- Stacks Project, Lemma 35.13.7, Tag 023Q: https://stacks.math.columbia.edu/tag/023Q, retrieval `turn217158704view0`. Read the fpqc universal-effective-epimorphism and representable-sheaf formulation used for the group-law descent. No local source-byte hash was obtained for this dynamic page.

The remaining SGA and Stacks exact locators were separately audited by the source worker, whose final merged proof/source PASS was reported by the parent. This mathematical reading checks the actual applications of the fundamental-group, pointed-cover, Néron-model, purity, quotient, and ampleness statements; it does not claim that every historical locator was independently reopened twice. The source-worker verdict is separate from my mathematical verification and is not represented as an additional blind reconstruction.

## 6. Final disposition and limits

No main manuscript file was edited by this checker. Corrections and the ampleness simplification were sent to the parent. The frozen independent report was preserved. Priority, novelty, repository publication state, and human validation are not certified by this exposed reading.

The final manuscript prints the first proof's imperfect-field descent explicitly and retains the second proof's characteristic-two chart, additive-torsor injection, residual-free-action proof, integral trace identities, and exact incidence scalar. Its direct cuts and all numerical requirements are supplied on the same surface. There is no identified unresolved mathematical obstruction to either proof.

**Hash-bound mathematical verdict: PASS** for TeX SHA256 `660f451c7e8c4df62537135d047f48ae0f9f3f6c4819100887d0c53361284540`, on the complete-reading and final-delta basis recorded in Section 1. This is a same-model AI expert reading, not human verification or a machine-checked formal proof. PDF rendering and page-by-page visual inspection are outside this review's scope.
