# H–I: post-freeze comparison with the current manuscript

## 1. Identity, authorization, exposure, and exact inputs

Checker: **GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime).**

**Verdict: PASS for Theorems H and I in their stated scopes. No mathematical correction to either proof or its used dependencies is required by this comparison.**

The root first checked the complete independent H/I reconstruction mathematically, then independently verified both saved-file SHA256 manifests at 2026-12-06 23:20:02 UTC. Only after that verification did the root explicitly authorize reading the current manuscript and comparing H and I.

Manuscript exposure began at **2026-12-06 23:20:31 UTC**. The first read made an exact read-only snapshot of:

/workspace/scratch/26bba572f9b0/audit_work/drafts/01_2612.00004v4/AUDIT_WAITING_PAPERS_20261206_2612.00004v4.tex

Snapshot:

/workspace/scratch/26bba572f9b0/tmp/p01_relative_affine_comparison_input.tex

The compared TeX has **581,730 bytes**, **5,323 lines**, and SHA256:

6302fe72339904fb235f3676a5de54a2b52f3932f560cc93b7a863d6ed6977b4

An intermediate check found that the current manuscript and snapshot still had this same hash. After the mathematical comparison was complete, the root updated only the closing Method and availability section. At 2026-12-06 23:27:50 UTC I independently verified that the first 5,038 lines, through that heading, remained byte-identical; the first difference is line 5039. The bibliography and all following bytes also remain identical. The updated TeX has 582,107 bytes and SHA256 55d8731baa805193e1e26128148dd120efba30b3549b1193693a7a8d68e29962. This is a closing-provenance delta, not a change to the compared mathematics or citations. The comparison remains tied to the 6302fe72... snapshot, and all line locators below refer to that exact snapshot. The initial broad index search returned incidental excerpts from other sections; substantive proof comparison was confined to H, I, and their used dependencies. No other agent's audit or reconstruction was opened.

The independent reconstruction remains unchanged:

/workspace/scratch/26bba572f9b0/audit_work/records/p01_relative_affine_fresh_independent.md

It has **34,935 UTF-8 bytes**, SHA256:

f2da28afd5218ea69794a9b8b034b82592f3a1229193a0f6d18add701b1406b5

Its logical freeze was 2026-12-06 22:39:58 UTC, before any manuscript-proof exposure. Its actual file, receipt, and source-access receipt were saved and made read-only before comparison.

The separate auxiliary J record remains **PARTIAL**, unchanged, and outside this verdict:

/workspace/scratch/26bba572f9b0/audit_work/records/p01_height_zero_aux_independent.md

Its 13,599-byte SHA256 remains:

bc303f58d08a208c1f4f2465bd776a7db104cd9d6db6d54c63c1e8fe289ab0fd

This comparison does not upgrade that record or claim an independent completion of J.

## 2. Proofs and dependencies read in full

The comparison read the entire relevant proof bodies, not only their statements or proof ideas.

| Item | Exact manuscript locator | Role |
|---|---|---|
| Theorem H | Statement label thm-brauer-relative-period, line 276; proof begins line 1639 | Full finite-Picard-period comparison |
| Degree-one/degree-index remark | rem-brauer-abel-uniform-errors, line 1680 | Checks the determinant-weight consequence |
| Theorem I | Statement label thm-brauer-wild-all-affines, line 290; proof begins line 2393 | Arbitrary affine bases and product Brauer identification |
| Finite coefficient control | lem-brauer-finite-coefficients, line 1413 | Prime-to-p bounded-order finiteness |
| Normalization by a section | lem-brauer-section-normalization, line 1435 | Full-cohomology Leray splitting and torsion-preserving lifts |
| Pointed curve comparison | lem-brauer-section-curve, line 1452 | Adjacent prime-to-p comparison; checks scope distinctions |
| Regular-base relative curve proposition | prop-brauer-relative-curve, line 1585 | Adjacent stronger regularity hypotheses; not silently transplanted to H |
| Affine-line finite-flat calculation | lem-affine-line-finite-flat, line 2147 | The permitted affine-line input and alpha_p argument |
| Affine-line torsors | thm-affine-line-torsors, proof line 2175 | Already permitted as an independently checked lemma; proof nevertheless read during comparison |
| Curve times affine line | cor-affine-line-brauer, proof line 2191 | Degree-one cycle, transfer retraction, normal-base Z term |
| Smooth bases with a regular function | thm-brauer-affine-bases, line 2261 | Bounded-kernel/divisible-rank group argument invoked by I |
| p-rank-zero smooth-base corollary | cor-brauer-affine-prank-zero, line 2356; proof line 2370 | Full alpha_p and Brauer–Severi section arguments reused by I |

References appearing only in unrelated later results were not treated as dependencies of H or I.

## 3. Theorem H: detailed comparison

### 3.1. Finite period and an actual positive-degree line

**Manuscript:** line 1640.

For genus other than one, the relative canonical line, or its inverse in genus zero, supplies positive degree. In genus one the degree-one Abel identification Y=P^1 identifies the original torsor class with the Picard-period class. A section x of P^n defines the map a_x:Y->J which, after an étale local section, is translation composed with multiplication by n. Pulling back the origin divisor therefore gives an actual line bundle of degree n^2.

**Frozen reconstruction:** Section 2.1 obtains the genus-one degree n^2 line by killing the obstruction of x with determinant weight n.

These constructions are different but valid. The manuscript's multiplication-by-n argument includes n divisible by p: on an elliptic scheme multiplication by n is finite flat of degree n^2. The construction uses a Picard class to define a morphism; it does not presume that x already has a line-bundle representative. Conversely, an actual degree-d line annihilates the P^1 torsor. Thus every equivalence and genus qualification in H is established.

### 3.2. The kernel in full H^2 and torsion saturation

**Manuscript:** lines 1642, 1644, and 1646.

The low-degree Leray kernel is the image of the obstruction map P(S)->H^2(S,G_m). On the gerbe of representatives of a Picard section, the ratio

det Rf_*(M tensor L) tensor (det Rf_*M)^(-1)

has weight d. Proper smooth curve pushforward is perfect and compatible with base change. The weight calculation is the difference of Euler characteristics, so d annihilates the obstruction in **full H^2**, including its possible nontorsion part before imposing that annihilator.

If a class beta on Y is killed by m and beta=f^*alpha for an unrestricted base class alpha, then m alpha lies in this kernel. Therefore dm alpha=0. The base lift is a Brauer class. This is exactly the torsion-saturation point in Sections 1.3 and 2.3 of the frozen reconstruction.

There is no substitution of Picard period n for the degree d of an actual line bundle. The distinction is necessary, as the frozen conic test demonstrates. There is also no unjustified assertion that full H^2 on a singular base is torsion.

### 3.3. The material difference: local Brauer vanishing

**Manuscript:** line 1648; the expanded deformation proof appears at lines 2375, 2377, and 2380.

**Frozen reconstruction:** Section 1.2 uses local projectivity, Gabber, and Colliot-Thélène–Ojanguren–Parimala's Azumaya specialization theorem, with finite-separable residue extension, ordinary finite-type henselization, and finite-presentation descent.

The manuscript instead proves local splitting directly. This difference is substantive and was checked independently after exposure. Its argument is valid in the required arbitrary-base scope:

1. A torsion germ of R^2 f_*G_m is represented on an étale neighborhood by a cohomology class. Its annihilating relation holds after further shrinking, because stalks are filtered colimits. Thus it can be represented by an actual torsion class.

2. On an affine étale neighborhood U, the already constructed positive-degree line is relatively ample. The total curve is projective over U and has an ample line bundle. Gabber applies without regularity or reducedness and gives an Azumaya representative.

3. On an algebraically closed geometric curve fiber, Tsen and regularity split the algebra. Its Brauer–Severi scheme becomes a projective bundle of line quotients of a vector bundle V.

4. Choose M_0 sufficiently positive that V^dual tensor M_0 is globally generated and has H^1=0. If rank V>=2, the locus of global sections vanishing somewhere has dimension strictly below the full section space: each point imposes rank V independent conditions, while the curve has dimension one. Since the geometric field is algebraically closed and infinite, a nowhere-zero section exists. Rank one is immediate. The resulting quotient V->M_0 defines a section.

5. The pulled-back Euler sequence is
   0 -> O -> V^dual tensor M_0 -> s^*T -> 0.
   H^1 of its middle term vanishes by construction, and H^2(O)=0 on a curve. Hence H^1(s^*T)=0.

6. The section functor is locally of finite presentation, using the graph locus in the Hilbert scheme of the projective total space. For a small Artinian extension, local lifts exist because the Brauer–Severi scheme is smooth over the curve. Their disagreement is the H^1(s^*T) obstruction. Its vanishing gives smoothness of the section scheme at the geometric point.

7. The smooth locus has a section after an étale localization of U. This yields a section of the Brauer–Severi scheme and splits the Azumaya algebra. If one started with an algebraically closed geometric point, smoothness supplies a separable point of a nonempty smooth fiber and hence the required étale neighborhood; no purely inseparable residue extension is being mistaken for an étale one.

Only the fiber used in the obstruction test is a smooth curve over a field. The local base U itself may be singular or nonreduced. Nonseparatedness is irrelevant after choosing affine étale neighborhoods. Thus the proof does not misuse regular-base Artin vanishing.

The manuscript states **(R^2 f_*G_m)_tors=0**, which is justified by this torsion-germ argument. It does not assert full R^2 vanishing on the arbitrary base. The frozen proof stated the sufficient consequence that every global Brauer class lies in F^1; applying its argument to a torsion germ would also give the manuscript's sheaf formulation.

### 3.4. The two edges and the torsion lift

**Manuscript:** line 1650 and equations eq-brauer-abel-edge and eq-brauer-abel-picard-quotient; line 1654.

The torsion-local result puts every Brauer class in the first Leray filtration. The full-H^2 saturation from Section 3.2 identifies the kernel of its edge on Brauer classes with f^*Br(S). This gives the injection e:B->Q.

For 0->J->P->Z->0, the boundary of 1 is [P^1], up to the common harmless connecting sign. The kernel of H^1(J)->H^1(P) is therefore cyclic of exact order n. The multiplication sequence for Z proves that H^1(S,Z) is torsion-free; the manuscript does not claim that it vanishes on a singular base. A torsion element q of H^1(P), killed by m, lifts to a in full H^1(J), and m a belongs to the cyclic kernel. Consequently n m a=0, so a is a torsion lift.

This gives exactly the canonical surjection u:G->Q with cyclic kernel of order n. The manuscript's short statement that a lift is torsion because the kernel is finite is justified by this displayed calculation; no missing assumption is involved.

### 3.5. Autoduality sign, normalized lifts, and canonicity

**Manuscript:** line 1660, equations eq-brauer-abel-degree and eq-brauer-abel-compatibility, and line 1669.

The manuscript writes epsilon=-lambda and explicitly fixes the convention j_s^*epsilon=1. The frozen proof defines eta as inverse Abel pullback and warns about the sign. These are the same map.

Moret-Bailly's Proposition 2.7.9 says j_a^*lambda=-id, and Corollary 2.7.10 identifies lambda as the principal polarization. I opened the original Numdam scan and checked these exact propositions on printed page 43. The source's relative projective smooth curve hypotheses hold here after the positive-degree construction and local projectivity; the assertion is compatible with descent and nilpotents.

Translation acts trivially on Pic^0 and multiplication by n pulls back there as n. Thus a_x^*epsilon is n times the inclusion J->P. Lemma lem-brauer-section-normalization, read in full, gives the unique zero-section-normalized lift in F^1H^2(J,G_m). Its proof uses the actual Leray filtration, not an assumed vanishing of R^2. Its lift is additive and preserves torsion.

Naturality consequently gives e Phi_x=n u. Since e is injective, this identity makes the map independent of x and characterizes it canonically. The manuscript retains the sign, the Picard-class rather than line-bundle input, and the zero-section normalization required by the frozen argument.

Canonicity is with respect to the displayed integer n. The text makes no extra assertion identifying normalizations by different minimal periods after a base change that lowers the period.

### 3.6. Integral exponents, primary groups, and simultaneous finiteness

**Manuscript:** equations eq-brauer-abel-finite-errors and eq-brauer-abel-direct-bounds; line 1677.

The same elementary calculations as in the frozen proof give:

- n Q is contained in e(B);
- n^2 annihilates ker Phi;
- n annihilates coker Phi;
- ker u is cyclic of exact order n.

The conclusions on primary groups follow at every prime not dividing n, including p when p does not divide n. Nothing here is restricted to invertible primes.

For finiteness away from p, the manuscript uses finite cotype of G and Br(Y), furnished by finite coefficients and Kummer. Subgroups and quotients of primary groups of finite cotype have finite cotype; a bounded-exponent group of finite cotype is finite. Since only the finitely many prime divisors of n occur, the **combined** prime-to-p error is finite.

The frozen reconstruction proves the needed H^1 finite-coefficient finiteness by normalization and precise smooth finiteness, then gives a direct finite-subgroup counting argument. The manuscript uses the broader appropriate theorem of Deligne and finite cotype. Both routes are valid.

I checked Deligne's actual Theorem 1.1 in the publisher's preview of the original text. Its regular low-dimensional auxiliary base is the spectrum of the ground field in this application. It does not require the manuscript's arbitrary finite-type S to be regular. The finite affine open cover and Čech argument in lem-brauer-finite-coefficients correctly remove separation: every finite intersection is a quasi-compact open in an affine member, hence separated and finite type. Nilpotents do not change finite étale coefficients.

The additional rational-Tate-module observation at line 1677 also holds without finite cotype at p: multiplication by an annihilator supplies the reverse map for a bounded-kernel or bounded-cokernel homomorphism, and tensoring the Tate module with Q_p inverts that integer.

### 3.7. The adjacent degree-index remark

At line 1685, determinant weight n+1-g kills the obstruction of x in P^n. Hence the class (n+1-g)x is represented by an actual line of degree n(n+1-g). The canonical line has degree 2g-2. This gives

n | I | gcd(2g-2, n(n+1-g)),

with the usual positive generator convention. The genus-one case gives n^2. This is consistent with the general weight identity in the frozen reconstruction and does not introduce a new gap.

## 4. Theorem I: detailed comparison

### 4.1. A function and a bounded kernel on an arbitrary affine base

**Manuscript:** lines 2394 and 2396.

The manuscript chooses a transcendental regular function on a positive-dimensional reduced component, then a closed point of its generic fiber. This gives a finite extension L/k(t). The frozen proof instead constructs a finite closed curve by Noether normalization. The manuscript's shorter choice is enough: a class trivial on X is trivial over that generic-fiber point. No proper or finite curve inside X is needed.

Both proofs use injectivity from the regular affine line to its function field, justified by proper extension of generic sections of abelian torsors. They do not require generic injectivity on the singular X.

The inseparable part is explicit. With L_s the maximal separable subextension and [L:L_s]=p^b, one has L^(p^b) contained in L_s. Frobenius sends an L-point of the torsor to an L_s-point on its p^b twist. The relative-Frobenius map is equivariant and identifies the pushed-out torsor with that twist. Verschiebung then kills the original class by p^b over L_s, and separable restriction/corestriction multiplies by [L_s:k(t)]. Thus [L:k(t)] kills the original class.

This is valid for every characteristic, without assuming the generic-fiber closed point separable, and is exactly the scope needed for singular, nonreduced, and disconnected affines.

### 4.2. Infinite divisible rank and countability

**Manuscript:** line 2398 and the bounded-kernel argument in thm-brauer-affine-bases.

The image of the affine-line group is divisible. If the kernel is killed by d, multiplication by d on the source factors through the image and surjects from that image onto the source. A finite-rank divisible p-group is Artinian, while the countably infinite direct sum of Prüfer groups is not. Hence the image has infinite Prüfer rank.

The frozen proof uses bounded-order subgroups to reach the same conclusion. Neither argument assumes that all of H^1(X,A) is torsion.

The countability argument uses finite-presentation étale trivializations and finitely many transition morphisms over a finite field. Such presentations form a countable set. This applies to torsors represented initially by algebraic spaces as well, since smooth torsors are étale locally trivial. It bounds the maximal divisible p-subgroup by countable rank. The subgroup is unique; the abstract decomposition and a complement are not canonical. These distinctions are maintained in the theorem and its introduction.

### 4.3. p-rank zero, including nilpotents

**Manuscript:** line 2371, invoked at line 2398; lem-affine-line-finite-flat.

The dual abelian variety has the same p-rank, by isogeny. Hence A[p] and its Cartier dual are connected, making A[p] a finite local-local unipotent group over the perfect ground field. SGA 3, Exposé XVII, Lemma 3.9(i), read directly in the supplied text during this comparison, gives a filtration with factors alpha_p^r; refining the coordinate filtration gives alpha_p factors over the ground field itself.

For affine X, the fppf sequence

0 -> alpha_p -> G_a --F--> G_a -> 0

and affine quasi-coherent vanishing give H^i(X,alpha_p)=0 for i>=2, even with nilpotents. The filtration therefore gives H^2(X,A[p])=0. Kummer makes p multiplication onto full H^1(X,A). A p-preimage of a class killed by p^r is killed by p^(r+1), so the primary subgroup itself is divisible.

This agrees with Section 3.4 of the frozen reconstruction. There is no étale-alpha_p mistake and no assumption of regularity in the additive vanishing.

### 4.4. Product Brauer comparison on singular bases

**Manuscript:** lines 2400, 2401, 2403, and 2408.

The manuscript correctly revises the regular-base corollary's full R^2 vanishing to torsion-only vanishing. Gabber is applied only after shrinking a torsion germ so that its representative is torsion. The direct section-deformation proof checked in Section 3.3 is valid on this base.

A degree-one line on C exists by Lang and Br(k)=0; its rational section gives a signed degree-one zero-cycle. Alternatively, the manuscript earlier gives the Weil-bound construction of such a cycle. Neither requires a k-rational point of C.

The signed finite-étale transfers at its closed points retract base pullback in every cohomological degree. They also respect the Leray construction, so incoming bottom-row differentials vanish. This produces the displayed split exact sequence on F^1, without asserting that full H^2 is torsion.

The choice of a degree-one line splits P as J plus Z. The multiplication sequence shows that H^1(X,Z) is torsion-free on each connected component. Taking torsion in the split exact sequence is therefore exact and gives

Br(C x X)/Br(X) = H^1(X,J)_tors.

The actual retraction proves that the notation Br(X) as a subgroup is justified. The resulting quotient identification does not depend on the chosen cycle: intrinsically it is the Leray edge followed by the inverse of the canonical Jacobian inclusion on torsion. This also proves naturality under base pullback.

The frozen proof obtains this identification as the n=1 specialization of H. The manuscript's separate signed-transfer proof is equivalent at the level of the canonical quotient and has the advantage of displaying a splitting in full cohomology for the constant product.

## 5. Scope matrix and adversarial checks

| Potential failure | Manuscript's actual treatment | Result |
|---|---|---|
| Replacing full H^2 by its torsion on a singular base | Full kernel bound precedes the Brauer edge; product proof retains F^1 and takes torsion only in a split sequence | Pass |
| Treating H^1(S,Z) as zero on arbitrary bases | Only torsion-freeness is used in H and I | Pass |
| Replacing actual degree d by Picard period n in the base kernel | d is retained for full-H^2 saturation; n controls the comparison errors | Pass |
| Applying regular-base Artin vanishing to singular bases | Direct Azumaya section deformation proves only torsion R^2 vanishing there | Pass |
| Losing the characteristic prime in the Abel construction | Multiplication by n, determinant weights, and normalized lifts work with p dividing n | Pass |
| Using only separate-prime finiteness | Errors are supported at the finitely many prime divisors of n | Pass |
| Omitting inseparable generic-fiber points | Frobenius–Verschiebung and separable corestriction are written explicitly | Pass |
| Assuming reducedness for alpha_p cohomology | Only affine fppf additive vanishing is used | Pass |
| Dropping “torsion” from the arbitrary-affine product identification | The statement and proof retain it | Pass |
| Claiming a canonical Prüfer decomposition or complement | Only the maximal divisible subgroup is canonical | Pass |

The frozen adversarial examples remain valid checks against the manuscript's exact formulations. The Severi–Brauer conic has Picard period one but a nonzero order-two base Brauer kernel, so the manuscript correctly bounds that kernel using an actual degree. A split nodal base can have H^1(Z) of infinite order, so its replacement by zero would be wrong. The explicit two-plane pinching along an affine elliptic curve produces infinite-order classes in H^1(X,E), so removing the torsion restriction from I would be wrong. Finally C x A^1 retains the countably infinite characteristic-primary Prüfer contribution, confirming that the statements are genuinely all-prime comparisons with only the finiteness conclusion restricted away from p.

None of these false variants occurs in H or I.

## 6. Primary-source checks performed during comparison

1. **Deligne, P. (1977).** Théorèmes de finitude en cohomologie l-adique. In Cohomologie étale, Lecture Notes in Mathematics 569, pp. 233-261. Springer. DOI: https://doi.org/10.1007/BFb0091524. The original printed Theorem 1.1 on p. 233 was read through the publisher's two-page preview:
   https://page-one.springer.com/pdf/preview/10.1007/BFb0091524.
   The IAS full-PDF link failed in the web tool, and a direct download returned HTTP 403; no successful full-PDF access is claimed. Theorem 1.1 suffices for the application after taking the auxiliary base to be a field. Corollary 1.10's finite-type-over-separably-closed-field consequence is also the immediate specialization; its text was visible in an indexed retypeset copy. The mathematical verification does not depend on treating that copy as an original scan.

2. **Moret-Bailly, L. (1985).** Métriques permises. Astérisque, 127, 29-87. Section 2's relative hypotheses and Proposition 2.7.9 / Corollary 2.7.10, printed p. 43, were read in the original scan:
   https://www.numdam.org/item/AST_1985__127__29_0.pdf.
   The explicit negative sign in Abel pullback matches the manuscript's epsilon=-lambda. The same source records determinant functoriality and scalar action in Section 1.

3. **Demazure, M., & Grothendieck, A. (Eds.). (1970).** Schémas en groupes II, SGA 3, Exposé XVII, Lemma 3.9(i). The full statement and radicial-case proof were read from the supplied source:
   /workspace/scratch/26bba572f9b0/AUDIT_WAITING_PAPERS_20261206/latex_sources/SGA3_EN/03_SGA3_EN_COMPLETE_READER.tex.
   Its factors alpha_p^r refine to the required alpha_p filtration. This is a more direct locator than Proposition 4.2.1 used in the independent reconstruction; there is no scope conflict.

4. Gabber's ample-line theorem, proper-flat perfect pushforward, the Picard construction, and the elementary Leray formalism had already been checked before freeze at the precise locators in the immutable independent source ledger. The manuscript's Brauer–Severi deformation proof was checked as an argument in its own right; the frozen CTOP theorem was not used to conceal or supply a missing regularity hypothesis in that proof.

The historical regular-base corollaries retain their stronger conclusions only where their hypotheses actually include regularity. Their proofs were not used to turn all of R^2 into zero on an arbitrary base.

## 7. Conclusion and preservation

There is no genuine mathematical gap or false scope extension in the compared H/I statements and their used proofs. The principal differences from the frozen reconstruction are valid alternate mechanisms:

- genus-one degree n^2 by pullback of the origin rather than determinant descent;
- direct unobstructed Brauer–Severi sections rather than henselian Azumaya specialization;
- Deligne's general finite-coefficient theorem rather than normalization down to smooth finiteness;
- a generic-fiber closed point rather than a finite closed curve;
- an Artinian-group argument rather than bounded-order subgroup counting;
- signed degree-one transfers for the product rather than invoking H with n=1.

No manuscript edit was made. No frozen independent record or receipt was altered. This is a new post-exposure comparison record, and its PASS is limited to Theorems H and I and the dependencies inspected for those statements. It is not a verdict on every later theorem in the manuscript.

No executable code is delivered with this mathematical comparison. The internal copying, hashing, and read-only verification commands are audit operations, not a delivered software artifact. The separate auxiliary J record remains explicitly incomplete.
