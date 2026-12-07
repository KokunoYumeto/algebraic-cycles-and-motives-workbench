# Targeted referee check of the independently frozen fourfold seed

**Reviewer:** GPT-6 Astra Pro, `/root/recover_archive`. **Effort:** inherited from the coordinating session; the exact effort setting is not exposed by the runtime. **Date:** 7 December 2026 (UTC).

## Reviewed record and decision

I read the complete new §6 and the rational-eightfold argument in §7 of `INDEPENDENT_REPROOF.md`, **50,770 bytes**, SHA-256 **`257fd11f30527546681058be90d287a622dd8ef3f2bd86c611015285b78196e9`**. The report was frozen before manuscript exposure at the time recorded in `record/INDEPENDENT_FREEZE.json`; my access occurred after that freeze. I independently recalculated the content hash before this check. This is a targeted referee review of a visible proof, not another statement-only re-proof. The independent report and manuscript remain untouched. No hints or messages have been sent to the second protected worker.

**PASS.** The proof establishes the normalized codimension-three elliptic family on a smooth projective fourfold, with zero entire integral singular cohomology class and nontorsion image in P³. The generic-point quotient-survival lemma is valid for the full relation subgroup N, including varying auxiliary parameter varieties. The torsion-tensor construction is correct; its three primary inputs have the required scope. The independent §7 also supplies its claimed rational eightfold in codimension five.

Together with the separately checked rationalization lemma, candidate SHA-256 `dd237a7832567692ab296d21e8f8ca33e81c11ca5b83f2ffd5605fd910a5d655`, the validated fourfold seed yields a **rational sixfold in codimension four**. Thus the improved construction supplies arbitrary smooth projective targets for i≥3, d≥i+1 and rational targets for i≥4, d≥i+2. These are construction ranges, not optimality claims. Integration must credit the known Totaro–Schoen product construction and keep quotient survival as the separate argument; see §8 below.

## 1. The lemma's actual conclusion and why it suffices

For a correspondence Z on E×X, the map

\[
w:E(\mathbf C)=\mathrm{CH}_0(E)^0\longrightarrow\mathrm{CH}^i(X),
\qquad e\longmapsto Z_e-Z_0
\]

is an actual homomorphism, since degree-zero zero-cycles on an elliptic curve are identified with its points. The lemma assumes a single relation n w(e)∈N at a point e generic over a countable algebraically closed common field of definition. It proves that w is zero on every primary torsion subgroup of E.

The contrapositive is exactly what is needed: one nonzero torsion value in the ordinary Chow group forces the generic value to have infinite order after quotienting by N. There is no assertion that the torsion value itself survives in P, and no assertion that all torsion in N vanishes. The proof does not identify P with an algebraic group and does not infer a rationally nonzero quotient merely from an abstract torsion-valued homomorphism.

The field being countable ensures that generic complex points exist. It can contain the finite defining data of X, E and Z. The relation witnesses may require additional transcendence, but they are included in a subsequent finitely generated field and are not assumed to be defined over the initial field.

## 2. Spreading the entire finite relation

Membership in N is a finite sum of correspondence images from smooth projective parameters. Each zero-cycle has finite support, and an equality of Chow classes has a finite rational-equivalence witness. Hence the varieties, correspondences, support points, Albanese maps and zero-sum equations, together with the rational functions and subvarieties witnessing the equality, all descend to a finitely generated field K over k₀. Because e is generic, K contains k₀(E).

A smooth integral model B of K can be chosen in characteristic zero and shrunk. The fixed complex varieties X and E descend over k₀; f:B→E is dominant. The varying parameter varieties become smooth projective families with geometrically connected fibres, and the support points become sections. The abelian varieties and pointed maps spread as abelian schemes and morphisms after shrinking. The relation at the generic point extends to an equality of the relevant classes on B×X after a further shrink by continuity and localization of Chow groups. Consequently refined fibre pullback gives the required identity at all points of the later curve open. This spreads the equality, not merely its cycle representatives.

### The specialized Albanese issue

The original maps are Albanese maps at the specified geometric generic point. For every prime ℓ, their maps on the integral lisse R¹ Zℓ-sheaves are isomorphisms there and hence throughout connected B. On each geometric fibre this says that the induced homomorphism from its actual Albanese to the chosen abelian-scheme fibre is an isogeny with no ℓ-primary kernel points. This holds for all ℓ. In characteristic zero a finite group scheme is étale, so its points detect it; a finite kernel with no primary points is trivial.

Thus the section sum is zero in the actual fibre Albanese, not only after an isogeny or after tensoring with Q. No intersection of infinitely many newly chosen opens is required: smooth proper models and their morphisms have already been fixed, and the lisse-sheaf isomorphism argument applies on that same base for every ℓ. This removes a possible finite-kernel specialization gap.

## 3. Curve multisection, compactification and the boundary

The generic fibre B over k₀(E) is nonempty and of finite type. A closed point on it has residue field finite over k₀(E). The normalization of its closure in B, after removing finitely many points, gives a smooth curve C⁰ mapping to B and still nonconstantly to E. Its smooth projective completion C admits an extension f_C:C→E, a finite nonconstant morphism. This construction needs neither a rational section of B→E nor a degree prime to any chosen ℓ.

Each pulled-back parameter family is smooth and projective over C⁰, so its total space is smooth and quasiprojective. Take a projective closure over C and apply characteristic-zero resolution preserving the original smooth open. The resulting S_j is smooth projective and contains that entire total space as an open subset. Włodarczyk's embedded-resolution statement, already independently checked in the rationalization report, gives precisely the preservation of the smooth open required here. There is no claim of smooth fibres over the missing points.

The support sections C⁰→S_j extend to C because the source is a smooth complete curve and the target is proper. Localization extends the correspondence class from the open total space to S_j×X. Its fibres along the original sections are unchanged; their equality follows from the functoriality of refined pullback.

For t∈C⁰, the weighted section sum lies in the Albanese kernel of the smooth fibre and thus in the Albanese kernel of S_j by proper functoriality. The sum of the maps from C to Alb(S_j) is a morphism which is zero on C⁰. It is therefore zero everywhere. The degree condition Σm_{jν}=0 makes this independent of choices of origins for the fibre and total-space Albanese maps.

Consequently

\[
V_{j,*}:\mathrm{CH}_0(C)^0\longrightarrow\mathrm{CH}_0(S_j)^0
\]

has image in the full Albanese kernel. For τ in J(C)[ℓ^∞], its image is also ℓ-primary torsion. Roitman's torsion injectivity for a smooth projective complex variety therefore gives V_{j,*}τ=0 in the Chow group itself.

The identity of homomorphisms

\[
n\,w\circ f_{C,*}
=\sum_j\overline W_{j,*}\circ V_{j,*}
\]

is valid on all of CH₀(C)⁰. Every degree-zero divisor class on C has a representative supported in C⁰, by Riemann–Roch/moving divisors away from a finite set. Evaluate the spread identity on that representative. The constant Z₀ term cancels, and all points lie where the correspondence extensions agree with the original classes. Thus boundary terms do not require a smoothness assertion at the missing fibres and cannot alter the homomorphism identity.

## 4. Torsion lifting on the curve Jacobian

Let δ=deg f_C. On Jacobians,

\[
f_{C,*}f_C^*=[\delta].
\]

For a∈E[ℓ^∞], choose b∈E[ℓ^∞] with δb=a; multiplication by every nonzero integer is surjective on this divisible primary group. Then f_C^*b∈J(C)[ℓ^∞] maps to a. Thus f_{C,*} is surjective on the full primary torsion subgroup even if ℓ divides δ. Surjectivity on a fixed E[ℓ^r] without allowing a larger exponent is neither assumed nor needed.

Roitman and the homomorphism identity now imply n w(a)=0 for all a∈E[ℓ^∞]. A second use of divisibility eliminates n: for a=nb with b in the same primary torsion subgroup, w(a)=n w(b)=0. This last step uses that w is a genuine Chow-group homomorphism. It would fail for a general set-valued family without the elliptic/Jacobian group structure.

This completes the proof of the quotient-survival lemma. Its characteristic-zero resolution and all-primes specialization arguments are explicit. No unjustified positive-characteristic extension is made.

## 5. Infinite mod-ℓ Chow classes produce the correct tensor

Let G=CH²(A/k), for the principally polarized abelian threefold over the countable algebraically closed field in Totaro's construction. Its integral cycle class takes values in H⁴(A_C,Z). This group is free of finite rank, as the integral cohomology of a complex abelian variety is an exterior algebra on a free lattice. The image L is therefore a finite-rank free abelian group. Hence

\[
0\longrightarrow K\longrightarrow G\longrightarrow L\longrightarrow0
\]

splits as an abstract sequence of abelian groups. Totaro's infinitude of G/ℓG then implies infinitude of K/ℓK. Merkurjev–Suslin's finiteness of G[ℓ] implies finiteness of K[ℓ]. By definition, every element of K is exactly integrally homologically trivial after the fixed embedding into C.

For T=K[ℓ^∞], the direct-limit construction gives

\[
\ker\bigl(K/\ell K\xrightarrow{\theta}
K\otimes\mathbf Q_\ell/\mathbf Z_\ell\bigr)
=(\ell K+T)/\ell K.
\]

Indeed θ(z)=0 exactly if ℓ^{r−1}z∈ℓ^rK for some r; equivalently z differs from an ℓ-multiple by an element killed by a power of ℓ. Conversely such a difference vanishes at a later stage of the direct system. The transition maps are multiplication by ℓ, so this is not a confusion of a finite quotient with the eventual tensor product.

The group T/ℓT is finite. Given a finite independent set of its classes, choose representatives in a finite ℓ-subgroup T₀ of T. Their independence persists in T₀/ℓT₀, whose dimension equals that of T₀[ℓ]. The latter is bounded by the finite dimension of K[ℓ]. Every independent set has that same finite bound, proving finiteness. Thus θ has finite kernel and infinite domain, so it has a nonzero value.

Choose z∈K with θ(z)≠0. The direct-summand inclusion K→G remains split after tensoring. Therefore z⊗(1/ℓ) is nonzero in G⊗Qℓ/Zℓ, while cl(z)=0 integrally. This also shows that z is neither a torsion class nor an infinitely ℓ-divisible class; both would give zero tensor. A bare assertion that G/ℓG is infinite would not, without the finite-torsion argument, suffice for this conclusion.

## 6. Primary theorem match and the fourfold family

### Totaro

I directly opened the published Annals PDF. Theorem 3.1, printed pp.371–372, gives infinitude of CH²/ℓ for the very general principally polarized abelian threefold. Section 1, printed p.365, explicitly formulates the underlying statement over the algebraic closure of the function field of the level moduli space over Q(ζ_N), and the proof starts with that formulation. This is a countable algebraically closed field embeddable in C. The primary argument therefore supplies precisely the k and G used above, rather than only an unspecified uncountable field of definition.

Totaro's Corollary 0.2, printed p.364, already records the ensuing higher-codimension Chow torsion after taking a product with a very general elliptic curve and credits Schoen. This is a direct prior construction to cite.

### Merkurjev–Suslin

I opened the primary MathNet page, followed its current English PDF link, and read Corollary 18.1, printed p.338, physical PDF32, together with the surrounding §18 context. For a smooth projective variety over an algebraically closed field, the subgroup killed by an invertible integer is finite. This applies to G[ℓ] over the countable k; it does not require the base field itself to equal C. The proof imports that theorem, not an unverified finiteness assertion about all of CH² or its full primary torsion subgroup.

### Schoen and the two fields

Schoen's Theorem 0.2 was re-read in the available primary full PDF, printed p.177/PDF1; the reduction in Proposition 2.1, printed pp.181–182, was also inspected. The hypotheses are a smooth proper variety over algebraically closed k and a genus-one curve over an algebraically closed extension whose j-invariant is transcendental over k. A/k and E/C satisfy these exact conditions. The theorem supplies injectivity of the exterior product with the torsion subgroup of CH(E).

The original k must be distinguished from the later k₀. Schoen is applied over k, with j(E) transcendental. Only afterwards is a countable algebraically closed k₀ chosen that also contains the defining coefficients of E and the family, for the generic-point lemma. Enlarging the field for that lemma does not reapply Schoen or erase the nonzero class already established in CH(E×A_C). The text keeps this order correctly.

Choose a direct summand Qℓ/Zℓ in E[ℓ^∞] and let a correspond to 1/ℓ. The nonzero tensor just constructed maps to the nonzero order-ℓ class ([a]−[0])×z in CH³(E×A_C). This is an ordinary Chow nonvanishing statement at this stage.

Set Y=E×A_C, of dimension four, and use

\[
Z^{(0)}=(\Delta_E-E_{\rm param}\times\{0\})\times z
\in\mathrm{CH}^3(E_{\rm param}\times Y).
\]

The first factor has codimension one and z has codimension two. The fibre at the origin is zero as an integral Chow class. The entire integral cohomology class of the correspondence is zero because cl(z)=0, so its rational singular cylinder and transpose certainly vanish. Applying the proved quotient-survival lemma to the nonzero torsion value gives an infinite-order class in P³(Y) at every parameter point generic over the chosen k₀. Thus u⊗Q≠0. No appeal to a converse of Theorem B occurs.

## 7. The independent rational-eightfold proof

The generic-projection input in §7.1 is accurately stated in the cited primary research report by Peskine, joint work with Gruson, printed p.1593/physical PDF21: projection of a smooth n-fold from P²ⁿ⁺¹ to P²ⁿ has only finitely many singularities, each with two transverse branches. I directly opened and read that passage. It states the classical result; I do not claim that the report contains a full proof of that input. The separate incidence count in the frozen proof is a consistency check, not a substitute for the ordinary-double-point theorem.

For n=4, blowing up the finite double-image set in P⁸ separates the two branches. Their exceptional P³ tangent spaces in P⁷ are disjoint because the four-dimensional tangent spaces were complementary. The strict transform is the point blow-up of the smooth source Y and is a smooth closed codimension-four center in a rational eightfold. Pullback to this point blow-up is split injective on P because a_*a*=1, so it preserves the nontorsion image. Normalization and zero entire cohomology class are also preserved.

For the further codimension-four blow-up, the claimed maps are

\[
\Phi(\beta)=j_*(\eta q^*\beta),\qquad
R(\gamma)=-q_*(\eta j^*\gamma).
\]

The exceptional fibre dimension is three. Consequently

\[
R\Phi(\beta)=q_*(\eta^3q^*\beta)=\beta.
\]

The exponents and minus sign are correct. These integral correspondences preserve N and act relatively on the family. The resulting rational eightfold family has codimension 3+1+1=5, with a split-injective quotient image and zero entire cohomology class. Its projective-space propagation gives exactly i≥5 and d−i≥3, as claimed in the independent packet proof.

This proves its original D target, while the separately accepted general rationalization lemma yields the stronger rational sixfold after the fourfold seed check above. The latter route does not need the generic-projection input. Both arguments should be retained in their respective proof records; the manuscript can use the more efficient construction.

## 8. Required credit, focus and integration scope

The mathematical checks reveal no blocker or needed weakening. The following distinctions should remain explicit in the integrated article:

1. **Totaro and Schoen supply the prior Chow construction.** Cite Totaro's Theorem 3.1 and Corollary 0.2, with Schoen's exterior-product theorem. The abelian-threefold times elliptic-curve construction is not newly discovered here.
2. **The relation-quotient step is separately proved.** Its finite spread, curve multisection and Roitman argument establish survival modulo every allowed N-relation. Neither Totaro's Chow theorem nor ordinary product nonvanishing states this conclusion by itself.
3. **The rationalization uses the full one-cycle defect.** It does not assert birational invariance of the entire P group or assume that X itself embeds as a smooth hypersurface in projective space.
4. **The historical Friedlander–Walker route remains valid.** The original full referee acceptance is not revoked. The improved argument changes the useful range and emphasis and therefore needs a fresh literal integration check, title/abstract credit, proof overview and dimensional statements.
5. **No optimality claim follows.** The fourfold and rational sixfold are the starting dimensions of the validated constructions. Smaller ranges have not been excluded by this check.

No additional numerical test was needed for the decisive geometry or group argument. The new dimension inequalities and exceptional identities were checked mathematically. Existing code outputs remain historical checks of their declared inputs; this report does not pretend that new numerical cases were run.

## Primary-source identities and access record

Totaro, B. (2016). Complex varieties with infinite Chow groups modulo 2. *Annals of Mathematics, 183*(1), 363–375. https://doi.org/10.4007/annals.2016.183.1.7. Primary PDF: https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n1-p07-p.pdf. Local source `/tmp/audit_geometry_inputs/sources/Totaro_infinite_Chow_2016.pdf`, SHA-256 `935c2781799c9b9243ff69ca528061990abf6ffd1f2e55ae61682c94c86b9341`. Personally inspected §1, Theorem 3.1/opening proof and Corollary 0.2. Web refs `turn402659025view0`, `turn790632884view0`.

Merkurjev, A. S., & Suslin, A. A. (1983). K-cohomology of Severi–Brauer varieties and the norm residue homomorphism. *Mathematics of the USSR-Izvestiya, 21*(2), 307–340. https://doi.org/10.1070/IM1983v021n02ABEH001793. Corollary 18.1 and §18.4, printed pp.338–339. The primary landing page is https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=1657&wshow=paper. Its current English link, successfully opened through the web reader, redirects to https://www.mathnet.ru/links/200c3da5ab8bec1f54d746fe993ce400/im1657_eng.pdf. Refs `turn790632884view2`, `turn893981334view0`. This report does not claim that my own shell saved those PDF bytes; the separate citation worker is handling persistence of that primary source.

Schoen, C. (2000). On certain exterior product maps of Chow groups. *Mathematical Research Letters, 7*(2–3), 177–194. https://doi.org/10.4310/MRL.2000.v7.n2.a4. Theorem 0.2 and Proposition 2.1. Local full PDF `/tmp/audit_geometry_inputs/sources/Schoen_exterior_2000.pdf`, SHA-256 `bb6aba1d21fd89d901a4e1ed93d6fc56702ae82d85d4489a9fc8fad60791fc07`. The full local source was available despite a fresh web-PDF open failing; no failed retrieval is represented as a successful download.

Peskine, C. (joint work with Gruson, L.). (2010). The k-secant lemma. In *Classical Algebraic Geometry*, Oberwolfach Report 27/2010, beginning p.1593. https://doi.org/10.4171/OWR/2010/27. Primary PDF https://publications.mfo.de/bitstream/handle/mfo/3185/OWR_2010_27.pdf?isAllowed=y&sequence=1; inspected p.1593/PDF21. Refs `turn636053562view0`, `turn568132971view0`.

Włodarczyk's precise embedded-resolution source and the projective weak-factorization source are recorded, with hashes and exact locators, in `RATIONALIZATION_ONE_CYCLES_TARGETED_CHECK.md`. The earlier Roitman primary reading is in the frozen full referee and the independent report's Bloch source audit. These inputs are imported theorems with their exact hypotheses, not claimed independent re-proofs.

Fresh queries for this targeted source check were “Totaro complex varieties infinite Chow groups modulo 2 Theorem 3.1 algebraic closure function field” and “Merkurjev Suslin 1983 Corollary 18.1 n torsion CH2 finite algebraically closed pdf mathnet”; the exact Peskine source was opened directly from the frozen report. Primary texts, rather than secondary search summaries, support all accepted applications above.
