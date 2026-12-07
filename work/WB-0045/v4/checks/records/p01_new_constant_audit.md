> Audit-summary correction,6December2026: the check descriptions for original15.9,15.10,15.18,15.21,15.22 (current17.9,17.10,17.18,17.21,17.22) are superseded by p01_audit_summary_errata.json and the root/referee rechecks. The manuscript statements and proofs were not changed.

# Constant torsors, singular surfaces and norm transforms: completed targeted audit

## Scope, method and outcome

The basis of this record is the incoming 120-page manuscript `incoming/telegram_001/01_2612.00004v4/VOL_III_A_MOTIVES_papers_tate_brauer.tex`, SHA256 `84cf95496181f2eba42e0dd4953fb9a5b1a2f9848ffa899d62c0a62ce3e7370a`. I read every line, statement, proof and display in original lines 1249–2649, together with the affine-line main statements whose proofs occur there and the dependencies needed to check the arguments. The original, unchanged source was compiled three times in a separate temporary directory; printed numbers below refer to that 120-page build, not a subsequently edited edition.

**No false theorem or unrepairable proof gap was found in the assigned range.** The most delicate arguments—inseparable transfer on arbitrary affines, the reduced multiplicative remainder, simultaneous-prime modular comparison, integral denominator bounds on nonnormal surfaces, and exact seminormal cyclic multiplicities—were checked as arguments, not accepted from author notes or numerical tests. Citation and attribution corrections are listed explicitly. This is a manuscript-led targeted audit. It is not a statement-only independent reconstruction; that separate task has its own exposure record.

Model recorded for this work: GPT-6 Astra, ChatGPT Pro mode. The inherited reasoning-effort setting is not exposed and is not asserted. Verification date: 6 December 2026. No attached original or parent manuscript was edited by this record generator. External papers remain temporary reference material and are not part of the delivered record.

## Corrections and credit decisions

| Classification | Original use | Exact action | Mathematical effect |
|---|---|---|---|
| Credit and citation | CT–Skorobogatov 2019, “Proposition 3.5.4” | Use **Theorem 3.5.4**, author-draft p.88. The source itself occasionally repeats its old Proposition designation internally, but its displayed statement is Theorem. | None; its hypotheses cover the regular generic-injectivity applications. |
| Credit and citation | Stacks 0ATT and 0BGJ used collectively for compactification, Chow and resolution | Cite 02O2, Lemma 30.18.1, for Chow; 0ATT/38.33.8 for compactification; 0BGJ, Theorem 54.14.5, for surface resolution; 0BI3, Lemma 54.15.6, for normal-crossing boundary. | None; each required construction is available over the finite field. |
| Credit and citation | Named Traverso–Swan criterion without a direct original entry | Add Traverso (1970), Theorem 3.6, pp.593–595, with its noetherian reduced finite-normalization scope; retain Weibel for the Laurent splitting. | None; finite-type reduced rings satisfy the required finiteness. |
| Credit and citation | Broad finite-group/duality references | Give SGA3 XVII Lemma 3.9(i) for the radicial-unipotent filtration, the actual decomposition locators, and Milne ADT III Theorem 7.8 for positive-characteristic local duality. | None; avoid presenting a characteristic-zero local-duality locus as the characteristic-p proof. |
| Credit and citation | Zarhin cited only at Theorem 1.2 | Also cite Theorem 2.6 and Corollary 2.7, pp.662–663, for finite-level uniformity. | None; the 2014 result includes characteristic two. |
| Credit and citation | Jacobian theta reference “(6.6)” | Use Theorem 6.6, p.186, its proof pp.187–188 and Summary 6.11, p.189. | None; the integral principal-polarization statement is the one needed. |
| Credit and citation | Higher-dimensional elliptic/global results | Explicitly acknowledge Keller (2019), Theorems 1 and 3, for the prior smooth projective-base results; distinguish the open/singular/modular finite-error extension. | No claim that the known projective case is new. |
| Presentation / source-access limitation | Katz–Mazur fine-level representability | Corollary 4.7.2 and its proof, p.117, were retrieved from the primary PDF index and then opened in the web reader. Local PDF downloading failed. Record the access method in REVIEW and do not claim a complete book read or invent a local hash. | The retrieved statement has exactly N>=3 and N invertible, matching the proof. No weakening is needed. |

The earlier audit's sign, closure-of-generic-divisor and unsupported historical-notification corrections remain documented in `p01_brauer_targeted.md`; the parent controls integration of common-body corrections. They are not new false theorems established in this range. Every finding here is classified as mathematics, credit and citation, presentation, or no finding; a mathematical claim is not downgraded silently.

## Exact computational controls

The self-contained program is `code/2612.00004v4/constant/check_constant_examples.py`. Run it from the audit package root with `python -I code/2612.00004v4/constant/check_constant_examples.py`. It uses only Python's standard library and does not read the manuscript, expected results, or a reference database. A second execution copied only the script into a new temporary directory and reproduced byte-for-byte identical output, with exit status zero and empty stderr. The exact command, interpreter, script hash and output hash are in `clean_rerun.json`.

The controls enumerate four elliptic curves directly from their equations and verify point orders and associativity; compute all 224 nonzero Gaussian shear presentations with coefficients in [-7,7] by integer determinantal divisors; compute the product NS determinant and Artin–Tate numeric factor; check nodal shears m=1,...,30; enumerate finite principal-unit groups by multiplication and power-map images; check cusp exact-order valuations for four primes and five heights; enumerate small cyclic augmentation invariants/coinvariants; and check 30 graph ranks. Eight intentionally false alternatives are rejected. The earlier characteristic-two formal-group and E1/F16 valuation controls remain in `code/2612.00004v4/brauer/` and are referenced in the individual rows.

These are finite controls of explicit calculations. They do not prove an infinite cohomological decomposition, a comparison theorem, descent, or literature novelty. Those conclusions rest on the proof checks below and the exact external theorem scopes in the source ledger.

## Literature and novelty assessment

Primary-source searches were run for affine-line abelian torsors over finite fields; seminormal abelian torsors; NPic exponents and bounded characteristic-primary pieces; nonnormal-surface full H2(Gm) lattices; and higher-dimensional modular/elliptic Tate–Shafarevich comparisons. Searches identified the relevant classical strata rather than an exact previously published version of the new combined formulas. Raynaud's nodal translation construction is classical; Weibel and Traverso supply the Picard/seminormal foundations; Esser proves the normal-surface torsion result; Keller proves substantial higher-dimensional proper-base BSD comparisons. Those contributions must receive credit. The exact sharp norm transform, all cyclic orders at the seminormal height, and the integral nonnormal-surface lattice conclusion were not located as identical published statements in these searches. This is a bounded search result, not a proof of priority or an assertion that no earlier result exists. No unsupported novelty superlative is recommended.

## Statement-by-statement proof record

The TSV and JSON companions retain the original statement text, stable label, original printed number/page, detailed proof checks, citation status, verdict, classification and exact proposed correction. A separate display inventory records all 113 displays in the assigned range, including unnumbered displays, by original line and enclosing result. Proof notes for a display are those of its enclosing argument; they do not pretend that every display is an independent theorem.

### Mainthm F — `thm-affine-line-torsors`

Original page 7; source line 233. **Verdict: PASS.**

**Steps checked.** Weil extension makes every A1-to-A section constant. Lang gives the finite-field cohomology and the Kummer section term is divisible away from its finite group. The finite-flat lemma yields surjectivity of p on H^1 and infinite p-rank, while prime-to-p Kummer homotopy invariance kills all other primary parts. Regular-curve generic injection and field transfer prove that the entire group is torsion. Countability follows from finite étale descent data over a countable ring. Classification of divisible torsion groups then gives countably infinitely many p-Prüfer summands. The Prüfer decomposition was reconstructed by lifting a basis of p-torsion through successive p-divisions.

**Citations and scope.** Milne Abelian varieties v2.0, Part I Theorem 3.2 and Proposition 3.9, opened; Keller 2016 Theorem 4.4 (regular separated base) and finite-flat inputs verified. No higher-dimensional singular generic-injectivity claim is used.

**Classification and correction.** none: Retain all hypotheses and the full-group conclusion.

### Corollary 1.1 — `cor-affine-line-brauer`

Original page 7; source line 240. **Verdict: PASS.**

**Steps checked.** A finite-field smooth projective curve has a degree-one zero-cycle. Restriction/corestriction along its points gives a retraction of base pullback in every degree, and Pic_C splits as J plus Z. Artin R^2 vanishing applies to the regular one-dimensional base A1, so Leray identifies the relative full H^2 with H^1(A1,J). Normality gives H^1(A1,Z)=0 here. Br(A1)=0 and the torsion computation in the preceding theorem complete the asserted equality, including the characteristic-primary part.

**Citations and scope.** Grothendieck Brauer III, Artin Theorem 3.1 and Corollary 3.2, printed pp.98–99, opened; Qin arXiv:2012.01324v2 introduction and proof outline read as contextual relative-Brauer comparison. Qin is not represented as proving this whole characteristic-primary calculation.

**Classification and correction.** none: Retain; spell out that the zero-cycle retraction replaces a rational-point assumption if useful.

### Example 1.2 — `thm-brauer-characteristic-two`

Original page 8; source line 246. **Verdict: PASS.**

**Steps checked.** On the infinity chart the curve is v+v^2=u^3. The displayed morphism a maps to [a:1:0] for a^2=0, satisfies the cubic, and identifies the Frobenius kernel scheme. The formal inverse u/(1+v)=u+O(u^4) forces the possible bilinear formal-group coefficient to vanish; the restricted comultiplication is additive, not merely a scheme isomorphism. The alpha_2 fppf sequence on F2[t] yields F2[t]/F2[t^2], with odd monomials independent. The finite control computes the curve directly and rejects square monomials as independent classes.

**Citations and scope.** The group-law proof is explicit and independent of a citation; finite-flat and smooth/fppf comparison sources checked. This example was already independently checked in the earlier component audit and reread unchanged here.

**Classification and correction.** none: Retain the explicit group-homomorphism verification.

### Lemma 14.1 — `lem-affine-line-finite-flat`

Original page 36; source line 1251. **Verdict: PASS mathematics; citation/editorial action as recorded.**

**Steps checked.** Split the finite commutative group over a perfect field into étale, multiplicative and local-local factors. For a twisted étale p-group, descend the Artin–Schreier–Witt sequence with its semilinear coefficient action; coefficient Frobenius commutes with the finite-field Galois action. Positive-degree monomials with exponent prime to p give an independent normal form because a nonzero coboundary has p-divisible leading degree. For alpha_p use affine quasi-coherent acyclicity and k[t]/k[t^p]. For multiplicative type use vanishing of H^0, H^1 and H^2 of mu_p on the splitting affine line; no coprimality assumption on the splitting-field degree is needed. Refine the radicial-unipotent filtration to alpha_p quotients. The long exact sequences give H^2=0 and the stated infinite or zero H^1 dichotomy.

**Citations and scope.** SGA3 XVII Lemma 3.9(i), corrected pp.333–334 (original 549–550), read in the primary retypeset scan; Stacks 03P2/01XB and Tsen 03RD/03RF opened. Snowden Lecture 6 finite-group decomposition and p-torsion section opened. Refine broad SGA3 theorem reference to the precise filtration and decomposition locators.

**Classification and correction.** credit and citation; presentation: Add precise SGA3 filtration/decomposition locators; retain the statement.

### Theorem 14.2 — `thm-brauer-affine-bases`

Original page 40; source line 1357. **Verdict: PASS mathematics; citation/editorial action as recorded.**

**Steps checked.** For smooth positive-dimensional X, choose a nonconstant function with nonzero differential after extracting all possible pth powers; a nonzero valuation bounds that extraction. Extend it to a separating transcendence basis. Purely transcendental restriction of a torsor or Brauer class is injective by specialization over the infinite function field k(t). A subsequent finite extension has kernel killed by its degree, using restriction/corestriction, and regularity gives injection into the generic field. The infinite divisible group from A1 retains infinite p-rank after a bounded kernel. A curve zero-cycle retraction gives the corresponding relative Brauer subgroup.

**Citations and scope.** Milne Weil extension and Keller 2016 Theorem 4.4 used only with regular bases. CT–Skorobogatov 2019 Theorem 3.5.4, p.88, and Proposition 3.8.3, p.100, read directly. The incoming text calls 3.5.4 a Proposition; the source itself labels it Theorem.

**Classification and correction.** credit and citation: Change Proposition 3.5.4 to Theorem 3.5.4; no mathematical change.

### Corollary 14.3 — `cor-brauer-affine-prank-zero`

Original page 41; source line 1450. **Verdict: PASS.**

**Steps checked.** If p-rank is zero, the constant p-divisible group has no multiplicative part (duality and isogeny invariance). On an affine scheme the remaining finite-flat factors have H^2=0; their H^1 direct limit is p-divisible. The Kummer section direct-limit subgroup is divisible, so the resulting torsor group is divisible. The preceding theorem supplies infinite p-rank and countability supplies at most countable rank. The exact product-Brauer assertion is restricted to the setting where the relative edge identifies its torsion.

**Citations and scope.** SGA3 radicial filtration and Snowden p-rank duality opened; affine quasi-coherent acyclicity and the previous theorem checked.

**Classification and correction.** none: Retain; do not extend p-primary Brauer homotopy invariance to arbitrary bases.

### Theorem 14.4 — `thm-brauer-wild-all-affines`

Original page 42; source line 1483. **Verdict: PASS.**

**Steps checked.** Choose a positive-dimensional irreducible component and a nonconstant regular function. A closed point of its generic fibre gives a finite extension L/k(t), possibly inseparable. For its separable part use transfer; if L^{p^b} lies in that part, Frobenius triviality followed by Verschiebung kills the remaining kernel by p^b. One uniform integer therefore kills the A1 pullback kernel. Countability and divisible-group classification give the infinite Prüfer summand. For a curve product over a singular affine base, only torsion R^2 is shown to vanish: represent a torsion gerbe by an Azumaya algebra, choose a sufficiently positive quotient line on a geometric fibre, and lift its unobstructed section étale locally. The zero-cycle splits the Leray filtration. H^1(X,Z) is torsion-free by the Z/n sequence and surjectivity on global component functions, although it need not vanish.

**Citations and scope.** Gabber/de Jong ample-line Azumaya theorem reused from the earlier exact-source check; Stacks smooth lifting and closed-curve inputs verified. No application of Artin regular-base R^2 vanishing to a singular base occurs.

**Classification and correction.** none: Retain the torsion qualification on the relative edge and the nonvanishing possibility for H^1(X,Z).

### Theorem 14.5 — `thm-brauer-affine-multiplicative`

Original page 44; source line 1520. **Verdict: PASS.**

**Steps checked.** Use the functorial multiplicative/étale/local-local splitting of the constant p-divisible group. The nonmultiplicative direct-limit cohomology is divisible by affine H^2 vanishing; quotienting by the divisible Kummer section image leaves the same reduced group. On a normal affine, mu_p classes inject into K^*/K^{*p}; dlog is regular in codimension one and has at most simple poles along a compactifying boundary. The coherent double-dual logarithmic space has finite dimension. After geometric base change, a shortest-relation argument makes Cartier-fixed Fp-independent forms linearly independent over the algebraic closure. Finite p-rank makes the Pontryagin dual a finitely generated Z_p-module, so its reduced torsion quotient is finite.

**Citations and scope.** Finite-flat decomposition and dlog/Kummer argument checked directly; Milne/SGA3 supply only the standard inputs. No Tate conjecture is used.

**Classification and correction.** none: Retain normality in the finiteness clause; the later conductor result is the separate singular extension.

### Corollary 14.6 — `cor-brauer-affine-torus`

Original page 45; source line 1547. **Verdict: PASS.**

**Steps checked.** Sections on Gm^r times affine space are constant by Weil extension. The geometric prime-to-p fundamental group and arithmetic Frobenius compute the prime-to-p Kummer quotient. The multiplicative p-factor is its Cartier-dual analogue. Taking Frobenius coinvariants of the Tate lattice identifies the finite remainder with Hom(A^t(k),Q/Z)^r. The other p-factor has the infinite divisible summand already proved. The formula keeps the base Brauer group explicitly; it does not assert characteristic-p Brauer homotopy invariance.

**Citations and scope.** Tate module duality and finite-field point calculation checked; Weil extension exact locus opened.

**Classification and correction.** none: Retain the explicit base Brauer term.

### Example 14.7 — `ex-brauer-cusp-finite-defect`

Original page 45; source line 1567. **Verdict: PASS.**

**Steps checked.** The conductor square for k[s^2,s^3,t] has normalization k[s,t] and conductor quotient with one square-zero direction. The Picard kernel is the additive group of polynomials in t in that direction. Its arithmetic multiplicative-p invariants have f copies, giving the asserted infinite exponent-p reduced term. For the ordinary F2 elliptic curve y^2+xy=x^3+1, the three affine points plus infinity and the unique nonzero 2-torsion point give a cyclic group of order four, not (Z/2)^2. Exact addition-law enumeration independently confirms this.

**Citations and scope.** Conductor Picard exact sequence and finite-flat splitting checked; the explicit curve calculation needs no external table.

**Classification and correction.** none: Retain; ordinary does not mean every rational p-primary point has order p.

### Theorem 14.8 — `thm-brauer-bounded-wild-remainder`

Original page 46; source line 1585. **Verdict: PASS.**

**Steps checked.** Induct through normalization and conductor strata. Nilpotent reduction is valid for affine Picard groups and smooth commutative H^1. In each fixed conductor quotient, nil-units have bounded p-exponent, constants contribute no p-primary torsion, and the remaining unit quotient is finitely generated. The assertion that p^a times the reduced group has finite cotype is stable under subquotients; an additional kernel killed by p^b increases the bound to a+b. This proves a finite remainder plus a bounded p-primary group. The proof does not claim one exponent uniformly for every quotient of a unit group.

**Citations and scope.** Jaffe 1994 Theorem 10.11 and Proposition 10.8 reused, with their actual Picard/unit scopes; conductor exact sequences checked directly.

**Classification and correction.** none: Retain the bound as depending on the particular affine scheme.

### Proposition 14.9 — `prop-brauer-cusp-exponents`

Original page 47; source line 1611. **Verdict: PASS.**

**Steps checked.** For m=p^(e-1)+1 the principal units modulo s^m are killed by p^e and contain elements of that exact order. For each j, take initial s-degree p^(e-j); after p^(j-1), the term has top s-degree m-1 and a t-exponent of p-adic valuation j-1. Distinct t-exponents prime to p remain independent modulo the next p-image, so the quotient measuring cyclic summands of exact order p^j has countable infinite dimension. A q-Frobenius factorization through the normalization and Verschiebung kill the remaining restriction kernel; the normalized affine plane has only the previously computed p-primary torsors. Finite principal-unit enumeration and monomial-valuation controls check the exact-order mechanism, including the failure at m=p^(e-1).

**Citations and scope.** Direct conductor calculation, finite-flat inputs and Frobenius/Verschiebung identities checked. No finite computation is claimed to establish the countable multiplicities by itself.

**Classification and correction.** none: Retain every exact cyclic order, rather than weakening to an exponent bound.

### Corollary 14.10 — `cor-brauer-weak-normal-height`

Original page 48; source line 1645. **Verdict: PASS.**

**Steps checked.** The weak normalization has the p-root closure property. A mu_p class trivial on the normalization is represented by a rational pth root whose root and inverse must lie in the weakly normal ring, so its comparison is injective. This gives finite cotype there. A finite purely inseparable universal homeomorphism has one uniform Frobenius height, and Frobenius/Verschiebung transfer gives the p^h bound. The cusp with m=p^(e-1)+1 has exactly height e, furnishing the stated sharpness.

**Citations and scope.** Stacks Lemma 29.47.9, tag 0CNF, opened for the universal-homeomorphism p-root criterion; normal-affine result and cusp witness checked.

**Classification and correction.** none: Retain the distinction between weak normalization here and seminormalization later.

### Example 15.1 — `ex-brauer-singular-infinite-period`

Original page 49; source line 1660. **Verdict: PASS.**

**Steps checked.** Reconstruct the doubled-plane pushout on affine charts, then the closed-cover exact sequence for units and cohomology. For the five-point F2 curve, point enumeration gives trace -2 and Frobenius polynomial T^2+2T+2; i=pi+1 has square -1, so the arithmetic endomorphism ring is the maximal order Z[i]. The branch Picard groups, mixed Hom summand, and degree-one class compute full H^2, including its free part. For h=a+bi the dual action on Pic^0 is h-bar, acting on the five-point group by a-2b. Its degree action is a^2+b^2 because the possible symmetric discrepancy is 2-torsion and E(F2)[2]=0. Relations 3u=0 and c v+(a^2+b^2)u=0 split because c=gcd(a,b) divides the norm. This yields the stated base kernel, relative group, and free rank, with h=0 handled separately.

**Citations and scope.** Ferrand/Stacks pushout and closed-cover sources reused; Tate endomorphism theorem and CT–Skorobogatov projective-bundle/curve inputs checked. Exact Gaussian Smith computations for all 224 nonzero pairs in [-7,7]^2 agree with the formulas and reject the wrong h versus h-bar action.

**Classification and correction.** none: Retain the dual endomorphism and separate h=0 clause.

### Proposition 15.2 — `prop-brauer-infinite-period-cyclic`

Original page 51; source line 1796. **Verdict: PASS.**

**Steps checked.** Specialize the Gaussian shear to realize each asserted cyclic relative group while retaining a non-torsion torsor class. Compute the pullback on the base torsion using the five-point factor and the gcd formula, rather than inferring it from a rational rank calculation. Direct integer minors give the relative invariant factor and the base-kernel order. Degenerate coefficients and negative coefficients are included in the independent finite range.

**Citations and scope.** Depends on the preceding explicitly checked pushout calculation; no separate external existence theorem needed.

**Classification and correction.** none: Retain the integral presentation.

### Theorem 15.3 — `thm-brauer-wild-shears`

Original page 52; source line 1833. **Verdict: PASS.**

**Steps checked.** Projective-bundle cohomology identifies the characteristic-primary torsor part on the affine extension with the A1 calculation. The normalized Leray map is additive on full H^2: its restriction to E squared gives the two dual endomorphism components, and the first filtration plus normalization at the origin kills the ambiguity. Thus pullback acts by h-bar on the wild module. With varpi=1+i, varpi^2=2i, divisibility by 2 is equivalent to divisibility by varpi; the module is a sum of the fraction-field quotient for the Gaussian DVR. The kernel of h-bar consequently has the claimed valuation and countable multiplicity. Brauer homotopy invariance in characteristic two is never assumed.

**Citations and scope.** Affine finite-flat calculation and normalized Picard/Leray edge checked; the explicit identity is recorded as display (30).

**Classification and correction.** none: Retain full H^2 additivity and the separate characteristic-primary computation.

### Theorem 15.4 — `thm-brauer-elliptic-bsd-test`

Original page 53; source line 1863. **Verdict: PASS mathematics; citation/editorial action as recorded.**

**Steps checked.** For the identity shear, Picard relations remove the graph of A^t(U) and the vector u plus/minus id, leaving the advertised finite upper torsion and relative zero. The identity endomorphism is primitive integrally: d n=m id implies deg(n)=(m/d)^2 is integral after reducing m/d, hence d divides m. Fixed-prime finite cotype turns vanishing of the Tate module into finiteness. A Sha class injects into H^1 over the good-reduction open by the Neron property and henselian/local approximation. Kato–Trihan converts one finite primary Sha part, including p when used, into full BSD over the global function field.

**Citations and scope.** Shin Theorem 1.1 (Gabber credited) opened for arbitrary-base projective bundles. Kato–Trihan published pp.537 and 541 read through the primary author-uploaded PDF; its statement is for any one prime. Milne ADT III Theorem 7.8, p.285, read for positive-characteristic local duality.

**Classification and correction.** credit and citation; presentation: Use the exact positive-characteristic local-duality locator; retain the arbitrary-base shear and the full implication.

### Theorem 15.5 — `thm-brauer-elliptic-global-converse`

Original page 55; source line 1898. **Verdict: PASS mathematics; citation/editorial action as recorded.**

**Steps checked.** On a curve, full Sha finiteness and local duality make the finitely many omitted-place contributions finite: E(F_v) has an open formal pro-p subgroup, so its prime-to-p dual torsion is finite. For nonconstant j over a higher-dimensional function field, descend to the relative algebraic closure of Fp(j); its one p-basis element makes the remaining extension regular. After alteration and normal-crossing compactification, boundary H^1 tensor the elliptic Tate module has a nonzero weight and no Frobenius invariants. The proper geometric edge is realized by actual Albanese-to-elliptic homomorphisms via Zarhin, hence by section Kummer classes. The curve Leray edge then kills the rational Tate module. Singular bases are handled through the localized finitely generated proper-descent kernel, not by an unjustified generic-injectivity assertion.

**Citations and scope.** Zarhin 2014 Theorem 1.2 read, including characteristic two. Milne ADT III.7.8; de Jong alteration and Deligne weights reused with checked scope. Keller 2019 Theorems 1 and 3 opened as prior higher-dimensional proper-base context.

**Classification and correction.** credit and citation: Explain the overlap with Keller 2019 for smooth projective bases, and distinguish the open/singular extension.

### Corollary 15.6 — `cor-brauer-elliptic-uniform`

Original page 57; source line 1936. **Verdict: PASS mathematics; citation/editorial action as recorded.**

**Steps checked.** The fixed boundary Frobenius determinant is nonzero and has only finitely many prime divisors away from p. Geometric NS torsion, a fixed alteration degree and denominators of finitely many section generators add only finitely many exceptional primes. Zarhin Corollary 2.7 identifies finite-level Galois-equivariant homomorphisms with algebraic ones for every remaining prime, including in characteristic two. The mod-prime Leray/Kummer comparison therefore vanishes for all but finitely many primes; fixed-prime finiteness at the others gives simultaneous prime-to-p finiteness.

**Citations and scope.** Zarhin Theorem 2.6, p.662, Corollary 2.7 and Remark 2.8, p.663, directly read. The 2014 result removes the old odd-characteristic restriction.

**Classification and correction.** credit and citation: Cite Corollary 2.7 explicitly for the almost-all-primes step, rather than only Theorem 1.2.

### Theorem 15.7 — `thm-brauer-modular-inflation`

Original page 58; source line 1955. **Verdict: PASS mathematics; citation/editorial action as recorded.**

**Steps checked.** Choose a fine level N at least three, prime to p, and descend the elliptic scheme after a finite level cover. A generically chosen multisection bounds one restriction kernel by a fixed degree. The open-curve Leray computation gives finite prime-to-p error without assuming BSD. The generic-trivial kernel on a singular base is finitely generated after inverting p by proper descent. In the group argument, P/(L+Q) is bounded by d, while P[d] and D/dD are finite, so P/Q is finitely generated. A torsion quotient by a torsion subgroup has torsion lifts, giving the finite torsion comparison. Inseparable transfer is handled by Frobenius after inverting p; finite-group descent of the level structure has finite errors because the localized section module is finitely generated.

**Citations and scope.** Katz–Mazur Corollary 4.7.2, printed p.117, exact primary page and its proof retrieved via the index and then opened in the web reader (turn909721131view0, lines3634–3635): fine Y(N) is smooth affine over Z[1/N]. Local PDF retrieval failed (503), so no local-PDF hash or claim of reading the complete book is made. Zarhin finite-level and proper-descent inputs verified.

**Classification and correction.** credit and citation; presentation: Record the limited primary-page access for Katz–Mazur in REVIEW. Keep the N>=3 and N prime to p conditions; no theorem weakening proposed.

### Corollary 15.8 — `cor-brauer-finite-modular-tests`

Original page 60; source line 1985. **Verdict: PASS.**

**Steps checked.** Apply the modular-inflation comparison to the finitely many relevant normal strata and recurse through conductor squares. The finitely generated section kernels contribute only finitely many generators and finite torsion error. Quotienting a finitely generated localized module by the indicated subgroup cannot generate an unaccounted infinite torsion summand once the preceding finite comparison is imposed. The result uses one fixed finite family; it does not assert a uniform family for all bases.

**Citations and scope.** Preceding modular theorem, conductor descent and finite-generation inputs checked. Exact hypotheses inherited from those statements.

**Classification and correction.** none: Retain the finite-family quantifier.

### Theorem 15.9 — `thm-brauer-relative-saturation`

Original page 61; source line 2000. **Verdict: PASS.**

**Steps checked.** Let H=H^2(S,Gm), M=H/H_tors and K be the cyclic obstruction image. The quotient (H/K)_tors divided by the image of H_tors is exactly (M/K-bar)_tors=K-bar^sat/K-bar. Insert this group at the first two terms of the Leray edge sequence. No surjectivity onto the final H^1 quotient is inferred. This is integral group algebra and remains valid when H has a non-torsion part.

**Citations and scope.** Direct abelian-group proof; the low-degree Leray filtration is the previously checked input.

**Classification and correction.** none: Retain exactness only at the positions asserted, with no terminal surjectivity added.

### Corollary 15.10 — `cor-brauer-surface-relative-finiteness`

Original page 61; source line 2020. **Verdict: PASS.**

**Steps checked.** For a separated surface over a finite field, normalization reduces the rational full H^2 to conductor Picard degree groups on proper curves. Esser makes the normal contribution torsion; finite-field proper curves have torsion full H^2, and nonreduced defects are bounded p-primary. If the surface is affine the conductor has no proper curve component, so the rational degree quotient is zero and full H^2 is torsion. For a general separated surface the remaining rational rank is finite and the cyclic saturation quotient is finite. This argument alone gives finite rational rank, not the stronger integral lattice theorem below.

**Citations and scope.** Esser Theorem 2.4 and its proof opened; CT–Skorobogatov Theorem 4.5.1(v), p.118, opened; closed-cover and nilpotent descent checked.

**Classification and correction.** none: Retain separation and distinguish finite rational rank from integral finite generation.

### Theorem 15.11 — `thm-brauer-surface-full-lattice`

Original page 62; source line 2047. **Verdict: PASS mathematics; citation/editorial action as recorded.**

**Steps checked.** Choose a finite-index degree lattice G from the conductor Picard groups; finite constant extension is injective on the torsion-free quotient by restriction/corestriction. On a normal surface resolve and compactify. Hodge index and boundary weights show that every rational cohomological degree vector on the proper conductor curves lies in the span of algebraic degree vectors. Esser’s henselian class-group torsion makes the pushed-down Weil divisors Q-Cartier; negative definiteness handles exceptional corrections. To bound denominators uniformly, control H^3 torsion: Picard semiabelian homomorphisms give torsion-free Tate-module cokernels outside finitely many isogeny primes, NS torsion has finite support, integral Poincare duality identifies the relevant compact-support torsion, and exceptional intersection determinants add finitely many bad primes. The conductor sequence makes G tensor Z_l saturated at every good l. Compatible Kummer connecting maps embed the torsion-free source lattice into H^3 modulo torsion, so the bad-prime indices are also bounded. Thus M tensor Z[1/p] is finitely generated and free, with the stated rational rank. No Tate conjecture is invoked.

**Citations and scope.** Esser Theorem 2.4 proof read for local Q-Cartier input; Schreieder Appendix A Lemma A.3, author p.33, read for positive-characteristic integral duality. Stacks 0ATT is compactification and 0BGJ is resolution, not Chow: add 02O2 Lemma 30.18.1; resolution Theorem 54.14.5 and embedded Lemma 54.15.6 (0BI3) opened.

**Classification and correction.** credit and citation; presentation: Add the precise Chow and embedded-resolution locators and retain all three integral steps. Rational finite rank alone is not an adequate replacement proof.

### Proposition 15.12 — `prop-brauer-nodal-saturation`

Original page 65; source line 2098. **Verdict: PASS.**

**Steps checked.** Enumerate E/F3: it has exactly one rational point, so pi has polynomial T^2-3T+3 and the arithmetic endomorphism ring is Z[zeta_3]. The element pi-1 has trace one and norm one. The Picard lattice of E squared consists of the two axes and that rank-two endomorphism order, with mixed Gram block [-2,-1;-1,-2]; determinant is -3. The Artin–Tate value is one, with q^(chi-1+dim Pic0)=3, hence Br(E squared)=0, including the characteristic-primary part. The shear relations (m^2,m id) and (m Tr(v),0) reduce to (m,0) and (0,m id) because trace is onto. Consequently full H^2 has two free and two order-m factors. The image of the base free class has order m, so its kernel is mZ and its saturation Z. Independent integer minors check every m from 1 to 30 and reject omission of the trace-one endomorphism.

**Citations and scope.** Tate endomorphism theorem, Milne product Picard formula and Geisser 2024 Introduction Artin–Tate formula (all primes) opened/reused. Exact finite field and lattice controls independent of manuscript values.

**Classification and correction.** none: Retain the full order Z[zeta_3], not merely the scalar endomorphisms.

### Example 15.13 — `ex-brauer-surface-lattice-rank`

Original page 66; source line 2125. **Verdict: PASS.**

**Steps checked.** Construct the stated nodal graph with 2r vertices and 3r-1 edges. It is connected, has first Betti number r and maximum valence three. Each normalization component has the specified branch degree lattice and each node gives the corresponding incidence relation, so the free quotient has rank r. The direct graph computation checks these counts for r=1 through 30; the general formula follows by adding one connected two-vertex, three-edge block.

**Citations and scope.** Conductor/Picard degree construction checked against the preceding surface theorem; graph rank is an elementary independent calculation.

**Classification and correction.** none: Retain every rank r, including the first nontrivial case.

### Theorem 15.14 — `thm-brauer-abelian-shear-tate`

Original page 66; source line 2130. **Verdict: PASS mathematics; citation/editorial action as recorded.**

**Steps checked.** The identity-shear Picard presentation removes the graph of D=A^t(U) and leaves M/Z phi_L above and D/Z L below; base pullback is minus the homomorphism attached to the line bundle. M=Hom(A,A^t) is torsion-free. A rank-one saturation quotient is finite because n divisibility of a nonzero polarization forces n^(2g) to divide its degree. For a principal polarization H, phi_H is primitive: an integer factor would give degree greater than one. If L=nH the upper torsion Z/n is covered by the lower H class, making the relative quotient zero. For Jacobians the pointed theta class is a principal polarization, with all line-bundle/endomorphism identifications integral.

**Citations and scope.** Milne Jacobian varieties Theorem 6.6, printed p.186, proof pp.187–188 and Summary 6.11 p.189 visually read. General duality formula and its sign already independently checked in the earlier audit.

**Classification and correction.** credit and citation: Use Theorem 6.6 and Summary 6.11 as exact theta locators; retain the integral saturation argument.

### Theorem 15.15 — `thm-brauer-finite-torus-transform`

Original page 68; source line 2155. **Verdict: PASS.**

**Steps checked.** For the degree-m power cover of Gm, P is the trace-zero abelian scheme. On reduced bases all fibrewise Gm-to-B maps are constant, so P sections equal B[m]; nilpotent section errors are bounded p-primary. For n prime to p and divisible by m, the geometric n-torsion is the augmentation kernel in B[n]^m. Direct cyclic invariants and coinvariants are B[m], and the actual Kummer connecting map gives their identification, avoiding an omitted Tate twist. Leray splits by these Kummer classes; quotienting its section term leaves H^1(U,B[m]). Universal base change follows from Deligne’s theorem over the field. For the full localized group, proper alteration gives compatible sections; their image is a finite universal homeomorphism and Frobenius/Verschiebung kills its descent obstruction. Finite affine cover and bounded section errors handle a nonseparated base. Exact augmentation enumeration verifies both the m|n case and failure without it.

**Citations and scope.** Deligne SGA4½ Finitude Theorem 1.9, printed p.236, read; Weil extension and proper-descent inputs checked. Coefficient inversion and the m|n choice are essential to the finite-level calculation.

**Classification and correction.** none: Retain the whole localized H^1 conclusion and its torsion-descent proof.

### Corollary 15.16 — `cor-brauer-twisted-torus-all-primes`

Original page 69; source line 2193. **Verdict: PASS.**

**Steps checked.** The norm has a section after division by m on the p-primary group, because m is prime to p. On the finite reduced arithmetic component its norm is multiplication by a unit, so that component has zero kernel. The remaining p-primary kernel is divisible. Artin–Schreier/alpha_p monomials of exponent prime to p and not divisible by m give infinitely many independent kernel classes. Combined with countability this gives the infinite Prüfer summand, and the prime-to-p part is the preceding finite transform.

**Citations and scope.** Finite-flat normal forms and the exact norm transform checked. The coefficient arithmetic does not require an mth root of unity to be chosen.

**Classification and correction.** none: Retain the prime-to-p degree assumption and the monomial exclusions.

### Theorem 15.17 — `thm-brauer-seminormal-norm`

Original page 70; source line 2211. **Verdict: PASS mathematics; citation/editorial action as recorded.**

**Steps checked.** The norm is an isomorphism on Laurent units modulo p^n: it multiplies base units by m and takes the Laurent exponent identically, with a harmless constant sign. This reduces the multiplicative Kummer kernel to the Picard norm kernel. Weibel decomposes Laurent Picard into Pic, two NPic pieces and H^1_et(Z), whose last term is torsion-free. Traverso–Swan gives NPic=0 on seminormal rings, hence vanishing there. A finite seminormalization has uniform p-height, bounding the general kernel. Conversely, a square-and-cube witness b outside R gives independent conductor gluing units 1+bF(w); exponent choices make trace zero. Laurent units on the reduced normalization are constants times locally monomial units, so a hypothetical trivial relation forces b into R. A fixed nonzero multiplicative-p invariant then yields the claimed infinite reduced part.

**Citations and scope.** Weibel Theorems 5.2 and 5.5, pp.365 and 367, and Lemma 1.5.1/Remark 1.5.2, p.355, read. Traverso 1970 Theorem 3.6, pp.593–595, directly read; it should be cited explicitly when invoking the named Traverso–Swan criterion.

**Classification and correction.** credit and citation: Add direct Traverso 1970 credit and its finite-normalization/noetherian scope. Retain the norm-kernel calculation.

### Example 15.18 — `ex-brauer-seminormal-norm-cusp`

Original page 71; source line 2240. **Verdict: PASS.**

**Steps checked.** For the first cusp, the conductor principal units are one square-zero additive coefficient space. The trace-zero monomials excluded by divisibility by m give countably many independent classes. Their exponent is exactly p, so the reduced norm kernel is the stated direct sum of Z/p factors when the multiplicative invariant rank is positive. If that rank is zero, the reduced component vanishes; it is not inferred from nonseminormality alone.

**Citations and scope.** Direct calculation in the preceding proof; independent principal-unit and augmentation controls agree.

**Classification and correction.** none: Retain the positive arithmetic multiplicative-rank condition.

### Theorem 15.19 — `thm-brauer-exact-seminormal-height`

Original page 72; source line 2251. **Verdict: PASS mathematics; citation/editorial action as recorded.**

**Steps checked.** Build a finite elementary subintegral chain; at an elementary step A[z]/A with z^2,z^3 in A, the NPic kernel is x(A[z]/A)[x] by the square-zero conductor sequence, and NPic surjects to the next ring. Greco–Traverso ensures a witness at every nontrivial step and the finite chain terminates. Substitution V_n is injective on NPic, and the Laurent decomposition proves K intersect V_n Pic=V_n K. For a=j-1 below the height, the intermediate ring D={y:y^(p^a) in R} is proper. Choose a square-and-cube witness b over D, set z=b^(p^a), and lift the corresponding polynomial line bundle. Its p^a power has a surviving coefficient at exponent with p-adic valuation a; it is killed by one more p. A norm projector preserves trace-zero exponents. Thus infinitely many classes survive the quotient detecting cyclic summands of exact order p^j. Arithmetic descent uses a genuine separable trace, which is surjective even if the extension degree is divisible by p; no division by that degree is made. Faithfully flat perfect-field base change preserves minimal height, and polynomial extension preserves seminormalization.

**Citations and scope.** Greco–Traverso Proposition 1.4(a), p.328, and Propositions 5.1–5.2, p.339, plus Corollary 5.7, p.341, read (5.1–5.2 visually checked). Weibel NPic structure and Traverso criterion verified. Finite monomial controls distinguish all asserted exact orders.

**Classification and correction.** credit and citation; presentation: Add precise elementary-extension and base-change citations, and explain why separable trace is used instead of averaging.

### Corollary 15.20 — `cor-brauer-affine-homotopy-defect`

Original page 74; source line 2296. **Verdict: PASS.**

**Steps checked.** Normalize a proper descent trivialization by evaluation at zero. On a reduced affine line over the base, the difference section is zero by rigidity; nilpotent errors are bounded p-primary. Frobenius/Verschiebung then proves torsion of the full defect. Prime-to-p Kummer homotopy invariance kills the other primary parts. The multiplicative reduced p-part is controlled by NPic and the same exact-height witnesses without the norm projector. Pullback of A1 classes has uniformly bounded kernel through a closed-point transfer, so the divisible rank remains countably infinite. Iterating coordinates does not change that countable cardinal. The result is a torsor defect calculation, not a claim of characteristic-p Brauer homotopy invariance.

**Citations and scope.** Weil extension, affine finite-flat lemma, proper descent and the exact seminormal-height proof checked. Polynomial permanence from Greco–Traverso 5.1–5.2 verified.

**Classification and correction.** none: Retain the distinction between torsor homotopy defect and Brauer pullback.

### Example 15.21 — `ex-brauer-h2-constant`

Original page 75; source line 2324. **Verdict: PASS.**

**Steps checked.** Reread the complete E5 characteristic-two calculation, including both Kummer sequences. Compute E5(F2)=Z/5 and Frobenius polynomial T^2+2T+2 from the equation. For each prime the tensor product of the dual group on rational points with the corresponding torsion quotient gives the stated H^2; the 2-primary part requires flat Kummer rather than étale mu_2. The countable direct-limit calculation and the duality direction agree with the original Grothendieck example. Existing finite controls plus the new point/addition enumeration reproduce the numerical inputs.

**Citations and scope.** Grothendieck Montpellier cote 12 scan 078 (folio 77) visually reread as the historical constant-Jacobian H^2 example. The exact mathematical reconstruction, rather than handwritten shorthand alone, fixes the dual factor. Earlier audit contains the full source and independent verification.

**Classification and correction.** none: Retain the full proof and the distinction between the torsion subgroup and full H^2.

### Example 15.22 — `ex-brauer-kahn-normalization`

Original page 77; source line 2453. **Verdict: PASS.**

**Steps checked.** Reread the E1/F16 normalization example: trace and eigenvalues determine the rational eigenspaces; integral normalization requires the explicit valuation computation, not only equality of dimensions. The inverse-limit Frobenius formulas and the 2-adic valuation at each level were checked against the earlier independent finite-field/integer program. The claimed surviving H^2 contradicts the historical broad vanishing assertion without contradicting the preceding correct constant-curve result.

**Citations and scope.** Grothendieck Montpellier cote 12 scan 082 (folio 81) visually reread for the vanishing assertion; Kahn 2025 exact source and its normalization example were verified in the earlier audit and the present proof matches that checked text.

**Classification and correction.** none: Retain the historical correction with exact folio and without an unsupported author-notification claim.

## Completion and remaining boundary

The assigned mathematical reading, proof checks, display inventory, explicit computational controls, negative controls and fresh-folder reproduction are completed. Primary-source openings are recorded individually in `p01_new_constant_sources.tsv`; web-only and limited-access cases are identified, not represented by invented local hashes. The motivated proof outlines are supplied separately in `p01_new_constant_proof_ideas.json` for the parent to integrate.

This verdict covers the stated original source range and its listed dependencies. It does not certify the newly merged final manuscript or its typesetting, and it does not replace the independent whole-paper referee. The four additional main statements assigned for statement-only reconstruction are deliberately outside this manuscript-led verdict and receive a separate frozen reconstruction record.
