# Statement-by-statement proof audit

2026-12-03. GPT-6 Astra (OpenAI), ChatGPT Pro mode. Type: targeted reading of the complete proofs, with exact-source comparison and rerun calculations.

The full proofs are in the canonical v3 source. This document records what was checked; it does not replace those proofs. Historical checks reported by earlier versions remain historical records. The independent reconstruction of the whole main theorem was incomplete; the separate referee subsequently checked the displayed proofs.

## Theorem A: `thm-surface-criterion`

Proof location: Sections 2–5 and Proposition 6.1.

Both construction chains checked over the original k. The regular-model chain replaces the finite prime-to-p geometric cover by a new Yuan model; cuts preserve pi_1 and generic H^1. The Hilbert-square chain gives a divisor-preserving composite e*m*d*(c id+2a^2 h tensor (−,h)), c>0. Applying the test assertion and subtracting the divisor-valued term gives Tate for the input surface. The reverse implication is inclusion of the test class.

## Corollary B: `cor-surface-all-divisors`

Proof location: Section 1, complete proof immediately following the statement.

Revised to an equivalence. Forward: Theorem A for all finite fields, constants for connected surfaces, and Ambrosi Corollary 1.2.3. Reverse: a finite Q_ell-linear combination of geometric line bundles has a common finite field of definition; norm and division by its degree yield a divisor class over k. The geometric-invariant union and the original-field invariant space are related by this explicit norm, not silently identified.

## Lemma 2.1: `lem-surface-prime`

Proof location: Section 2.

Surface Hodge index gives a nondegenerate rational NS pairing; averaging preserves nondegeneracy on finite Galois invariants. Norms identify rational divisors over k with these invariants. When these span fixed cohomology, the orthogonal complement has invertible F−1, so no additional generalized 1-eigenspace occurs. Deligne’s polynomial independence transfers the equality to every ell.

## Lemma 3.1: `lem-surface-finite-pi`

Proof location: Section 3.

The homotopy sequence is used only with right exactness. The section subgroup dies after its extension to P^1, so the geometric group is an abelian quotient of an abelian-variety group. H^1(O)=0 makes Pic^0 trivial; Kummer identifies prime-to-p characters with finite NS torsion, and Artin–Schreier eliminates the pro-p quotient. Finite characters separate this abelian profinite group.

## Proposition 3.2: `prop-surface-rebuilt-model`

Proof location: Section 3.

The rational section gives a closed arithmetic splitting subgroup of finite index, hence a k-cover with trivial geometric group and lifted whole section. The pointed smooth generic cover has H^0=K and is geometrically connected. The abelian group law descends fpqc, including over imperfect K. The prime-to-p dual isogeny has a quasi-inverse with composites [n], giving an isomorphism of Néron invariant differentials. SGA7 criterion (iv) preserves semistability. Yuan rebuilding restores H^1(O)=0; purity and proper birational invariance preserve pi_1. The SGA7 printed inclusion is corrected explicitly.

## Proposition 4.1: `prop-surface-cuts`

Proof location: Section 4.

P times P^1 handles ambient dimension two without changing the relevant invariants. Poonen’s two positive densities have sum >1 after choosing a large residue-degree smooth fiber, hence simultaneous cuts exist in arbitrarily high degrees over k. Properness and openness give generic smoothness. Duality/vanishing in the stated dimensions gives H^1(O)=0 and generic H^1 injection; smooth connected fibers are integral. SGA2 applies also at dimension three. Adjunction and the Chern identities yield the common positive cubic leading term, while the Hilbert polynomial gives p_g tending to infinity.

## Proposition 6.1: `prop-surface-hilbert-reduction`

Proof location: Section 6.5, using Lemmas 6.2–6.10.

The correspondence maps u=i^* f^* q_* r_1^* and its adjoint preserve divisors over k. The pairing computation identifies vu=e*m*d*(c id+2a^2 h tensor (−,h)) on all H^2, not merely algebraic classes. Since c>0, the preimage of a Tate class is algebraic whenever its image on the cut is. Yuan then removes the input H^1(O)=0 restriction.

## Lemma 6.2: `lem-surface-hilbert-universal`

Proof location: Section 6.1.

The quadratic algebra chart, inverse polynomial chart and conjugation are over Z without division by two. They identify the universal family with Bl_Delta(S^2); étale coordinate descent is justified by unique lifting of finite subschemes. The cover is finite flat of degree two; normality identifies the invariant algebra with O_Hilb.

## Lemma 6.3: `lem-surface-hilbert-trace`

Proof location: Section 6.1.

The fiber product has its two generic graph components with multiplicity one and no further top-dimensional component. Thus q^*q_*=1+sigma and q_*q^*=2 integrally. Pullback of j and beta follows. The blowup exceptional formulas b_*E=0 and b_*E^2=−[Delta] follow from the projective-line exceptional bundle and its tautological degree.

## Remark 6.4: `rem-surface-hilbert-boundary-two`

Proof location: Section 6.1.

In odd characteristic the reduced discriminant pulls back with multiplicity two, and E maps with degree one. In characteristic two the equation s=0 pulls back with multiplicity one while t=x_1^2 makes E->D purely inseparable of degree two. Hence beta=2[D] in characteristic two and q^* beta=2[E] in every characteristic. Both multiplicities were separately checked.

## Lemma 6.5: `lem-surface-hilbert-finite-abelian`

Proof location: Section 6.2.

H^1(O_S)=0 annihilates Pic^0; Kummer and Artin–Schreier show the abelianized geometric group is finite of order prime to p. Biswas–Hogadi Corollary 1.3 identifies it with pi_1(Hilb^2 S), in all characteristics.

## Lemma 6.6: `lem-surface-hilbert-arithmetic-cover`

Proof location: Section 6.2.

A lift of the Frobenius topological generator extends to a map Zhat into the arithmetic group. Its composite to Zhat is the identity by density of Z. The image is closed of finite index, so the selected connected finite étale cover over k has trivial geometric subgroup and full arithmetic image. No rational point is assumed.

## Lemma 6.7: `lem-surface-hilbert-ga-injection`

Proof location: Section 6.2.

An additive torsor trivialized upstairs gives a group 1-cocycle of global constants. A fixed point makes the cocycle vanish on each fixed-point generator. The resulting invariant section descends through affine invariant rings. This avoids averaging by an order divisible by p.

## Lemma 6.8: `lem-surface-hilbert-coherent-cover`

Proof location: Section 6.2.

The blowup of T^2 along disjoint graphs has W=G^2 semidirect S_2 action; H is the kernel of the product map to G. Point stabilizers lie in H, so residual G acts freely and Q->Hilb is the prime-to-p universal cover. Blowup H^1 is unchanged; tame G invariants on each factor vanish. Anti-diagonal invariants in H^1(T) direct-sum H^1(T) vanish. The involutions (g,g^{-1})swap generate H and fix exceptional points, so Lemma 6.7 proves H^1(Q,O)=0 also in characteristic two.

## Lemma 6.9: `lem-surface-hilbert-ample-pairing`

Proof location: Section 6.3.

A_0=a_0 j(h)−beta pulls back to a_0(h_1+h_2)−2E, which is ample for large a_0; finite descent and a power make A and its cover pullback very ample. The product expansion gives 2(h^2)(alpha,gamma)+4(alpha,h)(gamma,h), the E^2 term gives −4(alpha,gamma), and division by the cover degree two yields c=a^2h^2−2nu^2 and the coefficient 2a^2. The exact finite expansion was rerun.

## Lemma 6.10: `lem-surface-hilbert-two-cuts`

Proof location: Section 6.4.

Two ordinary Poonen cuts with large degrees preserve H^1(O)=0 and pi_1 by the displayed duality vanishings and SGA2. Their class is m*d*L^2. Fixing the first cut and increasing the second gives very ample canonical bundle, positive c_2, both unbounded K^2 and p_g, and K^2/c_2->1. Formal Chern identities were independently rerun.

## Proposition 7.1: `prop-surface-strictness`

Proof location: Section 7.

Use Fermat degree r=5, except r=7 in characteristic 5, over a finite field containing mu_r. Every nontrivial diagonal group element has four distinct eigenvalues, and its coordinate fixed points miss the Fermat equation. Thus the quotient is an étale C_r-torsor; linearized O(1) descends ample, trace gives H^1(O)=0, and Lefschetz gives the exact C_r fundamental group. High cuts of the product with P^1 preserve it and impose the numerical conditions. The required finite field is specified; strictness over each smallest field is not asserted.
