# Independent statement-only reconstruction: integral comparisons and places

**Investigator:** fresh GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; numerical reasoning effort not exposed. This is a same-model mathematical reconstruction, not human verification and not proof-assistant certification.

**Date:** 30 November 2026. **Initial permitted input:** `records/places_candidate_handoff/STATEMENT_ONLY.md`, SHA256 `9fd0b22a17d8c1819c914a17796977805d0a9131f75456711236bd6fa33189aa`, and its manifest. No candidate proof, source draft, prior check, or other agent's mathematical report was read before this report was frozen. Public mathematical sources were independently located; exposure and source records accompany this report.

## 1. Result and scope

I reconstruct A, B and C as stated, and reconstruct D in its full all-dimensional form. No mathematical weakening is required by this reconstruction. The proofs depend materially on the exact richness of the stated diagrams: actual lattices of every geometric isogeny quotient, Artin algebras and their module actions, polarizations and CM endomorphisms, and, for D, all smooth projective Brauer–Severi bundles and their divisor classes.

| Claim | Independent result | Main mechanism |
|---|---|---|
| A | Reconstructed, including equivalence with finite-subdiagram solvability and the final field criterion | CM image calculation; finite sets of polarized CM lattice maps; compactness; place counting |
| B | Reconstructed, including both exact images, the two-element kernel, and the canonical CM lift | Isogeny quotients force a common adelic scalar; positivity determines CM types; a transfer argument over varying CM fields removes the fixed-field obstruction |
| C | Reconstructed | Integral Jacobian quotient, Belyi, countability, and an infinite non-CM elliptic image of `Gcm` |
| D | Reconstructed without a dimension bound | Kummer classes, Gabber's Azumaya theorem, Brauer–Severi pullback, and primitive integral degree-two pullback |

These are proofs from the packet, using the external classical theorems identified below. They do not assert that the non-CM subgroup is trivial, that it avoids a specified clopen cylinder, or that the full pure-motivic Artin image is `{1,c}`.

I use `H_1` for homology and `H^2` for degree-two cohomology. If the packet's `H2` in D is meant as homology, the same conclusion follows by integral universal-coefficient duality on free quotients; see §9.7.

## 2. Preliminary bookkeeping and field facts

Write `F = Fcm`, `N = Gamma_Qcm`, and `G = Gcm = Gamma_F`. A finite compositum or normal closure of CM fields is CM. One way to see this is to write every CM field as `F0(sqrt(-a))`, where `F0` is totally real and `a` is totally positive. Adjoining all real square roots of the positive conjugates of the finitely many such `a` places the compositum inside `R(i)` for a finite totally real field `R`. Complex conjugation is central on its normal closure, and its fixed field is totally real. Consequently complex conjugation is central on `Gal(Qcm/Q)`.

Every totally real number field `R` lies in `Qcm`, because `R(i)` is CM. Every cyclotomic field is either rational or CM, so all roots of unity lie in `Qcm`. In particular

\[
\chi(\sigma)=1\quad(\sigma\in G),
\]

where `chi` is the cyclotomic character. The fields `Qcm` and `F` are normal over `Q` because conjugation by an element of `Gamma_Q` permutes their defining fields.

The extension `F/Qcm` is abelian: for each CM `K`, the extension `K^ab Qcm/Qcm` has Galois group a subgroup of the abelian group `Gal(K^ab/K)`, and a compositum of abelian extensions is abelian. Thus

\[
\overline{[N,N]}\subset G.                 \tag{2.1}
\]

Equality is also true, by descent of a finite abelian extension of `Qcm` to a sufficiently large finite CM subfield, but only inclusion (2.1) is needed below.

Artin algebras are important here. Their primitive integral idempotents recover geometric components, and compatibility with the labelled algebra and module maps forces a comparison to transport the component indexed by an embedding `a` to the one indexed by `sigma a`. Thus, after choosing the usual algebraic closure inside `C`, a comparison with Artin action `sigma` gives maps

\[
t_A:\Lambda_A\longrightarrow\Lambda_{\sigma A}
\]

for every geometric abelian variety, compatible with all geometric homomorphisms and quotient maps. The choices of finite models merely express these component maps within the original diagrams. No extension of scalars is being substituted for an actual integer lattice.

## 3. The isogeny-quotient scalar lemma

### 3.1 Statement

For any comparison on the CM diagram, or on the abelian diagram, with Artin action `sigma`, there is one common unit

\[
u\in\widehat{\mathbf Z}^{\times}
\]

such that for every positive-dimensional abelian generator in that diagram,

\[
\widehat t_A=u\,\rho_A(\sigma).            \tag{3.1}
\]

The scalar is common to all primes, all varieties, all finite models and all products in the sense that it is a single element of the product ring `Zhat`; at this stage it need not be a diagonal rational integer.

### 3.2 Proof using all quotient lattices

Fix `A`, an integer `n>=1`, and a subgroup `H` of `A[n](Qbar)`. It is defined over a finite extension, so the quotient `q:A -> A/H` and its actual lattice occur in the diagram. In a common rational homology space, this quotient lattice is the overlattice

\[
\Lambda_H=\{x\in n^{-1}\Lambda_A:x\bmod\Lambda_A\in H\}.
\]

The labelled equation for `q` implies that the rational extension of `t_A` transports `Lambda_H` to the corresponding overlattice for `sigma H`. Canonical torsion transport has the same property. Hence

\[
s_A=\rho_A(\sigma)^{-1}\widehat t_A
\]

stabilizes every subgroup of `Lambda_A/n Lambda_A`.

Here is the elementary module calculation, valid for composite `n` as well as primes. An invertible matrix on `(Z/n)^r` preserving every subgroup preserves each coordinate cyclic subgroup, hence is diagonal. Preserving the cyclic subgroup generated by `e_i+e_j` forces its two diagonal entries to be equal. Therefore the matrix is `u_n I` for a unit `u_n` of `Z/n`. The scalars are compatible as `n` varies, so `s_A=u_A I` for `u_A in Zhat^x`.

Apply the same argument to `A x B`, which is again in the relevant diagram. Compatibility with the two projections identifies its scalar with both `u_A` and `u_B`. This proves (3.1).

The actual quotient lattice is essential. An isogeny considered only as an invertible rational map would impose none of these subgroup-stabilizer conditions.

### 3.3 Identity Artin fiber

If `sigma=1`, then `widehat t_A=u I`. In an integral basis, `t_A` is an integer matrix; its diagonal entries show that `u` is the diagonal image of an integer. Invertibility gives `u=1` or `u=-1`. The same sign occurs for every `A`.

A polarization, via its graph and the Poincare divisor, supplies the labelled alternating pairing with values in the Tate lattice. Thus the Tate component in this fiber is `u^2=1`. Cohomology of an abelian variety is the exterior algebra on `H^1`; Artin component maps, cup products, tensor products, duality, and the specified projectors determine every other component. Consequently the identity Artin fiber consists exactly of identity and the weight sign `w`.

Conversely `w` is a comparison: all algebraic correspondences have the appropriate even degree/Tate adjustment, and multiplication by `(-1)^m` in weight `m` commutes with every labelled map. This proves the asserted kernel independently of the calculation of the image.

## 4. CM positivity forces the action on `Qcm`

Let the Tate component of a comparison be `epsilon in {1,-1}`. Choose a CM algebra `E` of dimension `2 dim A`, acting with rank-one rational homology, and choose an `E`-compatible polarization. Such choices are available for a CM abelian variety; the standard analytic construction uses an imaginary element of `E` with the prescribed signs at a CM type. Only finitely many rational endomorphisms and a polarization are needed to impose this structure.

Put `B=sigma A`. The labelled endomorphisms make `t_A` linear for the same abstract `E` action on source and target. Let `J_A,J_B` denote their complex structures, and let `psi_A,psi_B` be their Riemann alternating forms. Compatibility with the polarization gives

\[
\psi_B(t_Ax,t_Ay)=\epsilon\psi_A(x,y).      \tag{4.1}
\]

On each real factor `E tensor R = product C`, the two complex structures are either equal or opposite. If on a factor `J_B t_A=delta t_A J_A`, with `delta=+1` or `-1`, then

\[
\psi_B(t_Ax,J_Bt_Ax)
 =\delta\epsilon\psi_A(x,J_Ax).
\]

Both sides are positive for nonzero `x` in that factor, so `delta=epsilon` on every factor. Therefore `t_A` is Hodge-compatible if `epsilon=1` and anti-Hodge-compatible if `epsilon=-1`. This is a consequence, not an extra hypothesis.

For every finite Galois CM field `E` and every CM type `Phi` on it there is a CM abelian variety of that type over `Qbar`. Its conjugate has type `sigma Phi`. The previous paragraph says

\[
\sigma\Phi=\Phi\quad(\epsilon=1),\qquad
\sigma\Phi=c\Phi\quad(\epsilon=-1).
\]

The action on the set of all CM types is faithful. Indeed a CM type chooses one embedding from each conjugate pair; any nonidentity permutation of the embeddings respecting the pairs changes one such choice. Equivalently, differences between types differing at just one pair separate the embeddings. Hence `sigma|E` is identity or `c`, with the same choice for every `E`. Thus

\[
\sigma|_{Qcm}=1\quad\hbox{or}\quad c.       \tag{4.2}
\]

Complex conjugation itself supplies an integral comparison by its antiholomorphic homeomorphisms. Composing with it in the second case normalizes to `epsilon=1` and `sigma in N`.

In this normalized case the maps `t_A` on CM abelian varieties are induced by algebraic isomorphisms. They are integral maps of complex tori commuting with complex structures, hence holomorphic group isomorphisms; projectivity makes them algebraic. Homomorphisms between abelian varieties over `Qbar` do not acquire new elements after extension to `C`, so the isomorphisms are over `Qbar`.

## 5. The critical CM fixed-field argument

This section proves the necessity `sigma in G`, not just `sigma in N`. Merely citing the main theorem of CM at one fixed field would be insufficient: CM moduli do not in general generate the full maximal abelian extension of that fixed CM field. The following varying-field transfer argument removes precisely that difficulty.

### 5.1 A finite Serre torus calculation

Fix a finite Galois CM field `E`, put `F0=E^+`, and write `T_E=Res_(E/Q) G_m`. Define the torus `S_E` by its character lattice

\[
X^*(S_E)=\left\{(a_\tau)_{\tau:E\hookrightarrow\overline{\mathbf Q}}:
a_\tau+a_{c\tau}=w(a)\text{ independent of }\tau\right\}
 \subset X^*(T_E).
\]

Let `pi:T_E -> S_E` be the resulting quotient, and let `j:G_m -> S_E` have pairing `w(a)` with a character `a`. With this sign convention `j(z)` acts by the scalar `z` in every CM `H_1` representation (so it is the inverse of the usual homological weight cocharacter). The following exact sequence follows directly on character lattices:

\[
1\longrightarrow T_{F0}
\xrightarrow{a\mapsto(a,N_{F0/\mathbf Q}(a)^{-1})}
T_E\times\mathbf G_m
\xrightarrow{(e,r)\mapsto\pi(e)j(r)}S_E\longrightarrow1.       \tag{5.1}
\]

In particular `pi(a)=j(N_(F0/Q)(a))` for `a in T_F0`. The map in (5.1) is surjective on rational points because `H^1(Q,Res_(F0/Q) G_m)=0` by Hilbert 90.

For all CM types, the reflex-norm representations

\[
R_\Phi:S_E\longrightarrow T_E
\]

are jointly a closed immersion into their product. To verify the required integral, rather than merely rational, faithfulness: their characters include all CM-type indicators. If `Phi_0` is one choice, switching one pair gives the differences `e_tau-e_ctau`; these generate the weight-zero lattice. The indicator of `Phi_0` has weight one. Thus these indicators generate all of `X^*(S_E)`. This establishes the asserted closed immersion. Using inverse types instead is just the harmless reciprocal convention in the reflex norm.

### 5.2 Reciprocity gives a transfer image

Suppose now `sigma in N` is the Artin action of a normalized CM comparison. Choose a finite idele `s` of `E` with

\[
\operatorname{art}_E(s)=\sigma|_{E^{ab}}.
\]

For each CM type choose the rank-one-`E` abelian variety `A_Phi`. The classical main theorem of complex multiplication over the reflex field, together with norm functoriality when passing to `E`, gives an `E`-linear rational isogeny `alpha_Phi` such that

\[
\rho_{A_\Phi}(\sigma)=
 \widehat\alpha_\Phi R_\Phi(\pi(s)).          \tag{5.2}
\]

The precise external input is Milne, *Complex Multiplication*, version 0.10, Theorem 9.10; no assertion about arbitrary Hodge classes is used here.

The scalar lemma and rationality of `t_A` imply

\[
\alpha_\Phi^{-1}t_{A_\Phi}
 =uR_\Phi(\pi(s))\in E^\times.
\]

Joint closed-immersion faithfulness therefore implies

\[
q=j(u)\pi(s)\in S_E(\mathbf Q).
\]

Indeed an adelic point of a closed affine subgroup whose coordinates in a faithful rational representation are rational is a rational point of that subgroup. By rational-point surjectivity in (5.1), write `q=pi(e)j(r)`, where `e in E^x` and `r in Q^x`. It follows that `pi(s/e)=j(r/u)`. Quotienting by `j(G_m)`, whose inverse image in `T_E` is `T_F0`, shows that

\[
s/e=a\in\mathbf A_{f,F0}^{\times}.
\]

Principal ideles disappear under reciprocity; inclusion of ideles corresponds to transfer. Hence

\[
\sigma|_{E^{ab}}in
\operatorname{im}\bigl(\operatorname{Ver}_{E/F0}:
\Gamma_{F0}^{ab}\longrightarrow\Gamma_E^{ab}\bigr).           \tag{5.3}
\]

This conclusion holds for every finite Galois CM `E`. Notice that no unjustified claim `u=+/-1` was needed to get (5.3).

### 5.3 Real enlargement kills the transfer obstruction

Let `K` be any finite CM field and `L/K` any finite abelian extension. Put `K0=K^+`. Consider the continuous finite-quotient homomorphism

\[
\psi:\Gamma_{K0}\longrightarrow\Gamma_{K0}^{ab}
\xrightarrow{\operatorname{Ver}_{K/K0}}\Gamma_K^{ab}
\longrightarrow\operatorname{Gal}(L/K).
\]

Every complex conjugation `d` in `Gamma_K0` lies outside its index-two subgroup `Gamma_K`, since `K/K0` is totally imaginary. The transfer of such an order-two element is `d^2=1`. Thus `psi` kills every complex conjugation. Its kernel defines a finite Galois extension `R/K0` that is totally real: every embedding at every real place has trivial conjugation action.

Choose a finite Galois CM field `E` containing `K R`; take a normal closure of a CM compositum. Then its real part `F0` contains `R`, and `E=K F0`. In the square of absolute Galois groups, transfer and inclusion commute:

\[
\operatorname{res}_{E/K}\operatorname{Ver}_{E/F0}
 =\operatorname{Ver}_{K/K0}\operatorname{res}_{F0/K0}.          \tag{5.4}
\]

This can be checked using the same two coset representatives in both index-two transfer formulas; it is the cartesian base-change formula for transfer. Because `Gamma_F0` fixes `R`, the right side of (5.4) maps trivially to `Gal(L/K)`. Since `EL/E` is abelian, its action is visible in `Gamma_E^ab`. Apply (5.3): `sigma` fixes `L`.

The fields `L/K` were arbitrary. Therefore `sigma` fixes every `K^ab`, so `sigma in G`. Undoing the normalization proves

\[
I_{CM}\subset G\sqcup cG.                  \tag{5.5}
\]

This proof explicitly attacks the potential Hilbert-twelfth-problem gap. The fixed-field conclusion uses all CM fields and the finite real enlargement `R`, rather than a false maximality claim at one CM field.

## 6. CM sufficiency, abelian sufficiency, and exact fibers

### 6.1 Canonical CM comparison over `G`

Let `sigma in G` and let `A` have CM type `(E,Phi)` with reflex field `E*`. This reflex field is CM (or contained in a CM field in the semisimple formulation), and `sigma` fixes `E*^ab`. In the main theorem of CM, take the idele `s=1`. It produces a unique CM-linear rational isogeny

\[
\alpha_A:A\longrightarrow\sigma A
\]

whose action on every Tate module is `rho_A(sigma)`. Since that action is an isomorphism of completed integer lattices, the rational homology map preserves the actual lattices in both directions: a rational vector belongs to a lattice exactly when it belongs to that lattice at every prime. Thus `alpha_A` is an actual algebraic isomorphism, not merely a quasi-isogeny.

Uniqueness follows from its action on torsion, or from injectivity of homomorphisms on rational homology. These maps commute with every labelled correspondence and tensor operation: their completions are canonical etale transport, for which the equations hold, and equality of rational Betti maps can be checked after completion. They transport all algebraic cycle classes, the unit, cup products, duality and Tate objects. The Tate map is one because `chi(sigma)=1`.

The same argument handles either specified projector lattice. An ambient rational isomorphism preserving the ambient integer lattice and the projector carries `p(V) intersect Lambda` to its target and carries `p(Lambda)` to its target. Denominator-labelled rational maps are respected because their integral multiples are.

Thus the canonical family is a comparison. Together with complex conjugation and (5.5),

\[
I_{CM}=G\sqcup cG.
\]

The union is disjoint, since `i in F` and `c(i)=-i`.

### 6.2 Exact abelian image

Any abelian comparison restricts to a CM comparison. After composing with complex conjugation if necessary, its Artin action lies in `G`. Its completed action on every `H_1` is `u rho_A(sigma)` by §3. Choose one positive-dimensional CM variety. On it `rho_A(sigma)` already comes from the canonical integral isomorphism of §6.1. Comparing with that isomorphism shows that the common scalar `u` is an integer unit, hence `+1` or `-1`.

Therefore an abelian comparison over `sigma in G` forces

\[
\rho_A(\sigma)(\Lambda_A)=\Lambda_{\sigma A}
\quad\text{for every abelian }A,
\]

which is precisely `sigma in Sigma_F`.

Conversely let `sigma in Sigma_F`. Restrict `rho_A(sigma)` to the actual lattices, for every `A`, and extend by exterior powers, tensors, duals, Artin components and the specified projectors. All algebraic correspondence equations hold after etale comparison and therefore hold integrally on the torsion-free Betti lattices. This constructs an abelian comparison. Complex conjugation again gives the second coset, proving

\[
I_{ab}=\Sigma_F\sqcup c\Sigma_F.
\]

The identity-fiber computation §3.3 applies to both categories. Every nonempty fiber is a torsor under that kernel, so it has exactly two elements. The CM comparison with completed action precisely `rho`, rather than `-rho`, is the canonical one of §6.1. This proves every part of B.

## 7. Places and finite detection: claim A

### 7.1 Passage to embeddings

Choose representative embeddings `v,w:k -> Qbar subset C`. A tensor comparison on finite etale `k`-algebras is an isomorphism between their geometric-point fiber functors. Compatibility of the permutations of primitive idempotents gives an automorphism `sigma` of `Qbar` with `sigma v=w`. Conversely such a `sigma` specifies the Artin part.

The inclusion of all finite extensions of `k`, together with Artin-module labels, lets one apply the geometric argument of §§3–6 to these fibers. Every geometric variety, its endomorphisms, a correspondence, a quotient, and any finitely many further labels descend simultaneously to a finite extension. Thus existence of a CM comparison between the chosen representatives is equivalent to existence of

\[
\sigma\in G\sqcup cG\quad\text{with}\quad\sigma v=w.          \tag{7.1}
\]

Changing either representative by complex conjugation does not change existence, because conjugation itself is an integral comparison.

Since `F/Q` is normal, two embeddings of `k` lie in the same `G` orbit exactly when their restrictions to `k intersect F` agree. A group-theoretic verification is useful: if `H=Gamma_k`, the orbits on `Gamma_Q/H` are the cosets modulo `G H`; the fixed field of the subgroup `G H` is `k intersect F`, and `G H` is closed because `G` is normal and `H` is open. Allowing left multiplication by `c` replaces equality of embeddings by equality of archimedean places. This proves equivalence of (1) and (3).

### 7.2 Why finite solvability gives a global comparison

The implication (1) to (2) is immediate. For the reverse implication, unrestricted integer-matrix choices are not compact, so an unqualified inverse-limit argument would be invalid. CM positivity repairs this.

For each CM `H_1` generator, fix a finite core of labelled data consisting of a full CM algebra action and a compatible polarization, including the needed Artin algebra/component labels and denominator multiples. A map satisfying this core has, by §4, either Hodge or anti-Hodge behavior according to the common Tate sign. The positive definite forms

\[
Q_A(x,y)=\psi_A(x,J_Ay)
\]

are then preserved exactly: the sign in the polarization and the sign in the complex structure cancel. For each possible target geometric component, there are only finitely many integer lattice isometries for these positive definite forms. This finiteness follows by bounding the images of a fixed lattice basis in compact ellipsoids. There are finitely many component permutations at each finite field object and only two Tate signs.

Take the product of these finite candidate sets over all generating objects, Artin algebras and the Tate object. Every labelled equation is a closed cylinder condition involving finitely many coordinates. Any finite collection of such conditions, together with the corresponding finite cores, belongs to one finite labelled subdiagram. Hypothesis (2) makes that collection solvable. The finite-intersection property in the compact product therefore supplies one simultaneous family. Tensor operations, exterior powers and the labelled projectors determine the remaining components. It is the comparison required in (1).

This establishes the full three-way equivalence in A.

### 7.3 One finite diagram separating every place

If `k subset F`, distinct archimedean places have distinct restrictions to `k intersect F=k`. The equivalence just proved gives a finite separating witness for each distinct pair. There are finitely many pairs; the union of their labelled diagrams is one finite diagram separating every pair.

Conversely, a separating diagram implies that restriction of archimedean places from `k` to `k0=k intersect F` is injective. Put `d=[k:k0]`. A complex place of `k0` has `d` complex places above it. At a real place, the numbers `r,s` of real and complex places above it satisfy `r+2s=d`. If `d>=3`, there are at least two places above every real place; if `d=2`, injectivity can hold only when `k0` is totally real and every place above it is complex. In the latter case `k/k0` is a totally imaginary quadratic extension of a totally real field, so `k` itself is CM and lies in `F`, contradicting `d=2`. Thus `d=1`. This proves the final assertion of A, including the possible quadratic archimedean exception rather than silently ignoring it.

## 8. Curves, the Belyi tower, and size: claim C

### 8.1 An integral Jacobian quotient is available

For a positive-dimensional abelian variety `A/Qbar`, choose a smooth complete-intersection curve `C` in `A` (for an elliptic curve, take `C=A`). Choose a base point and obtain `f:J(C) -> A` from the inclusion. The usual ample-curve argument makes `f` surjective. More is needed here than rational surjectivity: the map

\[
f_*:H_1(J(C)(\mathbf C),\mathbf Z)\twoheadrightarrow
H_1(A(\mathbf C),\mathbf Z)                 \tag{8.1}
\]

is surjective on actual lattices.

Here is a direct verification of the extra integral assertion. A smooth complete-intersection curve obtained by successive ample hyperplane sections has connected inverse image under every connected finite etale isogeny `A' -> A`: pull back the smooth flag and repeatedly use connectedness of an ample divisor on a smooth projective variety of dimension at least two. These are the ingredients in Milne, *Abelian Varieties*, III, Lemmas 10.2–10.3 and the proof of Theorem 10.1.

Let `M=f_* Lambda_J`, a finite-index sublattice of `Lambda_A`. If its index exceeds one, there is an algebraic finite etale isogeny `A' -> A` with image lattice `M`. Explicitly choose `n Lambda_A subset M`, form the quotient of `A` by the subgroup `M/n Lambda_A` of `A[n]`, and use the isogeny induced by `[n]`. The map `J(C) -> A` lifts to `A'`, as is seen on complex-torus lattices; the lift is algebraic. Consequently the pullback cover over `C` has a section. A finite etale cover of degree greater than one with a section is disconnected. This contradicts the preceding connectedness. Hence `M=Lambda_A`, proving (8.1).

This avoids the invalid replacement of an integral quotient by an arbitrary rational isogeny decomposition.

### 8.2 Equivalence with the curve condition

The canonical Abel–Jacobi map identifies `H_1(C,Z)` with `H_1(J(C),Z)`; its effect on homology is independent of the base point, since translations act trivially. This identification is compatible with the corresponding etale realization and Galois transport.

If `sigma in Sigma_F`, it preserves all the Jacobian lattices, giving the curve condition. Conversely suppose the curve condition holds for every `C`. Apply it to a curve chosen in §8.1. Canonical transport commutes with `f_*`, and both `f_*` and `(sigma f)_*` are surjective on integer lattices. Therefore

\[
\rho_A(\sigma)(\Lambda_A)
 =\rho_A(\sigma)f_*\Lambda_{J(C)}
 =(\sigma f)_*\rho_{J(C)}(\sigma)\Lambda_{J(C)}
 =(\sigma f)_*\Lambda_{J(\sigma C)}
 =\Lambda_{\sigma A}.
\]

This is membership in `Sigma_F`.

Belyi's theorem (original paper, Theorem 4, §4, printed p.255) says that every smooth projective connected curve over `Qbar` admits a finite map to `P^1`, branched only over `0,1,infinity`. Removing the inverse images of those points produces a connected finite etale cover of the indicated punctured line. Thus the stated tower includes every needed curve as a compactification, up to isomorphism. No assertion of faithfulness of anabelian outer actions is needed.

### 8.3 Subgroup and Borel assertions

Functoriality gives

\[
\rho_A(\sigma\tau)
 =\rho_{\tau A}(\sigma)\rho_A(\tau).
\]

Because the defining property is required for every abelian variety, it is stable under products of automorphisms and inverses. Hence `Sigma_F` is a subgroup. Complex conjugation transports actual lattices and normalizes `G`, so it normalizes `Sigma_F` as well.

There are only countably many varieties and morphisms over `Qbar`, up to the finite presentations needed here. For a fixed `A` defined over a number field, divide `G` into the finitely many clopen pieces on which its conjugate model `sigma A` is constant. On each piece, in fixed integral bases, `sigma -> rho_A(sigma)` is continuous into `GL_r(Zhat)`. The condition of carrying the actual integer lattice onto the target one is membership in the countable subset `GL_r(Z)` of `GL_r(Zhat)`. This is a countable union of closed point fibers. Intersecting over the countable collection of `A` gives a Borel set (indeed a set of the form a countable intersection of countable unions of closed sets, after the finite partitions).

### 8.4 An infinite image of `G` on one non-CM elliptic curve

Take a non-CM elliptic curve `E0/Q`. For example `y^2=x^3-x+1` has `j=-6912/23`, which is not an algebraic integer, whereas a CM `j` is an algebraic integer. By Serre's open image theorem, for an odd prime `ell` the image

\[
H=\rho_{E0,\ell}(\Gamma_{\mathbf Q})\subset GL_2(\mathbf Z_\ell)
\]

is open. Choose an integral basis with `rho(c)=diag(1,-1)`, possible because `2` is a unit and the two eigenspaces of the order-two matrix are direct summands. For some `a>=1`, `H` contains `1+ell^a M_2(Z_ell)`.

Put `M= rho_(E0,ell)(N)`. Since `c` is central on `Qcm`, all commutators `[c,gamma]` lie in `N`. For the elementary unipotents `U_+(x)` and `U_-(x)`, conjugation by `diag(1,-1)` changes `x` to `-x`. Therefore `M` contains

\[
U_+(\ell^a\mathbf Z_\ell),\qquad
U_-(\ell^a\mathbf Z_\ell).
\]

By (2.1), their commutators belong to `rho_(E0,ell)(G)`. Fix `0!=x in ell^a Z_ell` and vary `y in ell^a Z_ell`. A direct matrix multiplication gives

\[
[U_+(x),U_-(y)]=
\begin{pmatrix}
1+xy+x^2y^2&-x^2y\\
xy^2&1-xy
\end{pmatrix}.
\]

The upper right entry varies injectively with `y`. Hence `rho_(E0,ell)(G)` is infinite. This argument is enough for the size conclusion; it does not assume that `F` has a solvable absolute Galois quotient or make an unproved disjointness claim about torsion fields.

### 8.5 Nullity and meagreness

Under the continuous homomorphism `rho_(E0,ell):G -> GL_2(Z_ell)`, each point fiber is a coset of the kernel. The compact image is infinite, so the kernel has infinite index. A closed subgroup of a compact group has positive Haar measure only if its index is finite; and a subgroup has interior only if it is open, again giving finite index in a compact group. Thus every point fiber is Haar-null and nowhere dense.

Membership in `Sigma_F` implies that this one elliptic-curve matrix belongs to the countable subset `GL_2(Z)`. Therefore `Sigma_F` lies in a countable union of these null, nowhere dense fibers. Since it is Borel, it is Haar-null, and it is meagre. Every nonempty clopen subset of `G` has positive Haar measure and is open; restriction of the same covering proves both relative conclusions there. This completes C. Nothing in this proof decides whether `Sigma_F` meets any particular such subset.

## 9. All-dimensional degree-two transport: claim D

This proof is independent of A–C. It only uses `sigma in G` to know that roots of unity are fixed, the Tate component one, and the full geometric diagram. In particular it introduces no Hodge compatibility and no restriction on `h^(2,0)`.

### 9.1 Set-up

For a connected smooth projective `X/Qbar`, write

\[
M_X=H^2(X(\mathbf C),\mathbf Z)/\mathrm{tors}.
\]

Let `T_X:M_X -> M_(sigma X)` be the given integral comparison. Fix `n>=1` and `v in M_X`, and choose an integral cohomology lift `x in H^2(X(C),Z)`. Betti–etale comparison identifies its reduction with a class

\[
\xi\in H^2_{et}(X,\mu_n),
\]

using the usual identification of `Z/n(1)` with `mu_n`. It is harmless here that the diagram only records the torsion-free quotient: the lift `x` is used in the construction, and the eventual congruence is in the free quotient. Since `sigma` fixes all roots of unity, there is no cyclotomic mismatch when transporting this class.

### 9.2 A projective bundle that turns the class into a divisor modulo `n`

By the Kummer exact sequence the image `alpha` of `xi` is an `n`-torsion cohomological Brauer class. A smooth projective scheme has an ample line bundle. Gabber's theorem, in the explicit formulation proved in de Jong, *A result of Gabber*, Theorem 1.1, says that such a torsion class is represented by an Azumaya algebra. The same formulation appears in Colliot-Thelene–Skorobogatov, author version dated 31 October 2019, Theorem 3.3.2, printed p.80.

Take an Azumaya algebra representing `alpha` and its Brauer–Severi scheme

\[
p:Y\longrightarrow X.
\]

It is smooth and projective with geometric fiber a projective space; `Y` is therefore another smooth projective variety allowed by the full diagram. The pulled-back Azumaya class is split. Kummer exactness on `Y` then gives a line bundle `L` on `Y` such that

\[
p^*\xi=c_1^{et}(L)\pmod n.
\]

Comparison and the integral coefficient exact sequence imply

\[
p^*x-c_1(L)\in nH^2(Y(\mathbf C),\mathbf Z).
\]

Passing to free quotients yields

\[
p^*v\equiv\overline{c_1(L)}\pmod {nM_Y}.                 \tag{9.1}
\]

All of `Y,p,L` descend to a finite extension of a number field, so their maps and cycle classes are present in the geometric diagram specified in the packet.

### 9.3 Primitive pullback on the free lattice

For this Brauer–Severi bundle the integral topological Leray spectral sequence has `R^0 p_* Z=Z`, `R^1 p_* Z=0`, and `R^2 p_* Z=Z`: projective-linear transition maps act trivially on the hyperplane class. Its low-degree terms give

\[
0\longrightarrow H^2(X,\mathbf Z)
\xrightarrow{p^*}H^2(Y,\mathbf Z)
\longrightarrow\mathbf Z
\longrightarrow H^3(X,\mathbf Z).                          \tag{9.2}
\]

In particular the cokernel of the first arrow is a subgroup of `Z`, hence free. Consequently torsion in `H^2(Y,Z)` is precisely the image of torsion in `H^2(X,Z)`, and

\[
p^*:M_X\hookrightarrow M_Y
\]

has torsion-free cokernel. It is primitive, so remains injective modulo every `n`. The same is true after applying `sigma`. This is the integral point that must be checked; rational injectivity alone would not suffice.

### 9.4 Compare the two transports modulo `n`

The line-bundle class in (9.1) is an algebraic divisor class. Its comparison map is the class of `sigma L`, because its correspondence from the Tate object is labelled and the Tate component is one. Apply the given comparison to (9.1), using compatibility with `p^*`:

\[
(\sigma p)^*T_X(v)
\equiv\overline{c_1(\sigma L)}\pmod {nM_{\sigma Y}}.         \tag{9.3}
\]

Canonical etale transport gives the identical congruence for the canonical completed transport of `v`. More explicitly one can first transport the full `ell`-adic lift of `x` and then divide out torsion; Betti–etale comparison is compatible with Kummer Chern classes and with pullback. Because `chi(sigma)=1`, its coefficient normalization is the same as in (9.3). Subtracting the congruences and using the primitive injectivity from §9.3 gives

\[
T_X(v)\equiv\rho_X^{(2)}(\sigma)(v)\pmod n
\]

in the free completed lattice reduced modulo `n`.

### 9.5 Pass to all completions

This holds for every `v` and every `n`, so for every prime `ell`

\[
T_X\otimes\mathbf Z_\ell
 =\rho_{X,\ell}^{(2)}(\sigma)
\quad\text{on }M_X\otimes\mathbf Z_\ell.                  \tag{9.4}
\]

The right side is thus the completion of the actual integral isomorphism `T_X`; in particular it carries the embedded integer lattice exactly onto `M_(sigma X)`. This proves D in all dimensions.

### 9.6 Limits of the argument

The construction makes a class algebraic only **modulo the chosen integer**, on a variety that may depend on that class and that integer. It does not assert that its rational pullback is a divisor. Thus there is no hidden Hodge-conjecture assumption. The period of the Brauer class need not equal its Azumaya degree; no period-index equality was used. The projectivity hypothesis is used for the Azumaya existence theorem and to keep the Brauer–Severi variety inside the labelled diagram. No analogous assertion for arbitrary smooth proper nonprojective schemes is being inferred.

The possible torsion in `H^2` and `H^3` causes no gap: the lift `x` is taken before discarding torsion; exactness of the coefficient sequence gives divisibility in full integral `H^2`; (9.2) proves precisely the primitivity needed after quotienting torsion.

### 9.7 If `H2` means homology

The universal coefficient sequence identifies `H^2/tors` canonically with `Hom(H_2/tors,Z)`. Its pairing with free `H_2` is perfect. Dualizing (9.4) gives the corresponding equality for canonical homological transport. The argument therefore resolves either of the two standard degree-two notations, with the usual covariant/contravariant inverse convention fixed by the pairing.

## 10. Attacks, repairs to tempting shortcuts, and residual limits

1. **Rational isogenies do not detect integer lattices.** The quotient-overlattice proof in §3 uses the actual quotient maps for every finite subgroup, exactly as provided in the packet.
2. **The scalar need not initially be a global sign.** From `u^2=1` alone one only gets independent primewise signs. The proof never makes that invalid jump. It first proves the fixed-field assertion by the Serre torus and transfer argument, then compares with a canonical CM integral map to get `u=+/-1`.
3. **CM moduli at one reflex field need not generate that field's entire abelian closure.** Section 5 explicitly replaces that false shortcut with a real enlargement annihilating the transfer obstruction. This is the main substantive reconstruction gate.
4. **Finite solvability of integer matrices is not automatically compact.** Section 7 first obtains finite candidate sets from the positive definite CM metrics.
5. **A quotient of a Jacobian only up to isogeny is not enough for C.** Section 8.1 checks surjectivity on actual integer homology using connected pullbacks of the complete-intersection curve.
6. **Nullity of a subgroup does not exclude a given cylinder.** Only relative nullity and relative meagreness were proved; no nonintersection conclusion was drawn.
7. **Degree two is not reduced to K3-type Hodge theory.** Section 9 uses Brauer–Severi geometry and keeps the full dimension range. It checks the torsion and saturation issues explicitly.
8. **This is not a formal certification.** The external classical inputs are CM reciprocity, standard abelian/complex-torus theory, class field reciprocity and transfer, Bertini/ample connectedness, Belyi, Serre open image, Betti–etale comparison, and Gabber's Azumaya theorem. The report gives the intervening deductions rather than re-proving those foundational theorems. Source retrieval limits are recorded separately, especially the scanned Serre PDF and the distinction between the 2019 Brauer-book preprint and the 2021 published book.

There is no remaining mathematical sublemma identified as unresolved within the stated scope. The next step, after freezing, may compare this reconstruction with the candidate proof. This report itself contains no such comparison.

## 11. Principal references used

- J. S. Milne, *Complex Multiplication*, v0.10, 14 July 2020, especially Theorem 9.10, Remark 9.11, and Theorem 9.17; analytic classification in §§1–3. https://jmilne.org/math/CourseNotes/CM.pdf
- J. S. Milne, *Abelian Varieties with Complex Multiplication (for Pedestrians)*, 1981 article with addendum/version dated 7 June 1998, §4, especially Lemma 4.1 and the representations following Lemma 4.3; Theorems 1.1 and 1.3 corroborate the torsion-transport formulation. https://jmilne.org/math/articles/1981dT.pdf
- J. S. Milne, *Class Field Theory*, v4.03, 6 August 2020, Chapter V, §3, Proposition 3.18 and the following Artin-transfer diagram, printed p.162; Chapters V and VII for global reciprocity. https://jmilne.org/math/CourseNotes/CFT.pdf
- J. S. Milne, *Abelian Varieties*, v2.0, 16 March 2008, III, §§9–10, especially Corollary 9.6, Theorem 10.1 and Lemmas 10.2–10.3; I, Corollary 16.4 for homomorphism descent. https://jmilne.org/math/CourseNotes/AV.pdf
- G. V. Belyi, *On Galois extensions of a maximal cyclotomic field*, Math. USSR-Izvestiya 14(2) (1980), 247–256, Theorem 4, §4, p.255; Russian original 43(2) (1979), 267–276. DOI https://doi.org/10.1070/IM1980v014n02ABEH001096
- J.-P. Serre, *Proprietes galoisiennes des points d'ordre fini des courbes elliptiques*, Invent. Math. 15 (1972), 259–331, Theorem 3 (open image). DOI https://doi.org/10.1007/BF01405086 . Author-institution scan: https://www.college-de-france.fr/media/jean-pierre-serre/UPL5874918517843398173_Serre_proprie_te_s_galoisiennes_des_courbes_elliptiques.pdf
- J. S. Milne, *Lectures on Etale Cohomology*, v2.21, 22 March 2013, Theorems 21.1 and 21.5; §23 for cycle/Chern compatibility; original general comparison reference SGA 4, XVI, §4. https://jmilne.org/math/CourseNotes/LEC.pdf
- A. J. de Jong, *A result of Gabber*, author-posted 9-page proof, Theorem 1.1, p.1. The fetched PDF is undated; the author's site calls it a preprint with missing references. https://www.math.columbia.edu/~dejong/papers/2-gabber.pdf
- J.-L. Colliot-Thelene and A. N. Skorobogatov, *The Brauer–Grothendieck group*, author version dated 31 October 2019, Theorem 3.3.2, p.80, and Kummer sequence (3.2), p.77. https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/BGgroup_book.pdf . The published 2021 book exists, DOI https://doi.org/10.1007/978-3-030-74248-5 ; its theorem numbering is not silently substituted for that of the inspected 2019 version.
- Stacks Project, tag `0A2J`, §59.62, final paragraph, independently corroborates the Brauer equality for quasi-projective schemes and explicitly distinguishes the unrestricted smooth-proper question. https://stacks.math.columbia.edu/tag/0A2J

