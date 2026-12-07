# Paper01: root audit of the December3 additions

Reviewer: GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime). Date:6December2026. This is a proof-led targeted check, not an independent reconstruction. Basis SHA-256:84cf95496181f2eba42e0dd4953fb9a5b1a2f9848ffa899d62c0a62ce3e7370a.

All assertions below and their displayed calculations were read in the incoming text; their proofs were checked step by step against the cited hypotheses. The original common surface/Brauer proofs have separate earlier audit records. The additional assigned constant and varying-primary regions have separate reviewer records. No later paper was opened for audit.

## Findings and scope

The new arithmetic, geometry and regulator computations pass fresh execution. No new false main assertion was found in the covered additions. The universal Weil–étale equivalence is Kahn’s established result and is credited accordingly. Citation precision and availability limits are recorded below and in the source manifests. The model checked use of the recent CM-Hodge theorem, not its complete proof. No source download or extraction is included in returned artifacts.

### 7.1 — thm-brauer-slope-covers

The complete-intersection construction is correct over the original finite field. Put W=Z×P^c and H=H_Z⊠O(1). The degree congruences d_i≡1 mod pM can be imposed simultaneously with d_i=a_i t+O(1). The successive first-jet bad loci have the stated codimension, and the union bound j q^{-(m+1)b} leaves a positive low-degree local probability. Bucur–Kedlaya, Lemma2.1 and Corollary2.7, control the high-degree tail by a polynomial in the d_i times q^{-d_1/max(m+1,p)}. This tends to zero for the fixed positive a_i. Smoothness is imposed at every intermediate cut; the final ambient dimension is three. Koszul cohomology and Lefschetz preserve H^1(O) and geometric pi_1. The projection has degree D=∏d_i, prime to pM, hence is separable. Whitney's formula gives limiting slope 2(Σa_i)^2/((Σa_i)^2+Σa_i²). Varying c and the positive a_i approximates every number in [1,2], including endpoints as limits. Independent exact code expands the total Chern class from the tangent normal sequence rather than copying the displayed coefficient. Negative sign control fails as required.

### 7.2 — cor-brauer-prescribed-surface-slope

Apply the slope construction to the preceding simply connected q=0 test surface. Pushforward of divisors transfers the invariant degree-two class after division by the prime-to-p degree. The large numerical thresholds and excluded small points are simultaneous eventual conditions, not separately chosen incompatible cuts. The endpoint slope 2 is an approximation assertion, not an asserted equality.

### 7.3 — cor-brauer-pointed-surface-tests

Poonen's imposed-subscheme Theorem1.1 applies because the retained section has dimension1 and ambient dimension at least3. Its smoothness density is positive. For a sufficiently high-residue-degree closed fibre the additional smoothness density tends to one, so the two densities sum to more than one. The final curve has a rational point over the original constant field from the section, and adjunction increases its genus. The construction does not base-change the finite field.

### 7.4 — cor-brauer-prescribed-zeta

First produce a pointed surface Z. Above its rational point, a projective-space factor of sufficiently large dimension supplies at least the prescribed number n_d of closed points of every degree d≤N. Distinct finite first jets make exactly these points lie on the intersection and every other point of degree≤N avoid it. The same tail estimate as the slope theorem leaves a smooth intersection. Thus arbitrary nonnegative counts, rather than only exclusions, are realized. Point counts imply the first N zeta coefficients by the usual Euler-product identity. Rational Tate transfer remains over k.

### 8.4 — lem-brauer-proper-section-descent

After nilpotent reduction the image of an equalizing section in the proper product is finite and universally homeomorphic to the base. Stacks Lemma29.47.9 (Tag0CNF) factors a power of Frobenius through this finite map. Verschiebung converts that Frobenius factorization to descent of a fixed p-power multiple of the section. The exponent is uniform for the given finite map. This proves equality after inverting p without falsely claiming that the universal homeomorphism is an isomorphism.

### 10.2 — thm-brauer-relative-period

The finite Picard period n produces a line of positive degree. For genus≠1 a power of the relative dualizing line supplies a nonzero degree; for genus1 the pullback of the zero divisor along multiplication by n supplies degree n² locally and descends as required. The determinant of cohomology has scalar weight d+1−g, so ratios of determinants annihilate the full base H² kernel by the appropriate integer. Gabber's ample-line theorem represents each torsion class by an Azumaya algebra; its Brauer–Severi scheme has a smooth local Hilbert-section scheme, giving R²f_*G_m torsion zero. This argument is applied before taking torsion of the full Leray filtration. H¹(S,Z) is torsion-free; the finite degree-boundary subgroup is cyclic of order n. The Abel map associated with the n-th Picard component gives n times the Jacobian edge through autoduality, with the normalization removing the base component. Hence the stated n²/prime-support error bounds, prime-to-p finite cotype, and degree-index divisibilities follow. The proof uses finite period, not the existence of an actual global section. Independent statement-only check is separately pending.

### 10.4 — prop-brauer-conductor-period

On a regular curve a generic abelian torsor extends uniquely in the needed direction and its generic class is torsion. For a reduced curve the finite normalization/conductor square has zero-dimensional conductor, so its section mismatch is finitely generated; the Picard-period conclusion survives. Nilpotent thickenings contribute bounded p-primary groups via successive additive coherent quotients. The proof also covers nonseparated curves through their finite gluing sequence. No assertion that a generic-point closure is finite is used.

### 10.5 — cor-brauer-surface-gluing

The rational contribution of a reduced surface conductor is a finitely generated multidegree quotient on proper conductor curves. Regular finite covers and norm descend finite period; factoriality makes closures Cartier when used. The result is a rational obstruction statement, not an integral vanishing assertion. Its later saturation refinement retains the missing full-H² lattice.

### 17.1 — thm-brauer-arithmetic-corank

For U=Spec O_K[S^{-1}], restriction identifies H¹(U,A) with global torsors trivial at every retained finite place, using the proper smooth model and henselian lifting. The unconditional completed-local Cassels–Tate dual sequence is used; Milne's conditional Sha-finiteness simplification is not substituted. Dual local points away from ell have zero rational rank. At ell, total rank is d. The compact Selmer image I contains the closure of rational points of rank c; its quotient image is δ(V_ell Sha(A^t)). A polarization isogeny identifies the two Sha coranks. Subtracting ranks gives d−c+dim ker δ. Real places at ell=2 contribute only finite groups and do not alter the rank. Every group is cofinitely generated at fixed ell, so corank zero is equivalent to finiteness. Independent reconstruction later separately recorded.

### 17.2 — prop-brauer-arithmetic-spectra

Fresh exact PARI/GP two-descents for the three displayed integral Weierstrass models establish ranks0,1,2 without analytic rank or BSD. Their rational2-torsion is zero and their two-Selmer dimensions leave no2-primary Sha. Displayed covering quartics have the exhibited rational points. At2 a nontorsion rational point has nonzero formal logarithm after a finite multiple, so its local closure rank is1. Products add g, r and local closure ranks; the displayed linear combination gives every claimed corank. Each model, descent output, soluble cover and local reduction calculation is in the delivered GP script with fresh empty-folder receipt. Altered coefficients and false ranks are rejected controls.

### 17.3 — cor-brauer-number-ring-exact

For the displayed rank-zero conductor11 curve the two-Selmer group is zero, so completed-local duality reduces H¹ over Z[1/22] to the dual local-point groups. The Newton polygon of the2-division polynomial excludes rational2-torsion at2. At11 split multiplicative reduction contributes one Z/2. The real locus is connected. Thus the exact group is Q_2/Z_2⊕Z/2. The same curve over Z[1/(11ell)] has corank at least1 for every ell, since global points have rank0 and the ell-adic local group has rank1. This refutes the boxed universal finiteness statement on Grothendieck's scan075.

### 17.4 — thm-brauer-finite-support

The finite q-Selmer comparison is exact at the same q. Relaxing local conditions only at S gives a quotient equal, by finite Poitou–Tate duality, to the annihilator of the ordinary dual Selmer image. Quotienting both Selmer groups by the identical Kummer subgroup preserves the Sha[q] kernel. No replacement q→q² or inverse-limit argument is needed. The real-place modified local term is retained at2. The point(−1,0) on y²=x³−x supplies the displayed nonzero obstruction; its local Kummer class has order2 and is not discarded by a rank count.

### 18.1 — thm-brauer-two-boundary

The étale and motivic support triangles carry the same signed Gysin map from the intersection S to the two boundary components. Purity and weights eliminate all lower-weight invariant and coinvariant terms, leaving precisely the invariant kernel. The motivic image is the cycle class of the corresponding Chow kernel. Comparing kernels gives the stated short exact sequence separating the Chow obstruction from the Tate defect. At r=2 the surface divisor pairing is nondegenerate on Néron–Severi invariants: finite Galois averaging and Hodge index give an equivariant orthogonal projector. This splits off the invariant Brauer space canonically without assuming general Frobenius semisimplicity. Independent statement-only reconstruction pending separately.

### 18.2 — thm-brauer-snc-regulator

Filter supports by boundary depth. Weights leave the pairwise primitive middle spaces and the ambient row. Dividing ambient generators by the component degrees turns the row into the augmented simplex boundary complex, whose exactness was recomputed by matrices for2–8 components with signed and deliberately unsigned controls. Higher incoming motivic differentials have negative higher-Chow index1−j; the sole outgoing d_2 target is CH^{r+1}(P,1)_Q=0. Thus no hidden higher differential changes the image. Normalization of hyperplane powers is essential and was checked independently.

### 18.3 — cor-brauer-snc-descent

Frobenius permutes the components and the oriented pair terms. Exchanging a pair reverses its orientation; hence the conjugate-boundary target is the anti-invariant primitive part rather than the invariant part without sign. The orientation character is included before taking fixed points and before cycle-class comparison. A two-component involution matrix supplies a rejecting control for the omitted sign.

### 18.4 — ex-brauer-two-quadric-ranks

Both F_7 configurations were rebuilt from their quadratic equations. Enumeration of all2801 projective points gives intersection size78, split complement size2079 and conjugate complement size2723. Gradient rank verifies smoothness and transversality. The determinant cubic and five singular quadrics determine the degree-four del Pezzo Picard action; invariant rank is4 in the split primitive part and anti-invariant rank1 in the conjugate primitive part. A wrong quadratic coefficient changes the counts and is rejected. This is a direct finite computation from equations, not a check of internal printed summaries.

### 19.1 — thm-brauer-surface-supported-chow

Spread the generic zero-cycle relation and transpose the resulting decomposition of a multiple of the diagonal. Its action on CH² factors through zero-cycles of a smooth projective alteration of the support surface and divisors on an alteration of the complementary divisor. Over a finite field, CTSS Proposition4 gives finite degree-zero CH_0 for surfaces, while Pic^0(k) is finite. Thus rationally trivial numerical classes vanish. CTSS Theorem1 says the full CH² torsion is finite, including the characteristic-primary part, so the integral kernel is finite. The image is a subgroup of a finitely generated numerical lattice. The method is close to Fu–Vial Lemma5.1, but their characteristic-zero curvesupport statement is not quoted as this surfacesupport result. Nearby CT–Kahn Prop3.2 and Scavia–Suzuki Prop6.2 concern unramifiedH³ and integral cycle cokernels; they warrant explicit credit but do not state this finite-generation conclusion.

### 19.2 — cor-brauer-uniruled-boundary

On a geometrically uniruled threefold, move the generic zero-cycle along the covering P¹ to a fixed section surface and transfer along the generically finite cover. This yields the rational generic support required by the preceding theorem. The argument does not assert universal integral CH_0 support with coefficient1. The regulator conclusion then removes precisely the Chow obstruction while retaining the invariant surface Brauer group.

### 19.3 — prop-brauer-abelian-weil

The exact statements of the two new CM-Hodge inputs were opened: van Hoften–Sempliner TheoremI and OpenAI Theorem1.1. They are external theorems; no independent audit or formal rerun of their complete proofs is claimed. Milne1999 Theorem7.1 transfers CM Hodge to Tate for finite-field abelian varieties. Kahn2003 Theorems5.1 and5.2 establish the universal chain of Tate–Beilinson, Weil–étale finite generation and comparison equivalences, including the all-twists quantifiers. This chain was previously insufficiently credited and is now cited rather than reproved. Kahn's nilpotence/semisimplicity inputs apply to abelian-type summands. These inputs prove no general surface Tate conjecture.

### 19.4 — prop-brauer-diagonal-comparison

Balkan–Schreieder Cor1.3 and Th7.1 reduce rational=numerical tests to i≤ceil(d/2). Multiply a d-fold by P^{d−2i+1}, and the codimension-i cycle by the top hyperplane power, to obtain odd-dimensional middle codimension. Pushforward is a left inverse. Embed a(2m−1)-fold into P^{4m−1} after a finite extension and blow up. The map j_*(xi^{m−1}pi^*z) has retraction −pi_*(xi^{m−1}j^*w), because j^*j_*=-xi and pi_*xi^{2m−1}=1. Descent uses rational transfer. The embedding uses a projection center avoiding the secant/tangent variety, not an unstated characteristic-zero generic projection theorem.

### 19.1 — sec-brauer-arithmetic-generator

For the point, twist0 gives Z in degrees0,1 and restriction sends the arithmetic generator e_q to a e_{q^a}. In a nonzero twist u, the degree-one finite cyclic group has order q^{|u|}−1 and restriction follows the appropriate norm factor. The integral direct limit at twist0 is Q, explaining the need to normalize the generator. Positive-twist finite-field K-theory is Quillen's standard calculation with Geisser comparison; a direct Quillen primary full-page retrieval remains pending, so it is not labelled fully opened.

### 19.2 — sec-brauer-colimit-examples

For k=Fbar_2, units on the affine line minus a finite set give the free lattice on that set. Kummer completion at3 gives a finite direct sum of Z_3; the open colimit has finite support. In k(t), constants are divisible and valuation gives ⊕_{a∈k} Z, whose3-adic completion is the restricted product of coordinates tending to0. Enumerating irreducible polynomials P_j over F_2, the products ∏_{j<n}P_j^{3^j} converge to a Galois-invariant infinite-support class; multiplication by a fixed power of3 does not make its support finite. The completion of C_lc(Z_3,Z) is C(Z_3,Z_3). Translation x↦x+1 has only finite orbits before completion, but the binomial3-adic exponential4^x is an eigenfunction of eigenvalue4 after completion. A finite-period eigenvector of eigenvalue4 must vanish because4^n−1 is nonzero in the torsion-free coefficient ring.

## Reproducible computations

The arithmetic and geometry programs were run again in newly created empty directories with only the delivered inputs. Each expected output and clean-run receipt records the command, exit status, output hash and rejecting controls. External runtime PARI/GP2.19.1 is identified and is not bundled. Source hashing includes all fresh program inputs.

## Production gates still open at this record

The current manuscript is provisional. Final all-source inventory reconciliation, statement-only reconstruction dispositions, final whole-paper integration referee, three-pass final build and every-page visual inspection remain separate gates. The phrase checked above concerns the specified mathematical argument; it does not certify publication readiness.
