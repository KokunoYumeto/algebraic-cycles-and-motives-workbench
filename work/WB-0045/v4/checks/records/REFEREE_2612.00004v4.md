# Independent referee report: merged manuscript 2612.00004v4

## 1. Identification, independence, and recommendation

**Manuscript reviewed:** “The divisor Tate conjecture reduces to simply connected surfaces, after Yuan,” version 4, 6 December 2026.

**Reviewed source:** /workspace/scratch/26bba572f9b0/audit_work/drafts/01_2612.00004v4/AUDIT_WAITING_PAPERS_20261206_2612.00004v4.tex.

**Initial review snapshot:** SHA-256 86e60154cc5a9d3ab49e3e6883281d58ac11d8795587e48b9ce196b03f1ec190; 2,678 lines, 200,494 characters. All lines, including all 39 proof environments, the examples outside proof environments, introduction, qualifications, and bibliography, were read. References below to manuscript line numbers refer only to this snapshot.

**Final checked revision:** SHA-256 bd633fa0f2d98a94af5e6f2437d6f3cd9fc172614c0a67bb1e25fb2de875356f; 2,680 lines, 203,679 characters. The revised theorem, its full proof, affected downstream consequences, notation, and editorial responses were reread. The initial minor-revision requests below are now resolved; see §12 for the final disposition.

**Reviewer:** a separate GPT-6 Astra instance, runtime identified as GPT-6 Astra Pro. The runtime does not expose a reasoning-effort setting. “ChatGPT Pro mode” was requested in the assignment; I cannot independently inspect a UI mode toggle. This is a same-model AI referee review, not a human review or formal verification. I have not edited the manuscript.

Before reading this manuscript, I froze two statement-led records:

- The independent attack on the three Brauer/Kummer/torsor claims: records/p01_brauer_independent.md, SHA-256 c6d5bf774567c83859c7408ccb995088255691effde2a2e9edf04937918045d5.
- The independent reconstruction of the characteristic-two example: records/p01_theorem_F_independent_supplement.md, SHA-256 288e72af25ae7b1f069cb00abec1bf2622fef1fd17c7437de85fec42bc04ce4f.

The first record explicitly left the arbitrary-singular-base finite-generation step incomplete. I did not subsequently relabel that work as a completed independent proof. The present report is a different activity: a complete reading and adversarial examination of an existing manuscript. The earlier independent records remain unchanged.

**Recommendation on the reviewed snapshot: mathematically favorable, with a short revision and recheck before release.** I found no established false theorem and no unresolved mathematical gap in the new proofs after examining the singular descent argument and its principal external inputs. The general-base argument addresses the substantive gap left in my statement-led reconstruction. The characteristic-two construction agrees with my independent proof. The first and second surface arguments have different mechanisms, and I found their delicate characteristic-two and fixed-field steps internally coherent.

There are two release items, not reasons to discard the results:

1. Add the short proof-idea pointer before the first proof of Theorem A, and complete the presentation corrections already identified by the coordinating reviewer.
2. Incorporate or explicitly decide against the sharp morphism criterion proved in §7 below. The existing equal-units assertion is correct, but its injectivity assumption is unused. The stronger necessary-and-sufficient formulation follows from the paper's own results and is preferable for an audit whose remit includes removal of unnecessary hypotheses.

**Replies and disposition:** Point 1 was implemented and checked in the final revision. Point 2 was implemented as Theorem D(a)–(d), with the full proof, the unconditional equivalence (c)⇔(d), a power-map control, and the corresponding fixed-prime consequence. I reread these changes and found them correct. Both points are closed.

This report approves the mathematical arguments in the identified snapshot subject to those stated checks. It does not certify unseen later changes or claim that all proofs in every cited external work have been independently reproduced.

## 2. Scope and logical organization

The paper distinguishes three assertions that must not be conflated: unconditional rational Kummer splitting, arithmetic/geometric comparison up to finite groups, and actual finiteness. The last remains equivalent to the universal surface divisor Tate hypothesis. The final discussion does not claim that the smaller simply connected test class has been solved.

The conventions adequately protect the broad statements. “Finite type” permits nonreduced and nonseparated schemes; Brauer means torsion in étale H²(Gm); the full localized group is retained separately; abelian schemes need not carry polarizations; and prime-to-characteristic torsion is one group across all relevant primes. The section-free curve comparison is proved on smooth separated bases, while the arbitrary-base theorems use a different argument. This is a mathematically meaningful boundary, illustrated by an infinite-period genus-one torsor over a singular projective surface.

The all-primes assertions have genuine uniform arguments. They are not inferred from separate finiteness for every prime. Qin's theorem is used for the smooth geometric group; a single alteration degree and a single finite descent discrepancy supply the remaining uniform bounds. This distinction is maintained in the fixed-prime corollary.

The paper's two surface proofs keep the originally specified finite field. Constant extensions occur in the separate pencil converse and strictness example, where the statements permit them and norm descent is supplied where needed.

## 3. Surface criterion and the two reductions

### 3.1 First proof

The prime-independence lemma uses the nondegenerate surface intersection form on the Néron–Severi space, finite-group averaging on algebraic classes, and the Frobenius polynomial. It does not silently assume full semisimplicity of H². If the algebraic invariant space exhausts the fixed vectors, its orthogonal complement has no eigenvalue one, hence no generalized one-eigenspace.

The fundamental group of Yuan's model is correctly shown to be a quotient of the abelian geometric generic-fibre group. The section over the complete rational base kills the contribution from the open base. Kummer theory and the finite Néron–Severi torsion bound the prime-to-p abelian quotient; Artin–Schreier theory and H¹(O)=0 eliminate a nontrivial abelian pro-p quotient.

The geometric cover's descent to the original finite field is justified by the rational section. The pointed generic fibre is geometrically connected and becomes an abelian variety over an algebraic closure. The uniqueness of the pointed cover structure gives the required descent through the possibly imperfect function field. One should not replace this step with an unjustified assertion that arbitrary covers have rational points.

The prime-to-p isogeny preserves the Hodge bundle because an isogeny and its complementary isogeny have composite multiplication by an integer invertible on the base. Semistability is isogeny invariant by the rational inertia criterion. Applying Yuan's regular-model theorem again is essential: a finite étale cover alone need not preserve H¹(O)=0. Birational invariance of the fundamental group then retains simple connectedness.

The two-density use of Poonen is sound. A closed fibre of sufficiently large residue degree makes the fibre-smoothness density sufficiently close to one; intersecting this condition with the positive-density ambient-smoothness condition yields a permissible cut over the original field. Coherent vanishings, generic-fibre H¹ injection, and étale Lefschetz have the needed dimensional range. The final threefold calculation gives positive leading cubic terms in both K² and c₂, ratio tending to one, and unbounded geometric genus. Eventual very ampleness follows from adjunction.

The last Artin–Tate/BSD transfer has the correct direction: the tangent-space injection makes the appropriate abelian variety an isogeny factor of the generic curve's Jacobian, so BSD for that Jacobian implies BSD for the original factor. No surface-Tate assertion has entered before the actual hypothesis is applied.

### 3.2 Hilbert-square proof

The universal-family calculation is integral. On the chart with quadratic algebra in one variable, adjoining a chosen root gives the blowup chart, and recovering the second root does not divide by two. This supports the stated characteristic-two scope.

The correspondence identities use the top-dimensional cycle of the finite flat fibre product, not an equality asserted only on the distinct-point locus. Thus they control the ramified locus. The exceptional multiplicity in characteristic two is properly distinguished: the reduced boundary pulls back with multiplicity one, while the exceptional divisor maps radicially with degree two. Consequently the class defined as its pushforward is twice that boundary. The factors of two in the pairing are consistent with this convention.

Biswas–Hogadi's fundamental-group theorem applies in all characteristics. The arithmetic cover exists without a rational point: a lift of a generator of the procyclic absolute Galois group extends to a continuous procyclic section; its image is an open subgroup because the geometric kernel is finite.

The coherent-vanishing proof does not average over an involution in characteristic two. The quotient construction uses the product of the maximal abelian cover, the disjoint graph blowups, the antidiagonal subgroup, and exchange. Each generator of the relevant subgroup has fixed points on an exceptional divisor. The additive-torsor lemma makes pullback injective on H¹(O), and the antidiagonal invariants upstairs vanish. This supplies the missing wild-characteristic argument rather than assuming it.

The ample class and its pairing have the correct signs. On the product the incidence contribution is the scalar multiple of the original intersection form plus the rank-one ample correction; the exceptional square contributes the negative diagonal correction. Taking the incidence coefficient sufficiently large makes the scalar c positive. The transpose composite is an invertible rational scalar times the identity, modulo the ample divisor direction. It therefore descends divisor algebraicity from the cut to the original surface, even for ℓ=2.

The Fermat quotient examples establish the stated strictness after a permitted finite extension. Their nonidentity diagonal elements have four distinct eigenvalues, all coordinate fixed points miss the hypersurface, and the quotient is finite étale. The manuscript appropriately does not claim this example over every smallest field.

## 4. Kummer comparison and relative curves

### 4.1 Section lattices and arbitrary bases

The section argument uses a finite collection of smooth strata covering the reduced scheme, rather than restriction only to a dense open. That is necessary on reducible and singular bases. The separatedness of the abelian scheme makes equality loci closed; reducedness then detects equality on the strata. After bounded p-primary infinitesimal errors are removed, the section lattice injects into a finite product of Lang–Néron lattices. The trace's algebraic-closure points are torsion. This proves finite rank and finite Galois action on the rational section space.

Finite ℓ-torsion yields the usual finite-cotype structure of the torsion subgroup, which is enough for the rationalized completion comparison. The proof does not assert that all geometric sections form a finitely generated abelian group.

On a smooth base, the dual abelian scheme and the Poincaré line bundle place the section Kummer subspace inside the eigenvalue-a summand of H² of the total space. Multiplication-by-a separates the relevant Leray rows. Ertl–Keller–Qin's divisor-class retraction can be projected to this summand even when the initial retraction does not commute with multiplication. For a general base, restriction to the strata followed by a finite-group projection onto the global section subspace produces the desired retraction. Injectivity of restriction on all of H¹ is not needed.

The H⁰ Tate module has no Frobenius eigenvalue one, as seen by evaluation at a closed point. Hochschild–Serre consequently gives the required rational arithmetic/geometric H¹ comparison. The invariant-section norm argument and the equivariant splitting identify the rational torsor Tate modules. Finite cotype then converts the rational isomorphism to finite kernel and cokernel on ℓ-primary torsion.

The manuscript correctly avoids the false assertion that the absolute Galois group of a finite field has cohomological dimension one for arbitrary discrete lattices. Its displayed correction involving H²(Γ,M) is appropriate; in particular H²(Γ,Z)=Q/Z need not vanish.

### 4.2 Section normalization and the degree lattice

The section-normalized Leray lemma is valid for full H²(Gm), without requiring R²f_*Gm to vanish. A section makes the spectral-sequence maps to the identity spectral sequence equal to the identity on the bottom row, so all differentials into that row vanish. The resulting lift is uniquely characterized inside F¹ by vanishing pullback along the section; it preserves bounded order.

For pointed smooth proper curves over arbitrary bases, relative prime-to-p Kummer theory kills the relevant torsion in R²f_*Gm. The decomposition Pic=J⊕Z then works on torsion because H¹(S,Z) is torsion-free. The manuscript does not claim H¹(S,Z)=0 on a singular base. That false shortcut was one of my independent adversarial controls.

The regular-base section-free proof uses a Cartier divisor of constant relative degree. It does not use Keller's false claim that the closure of a generic point must be finite over a higher-dimensional base. The Abel map and the sign-normalized Jacobian autoduality give multiplication by the one degree d. The resulting kernel/cokernel bounds by powers of d retain the primes dividing d, and finite coefficients control them. This is sufficient for a uniform finite prime-to-p error.

The explicit blowup of the origin in A² supplies a genuine counterexample to Keller's closure assertion. The manuscript identifies precisely the discarded claim while retaining the correct Cartier-degree argument.

## 5. Full localized Brauer descent and the torsor lattice

This was the main outstanding issue in the independent reconstruction. The manuscript now supplies a complete mechanism whose inputs have the stated scope.

### 5.1 Smooth schemes and arithmetic units

Units modulo torsion form a finite free lattice. Their restrictions to generic components, followed by finitely many divisorial valuations on normal projective models, give a matrix of full rational rank. Arithmetic-character residues multiply these valuations by the finite constant-field degrees. Smith normal form therefore makes the unit-cup kernel finite simultaneously at all primes away from p. The sign of the residue is irrelevant to finite-kernel detection but is nevertheless correctly recorded.

For a smooth open in a smooth projective compactification, the geometric Brauer invariants are finite under the surface hypothesis, with simultaneous-prime finiteness supplied by Qin. In arithmetic Hochschild–Serre, the constant-field units, the finite-rank unit lattice, and the Picard group contribute precisely the stated finite remainder and the arithmetic unit cups. The coinvariant computation uses the continuous cohomology of a lattice correctly.

A proper generically finite alteration to a source admitting a smooth compactification permits an integral trace. Both source and target are regular and quasi-projective, so Riou's absolute-purity/Gysin hypotheses are met. On a dense finite flat locus the composite trace/pullback is multiplication by the degree; this identifies the global scalar. Compatibility with generic-point corestriction makes the trace descend to Brauer classes. Norms of units remain global units by properness and normality. The resulting exponent bound includes degree primes; no unsupported prime-to-degree restriction is inserted.

### 5.2 Perfect descent

Perfection identifies H^i_et(U_perf,Gm) with H^i_et(U,Gm)[1/p] through topological invariance and filtered coefficient colimits on qcqs schemes. Bhatt–Scholze's theorem at Witt length one gives effective v-descent for line bundles on perfect qcqs schemes. Thus Gm is a v-sheaf and H¹_v=Pic. The small-étale sheafification of Pic is zero, giving R¹ε_*Gm=0 and the degree-two étale-to-v injection. The proof does not overclaim a comparison in all higher degrees.

The Čech filtration of a v-cover controls its degree-two restriction kernel by subquotients of Pic(T₁)[1/p] and units(T₂)[1/p]. Jaffe's theorems make these finitely generated. The étale restriction kernel embeds in this v-cohomological kernel and hence is finitely generated.

The nonseparated case is explicitly accommodated. A finite affine cover, reduction, irreducible components, and proper alterations produce a v-cover with smooth quasi-projective total source. The composite need not be proper over the original scheme. All Čech terms remain finite type, so the same unit and Picard bounds apply to their singular overlaps.

For the unit equalizer, rational exactness of finite free lattices is enough. Clearing denominators and applying Smith normal form gives finite middle cohomology after tensoring with D. The proof correctly uses divisibility of the preceding image.

The final descent argument has two different finiteness steps: a finitely generated restriction kernel and a bounded image after quotienting by the pulled-back divisible cup subgroup. The bounded image lifts to bounded-order Brauer classes upstairs, which are finite by finite coefficients. Thus the full quotient downstairs is finitely generated. This proves more than torsion finiteness and does not accidentally discard a possible free lattice.

### 5.3 Torsors and converse

For the dual abelian scheme B, the map L↦L⊗([-1]*L)^−1 lands in relative Pic⁰, including on nonreduced test schemes. Lan's arbitrary-base duality identifies this with A. Its composite with A→Pic is multiplication by two. For p≠2 the kernel on H¹ is finite by finite coefficients; for p=2 it disappears after localization. Section normalization then embeds the image into the relative full localized Brauer quotient. No polarization is required.

The converse uses only relative Jacobians of pointed curve families over opens of P¹. The pencil construction, regular generic-point injectivity, and the section extending over P¹ yield the needed injection from the surface Brauer group into the relative group. Rational Kummer gives divisor Tate after a finite extension, and norm descends it. The degree of that extension need not be prime to the selected ℓ.

## 6. The explicit examples

**Characteristic two.** I reconstructed this before seeing the manuscript. The cubic is smooth. On the Y=1 chart, the Frobenius kernel has coordinate algebra F₂[u]/(u²). The manuscript's formal-inverse calculation correctly eliminates the possible u₁u₂ term in its group law, so a↦[a:1:0] is an inclusion of α₂ as a group scheme, not merely a scheme map. Frobenius acts identically on E(F₂[t])=E(F₂), so the fppf α₂ classes inject into E-torsors. Smooth-group torsors are étale locally trivial. Section normalization produces actual order-two H² classes and hence Brauer classes. The additive quotient F₂[t]/F₂[t²] and its odd-monomial basis are correctly stated.

**Infinite period over a singular surface.** The explicit fibre-product algebra realizes two projective planes glued along an elliptic cubic. Smooth henselian lifting proves the closed-cover exact sequence for the constant elliptic sheaf. The boundary injects the elliptic endomorphism lattice, giving an infinite-period torsor. The closed-immersion pushout exists as a scheme and is locally the trivial torsor in the étale topology. Degree-d relative Picard torsors have class ±dα, so every global line bundle has degree zero. This demonstrates failure of projectivity and of the regular-base positive-degree argument, while making no false assertion about the relative Brauer quotient.

**Nonzero V₃H².** The elliptic point count gives characteristic polynomial t²+2t+2. Its centralizer has dimension two. The degree-one torsor group's 3-primary part is finite; properness over the regular curve makes the full H¹ torsion. Hence the finite completion term in degree-two Kummer disappears only after rationalization. Hochschild–Serre leaves the coinvariants of V∨⊗V, correctly retaining the dual. This matches the rational endomorphism algebra. It refutes the broad degree-two vanishing written on the cited archival scan.

**Normalization obstruction.** The quartic field, seed point, Frobenius relation π⁴=[−4], valuation identity, and orbit lengths are consistent. The selected divisor is smooth and irreducible over F₂, without an incorrect claim of geometric irreducibility. The constant extension is the full normalization in the specified function field. Restriction splits via the Gm projection, but the divisor's Picard order is exactly 5^r. The induced-representation calculation gives the same 5^r order for geometric cohomology invariants. The warning that shrinking can principalize the divisor, and that a different neighborhood may succeed, is essential and present.

## 7. Sharp morphism criterion: a valid strengthening

The coordinating reviewer proposed, during this referee pass, replacing the equal-global-units consequence by the exact condition actually used. I independently checked both implications. Under T_p, for every finite-type morphism f:X→S the following are equivalent:

1. The prime-to-p Brauer cokernel is finite.
2. B_X/f*B_S is a finitely generated Z[1/p]-module.
3. f*C_S=C_X.
4. The cokernel of units(S)→units(X) is torsion.
5. The map units(S)⊗Q→units(X)⊗Q is surjective.

Here B denotes the full localized H² group, and f*C_S means its image.

For (3)⇒(1),(2), take quotients of the finite group Br(X)[p′]/C_X and the finitely generated module B_X/C_X.

For (1)⇒(3), the image of divisible C_X in the finite cokernel is zero. Hence C_X⊂f*Br(S)[p′]. The quotient C_X/f*C_S is divisible and embeds in the finite image of Br(S)[p′]/C_S, so vanishes.

For (2)⇒(3), use the same argument twice with finitely generated Z[1/p]-modules, which have no nonzero divisible subgroup. First C_X maps to zero in B_X/f*B_S. Then C_X/f*C_S embeds in the finitely generated image of B_S/C_S and is therefore zero.

For (4)⇒(3), tensor the right-exact unit sequence with D; a torsion group tensored with D is zero.

Conversely, assuming (3), the target units⊗D is the sum of the image of source units⊗D and the finite kernel of its cup map. The quotient by the image is divisible and a quotient of a finite group, so zero. Since units modulo torsion are finite free, surjectivity after tensoring with D is equivalent to rational surjectivity, and hence to (4). This proves the equivalence.

The power map on Gm, t↦t^n with n>1, tests the improvement: the map on global units has finite nonzero cokernel on its exponent lattice but satisfies the criterion. Gm→Spec Fp tests the necessity: its unit rank grows, and the prime-to-p Brauer cokernel is infinite. The latter is a deliberately false extension of the old sufficient hypothesis, not a counterexample to a theorem as stated.

For a fixed ℓ, the analogous sharp criterion follows by localizing: the ℓ-primary cup group still detects the full rational unit rank because the cup kernel is finite and units modulo torsion are finite free. If the fixed-prime consequence is restated, it should be kept consistent with the strengthened full-prime statement.

## 8. Proof-by-proof coverage ledger

All entries below were read; “satisfactory” means no unresolved objection was found in the identified proof, with external theorems used at the checked scope.

| Proof beginning at source line | Subject | Referee result |
|---|---|---|
| 292 | Surface prime independence | Satisfactory; algebraic intersection splitting suffices. |
| 330 | Finite geometric fundamental group | Satisfactory; section, Kummer, and Artin–Schreier have distinct roles. |
| 359 | Rebuilt simply connected model | Satisfactory; pointed descent and Hodge-bundle isogeny checked. |
| 405 | High-degree surface cuts | Satisfactory; density, coherent vanishings, and numerical asymptotics checked. |
| 450 | First proof of Theorem A | Satisfactory; add nearby proof-idea pointer. |
| 469 | Corollary B | Satisfactory; Ambrosi and norm descent have the stated scope. |
| 556 | Hilbert-square universal family | Satisfactory, including characteristic two. |
| 661 | Trace/blowup identities | Satisfactory; integral top-dimensional cycle reasoning checked. |
| 713 | Finite abelianized surface group | Satisfactory. |
| 727 | Arithmetic descent of universal cover | Satisfactory; no rational point needed here. |
| 770 | Additive-torsor injectivity lemma | Satisfactory; fixed points kill constant cocycles. |
| 798 | H¹(O) on universal Hilbert-square cover | Satisfactory; wild involution handled without averaging. |
| 940 | Ample class and pairing | Satisfactory; exceptional sign and coefficients checked. |
| 1010 | Two ample cuts | Satisfactory. |
| 1060 | Incidence transfer | Satisfactory; positive scalar permits rational inversion. |
| 1123 | Second proof of Theorem A | Satisfactory. |
| 1144 | Fermat strictness | Satisfactory at the expressly permitted constant extension. |
| 1182 | Finite coefficients and localized torsion | Satisfactory; corrected finiteness source verified. |
| 1201 | Section-normalized Leray | Satisfactory; no R²-vanishing premise needed. |
| 1212 | Pointed curve comparison on all bases | Satisfactory; H¹(Z) torsion-free suffices. |
| 1232 | Sections over reduced bases | Satisfactory; complete smooth stratification is used. |
| 1247 | Smooth section Kummer splitting | Satisfactory; Poincaré and eigenspace projector checked. |
| 1269 | Theorem C on all bases | Satisfactory; rational comparison and finite cotype checked. |
| 1317 | Constant/projective case | Satisfactory; Tate homomorphisms supply the invariant space. |
| 1350 | Section-free regular-base curve comparison | Satisfactory; degree/sign/uniform-error bounds checked. |
| 1572 | Unit-cup finite kernel | Satisfactory; valuation matrix detects all unit ranks. |
| 1595 | Smooth uniform Brauer finiteness modulo cups | Satisfactory; Qin and integral alteration trace checked. |
| 1651 | Perfect-descent kernel | Satisfactory; degree-two injection and Čech filtration checked. |
| 1695 | Unit equalizer modulo a finite group | Satisfactory; finite lattice calculation checked. |
| 1712 | All-base finite generation | Satisfactory; bounded image lifts to finite bounded torsion. |
| 1749 | Pencil converse | Satisfactory. |
| 1766 | Theorem D equivalences | Satisfactory; strengthen the morphism consequence as in §7. |
| 1779 | Theorem E torsor lattice | Satisfactory; doubling handles both characteristic cases. |
| 1806 | Singular-base relative Picard torsion | Satisfactory; infinite-period degree torsor is allowed. |
| 1864 | Fixed-prime equivalences | Satisfactory; keep consequence aligned with §7 if revised. |
| 1964 | Theorem F | Satisfactory; independent pre-reading reconstruction agrees. |
| 2018 | Infinite-period projective-base example | Satisfactory; scheme pushout and degree obstruction checked. |
| 2165 | Nonzero rational degree-two cohomology | Satisfactory; finite Kummer kernel not lost integrally. |
| 2305 | Quantified normalization obstruction | Satisfactory; exact orders and neighborhood qualification checked. |

## 9. External sources and source corrections

The following primary-source statements were inspected directly in this referee phase, online or in the cached source files. This is verification of the cited statements and their applicability, not a claim to have re-proved every imported theorem.

| Source | Exact locator checked | Result |
|---|---|---|
| Yuan (2021) | Lemmas 4.2, 4.4; Theorems 4.3, 4.5; §4.2, Steps 1–4 | Supplies the stated BSD factor, regular-model, fixed-field, and two-density inputs. |
| Poonen (2004) | Theorem 1.1 | Positive-density smooth hypersurface statement has the required scope. |
| Fogarty (1968) | Printed p. 517, Proposition 2.3 and Theorem 2.4, visually | Connectedness and smoothness of Hilbert schemes of points on surfaces; no characteristic-two exclusion. |
| Biswas & Hogadi (2015) | Corollary 1.3, author p. 2 | Fundamental group of Hilbⁿ is the abelianization for n>1 in all characteristics. |
| SGA 7 I | Exposé IX, Proposition 3.5, printed p. 350, visually | Printed V⊂V⊥ is reversed. The manuscript's V⊥⊂V and rational two-step inertia argument are correct. |
| Morrow (2019) | Proposition 4.1, Lemma 4.2, Theorem 4.3, author pp. 24–28 | Crystalline/ℓ-adic comparison and the surface reduction have the stated form. |
| Ambrosi (2018) | Corollary 1.2.3 | All finite fields' smooth projective surface conjectures imply the finitely generated field divisor conjecture. |
| Ertl, Keller, & Qin (2025) | Propositions 2.5–2.6; Theorem 2.7 and following corollary | Smooth nonproper divisor splitting and Brauer interpretation apply to the smooth strata/opens used. |
| Qin (2021) | Theorem 5.2 and proof, pp. 14–15 | One-prime finiteness implies whole prime-to-p geometric invariant finiteness for smooth geometrically connected varieties over finite fields. |
| Bhatt & Scholze (2017) | Definition 3.2, Theorem 4.1(ii), Proposition 4.5 | Perfect qcqs v-descent really includes the length-one line-bundle assertion used. |
| Jaffe (1994/1997) | Proposition 10.8 and Theorem 10.11, preprint pp. 42–43 | Reduced units are finitely generated; Pic of every finite-type Fp-scheme has finitely generated quotient by bounded p-primary torsion. No separation assumption is silently imposed here. |
| Riou (2014) | Proposition 2.5.13, Remark 2.5.14, Corollary 3.1.2 | Integral Gysin trace and finite-flat compatibility apply to regular quasi-projective sources and targets. |
| Deligne (1977), SGA 4½ Finitude | Theorem 1.1 and Corollary 1.10, printed pp. 233, 236 | Supplies nonproper finite-coefficient finiteness over finite fields. Finite affine covers address nonseparated bases. |
| Lan (2021 revision) | Definition 1.3.2.1, Theorem 1.3.2.3, Lemma 1.3.2.8 | Arbitrary-base Pic⁰, duality, and fibrewise condition include nonreduced test schemes without a polarization. |
| Moonen, van der Geer, & Edixhoven (2011) | Corollaries 7.23, 7.25, pp. 106–107 | Printed φ_{[-1]*L}=−φ_L is a sign error; the corrected identity is equality. Stated corollaries used remain correct. |
| Moret-Bailly (1985) | Proposition 2.7.9 and Corollary 2.7.10, p. 43 | j_s*λ=−id is exactly the printed convention; ε=−λ gives the manuscript's positive degree identity. |
| Colliot-Thélène & Skorobogatov (2019 draft) | §1.4.1, Proposition 1.4.5 and following residue formulas, pp. 36–37 | Character cup unit has residue −v(u)χ in that convention. |
| Keller (2016) | Lemma 2.17 and its proof, printed p. 7 | The false closure-finite assertion really appears; the manuscript's blowup control refutes it. |
| Stacks Project | Tags 0B7M, 0CYY, 0H74, 0E0L | Closed pushouts, smoothness of the glued morphism, henselian lifting, and universal equality of functions have exactly the used hypotheses. |
| Gillibert & Gillibert (2019) | Corollary 1.2 and Proposition 1.4, pp. 20–22 | Abstract finite-level Kummer splitting and failure of general Galois-equivariant splitting are accurately distinguished. |
| Welters (1995) | Propositions 4.6 and 4.10, pp. 323–324 | Curve, prime/polarization, and divisibility restrictions justify the manuscript's scope comparison. |
| Huybrechts & Mattei (2025) | Theorems 1.1–1.2, publisher introduction | Fixed-abelian-variety splitting of function-field classes over algebraically closed constants differs from this arithmetic finiteness problem. |
| Gupta & Krishna (2026) | Publisher introduction, Theorems 1.3–1.4 | Direct singular-surface predecessors are accurately credited. Full published proof was not available in this access. |
| Grothendieck, cote 12 | PDF scans 075, 078, 079, 082, visually | The boxed torsor question, rational degree-two example, relative Brauer question, and broad higher vanishing are present as described; PDF/folio offset is correct. |
| OpenAI (2026) | Fixed-commit introduction, theorem and consequence paragraphs, cached primary HTML | The reported CM-Hodge and finite-field abelian Tate scope is actually stated. Its proof was not used or certified. |
| Milne (2026) | Theorem 3.1, printed p. 7 | The report states the full finite-field abelian Tate conclusion and distinguishes arbitrary surfaces. No proof dependence is introduced. |

The independent record separately documents the Lang–Néron, alteration, finite-cotype, and classical Artin–Tate references consulted before manuscript exposure. Standard SGA purity, fundamental-group, and Lefschetz imports were checked against their precise uses and the coordinating source record; I do not claim a fresh full reading of all SGA volumes.

Jaffe's bibliography entry is a correct version-specific preprint citation, but it would be preferable also to record the eventual publication: Transactions of the American Mathematical Society, 349(2), 481–527 (1997), https://doi.org/10.1090/S0002-9947-97-01616-4. This is a bibliographic improvement, not a mathematical defect.

## 10. Literature search and novelty assessment

Searches were run on 6 December 2026. Primary sources were preferred; failed version-suffixed arXiv PDF URLs were retried without the version suffix and the internal version checked. Key queries included:

- “Jaffe” “10.11” “Picard”; “Coherent functors, with application to torsion” PDF.
- “On geometric Brauer groups and Tate–Shafarevich groups” “5.2”.
- “Tate conjecture” “simply connected” “surfaces”.
- “Brauer” “finite type” “units” “finite fields” Tate.
- “Kummer” “split” “abelian schemes” “finite fields”.
- “Duality theorem over finite fields and applications to Brauer groups” “Theorem 1.4”.
- “Splitting unramified Brauer classes by abelian torsors” “Theorem 1.1”.

The surface query returned the author's earlier public versions and an index entry for them. These were encountered only after the independent phase had been frozen and the merged proof read. They were not counted as external corroboration or prior independent literature. The search did not identify an external publication already proving the full stated simply connected criterion or the exact all-dimensional unit-cup/full-module package. Search non-discovery is not a proof of novelty.

The manuscript's novelty language is appropriately limited. Yuan, Fogarty, Biswas–Hogadi, Poonen, Ertl–Keller–Qin, Qin, Jaffe, and Bhatt–Scholze are credited for the ingredients actually used. The recent singular-surface predecessor of Gupta–Krishna is expressly discussed. The finite-level Kummer predecessor is separated from rational Frobenius-equivariant splitting. The characteristic-two example is explicit evidence for a boundary, and the normalization example quantifies an obstruction anticipated by Kahn rather than claiming to resolve his neighborhood problem.

A referee can reasonably describe the new content as the fixed-field simple-connectedness refinement with two proofs; the all-base section splitting/comparison; the full localized all-dimensional descent modulo arithmetic unit cups; and the resulting torsor lattice and sharpened morphism criterion. Absolute priority should remain unclaimed.

## 11. Editorial and release checks

The exposition has a clear dependency overview and substantial proof ideas before the long arguments. A scan of all 39 proof environments found the first Theorem A transfer proof as the only proof exceeding approximately 170 words without a nearby proof-idea paragraph; the coordinating review already proposes a pointer. The shorter corollaries and formal lemmas do not need duplicated outlines.

The proposed table-of-contents page break, correction of “Colliot-Th'elène” to the proper accented name, and replacement of the quintic geometric-genus illustration by h⁰(P³,O(1))=4 are appropriate. I found no further necessary outline addition.

Keep the limitations already present: no proof of the remaining Tate conjecture; no automatic characteristic-primary extension; no full integral identification in the H² example; no claim that the normalization example defeats every neighborhood; no replacement of independent failed reconstruction by a success claim; no human or formal verification claim.

**Initial release gate, now closed for the final checked revision:** revise the indicated presentation points, incorporate the sharp units criterion if adopted, and inspect the affected proofs/corollaries. Those mathematical and source-text checks are complete as recorded in §12. Approval should not be extended to additional changes that have not been read.

## 12. Revision response and final disposition

The coordinating reviewer supplied a revised source after the initial report was drafted. The initially announced intermediate hash was d509a0b938cb9c3d9eb85e8fe8be78a3ab1380ef923c2104c5c4ba6b7172732e; the file actually visible during this final recheck was bd633fa0f2d98a94af5e6f2437d6f3cd9fc172614c0a67bb1e25fb2de875356f. I notified the coordinator of the difference and based this response on the latter, confirmed stable at the end of the reread.

| Point | Revision read | Referee response |
|---|---|---|
| Unused unit-isomorphism hypothesis | Theorem D(a)–(d) now gives the exact equivalence with torsion cokernel on units, or rational surjectivity | Correct; both necessity arguments and the sufficient quotient argument are complete. Closed. |
| Unconditional relation between cup equality and unit rank | The full proof uses the finite kernel of c_X and divisibility, then finite free unit lattices | Correct without T_p; the proof makes this independence explicit. Closed. |
| Hypothesis-removal control | Power map t↦t^n on Gm, n>1 | Correct: multiplication by n on a free unit lattice is rationally onto and surjective on the corresponding divisible cup group. Closed. |
| Downstream Theorem E | Relative full H² on the dual abelian scheme is still controlled because its units equal the base units | Correct; the stronger Theorem D contains the previous sufficient case. No new premise is needed. Closed. |
| Singular relative Picard corollary | Kernel remains a quotient of the localized H¹(J), while H¹(Z) is torsion-free | Unchanged and valid. Closed. |
| Fixed-prime corollary | Units consequence now assumes torsion cokernel; its proof takes the primary part of Theorem D | Valid. The shortened universal-prime comparison uses the already proved surface prime-independence lemma correctly. Closed. |
| First transfer-proof outline | A proof-idea paragraph now precedes the first Theorem A proof | Accurate and sufficient. Closed. |
| Geometric notation | The geometric abelian scheme notation and the dual Jacobian notation are explicit/consistent | The checked statements retain the correct dual and Tate twist. Closed. |
| Abstract scope | Prime different from the characteristic is explicit; rational unit surjectivity is stated under the universal condition | Matches the theorems. Closed. |
| TOC, structure, names, illustration | Separate TOC page; parts distinguish results/context from complete proofs; corrected Colliot-Thélène; quintic p_g from O(1) | Source changes are appropriate. Visual/typesetting confirmation remains with the coordinating reviewer. |
| Disclosure of checks | Closing note keeps same-model AI provenance, unavailable effort setting, no human check, and finite-computation limits | Accurate as a methodological qualification; no stronger verification status is inferred. |

**Final mathematical disposition:** favorable. There is no outstanding mathematical objection or unaddressed referee condition from this review for source SHA-256 bd633fa0f2d98a94af5e6f2437d6f3cd9fc172614c0a67bb1e25fb2de875356f. The original independent reconstruction's singular-descent gap was filled by reading and checking the manuscript's proof, not by retrospectively claiming an independent derivation. The final units criterion was additionally checked independently after being proposed by the coordinating reviewer. Remaining production checks are compilation, cross-reference integrity, and visual inspection of the final rendered document, which are outside this source-review approval and are being handled by the coordinator.

## Selected primary-source URLs

- Bhatt, B., & Scholze, P. (2017). Projectivity of the Witt vector affine Grassmannian. https://people.mpim-bonn.mpg.de/scholze/Witt.pdf
- Ertl, V., Keller, T., & Qin, Y. (2025). Comparison of different Tate conjectures (arXiv:2012.01337v4). https://arxiv.org/abs/2012.01337v4
- Jaffe, D. B. (1994). Coherent functors, with application to torsion in the Picard group (arXiv:alg-geom/9410009). https://arxiv.org/abs/alg-geom/9410009
- Qin, Y. (2021). On geometric Brauer groups and Tate–Shafarevich groups (arXiv:2012.01681v2). https://arxiv.org/abs/2012.01681v2
- Riou, J. (2014). Classes de Chern, morphismes de Gysin, pureté absolue. Astérisque, 363–364, 301–349. https://www.numdam.org/item/AST_2014__363-364__301_0.pdf
- Moret-Bailly, L. (1985). Métriques permises. Astérisque, 127, 29–87. https://www.numdam.org/item/AST_1985__127__29_0.pdf
- Yuan, X. (2021). Positivity of Hodge bundles of abelian varieties over some function fields. Compositio Mathematica, 157, 1964–2000. https://doi.org/10.1112/S0010437X21007430
- Gupta, R., & Krishna, A. (2026). Duality theorem over finite fields and applications to Brauer groups. Journal of Algebra, 693, 450–509. https://doi.org/10.1016/j.jalgebra.2025.12.025
- Gillibert, J., & Gillibert, P. (2019). On the splitting of the Kummer exact sequence. Publications mathématiques de Besançon, 2, 19–27. https://doi.org/10.5802/pmb.34
- Grothendieck, A. (n.d.). Unpublished notes, cote 12. Montpellier Grothendieck archive. https://grothendieck.umontpellier.fr/12.pdf

## 13. Final wording and hash addendum — 6 December 2026

The final source snapshot has SHA-256 `4922f1742aba761362420451bce212b17c5a8de0c1d5da7e2912ded08b7f8ec4`. Its one occurrence of “relative Brauer cokernel is finite” replaces “relative quotient is finite”. Replacing precisely that occurrence back, in memory without modifying the source, reproduces the previously approved SHA-256 `bd633fa0f2d98a94af5e6f2437d6f3cd9fc172614c0a67bb1e25fb2de875356f` exactly. Thus this is a verified one-phrase change, rather than a presumed identity based on a coordinator's description.

The change is correct: Theorem D gives finiteness of the prime-to-characteristic Brauer cokernel and finite generation, rather than necessarily finiteness, of the full localized cohomological quotient. The proof-idea wording now names the finite object precisely. The favorable mathematical disposition in §12 extends to this exact final source hash, with no new mathematical objection.

**Scope of this approval:** while this addendum was being prepared, the coordinating reviewer received a newer, 3 December merged manuscript containing additional computations and directed that it become the starting basis. The approval above remains an approval of the specified 55-page source snapshot. It is not approval of the newly received manuscript or a declaration that paper 01 is ready for deposit. Paper 01 remains open for the new-input comparison and review.

## 14. Deposit-document consistency audit — 6 December 2026

The following three files were read in full, without editing them or the manuscript. They are under `audit_work/WAITING/papers/01_2612.00004v4/`.

| File | SHA-256 of inspected snapshot | Result |
|---|---|---|
| `REVIEW.md` | `428f37dd33c82b8f93716f924d854918f02c79c0ca284a2d4878835636853f93` | The ordered statement/equation ledgers, source corrections, strengthening of Theorem D, predecessor credit, and distinction between partial independent reconstruction and subsequent proof checking are consistent with this referee review. Its opening “Current gate” and closing build paragraph still describe final source review and PDF inspection as pending; update these to the actual new-input gate rather than silently treating the older snapshot as deposit-ready. |
| `CHANGES.md` | `796434d20e7a8fdb435469ce0ea521c11a8004d736bf24aeba96ff9562a1a908` | Covers the material mathematical, citation, structural, and presentation changes observed in the reviewed snapshot. Both promised original-to-merged patch files exist. The final one-phrase clarification is covered in §13 above. The new manuscript will require a new comparison against its actual starting basis. |
| `DEPOSIT.md` | `447fc04114b1d96c72fffaeaf69143b95f72eefae9c99b01d9286eec10f2f176` | Title, abstract, version note, subjects, classification list, keywords, blank author instruction, CC0 license, workbench URLs, AI provenance, and limits of checking are supplied. Its mathematical summary agrees with the approved snapshot. It must not be used unchanged to describe additions from the newly received manuscript. |

**Abstract count correction.** The deposit abstract contains **189 words** by whitespace separation. The TeX source yields 188 raw whitespace tokens only because `Opus~5.5` contains a TeX nonbreaking space. Replacing `~` with an ordinary space makes the abstracts identical after whitespace normalization and gives 189 words in both. Consequently the references to a “188-word abstract” in `REVIEW.md` and `CHANGES.md` should say 189, or omit the count. No abstract-content change is needed for this correction. The discrepancy was sent promptly to the coordinator.

**Other directly verified metadata.** The TeX has the stated title, an empty `\author{}` field, date 6 December 2026, both recorded repository URLs, CC0 1.0, unavailable reasoning-effort disclosure, and no-human-check qualification. It contains 53 distinct bibliography keys; all 53 are cited, no cited key is missing, and no duplicate label was found. There are 39 proof environments and 32 proof-idea headings. The classifications and keywords are appropriate to the contents; this consistency audit does not claim a new external classification-catalog check.

**Production-record incompleteness.** At the time of this audit no file named `BUILD.md` existed anywhere under `audit_work`, although `REVIEW.md` points to it. The coordinating reviewer should supply the actual final build record or replace that reference with its real location. This is a documentation gap, not evidence that compilation failed. The complete final rendered-page checks remain outside this source referee's direct observation. The newly supplied manuscript will in any event require its own final build and page-inspection record.

No later paper was opened or reviewed during these checks. No manuscript, deposit sheet, change log, or review ledger was edited by this referee.
