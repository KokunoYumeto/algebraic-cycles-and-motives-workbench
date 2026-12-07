# Root verification of the fresh H/I reconstruction

Checker: GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime).

The fresh reader logically froze its complete 34,798-character reconstruction at 2026-12-06 22:39:58 UTC, before any manuscript-proof comparison. Because the execution environment was offline, it transmitted the unchanged text to the root checker in three messages covering characters 0–11999, 12000–23999 and 24000–34797. The root read all three messages in full on 2026-12-06, completing the substantive check at approximately 22:48 UTC. The actual saved-file hash and any later comparison are separate evidence and must not be retroactively claimed by this record.

## Verdict and scope

PASS: the independent reconstruction proves H and I in their stated all-prime scope over finite-type bases, including singular, nonreduced and nonseparated bases where allowed. It retains torsion restrictions at the necessary points. It does not replace full multiplicative H2 by its torsion subgroup, and it does not claim that all abelian torsor cohomology is torsion.

This is verification of the reader's complete independent proof, not another statement-only reconstruction by the root. The root had already seen the manuscript and other audit material. The reader's own isolation boundary remains separately documented.

## Relative Leray and local Brauer gate

The degree sequence 0→J→P→Z→0 is valid étale locally because a smooth proper curve has an étale-local section and that section is a relative degree-one Cartier divisor. The resulting line bundle is relatively ample; this justifies invoking the projective relative Picard construction locally and descending it. Nilpotents and nonseparatedness do not invalidate this local argument.

The proof correctly uses F1H2, the kernel of the Leray edge to H0(R2f_*Gm), throughout. The exact segment from P(S) through H2(S,Gm), F1H2(Y,Gm), and H1(S,P) is the relevant low-degree Leray segment. No later differential enters or leaves bidegree (1,1). In particular the full base-pullback kernel is the image of the obstruction homomorphism P(S)→H2(S,Gm).

The critical all-prime local assertion is that a torsion Brauer class on Y becomes zero after an étale covering of the base. The fresh proof first passes to an affine étale neighborhood admitting a section; the induced ample bundle permits Gabber's theorem to represent the torsion class by an Azumaya algebra. It then uses vanishing of the Brauer group of the smooth proper geometric curve fiber. The splitting bundle and its algebra isomorphism descend from the separably closed residue field to a finite separable extension. A pointed finite-type étale neighborhood realizes that residue extension. Applying the Azumaya specialization theorem to the ordinary henselization of its local ring, and then descending the resulting splitting data to a further étale neighborhood, proves the desired assertion.

The root independently opened Colliot-Thélène–Ojanguren–Parimala's primary preprint, Theorem 1.8(a), printed pp. 6–7, at https://www.math.uni-bielefeld.de/lag/man/044.pdf. Its stated base is the henselization of an algebra of finite type over a field or excellent DVR; the proper scheme has special fiber of dimension at most one. Part (a) is an isomorphism on Azumaya Brauer groups and has no regularity requirement. The reader's intermediate finite étale neighborhood and ordinary henselization are therefore essential and correct. Direct application to an arbitrary strict henselization was neither needed nor asserted. The separate regularity-dependent clauses in that source were not imported.

## Determinant weight, finite period, and saturation

For a degree-r Picard class x, the representing Gm-gerbe carries the determinant of cohomology of its tautological line bundle. The scalar weight is its Euler characteristic r+1−g, so (r+1−g)δ(x)=0 in full H2. Adding an actual line bundle of degree d leaves δ(x) unchanged and changes the Euler characteristic by d. Subtraction gives dδ(x)=0. Thus the full base-pullback kernel is killed by the degree of an actual line bundle.

This distinction is used correctly. The Picard period n need not kill the base-pullback kernel: the conic example at the end of the record demonstrates this. For genus other than one the canonical bundle or its inverse supplies an actual positive degree. In genus one the degree-one Abel map identifies the curve torsor with P1; a degree-n Picard class x exists when its period is n, and determinant weight gives nδ(x)=0. Hence nx is an actual degree-n² line bundle. This is sufficient for the required saturation argument; no optimal index bound is claimed.

If a torsion class β on Y with zero Leray edge is f*α, and mβ=0, then mα lies in the full base-pullback kernel, so dmα=0. Thus α itself is torsion. This validates the injective homomorphism from Br(Y)/f*Br(S) into torsion H1(S,P). It is precisely the step that would fail if full Leray were used without a bound on the full base kernel.

## The canonical maps and all error exponents

On connected S, the constant-sheaf sequence for multiplication by m on Z gives torsion-freeness of H1(S,Z); the proof does not assert its vanishing. A torsion element of H1(S,P) therefore lifts to H1(S,J), and multiplying the lift by its order puts it in the finite cyclic subgroup generated by [P1]. A further multiplication by n makes the lift torsion. The exact sequence with kernel <[P1]> of order n follows.

For an abelian scheme with its zero section, naturality of the Leray spectral sequence forces every differential into the bottom row to vanish. Consequently the F1H2 extension by base H2 splits uniquely after imposing zero restriction along the zero section. This normalized lift is an additive homomorphism and therefore preserves torsion, without requiring full base H2 to be torsion.

The inverse of degree-one Abel pullback defines the relevant Jacobian autoduality map. It is independent of the chosen local point because translations act trivially on Pic0. Its sign is fixed by the identity i*η=1 rather than by an ambiguous convention for a theta polarization. For a degree-n Picard class x, the map y↦n[y]−x pulls back η to n times the inclusion J→P. Functoriality of the normalized Leray construction therefore gives eΦ=nu.

Because e is injective, this identity makes Φ independent of x and characterizes it uniquely. It yields coker(e) killed by n, ker(Φ) killed by n², and coker(Φ) killed by n. The primary components away from n are consequently canonically isomorphic. The reader also correctly distinguishes compatibility using a fixed integer n from a new normalization after base change lowers the minimal period.

## Finiteness of the combined prime-to-characteristic errors

For ℓ≠p, Kummer bounds G[ℓ^r] by H1(S,J[ℓ^r]). The fresh proof uses smooth separated prime-to-characteristic finiteness only in its actual scope, then extends it to arbitrary finite-type S. On a normal component, a finite étale torsor trivial on a dense smooth separated open has a generic section, whose finite birational component extends to a section by normality. This gives injection into the finite group on that open. Finite normalization and the exact sheaf sequence F→ν*ν*F→D, with D constructible finite, then prove finiteness on S. Finite pushforward is exact here because the geometric fibers are finite zero-dimensional schemes. Nilpotent reduction does not change finite étale coefficient cohomology.

The finite-subgroup counting argument for M/ℓ^rM is also valid: representatives of any finite set of cosets lie in a finite subgroup F, and the number of such cosets is bounded by |F/ℓ^rF|=|F[ℓ^r]|≤|M[ℓ^r]|. Thus a bounded quotient is finite whenever the relevant bounded torsion is finite. Applying this to the kernel and cokernel exponents, only finitely many primes dividing n can contribute. The conclusion concerns their combined prime-to-p part, not just one fixed prime.

## Constant abelian torsors on arbitrary positive-dimensional affines

The affine-line input is explicitly a permitted lemma. Noether normalization of a positive-dimensional integral component supplies a closed integral curve finite dominant over A1. Lifting its coordinate to the whole affine ring gives a global morphism X→A1. This works even when X is reducible or nonreduced.

Restriction from H1(A1,A) to its function field is injective by proper extension of generic sections over every DVR of the regular curve. For a finite field extension of degree m, the restriction kernel is killed by m: ordinary restriction/corestriction handles the separable part; a point over a purely inseparable extension of exponent e becomes rational after e-fold relative Frobenius, and composing with Verschiebung kills the class by p^e. That exponent divides the inseparable degree. Thus pullback from A1 to X has bounded kernel.

A quotient of the countably infinite-rank divisible p-group by a bounded subgroup remains divisible of infinite p-rank. The proof explicitly obtains an infinite bounded-order quotient to exclude finite corank. Countability follows from finite-presentation étale descent data over a finite field. These bounds identify the maximal divisible p-primary subgroup with a countable direct sum of Prüfer groups. The subgroup is canonical; a direct-sum presentation and complement are not.

When A has p-rank zero, A[p] is local-local because the dual abelian variety has the same p-rank. Over the perfect finite field its radicial unipotent composition factors are αp. On every affine characteristic-p scheme, fppf cohomology of αp vanishes in degrees at least two by the Frobenius sequence of Ga and quasi-coherent acyclicity. Induction gives H2(X,A[p])=0. Kummer makes p multiplication surjective on H1(X,A), and any p-division of a p-primary torsion class remains p-primary. This proves divisibility of the entire primary group in the asserted p-rank-zero case.

For a fixed curve C over the finite field, Lang's theorem makes P1(k) nonempty and Br(k)=0 lifts that class to an actual degree-one line bundle. No rational point or effective degree-one divisor is claimed. The relative comparison with n=d=1 gives the canonical product Brauer identification with torsion H1(X,J). Connected components assemble without affecting the argument.

## Adversarial checks

The quaternion Severi–Brauer conic over the two-dimensional torus has Picard period one but a nonzero order-two base Brauer class that becomes zero upstairs. This checks why the full base-kernel bound must use an actual line-bundle degree.

The split nodal curve has nonzero H1(Z) by its normalization branch-difference sequence. This checks torsion-freeness rather than vanishing and the need to distinguish full H2 from Br.

The affine pinching example R×_(R/(F))R, for F=y²−x³−1 over F5, is correctly represented by z(z−F)=0. The étale sheaf sequence for maps to E is locally surjective by smooth local lifting through an étale coordinate chart. Maps from either affine plane to E are constant; maps from E minus its origin extend to E and are translations plus endomorphisms. The resulting quotient injects End(E), including an infinite-order identity, into H1(X,E). This independently refutes omission of the torsion restriction from the product formula.

The affine-line positive check retains the whole wild primary group and is consistent with the permitted lemma.

## Disposition

No mathematical correction to the frozen H/I proof is required by this root check. The only remaining administrative steps are the exact filesystem write/hash of that record and the postfreeze comparison with the current manuscript. These must be documented when they actually occur. The offline failure is not a claim that the workspace was deleted.
