# Paper 01: targeted audit of variable torsors and characteristic-primary edges

## Identity, exact source, and current status

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode. The inherited reasoning-effort setting is unavailable and is not asserted. Date: 6 December 2026.

This is a manuscript-led audit of lines 2650–3654 of `incoming/telegram_001/01_2612.00004v4/VOL_III_A_MOTIVES_papers_tate_brauer.tex`, SHA-256 `84cf95496181f2eba42e0dd4953fb9a5b1a2f9848ffa899d62c0a62ce3e7370a`. It is not a blind reconstruction. Earlier dependencies are read only as needed. No later paper is being audited and no manuscript source is edited by this reviewer.

**Completed targeted mathematical reading and finite controls.** All 20 numbered assertions in this range, their displayed formulas, and their proofs or in-example arguments have been read and checked. I found no mathematical counterexample or proof gap in the assigned arguments, subject to the published inputs and earlier manuscript dependencies identified below. This is not a claim to have re-proved every cited theorem or independently re-audited the whole preceding paper. The Fuchs source has the specific access limitation recorded below; I supplied an independent proof of the required countable-group criterion, so that the mathematical check does not rest on a search snippet.

## Immediate risk findings

1. The global-duality argument must use completed local fields. The published González-Avilés–Tan (2009) article, Theorem 1.1 on p. 828 and Remark 1.2 on p. 829, has now been opened and checked. Remark 1.2 explicitly corrects the earlier use of henselizations. The arXiv v3 file does not contain that remark. The manuscript's mathematical convention and numbered locator are correct for the published version; its bibliography should link to that version instead of only to arXiv.
2. SGA 4, Exposé X, Theorem 5.1 has been checked in the supplied French source. It does state that every noetherian affine scheme of characteristic p has étale p-cohomological dimension at most one. Thus the all-affine primary-edge proof is entitled to apply it to the p-torsion cokernel of multiplication by p on the reduced unit sheaf; smoothness is not needed for this step.
3. The ordinary Cartier formula, the characteristic-two symmetric-matrix wedge argument, and the elliptic finite-height/Ulm-quotient construction survive the first independent algebraic check. Their full targeted checks and the remaining source-access limitation are recorded below.

## Source files obtained so far

External source files remain under `tmp/sources/`; none is copied into this report directory or the manuscript deliverable.

| Source | Local file | SHA-256 | Exact locator checked so far |
|---|---|---|---|
| González-Avilés–Tan, published 2009 article | `tmp/sources/p01_new_variable/gt_correction_published.pdf` | `dafc5aaff6703210ab03d10ee4d23b7ec6cddc8b6c84eb3c29fd5b9afe55e7cd` | Theorem 1.1, p. 828; Remark 1.2, p. 829 |
| Katz, Serre–Tate local moduli | `tmp/sources/p01_new_variable/katz_serre_tate.pdf` | `9c1209a71dbcd8f14da7cc42cf768fcfabaf43d2dc317483a992d5ceaf377938` | Theorem 2.1(1)–(4), pp. 148–149; construction pp. 149–152 |
| Katz, p-adic properties of modular schemes | `tmp/sources/p01_new_variable/katz_modular.pdf` | `f9c14dc0c8da65bbe355926d149141b548a03e4016b883c4b800b14150cc2b1a` | Section 1.4, pp. 81–82 |
| Illusie, de Rham–Witt | `tmp/sources/p01_new_variable/illusie_cartier.pdf` | `bf9b783b4f5f255133c68ccb544aec029f25828aa943a744ccb6958d51f218d8` | 0, (2.1.22)–(2.1.24), p. 518; Section 2.2, pp. 519–520 |
| González-Avilés, Brauer groups and Tate–Shafarevich groups | `tmp/sources/p01_new_variable/ga_cassels_cup.pdf` | `f839d6ffb84120141cf1e4fd8ee40b7e7b9e349341e93a664d3fc029f10f9ff6` | Appendix, equations (10)–(11), pp. 411–412 |
| Česnavičius, p-Selmer growth | `tmp/sources/p01_new_variable/ces_selmer.pdf` | `40c49772e5163ebbbecddfdbba81b67d40ac193dfeb04efacfbe7c1f76680791` | Theorem 3.2 and Example 3.4, PDF p. 8 |
| Milne, local Weil–Châtelet addendum | `tmp/sources/p01_new_variable/milne_addendum.pdf` | `2cb68323a500c48a72851fdd60642589433f10073c174975512c5fdc617a4a41` | Theorem, printed p. 261 |
| Antieau–Auel, explicit descent | `tmp/sources/p01_new_variable/auel_antieau.pdf` | `af0c98f606b998ba54f5fa110e1ebed80f8ce8c15612ebe67641772041dc77d1` | Section 2.1, pp. 5–6 |

The requested original SGA 4 X scan at `https://fabrice.orgogozo.perso.math.cnrs.fr/SGA4/originaux/SGA4-Xo.pdf` returned HTTP 503; the supplied exact French transcription was used instead. The completed checks and source locators follow.

## Proposed corrections

These are proposed changes only; this reviewer has not edited the manuscript.

1. **Fuchs, line 3418 and bibliography:** replace `Chapter 3, Theorem 5.2` by `Chapter 3, Theorem 5.3, p. 96`. The former is the bounded-group theorem; the latter is the countable p-group/no infinite-height criterion. The indexed actual-book page distinguishes them. The publisher chapter page was opened, but its full text is subscription-only; direct retrieval of the indexed university repository PDF returned HTTP 503. The exact book page is therefore **not marked fully opened**. The needed mathematical criterion is independently proved below.
2. **SGA 3, line 2694:** replace `VII_A, Théorème 7.4.1` by `VII_A, §7.4, theorem (proof §§7.4.1–7.4.2)`. Retain XVII, Appendix II, Proposition B.2.1 and Theorem B.2.2 in the Gille–Polo draft numbering (version 18 November 2008). The supplied original-text translation states the theorem under §7.4 and explicitly explains the historical misleading cross-reference. The independently downloaded French XVII draft (footer “version xy du 18/11/08”) has B.2.1–B.2.2, printed pp. 369–370 (original marginal pp. 624–625). Expand the general SGA 3 bibliography entry to cover these uses.
3. **GT correction, line 2675 and bibliography:** retain Theorem 1.1 and Remark 1.2, but link to the **published 2009 article**, not solely arXiv:0806.0658v3. The exact pages are 828–829. This is a version distinction, not a false citation.
4. **Katz Serre–Tate, line 3119:** use `Theorem 2.1(1)–(4), pp. 148–149, and its construction, pp. 149–152`. The pushout construction defining the Kummer parameter continues through p. 152; the present `pp. 148–151` is slightly too narrow for that use.
5. **Milne affine-curve computation, line 2711:** the present II, Propositions 2.3 and 2.6 reference supports the compact-support derivation. The more direct locator is **II, Proposition 2.1 and Remark 2.2(a)–(b), pp. 163–165**, with 2.3/2.6 for compact support. Add these chapter-II locators to the bibliography entry currently listing only chapter I.
6. **Example 16.9, lines 3566–3570:** write “no cyclic direct summands of orders \(p,\ldots,p^{s-1}\)” instead of “none of orders …”. The intended meaning is recoverable from the preceding sentence, but elements and torsors of these orders still exist inside higher-order cyclic summands.
7. **Theorem 15.23 notation, optional:** the reduced quotient is canonical, but a finite direct summand \(F_U\) is not. “\(F_U\) is isomorphic to the canonical reduced quotient” would prevent confusion. The proof already says its splittings need not be canonical.

The main hypotheses have actual roles: affineness supplies cohomological vanishing or dilation; regularity supplies generic injectivity; seminormality removes infinitesimal conductor sections; positive relative dimension supplies infinitely many local directions; and \(g\ge2\) is essential for the ordinary rigidity examples. In Theorem 16.10, smoothness and finite Picard period are deliberately absent from the main exact sequence, and the proof does not reintroduce them. I found no unused substantive hypothesis requiring deletion.

## Statement ledger and mathematical findings

Numbers below are the incoming theorem counters. The machine-readable counterpart is `p01_new_variable_statements.tsv`. There is no separately numbered equation environment in lines 2650–3654; every display was checked as part of its parent statement or proof. Examples 16.9 and 16.11 include their arguments inside the example environment.

### Theorem 15.23: varying abelian schemes on affine curves

**Status: checked, with the published-version citation above.** Generic restriction identifies torsors on the smooth curve with global classes locally trivial at represented valuations. The completion-to-henselization step works for a smooth torsor by approximation in smooth étale coordinates and Hensel lifting. The converse uses Lang over the finite residue field and smooth lifting.

The corrected dual Cassels–Tate sequence identifies the image of the boundary local terms with the annihilator of the localized pro-Selmer group, giving precisely
\[
0\to\Sha(A/K)[p^\infty]\to H^1(U,B)[p^\infty]\to(L_D/I_D)^D\to0.
\]
Česnavičius's isogeny-Selmer finiteness makes \(\Sha[p]\) finite, hence its p-primary group has finite cotype. Mordell–Weil and the pro-Selmer exact sequence make \(I_D\) finitely generated and closed. No finiteness assumption on full \(\Sha\) enters.

A small open formal subgroup avoids the finite set of nonzero rational p-torsion, hence all p-power torsion; the torsion of the full pro-p factor is finite. Factoring \([p]\) through relative Frobenius bounds its image modulo \(\pi^n\) by \(O(Q^{g\lceil n/p\rceil})\), compared with \(O(Q^{gn})\) points in the chart. The quotient modulo p has infinite rank. Pontryagin duality and the countable neighborhood basis give a countable product of \(\mathbf Z_p\)'s, up to finite torsion.

Quotienting by \(I_D\) introduces only finite torsion: finitely many coordinates detect its rational span, and a nonzero maximal minor bounds the denominators of its saturation. For the discrete extension by finite reduced \(\Sha\), if that kernel has exponent \(e\), then \(eT\) is divisible and \(T=eT+\ker(T\to D)\). This proves the claimed finite-error order bound. Finite conductor errors and affine nilpotent reduction preserve the type on an arbitrary affine curve.

### Proposition 15.24: generic p-rank zero

**Status: checked.** Local–local p-torsion has an \(\alpha_p\)-filtration geometrically; the height-one restricted Lie operator is nilpotent, and nilpotence descends to the imperfect generic field. The last nonzero iterate gives a kernel line, and induction gives a rational full flag. Saturation in a Lie bundle on a normal base gives torsion-free successive quotients, free at height-one DVRs. Removing their non-locally-free loci leaves an open containing every codimension-one point; on a smooth curve this is the whole curve.

The height-one correspondence, together with the dual flag, filters \(B[p]\) by additive Frobenius line kernels. Their affine \(H^2\) vanishes, proving p-divisibility. The first line's \(H^1\) injects because the quotient has no nonidentity sections on the reduced base. For a generically nonzero section \(s\) and \(t\notin K^p\), the classes \(t b^pF(s)\) are additively independent as \(b\) varies: any nonzero relation would put \(t\) in \(K^p\). Kummer removes only the finite \(B(U)/p\), by Lang–Néron. The dual flag is genuinely used for divisibility.

### Corollary 15.25: all periods over affine curves

**Status: checked, using the preceding relative-Picard input.** Global reciprocity gives
\(\Br(U)=\ker((\mathbf Q/\mathbf Z)^D\to\mathbf Q/\mathbf Z)\)
and \(H^3(U,\mathbf G_m)=0\) on a smooth affine curve. Finite conductor schemes and affine nilpotent reduction preserve both groups. Thus full \(H^2\) is divisible torsion.

The étale-local section argument supplies torsion-free \(R^2f_*\mathbf G_m\), and every torsion edge class lifts as torsion because its kernel is torsion. The degree sequence contributes exactly the finite subgroup generated by the componentwise \(\Pic^1\) classes. The argument uses only torsion-freeness of \(H^1(U,\mathbf Z)\), not its vanishing. Quotienting a divisible p-group by a finite group preserves divisibility and countably infinite rank. Away from p, the missing local torsor groups are finite simultaneously because the local point groups have an open pro-p subgroup.

### Theorem 15.26: the two Poincaré edge obstructions

**Status: checked.** The extension \(E_x\) of \(\mathbf Z\) by \(J\), with degree-one fiber \(T\), correctly encodes the torsor. Locally after choosing a section, extensions of \(J\oplus\mathbf Z\) by \(\mathbf G_m\) are a rigidified algebraically trivial line on \(J\) and a base line. Restriction to degree one is therefore the claimed Picard-stack equivalence, including scalar automorphisms.

Derived internal Hom identifies the two-term connecting morphism with composition by \(x:\mathbf Z\to J[1]\). Barsotti–Weil gives the internal Ext sheaf \(J^\vee\), and its evaluation is the Poincaré biextension. Abel pullback identifies it with the degree-zero part of the curve's Picard stack. Its \(H^1\)-connecting map is consequently the asserted \(H^3\)-valued cup, up to the harmless common sign. Vanishing on \(D_x\) follows from the actual degree-sequence boundary; no division by two or unproved alternating-pairing claim is needed.

For \(ny\in A_0\), the class \((ny)/n\) modulo \(\operatorname{im}A_0\) is independent of \(n\) and of the lift. It vanishes exactly when a change of lift makes \(y\) torsion. The torsion kernel is exactly \((A_0)_{\rm tors}/\operatorname{im}H_{\rm tors}\). The affine-surface application uses the earlier full-\(H^2\) torsion result.

### Corollary 15.27 and the following identity-shear paragraph

**Status: checked; the shear application uses the earlier shear computation.** Replacing \(\mathbf Zx\) by \(\mathbf Zmx\), for infinite-order \(x\), contributes exactly \(\mathbf Z/|m|\) in the torsion quotient. Torsion classes lift through this finite kernel, and bilinearity changes the transgression to \(m c_x\). Bounded kernels and cokernels preserve rational Tate modules without a finite-cotype assumption: multiplication by an annihilator supplies the inverse up to a scalar.

For the identity shear, full base \(H^2\) is torsion by the conductor calculation: its branches over affine space are regular and the double-locus Picard cokernel remains the old finite one. With the earlier relative Brauer group zero, the Poincaré cup is injective on the indicated affine-line Prüfer summand. Multiplication by \(2^a\) kills exactly its \(2^a\)-torsion. This does not claim to compute the entire \(H^3\).

### Corollaries 15.28–15.29: separated and nonseparated curves

**Status: checked.** On a proper normalized component, full \(H^2(\mathbf G_m)=0\) and \(H^3=\mathbf Q/\mathbf Z\); on an affine component, \(H^3=0\). Finite conductor terms add no positive multiplicative cohomology. On separated curves coherent \(H^1\) is finite over the finite field, so the nilpotent torsor error is finite. The proper-component Poincaré cup followed by trace is the Cassels–Tate pairing, as in González-Avilés's Appendix, equations (10)–(11), pp. 411–412. Its image is finite because \(x\) is torsion.

For a normal nonseparated curve, the affine charts map openly to the smooth proper model of its function field, producing the separated open \(V\). Only finitely many valuations are duplicated. The good-reduction abelian scheme and its torsors are controlled by those DVRs, independent of duplication. In the multiplicative residue sequence, duplication repeats coordinates; projection to one copy per valuation is a left inverse. Hence \(H^2\) is unchanged and \(H^3(V)\to H^3(C)\) injects. The cup of descended classes comes from \(V\), so extra third cohomology imposes no extra test.

For a nonreduced nonseparated curve, coherent \(H^1\) can be infinite; its torsor contribution is nevertheless killed by a fixed p-power, while coherent \(H^2\) vanishes in dimension one. The manuscript correctly weakens its finite-reduced-part conclusion in this case.

### Example 15.30: doubled nilpotent line

**Status: checked, including \(N=1\) and both formal heights.** Čech cohomology gives the formal-group quotient. Successive extraction of nonnegative and negative Laurent parts is legitimate because formal addition is additive on successive \(\epsilon\)-graded pieces; the negative part is closed under the law.

For \(Q=p^c\), the series \([p]=v(X^Q)\) has invertible linear coefficient in \(v\). The group is killed by \(p^h\), \(h=\min\{j:Q^j\ge N\}\). For each \(1\le j\le h\), \(s=\lceil N/Q^j\rceil\) satisfies \(sQ^{j-1}<N\le sQ^j\). The leading exponents \(-dQ^{j-1}\), \(p\nmid d\), cannot occur in a \(p^j\)-multiple, giving infinitely many independent vectors in the jth socle quotient. The bounded-group classification gives the stated multiplicities. At \(N=1\) the supplementary group is zero. Quotienting by one finite subgroup preserves the countably infinite multiplicities after splitting the divisible part.

### Theorem 16.1: every elliptic cylinder has arbitrarily large periods

**Status: checked.** The dilation argument works over a reduced ring with several components. Localize by an element nonzero on the chosen component and zero on the others, choose the fixed finite-projective module \(\mathcal O(G)[t]\), and encode the algebra, coaction, and inverse torsor isomorphism by finitely many polynomial coefficients. Their constants are the trivial torsor data. Dilation clears denominators; further dilation kills every positive-degree error vanishing after localization. The constant errors are already zero, and the module remains finite locally free of positive rank.

Normalized Kummer on the generic line is an isomorphism because abelian sections on the line are constant. The ordinary extension boundary is the Artin–Schreier–Witt symbol. The identity \([[u],u)_{p^n}=0\) follows from reciprocity over \(\mathbf F_p(u)\): all finite invariants vanish, including the split point at zero, leaving infinity zero. The designated characters therefore lift.

Corestriction need not be injective and its degree can be divisible by p. The proof correctly avoids either assumption: linear independence of distinct field embeddings chooses a coefficient with nonzero differential in the nonsplit case, or a nonzero coefficient in the split case. Distinct p-free monomial orbits preserve independence after transfer and dilation; separable extensions do not create missing pth roots.

For a supersingular generic elliptic curve, the two additive line kernels make \(H^2(E[p])\) vanish on the affine line. Division by p and first-kernel monomials give exact p-power orders. An injection on the socle of the proposed direct sum injects the whole p-group. The relative Brauer assertion uses the pointed Poincaré splitting, not p-primary homotopy invariance.

### Corollary 16.2: finite-period genus-one torsors

**Status: checked.** A chosen trivialization of the pushout by a period \(a\) gives the finite-flat degree-\(a^2\) map to \(E\). Pullback/norm is multiplication by \(a^2\), so the kernel is bounded even when p divides \(a\). The elementary group argument is sufficient: sufficiently long input cyclic factors have images with infinitely many independent top socles; recursive choices outside the finite span of previous socles supply the direct sum. This is a subgroup assertion, not a claim that a bounded-kernel quotient preserves the entire cyclic decomposition.

### Theorem 16.3: ordinary Cartier criterion

**Status: checked.** Over the marking field the multiplicative part has zero normalized \(H^1\), by line units and \(\Pic(K'[t])=0\). The remaining obstruction is the vector of symbol cups. Illusie's logarithmic exact sequence, with local Artin–Schreier preimage \(z_j^p\omega_{ij}\), identifies the symbol with
\[
t^{dp^s}\sum_jc_j\omega_{ij}\pmod{(1-C)Z\Omega^1}.
\]
Positive weights split into p-free orbits. A closed preimage has the same highest weight as the obstruction; subsequent weights are forced to be Cartier images. At final weight \(d\), a nonzero horizontal form is not closed because its \(dt\)-coefficient is nonzero. This is precisely membership in \(B_s\); in particular \(s=0\) gives the ordinary row kernel, not \(B_1\).

The Frobenius transitions are correct because logarithmic forms are Cartier-fixed. Galois-invariant descent remains valid when p divides the marking degree: the outside restriction–inflation terms for \(A(K'[t])\) and \(A(K')\) coincide, and evaluation at zero splits the comparison. No averaging by the group order is used.

### Theorems 16.4 and 16.6: ordinary rigidity and a surface example

**Status: checked.** For an independent symmetric logarithmic matrix and \(g\ge2\), the wedge equations force every \(dc_j\) to vanish. For \(g\ge3\), the row spans have zero common intersection; for \(g=2\), it is the off-diagonal line and the two equations separately kill its coefficients. Characteristic two causes no exception. Cartier descends from \(V_s\) to \(V_{s-1}\), starting with \(V_0=0\). Regular generic injection gives torsion, and prime-to-p finite-coefficient homotopy invariance eliminates the other primes.

Katz's Serre–Tate theorem supplies independent principal-unit parameters with a symmetric matrix under polarization, including unrestricted diagonal parameters at p=2. The basic-extension pushout identifies the p-division fibers with pth roots of these units. For \(g=2\), a geometrically indecomposable principal theta is irreducible of arithmetic genus two; its normalization is neither rational nor elliptic, hence it is smooth. The Jacobian map has degree one by the projection/Hodge-index calculation. A point and the data spread after a finite separable extension.

For the surface construction, \(X^2-bX-1\) can be chosen irreducible modulo every p: the odd-prime quadratic-character sum is \(-1\), and \(b=1\) works at p=2. The graph parameter scheme has discrete homomorphism fibers. Katz's lifting equations give \(q_{12}=q_{21}\), \(q_{22}=q_{11}q_{12}^b\), hence a smooth formal surface. The two-variable p-basis calculation eliminates all coefficients except pth powers because \(\lambda i-j\ne0\) for \(\lambda\notin\mathbf F_p\) and \((i,j)\ne(0,0)\).

The argument persists under finite separable extension and adjoining independent transcendentals. The generic principally polarized surface cannot be a product: a real quadratic field cannot act on two nonisogenous ordinary elliptic factors, and any fixed-degree isogeny-product locus has dimension at most one. A generic isogeny would have one fixed degree, so no countable-union dimension assertion is being used. The theta family supplies the pointed genus-two curve, and Corollary 16.5 proves the dimension minimum.

### Corollary 16.5: testing a smooth affine base

**Status: checked.** Each \(V_s\) is a vector space over \(K'^{p^s}\), stable under semilinear descent. Galois descent supplies a nonzero invariant vector when \(V_s\ne0\); exactness of invariants in characteristic p is not assumed. Dilation realizes infinitely many distinct p-free weights over the affine base. For a one-variable function field, the domain has dimension \(g p^s\) over \(K'^{p^s}\), and the iterated Cartier quotient target has dimension \(g\). Thus \(\dim V_s\ge g(p^s-1)\), excluding ordinary affine-curve rigidity.

### Theorem 16.7: complete elliptic cyclic classification

**Status: checked; Fuchs access limitation disclosed below.** Nonconstant j has finite inseparable height, bounded by a nonzero divisor order on a normal projective model. Its generic elliptic curve is ordinary. A split level \(p^a\) étale subgroup forces j to be a \(p^a\)th power via the dual purely inseparable isogeny; separable extension cannot supply a missing purely inseparable root.

At level \(p^{h+1}\), write the Kummer coordinate \(x=y^{p^a}\), \(a\le s\), set \(\theta=x^{1/p^h}\), and pass to \(L=F(\theta)\). The boundary becomes the level-one symbol with \(\theta\). Transfer and embedding independence give a nonzero coefficient at prime-to-p weight; its horizontal logarithmic form is not a Cartier coboundary. This independently obstructs a further \(p^h\)-division of each chosen top socle and proves the infinite hth multiplicity for \(h\ge\max(1,s)\).

The separate no-infinite-height argument is essential and valid. For a fixed character \(ct^{dp^r}\), choose \(h\ge s+r\). With \(N=h-a\ge r\), the identity \(F\cap L^{p^i}=F^{p^i}(y)\) forces each available \(p^i\)th root of \(c\), \(i<N\), to have zero \(d\theta\)-component. Closedness of its product with \(d\log\theta\) forces its entire differential to vanish. Iterating Cartier cannot produce zero from its nonzero final logarithmic coefficient. Thus every order-p element has bounded height, and \(\bigcap_h p^hM=0\).

On an everywhere ordinary base, \(j\in K^{p^n}\) gives the split étale part at level \(p^n\). Its generic purely inseparable lift extends on the normal marking cover, and uniqueness on reduced étale bases descends the splitting. Affine \(H^2\)-vanishing for étale p-groups makes the transition maps surjective, eliminating exactly the lower Ulm quotients \(h<s\).

If there are supersingular fibers, the modular Frobenius ancestor exists globally: the level-modular field is separable over the j-line, unique p-power roots of regular pullbacks extend by normality, and the frame action commutes with Frobenius. The groups \(G_i=\ker V\) have additive-polynomial line presentations and zero affine \(H^2\). The identification of normalized \(H^1(Q_h)\) with \(M[p^h]\), injectivity of iterated Frobenius on normalized classes, and specialization to a supersingular \(\alpha_p\)-fiber then supply every lower multiplicity. Target-line fiber coefficients lift to global sections by affineness; the point need not be rational over k.

For constant ordinary j the splitting works at every level; for constant supersingular j the additive line kernels give p-divisibility. Theorem 16.1 and countability give the Prüfer rank. Successive affine-coordinate evaluations split the multivariable defect into finitely many groups of the same type, absorbed by the infinite multiplicities.

### Corollary 16.8 and Example 16.9

**Status: checked.** Illusie's unit/Cartier sequence gives \(H^2(\nu(1))=0\) on a smooth affine base, hence \(H^3(\mathbf G_m)[p]=0\). The primary Poincaré transgression vanishes. Regularity makes full \(H^2\) and abelian torsors torsion, removing the rational lift obstruction. The finite degree generator can be projected to its primary part and remains in the constant summand under evaluation. This identifies the full normalized genus-one relative-Brauer defect with the elliptic defect.

Katz §1.4 gives the full-level curve finite flat over the j-line and étale away from 0 and 1728; its generic j-map is separable in every characteristic. Each geometric pairing component maps finitely and nonconstantly, hence surjectively, and contains supersingular points. Frobenius twists realize the advertised heights. The base Prüfer part and cylinder cyclic part have the displayed abstract sum; finite residual base factors are absorbed by the infinitely repeated cyclic factors. Clarify small “orders” as cyclic summands.

### Theorem 16.10: the all-affine primary edge

**Status: main exact sequence checked; the dimension-two special case uses the earlier surface result.** SGA 4 X 5.1 applies to arbitrary noetherian affine characteristic-p schemes. On the reduced étale site the cokernel of multiplication by p on \(\mathbf G_m\) is p-torsion, giving \(pH^2=H^2\) and \(H^3[p]=0\). Affine nilpotent reduction preserves these groups.

For a p-primary edge class, p-divisibility of \(H/K\) allows subtraction of a base lift to make it killed by the same p-power. The remaining kernel is
\[
\big((H/H_{\rm tors})/L\big)[p^\infty]=L[1/p]/L.
\]
The equality is canonical because \(H/H_{\rm tors}\) is torsion-free and p-divisible, making p-power divisions unique. The kernel is divisible and splits abstractly. The section boundary makes \(L\) finitely generated: reduced abelian sections inject into finitely many finitely generated Mordell–Weil groups, the degree group has finite rank, and nilpotent section errors are bounded torsion and vanish in a torsion-free group.

Finite period bounds \(K\) by the earlier determinant argument, so \(L=0\). The final finiteness implication uses only that the kernel from \(H^1(S,J)[p^\infty]\) to the right term lies in the finite torsion of \(D_x\). Surjectivity from primary torsors is asserted only in finite period, correctly.

### Example 16.11: affine-threefold discrepancy

**Status: checked.** The exact \(\mathbf F_3\) point count is one, with no affine points. Frobenius has trace 3 and discriminant \(-3\); its generated order is already the maximal \(\mathbf Z[\zeta_3]\), forcing the asserted k-rational endomorphism ring. Removing the coordinate origins from \(E^2\) removes the two factor divisor classes. Picard-zero rational points vanish, and the mixed group is \(\End_k(E)\), so \(\Pic(C^2)\) is free rank two and \(\Pic(C)=0\).

The conductor injects \(\Pic(C^2)\) into full \(H^2(S,\mathbf G_m)\), since endpoint Picard restrictions agree by regular homotopy invariance. The Poincaré endpoint difference for \(a t_1+b t_2\) is the mixed class \(a\); the second term pulls back from \(C\) and vanishes. Thus \(L\) has rank two and the edge kernel is \(D_p^2\).

The translation class has infinite period because maps from \(C^2\times\mathbf A^1\) to \(E\) are constant in the affine coordinate, whereas the second projection has infinite order. The finite pinching is represented using affine neighborhoods of its finite fibers in the quasi-projective normalization; its local translation description makes an elliptic torsor. The split ordinary node and smooth product give seminormality and geometric integrality.

The two \(\alpha_p\)-kernel vanishings make \(G=H^1(S,E)\) p-divisible. The map defined by \(p^n\tilde z=b x\) from \((G/\mathbf Zx)[p^\infty]\) to \(\mathbf Z[1/p]/\mathbf Z\) is well-defined, onto, and has exactly the image of \(G[p^\infty]\) as kernel. This additional rank-one degree-boundary discrepancy is distinct from the rank-two edge kernel.

### Theorem 16.12: seminormal and general reduced affine curves

**Status: checked.** A seminormal curve's conductor is radical in both rings, by eventual powers and the square-and-cube criterion. Its residue fields are perfect. Normalized torsor restriction to the normalization is injective, including for the finite flat groups used later: normalized sections on finite-field affine lines are constant, and Galois descent and the conductor pushout glue the sections.

Large-height generic classes can be dilated by a conductor-vanishing function before gluing, preserving their generic obstruction and exact orders. Frobenius ancestors descend because their unique roots agree on the reduced perfect conductor fields. The lower-height calculations, including supersingular fibers at singular points, then use the same additive-polynomial presentation and generic injectivity. Constant-j divisibility follows after finite étale isotrivialization or from the additive kernels.

For a general reduced curve, seminormalization is subintegral, so the reduced conductor schemes are isomorphic. Affine nilpotent lifting makes their \(H^1\) groups isomorphic, but normalized section groups can differ. The exact conductor sequence gives exactly the displayed bounded p-primary kernel. Sections on the reduced seminormal base have no normalized part. Affine nilpotent thickening of the whole base changes neither normalized \(H^1\) group.

## Independent proof of the countable-group criterion

Let \(G\) be a countable abelian p-group with \(\bigcap_n p^nG=0\). For \(a\) of order \(p^k\), its top socle \(x=p^{k-1}a\) has finite height \(n\). Choose \(y\) with \(p^ny=x\). Every nonzero \(p^iy\), \(0\le i\le n\), has height exactly \(i\), since a larger height would make the height of \(x\) exceed \(n\). Therefore \(\langle y\rangle\) is pure.

A finite pure cyclic subgroup is a direct summand. It embeds into \(G/p^{n+1}G\), and its character sending \(y\) to \(1/p^{n+1}\) extends to that quotient because \(\mathbf Q/\mathbf Z\) is injective. Its image lies in the cyclic subgroup killed by \(p^{n+1}\), giving a retraction. In the complementary summand, the projection of \(a\) has smaller order. Induction puts \(a\) inside a finite direct summand. Repeating in complements puts any finite subset inside a finite direct summand.

Enumerate \(G\), construct an increasing sequence of these finite summands containing the successive enumerated elements, and split their successive complements. Their union is \(G\), a direct sum of finite cyclic groups. Conversely a nonzero element of such a direct sum has finite support and finite height. This proves precisely the criterion needed in Theorem 16.7. Countability is essential; the argument does not assert the same result for arbitrary uncountable separable p-groups.

## Exact finite controls and false controls

Own code: `code/2612.00004v4/variable/check_variable_controls.py`.

Output: `code/2612.00004v4/variable/variable_controls_results.json`, SHA-256 `7ed2fd75afe4fd519c089246f111d0e7cda301f0941706aa96ee1cb6471699a7`.

All exact assertions passed. The file states its limitations; finite samples are not substituted for infinite or geometric arguments.

- Irreducible \(X^2-bX-1\) choices for primes 2,3,5,7,11,13,17,19,23,29,31; the odd-prime character sums equal \(-1\).
- Full symmetric-wedge column rank for \(g=2,3,4\), \(p=2,3,5,7\). The \(g=1\) false control retains a kernel, and a rational eigenvalue leaves nonzero p-basis solutions.
- 2,020 exact Cartier monomial checks, including negative exponents and the non-exact logarithmic exponent zero; one-variable dimensions \(p^s-1\).
- Actual finite negative-power groups for the multiplicative formal group at p=2,3, with small thicknesses; their p-power image sizes and cyclic multiplicities agree. Height-two tests check the proposed socle exponents only, not a simulated formal law.
- Socle inequalities and Laurent-exponent obstructions for p=2,3,5, formal heights 1 and 2, and all \(1\le N\le100\), including \(N=1\) and the jumps at \(Q^j+1\).
- Exact elliptic \(\mathbf F_3\) count, trace 3, discriminant \(-3\).

Decisive mathematical false controls:

1. Without an affine boundary the infinite-rank conclusion fails: a constant elliptic scheme on \(\mathbf P^1\) over a finite field has zero torsor group, by the geometric finite-flat calculation and Lang.
2. \(0\to\mathbf Z\xrightarrow p\mathbf Z\to\mathbf Z/p\to0\) has no nonzero torsion lift. Thus p-divisibility of full base cohomology is a genuine ingredient, not a formal consequence of an edge sequence.
3. \(G=\mathbf Z[1/p]\), \(x=1\), gives \(G/\mathbf Zx=D_p\) although \(G[p^\infty]=0\). Finite period is genuinely needed to recover the right edge term solely from primary torsors.
4. A cyclic factor of order \(p^s\) contains elements of every lower p-power order. Vanishing low cyclic multiplicities does not mean absent periods.
5. The doubled-origin nilpotent example rules out a finite reduced p-primary remainder on every nonseparated curve base.

## Completed source ledger and verified bibliographic corrections

All new PDFs and extractions remain in `tmp/sources/p01_new_variable`. Earlier inputs are reused without copying. No external scan or source text is included in this report or the own-code directory.

| Key / author | Exact source used and locator | Finding |
|---|---|---|
| `brauer-gt-support`, González-Avilés & Tan (2007) | *Math. Res. Lett.*, 14, 295–302; Main Theorem and (6). Existing `tmp/sources/p01_new_root/gt_support.pdf`, SHA `5c207c77d58896b0d870f9f530ce29aa5143265f5ab0a785bce524a8d62acbac`. https://arxiv.org/abs/math/0608587 | Opened theorem and pro-Selmer sequence; use with published completion correction. |
| `brauer-gt-correction`, González-Avilés & Tan (2009) | *Math. Res. Lett.*, 16, 827–839; Theorem 1.1 p. 828; Remark 1.2 p. 829. https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1806604805575438338-1806604805575438338-fe67207966aeb8faabb890ab8fd04116.pdf | Fully opened published text; arXiv mismatch disclosed. |
| `brauer-ces-selmer-finiteness`, Česnavičius (2017) | *J. Lond. Math. Soc.*, 95, 833–852; Theorem 3.2 and Example 3.4, PDF p. 8. https://arxiv.org/abs/1408.1151 | Both opened; arbitrary isogenies including \([p]\) meet the compact local Selmer conditions. |
| `brauer-milne-wc-addendum`, Milne (1972) | *Ann. Sci. ÉNS*, 5, 261–264; theorem p. 261. https://doi.org/10.24033/asens.1227 | Opened; local duality explicitly includes equal characteristic p. |
| `brauer-milne-finite-duality`, Milne (2006) | *Arithmetic duality theorems*, 2nd ed.; II, Proposition 2.1 and Remark 2.2 pp. 163–165; Proposition 2.3; Proposition 2.6 p. 169. https://www.jmilne.org/math/Books/ADTnot.pdf | Opened full and compact-support statements. Existing PDF SHA `2c6195ec76a974f3f336c77cb71cc3845b018aad2d43136716b3477a3bc5fb31`. |
| `sga3` | VII_A §7.4 theorem and proof §§7.4.1–7.4.2; XVII Appendix II B.2.1–B.2.2. Supplied English complete source SHA `5d3933f9599a1151ff13f90588666ec03942fbc8601998e4fec9229e70eb8a9f`; French XVII `tmp/sources/p01_new_constant/SGA3_17.pdf`, SHA `687f333c4f86221e7898f44c1706845d8e0b79af50ab31f3ed9a3b0f696ae25b`. | Exact statements opened. Preserve finite flatness and local freeness; the applications satisfy them. Correct VII_A locator. |
| `brauer-conrad-lang-neron`, Conrad (2006) | *Enseign. Math.*, 52, 37–108; Theorem 7.1, Corollary 7.2. https://virtualmath1.stanford.edu/~conrad/papers/Kktrace.pdf | Opened existing `reference_cache/p01_brauer/brauer_BConrad2006.txt`; PDF SHA `f73508a447bd0110aa5c2646f2cde9a70f96055b6a5f6846112b88c8d15611ec`. Corollary 7.2 directly covers finitely generated fields. |
| `brauer-auel-antieau-pair`, Antieau & Auel | *Explicit descent on elliptic curves and splitting Brauer classes*, §2.1, Proposition 2.1 and Definition 2.2, pp. 5–6. https://math.dartmouth.edu/~auel/papers/docs/AA_g1c.pdf | Opened Barsotti–Weil and degree-zero Tate/Leray interpretation. The higher transgression was checked from the manuscript's own proof. |
| `brauer-ga-cassels-cup`, González-Avilés (2003) | *J. Math. Sci. Univ. Tokyo*, 10, 391–419; Appendix, (10)–(11), pp. 411–412. https://www.ms.u-tokyo.ac.jp/journal/pdf/jms100207.pdf | Opened derived Poincaré cup, compact-support trace, and Cassels–Tate identification. |
| `brauer-illusie-cartier`, Illusie (1979) | *Ann. Sci. ÉNS*, 12, 501–661; 0, Theorem 2.1.17 and Corollary 2.1.18 p. 517; (2.1.22)–(2.1.24) p. 518; §2.2 pp. 519–520. https://www.numdam.org/item/ASENS_1979_4_12_4_501_0.pdf | Opened logarithmic sequence, étale surjectivity of \(1-C\), and iterated exact forms. The monomial obstruction formula is derived here, not attributed as an existing Illusie theorem. |
| `brauer-katz-serre-tate`, Katz (1981) | *Serre–Tate local moduli*, LNM 868, 138–202; Theorem 2.1(1)–(4), pp. 148–149; construction pp. 149–152. https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf | All four parts and basic-extension pushout opened; include p. 152. |
| `brauer-katz-modular`, Katz (1973) | *p-adic properties of modular schemes and modular forms*, LNM 350, 69–190; §1.4, pp. 81–82. https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf | Opened finite-flat j-map, étaleness away from 0 and 1728, smooth full-level curve, pairing components. |
| `brauer-fuchs-abelian`, Fuchs (2015) | *Abelian groups*, Chapter 3, Theorems 5.2 and 5.3, p. 96. https://doi.org/10.1007/978-3-319-19422-6_3 | Publisher metadata opened; numbering visible in indexed actual-book text, full-page access failed. **Not fully source-verified.** Independent proof above. |
| `brauer-sga4-affine-p` | SGA 4, Tome III, Exposé X, Theorem 5.1. Supplied French `SGA4_FR/current/10/10.tex`, SHA `cdf9665f4cea90dccdf349c2ca5ced282983e7cf8b0ca34deb1116fa537bc418`. | Exact theorem and proof opened; original scan URL returned HTTP 503. No original-scan visual confirmation claimed. |

## Novelty and attribution boundary

The literature supplies global/local duality, finite Selmer groups, the height-one correspondence, logarithmic Cartier sequence, Serre–Tate coordinates, modular j-map, and countable-group structure. These inputs should remain explicitly credited. The particular support calculation, full edge with rational lift obstruction, ordinary matrix test, elliptic cyclic-multiplicity argument, and explicit affine examples are supplied by the manuscript; I checked their derivations rather than treating them as formulas already stated in the cited sources.

Targeted searches for ordinary abelian affine-line torsors, elliptic-cylinder Frobenius heights, and affine-curve divisible torsor groups did not produce an independent published predecessor stating these exact combined formulas. This limited search is **not** a proof of priority. Results about reductive-group torsors, nodal finite-flat torsors, and unrelated cylinder geometry do not settle the present claims. Some results led to the same author's public teaching/workbench material; these were not used as independent confirmation. No later submitted paper was opened.

## Dependencies and final scope

The relative-Picard edge uses the earlier étale-local Azumaya-splitting proof in `thm-brauer-relative-period`; its relevant argument was read. The finite conductor-period assertion was read at lines 813–839. The affine-surface full-\(H^2\) torsion result and identity-shear computation were read for dependency consistency; the neighboring auditor is responsible for their complete source audit. The threefold Picard/endomorphism calculation was independently reconstructed here.

The assigned new proofs remain mathematically credible after this check. Requested changes are source/version locators and clarification of cyclic summands versus elements, rather than a theorem-content correction. The inaccessible Fuchs page and reuse of earlier dependency checks are expressly recorded; this is not represented as a wholly independent source-complete audit of the enlarged paper.
