# Independent statement-only report: general fields and plain integral Betti comparisons

## Identity, scope, and verdict

Checker: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode, same-model independent checker. The numerical reasoning-effort setting was not exposed. Date: 2026-11-30 UTC.

The sole local mathematical input read before this report was frozen was `places_general_handoff/STATEMENT_ONLY.md`, whose verified SHA256 is `168c857ee7b4cac6984b85833c33e2634a8749dbb6378d9e69c60c1313eae73a`. No supplied proof, manuscript, provenance, prior check, or other local mathematical record was opened. Independently located literature and incidental search exposures are recorded separately in `SOURCES_AND_EXPOSURE.md`.

**Verdict: all five mathematical existence/comparison claims pass in the precise plain-Betti interpretation of the packet.** The proofs below establish somewhat stronger statements:

1. The comparisons constructed by actual paths act on full integral singular cohomology, including torsion, before passage to the specified free lattices.
2. The positive and negative countable examples can use the same countable algebraically closed subfield of `C` of transcendence degree one over `Qbar`.
3. Both uncountable behaviors occur already for the field `k = C`, with embeddings that are field automorphisms fixing the usual `Qbar` pointwise.
4. The negative result already follows from one elliptic curve, its cyclic quotient isogenies in two fixed torsion directions at every level, and naturality on the actual integral homology lattices.

The historical assertions concerning “15:221” and “15:223” are not independently source-verified here. I did not open those paragraphs. The mathematical failure of the stated countability inference and of the stated all-finite-transcendence-degree injectivity extension is proved. The narrower number-field assertion is neither proved nor refuted by this report.

All comparisons below forget Hodge filtrations and do not add separately specified real-Frobenius operators. All references to finite-coefficient cohomology of varieties mean actual singular cohomology with those coefficients. For an object equipped only with a specified projector lattice, reduction of that lattice is available; an arbitrary rational projector is not silently reduced modulo a prime dividing its denominator.

## 1. Two path lemmas and the transport mechanism

### 1.1. Avoiding countably many proper complex subvarieties

**Lemma.** Let `M` be a connected complex manifold and let `A_j`, for `j >= 1`, be closed complex analytic subsets, each of positive complex codimension. Any two points of `M \ union_j A_j` can be joined by a piecewise smooth path in that complement.

Here is a direct proof, including the point that countable sets can be dense. In a convex coordinate ball `B` of real dimension `2d`, each analytic set can be covered by countably many smooth strata of real dimension at most `2d-2`. Fix `x` outside all those sets. If the segment from `x` to `z` meets `A_j`, then

`z = x + lambda (a - x)`

for some `a in A_j intersect B` and `lambda >= 1`. On each stratum and on bounded coordinate/parameter pieces, these bad endpoints are images of smooth maps from spaces of dimension at most `2d-1`. They have `2d`-dimensional Lebesgue measure zero. Countably many pieces and countably many `j` still have measure zero. For two prescribed allowed points `x,y` in `B`, choose `z` outside the two resulting unions of bad endpoints. The broken segment `x -> z -> y` avoids every `A_j`.

A connected manifold is path connected. Cover an ordinary joining path by a finite chain of such coordinate balls, choose allowed joining points in successive overlaps (the excluded sets have measure zero there), and apply the local construction in each ball. This gives the asserted path. No openness of the complement of the countable union is claimed or needed.

In particular, if `S` is a smooth geometrically integral variety over a countable field `F` embedded in `C`, the locus

`G_F(S) = { z in S(C) : z lies in no proper F-closed subvariety of S }`

is path connected. There are only countably many relevant closed subvarieties, since `F` and finite-type coordinate rings over it are countable. The analytification of `S_C` is connected, and every proper closed subvariety has positive complex codimension. Points of `G_F(S)` are precisely the complex points whose maps on affine coordinate rings are injective, equivalently the points defining embeddings `F(S) -> C` extending the chosen embedding of `F`.

### 1.2. What actual smooth-proper transport preserves

For a smooth projective morphism over a smooth complex base, analytification is a proper smooth submersion. Path transport gives isomorphisms on full integral cohomology. One can see this by choosing a horizontal distribution: properness makes the horizontal lift along a compact path complete, and the resulting fiber diffeomorphism induces the local-system transport. The induced cohomology transport is independent of the auxiliary distribution. Ehresmann's original discussion supplies a primary reference for this mechanism [E].

The following compatibilities are essential here.

* Cup products are morphisms of the cohomology local systems and hence commute with transport.
* Products of families identify Kunneth maps along the path, including the free integral Kunneth maps after quotienting torsion.
* Complex orientations vary continuously. Fundamental classes and trace maps are preserved, so duality and pushforwards commute with transport.
* A morphism of families induces a morphism of the corresponding local systems. It therefore commutes with transport, even if independently chosen horizontal distributions do not commute as pointwise maps.
* Algebraic correspondences also commute with transport. To justify this without silently assuming smooth cycles, resolve each irreducible correspondence over the characteristic-zero function field. Spread its smooth projective resolution and its map to the product of the source and target over a smaller open base. The cycle class is the pushforward of the resolution's fundamental class, with the given integer multiplicity. It is therefore flat under the transports just described. Pull-cup-push gives the required compatibility for the correspondence.

Every variety, cycle, morphism, resolution, and finite relation over a function field spreads over a nonempty open of a finite-type model; smoothness and projectivity hold after shrinking. Two choices of a model, or of its identification with the generic fiber, agree after comparison over a common smaller open. Consequently transport along a path lying in every nonempty base-field open is independent of these choices and compatible with all diagram maps, not just a preselected finite subset.

For a rational projector `e` and an integral lattice `Lambda`, an integral transport `T` satisfying `T e = e' T` preserves both specified constructions

`Lambda intersect e(Lambda_Q)` and `e(Lambda)`.

Thus it respects intersection and image lattices without asserting an integral direct-sum splitting. Rational linear combinations of correspondences, finite direct sums, tensors, duals, and idempotent completions inherit the comparison. Extending scalars to `R` is then immediate. Unit and Tate transports are the constant standard ones; in particular the complex orientation class of `P^1` is preserved.

### 1.3. Simultaneous continuation over an algebraically closed constant field

**Continuation lemma.** Let `F` be an algebraically closed subfield of `C`, let `t_0` be transcendental over `F`, and put

`k = { z in C : z is algebraic over F(t_0) }`.

Let `gamma` be a path in `C \ F` from `t_0` to `t_1`. Analytic continuation along `gamma` defines an embedding

`w_gamma : k -> C`

fixing `F` and sending `t_0` to `t_1`. It also defines a simultaneous tensor comparison on the entire smooth-projective integral Betti correspondence diagram over `k`, between the inclusion and `w_gamma`.

To prove the field assertion, an element `a in k` determines a branch, at `t_0`, of its algebraic function over `F(T)`. Its denominators, leading coefficient, and discriminant have finitely many zeros, all in `F`, so this branch can be continued along `gamma`. Equivalently, take the normalization of an open in `A^1_F` in the finite extension `F(t_0,a)`: after deleting finitely many points in `F`, it is a finite etale covering, and the selected initial point has a unique path lift. For several elements use a common finite extension. Uniqueness of lifting proves compatibility with sums, products, inverses, and inclusions of finite extensions. This constructs a field embedding on their union. Its image is the algebraic closure of `F(t_1)` inside `C`.

For the Betti assertion, a variety or any finite package of correspondences over `k` descends to a finite extension `L/F(t_0)`. Normalize a suitable open of `A^1_F` in `L` and spread the package smoothly and projectively over a smaller open of this curve. There are only finitely many further excluded points on the curve. Their images in `A^1_F` lie in `F`, since `F` is algebraically closed. Hence the lift of `gamma` avoids all exclusions. Apply 1.2 to that lift. Finite composita and common shrinkings make the comparisons independent of the chosen `L` and models and ensure compatibility for every map and every tensor construction. This works for an uncountable `F` as well: a single fixed path avoids the whole set `F`, and every individual package has only finitely many excluded values.

The reverse path supplies the inverse field map: continue each resulting germ back along the same path in reverse, and uniqueness of continuation returns the initial germ. If `t_1 = t_0 + c` with `c in F`, the source and image algebraic closures coincide, so `w_gamma` is an automorphism of the displayed concrete subfield `k`. A closed path similarly gives an element of `Gal(k/F(t_0))`.

The construction uses genuine transport on full cohomology, not a putative action of a profinite path on an integral lattice. It induces compatible maps on all singular cohomology groups with `Z/n` coefficients and on the free lattices' real spans. Finite etale frames along the same path give the associated finite-coefficient continuation comparisons. The standard correspondence between finite algebraic and analytic covers is recorded in SGA 1, XII, 5.1 [G], although the construction above uses only the analytic coverings attached to the already given finite algebraic extensions.

## 2. Claim 1: finite diagrams and the finitely generated global statement

Let `k_0` be the algebraic part of `k/Q`. It is countable. Suppose first that `k/k_0` is finitely generated. Since `k_0` is algebraically closed in `k` and characteristic is zero, the extension is regular. There is a smooth geometrically integral model `S/k_0` with function field `k`. If the transcendence degree is zero, then `k = k_0`, and the two embeddings coincide, so the result is immediate.

Otherwise, use the common embedding of `k_0` specified by `v` and `w`. The two embeddings of `k` define points `s_v,s_w` of `G_{k_0}(S)`. By 1.1 choose a single path

`gamma : s_v -> s_w`

contained in `G_{k_0}(S)`. Every nonempty open of `S` defined over `k_0` contains this entire path. Every smooth projective variety over `k` has a smooth projective model on such an open. Transport as in 1.2 defines its comparison. Every algebraic correspondence and every relation between diagram maps extends over another such open; the same path lies there. Independence of models and naturality therefore produce one comparison for the whole diagram, simultaneously. There is no induction choosing unrelated comparisons on an expanding list of objects.

For arbitrary `k`, a finite diagram and all its finitely specified algebraic data descend to a subfield `K` of `k` finitely generated over `k_0`. Its algebraic part over `Q` is still `k_0`: an element of `K` algebraic over `Q` lies in `k_0` by the definition of the latter. The restricted embeddings agree on `k_0`. Apply the preceding global construction over `K` and restrict to the given finite diagram.

All the requested integral, correspondence, cup, Kunneth, duality, unit, Tate, rational-projector-lattice, rational tensor, and real-span compatibilities follow from 1.2. This proves Claim 1. It is important that the global hypothesis is **finite generation over the algebraic part**, not merely finite transcendence degree.

## 3. Claim 2: an explicit countable obstruction

### 3.1. Fix the concrete field and an ordinary continuation automorphism

Choose a real number `r` with `0 < r < 1` transcendental over `Q`, for example `r = 1/pi`. Set

`t = i r`, `K = Qbar(t)`, and `k = { z in C : z is algebraic over K }`.

Thus `k` is a concrete countable algebraically closed subfield of `C`, and `trdeg_{Qbar} k = 1`. The usual `Qbar` is contained in it and remains fixed throughout.

Consider the loop

`gamma(s) = t exp(2 pi i s)`, `0 <= s <= 1`.

It avoids `Qbar`: the modulus of an algebraic complex number is algebraic, whereas every point on this circle has modulus `r`. It winds once around `0` and not around `1`. The continuation lemma produces

`tau = w_gamma in Gal(k/K)`.

Take the Legendre elliptic curve over `K`

`E : y^2 = x(x-1)(x-t)`

with the point at infinity as origin. Let `Lambda = H_1(E(C),Z)`. Choose a basis `e_1,e_2` in which the monodromy of `gamma` is

`U = [[1,2],[0,1]]`.

Only this one unipotent monodromy is needed; no assertion about the full adelic image or about a congruence subgroup being the full topological monodromy group is required.

For completeness, the factor `2` has a local explanation. Near the collision `x = t = 0`, divide `y` by an analytic square root of the nonzero factor `x-1`, obtaining `u^2 = x(x-t)`. With `z = u + x - t/2` and `w = u - x + t/2`, this becomes `zw = -t^2/4`. The smoothing parameter for the node is thus a nonzero constant times `t^2`. One turn in `t` makes two turns in the nodal smoothing parameter. The annular gluing description of a node gives one Dehn twist for one smoothing-parameter turn, so the action is the square of a primitive nonseparating Dehn twist. On a genus-one homology basis this is `e_1 -> e_1`, `e_2 -> e_2 + 2e_1`, after an allowed sign convention. The Legendre matrices are also explicitly recorded in Corvaja–Zannier, section 2.3, equation (2.7) [CZ].

The identification

`E[n](C) = (1/n)Lambda / Lambda`

intertwines analytic continuation of torsion points with the reduction of this integral monodromy. All these torsion points belong to `E(k)`, since their coordinates are algebraic over `K`.

### 3.2. A profinite exponent that is not an integer

Write `Zhat = product_p Z_p`. Choose

`a_2 = 0` and `a_p = 1` for every odd prime `p`.

This defines `a in Zhat`. Put `b = 2a`. Then `b` is not the image of any integer: its `2`-adic component is zero, which would force that integer to be zero, while its `3`-adic component is `2`.

Define the profinite power

`sigma = tau^a in Gal(k/K)`.

This has a completely explicit inverse-limit meaning. For every finite Galois extension `L/K` inside `k`, the restriction of `tau` has some finite order `d_L`. Let `sigma|L` be `(tau|L)^(a mod d_L)`. These definitions are compatible as `L` varies and hence define an automorphism of `k`. On completed homology, or equivalently on the compatible system of all torsion groups, its matrix is

`h = [[1,b],[0,1]] in SL_2(Zhat)`.

Take `v` to be inclusion and `w = sigma`. Both fix `Qbar` pointwise and fix `t`. They are different embeddings, since `h` is nontrivial on some torsion group. They determine different complex places: complex conjugation sends `i` to `-i`, whereas `w(i) = v(i) = i`, so `w` cannot equal conjugation after `v`.

### 3.3. Why every finite subdiagram has an integral comparison

There are two independent justifications. Claim 1 applies because the embeddings agree on the algebraic part. More concretely, any finite diagram over `k` descends to some finite Galois `L/K` inside `k`. Choose an ordinary integer `m` with `m = a mod d_L`. Then `sigma|L = tau^m|L`. Actual continuation along the ordinary loop `gamma^m` gives the required integral comparison for this finite diagram. Its equations and all relevant excluded parameter values are algebraic over `Qbar`, so the same avoidance argument applies.

The integer `m` depends on the finite diagram. There need be no one integer, or one integral matrix, that works for all of them.

### 3.4. The quotient-isogeny lattice lemma

Let `E(C) = V/Lambda` be a complex elliptic curve, and let `H` be a finite subgroup of `E(C)`. Regard its torsion subgroup as `Lambda_Q/Lambda` and define

`Lambda_H = { u in Lambda_Q : u mod Lambda belongs to H }`.

For the quotient isogeny `q_H : E -> E/H`, the rational isomorphism induced by `q_H` identifies the integral lattice of `H_1((E/H)(C),Z)` with `Lambda_H`. This follows directly from the analytic quotient `E/H = V/Lambda_H`: under this identification the map on homology is the inclusion `Lambda -> Lambda_H`.

In the present situation `E^sigma = E`, since `E` is defined over the fixed field `K`. Suppose a natural integral comparison on the abelian-variety/isogeny diagram existed. Its component at `E` would be some `A in GL_2(Z)`. For every finite subgroup `H` of `E(k)`, naturality for the actual algebraic quotient isogeny `q_H` would give

`A(Lambda_H) = Lambda_{sigma H}`.

Indeed the comparison at `E/H` is an integral isomorphism, and after the rational identifications by the two quotient isogenies, its rational linear map is forced by the naturality square to be `A`. Passing to quotients by `Lambda` therefore gives the necessary condition

`A(H) = sigma(H)`

inside `Lambda_Q/Lambda` for every such `H`. No pointwise action on torsion is incorrectly inferred from translation correspondences; it is the lattice of the quotient isogeny that detects the subgroup.

### 3.5. Two families of cyclic subgroups force the contradiction

For every positive integer `n`, take

`H_{1,n} = < e_1/n mod Lambda >`,

`H_{2,n} = < e_2/n mod Lambda >`.

These are finite subgroup schemes over the algebraically closed field `k`, and their quotient isogenies are maps in the stipulated diagram. The action of `sigma` fixes `H_{1,n}` and sends `H_{2,n}` to the subgroup generated by `(b mod n, 1)/n`.

Write `A = [[u,v],[w,z]]` with integer entries and determinant `+1` or `-1`. From `A(H_{1,n}) = H_{1,n}` for every `n`, one obtains `w = 0 mod n` for every `n`, hence `w = 0`. The determinant condition then implies `u,z in {+1,-1}`.

The equality for `H_{2,n}` says that the vector `(v,z)` modulo `n` generates the same cyclic subgroup as `(b,1)`. Comparing the second coordinate shows that its scalar multiplier is `z`; therefore

`v = z b mod n`

for every `n`. Consequently `b = v/z` in `Zhat`, which makes `b` an ordinary integer. This contradicts its construction.

Thus **no** natural integral comparison exists, even on the indicated abelian-variety/isogeny subdiagram. Merely exhibiting one nonintegral completed matrix would not have proved this; the quotient-isogeny argument rules out every alternative integral matrix. Claim 2 follows.

## 4. Claim 3: ordinary path torsors versus completed path torsors

### 4.1. A tower directly attached to the negative example

Let `U = P^1_Qbar \ {0,1,infinity}` and keep the Legendre family, `t`, `tau`, `sigma`, `a`, and `h` above. For `n >= 1`, let

`L_n = K(E[n!])`

be the field obtained by adjoining the coordinates of all `n!`-torsion points, and let `C_n` be the normalization of `U` in `L_n`, base-changed to `C`. These are connected smooth complex algebraic curves, with finite etale transition maps `C_{n+1} -> C_n`. The extensions are unramified over `U` because the torsion of the smooth elliptic scheme is finite etale there; taking its splitting cover remains finite etale. Connectedness follows from using a field and from `Qbar` being algebraically closed. Repeated levels at small `n` cause no problem.

The inclusion and `sigma` give compatible points `x_n,y_n` of `C_n(C)` lying over `t`. At the base level `L_1 = K` and `x_1 = y_1 = t`. Let `P_n` be the set of ordinary endpoint-fixed homotopy classes of paths from `x_n` to `y_n` in `C_n`. Each `P_n` is nonempty since `C_n` is connected.

If a compatible element of `lim P_n` existed, all its projections to `U(C)` would have one and the same class `delta` in `pi_1(U(C),t)`. Let `M in SL_2(Z)` be the Legendre integral monodromy of that ordinary loop. The endpoints at level `n` force its action on every `n!`-torsion point to agree with `sigma`; hence

`M = h mod n!` for all `n`.

It follows that `M = h` in `SL_2(Zhat)`, impossible because the upper-right entry of `h` is the nonintegral profinite integer `b`. Therefore `lim P_n` is empty.

Now put `G = pi_1(U(C),t)`. A path in `C_n` projects to a loop in `U`; by the path-lifting theorem, `P_n` identifies with the coset in `G` of those loops that lift from `x_n` to `y_n`. Its stabilizer is the finite-index subgroup corresponding to `C_n`. The profinite completion of `P_n` is consequently the corresponding coset in `Ghat`: a finite-index subgroup inherits the full profinite topology, so its completion embeds as the corresponding open subgroup of `Ghat`.

The element `gamma^a in Ghat` lies in every one of these completed cosets, because on `L_n` its action is precisely `tau^a = sigma`. It gives a compatible point of the completed path torsors. Its action on `Lambdahat` is `h`; in particular

`h(e_2) = b e_1 + e_2`

does not lie in `Lambda`. This is exactly the completed-versus-integral phenomenon in Claim 2.

### 4.2. An elementary model that isolates the inverse-limit issue

There is also a model using only `C^*`. Set `D_n = C^*` and let the map to `D_1` be `z -> z^(n!)`; the consecutive map is `z -> z^(n+1)`. Choose residues `a_n = a mod n!`, points `x_n = 1`, and

`y_n = exp(2 pi i a_n/n!)`.

They are compatible under the covering maps. Projection to `D_1` identifies ordinary path classes from `x_n` to `y_n` with the integers congruent to `a_n` modulo `n!`. Thus the inverse limit of these nonempty sets is

`intersection_n (a_n + n! Z)`,

which is empty because `a` is not an integer. After completion the corresponding intersection is

`intersection_n (a_n + n! Zhat) = {a}`.

The ordinary path sets here are countable, not compact. Countability does not supply the compactness argument that is valid for completed torsors. This proves every assertion of Claim 3, with 4.1 providing the direct linkage to the elliptic obstruction.

## 5. Claim 5: distinct places with a global comparison

Use the same concrete field as in section 3:

`t = i r`, `k = algebraic closure of Qbar(t) inside C`.

Now take the path

`eta(s) = t + s`, `0 <= s <= 1`.

It avoids `Qbar`, since its imaginary part is the transcendental real number `r`, whereas the imaginary part of an algebraic complex number is algebraic. The continuation lemma gives an automorphism `w_+` of `k` fixing `Qbar` and satisfying

`w_+(t) = t + 1`.

It is an automorphism of the same concrete field, not just an abstractly isomorphic copy, because `Qbar(t+1) = Qbar(t)` inside `C` and the relative algebraic closures therefore coincide.

The inclusion `v` and `w_+` are different embeddings. They are also different complex places: `w_+(i) = i`, so `w_+` is not complex conjugation, and `w_+(t) != t`, so it is not inclusion. By the continuation lemma, the single path `eta`, with its compatible lifts to every finite extension, gives a simultaneous tensor isomorphism on the entire integral Betti correspondence diagram over `k`.

This is an all-diagram assertion. Any variety, correspondence, chosen rational projector, diagram relation, tensor map, or duality map descends to a finite extension and a model to which the same continuation applies. The resulting comparisons agree after passage to common extensions and common opens. Thus the assertion is stronger than objectwise equality of Betti numbers or independent choices of lattice isomorphisms.

The comparison extends to real spans and to the actual finite-coefficient cohomology comparisons constructed by this same transport. In particular no collection of tests whose entire input is this plain integral Betti correspondence diagram can distinguish the two places. Both `trdeg_Q k` and `trdeg_{Qbar} k` equal one. This proves the mathematical content of Claim 5. It makes no assertion about the number-field case or about Betti realizations enhanced with Hodge or separately labelled real structures.

## 6. Claim 4: both behaviors already occur for k = C

### 6.1. Positive uncountable example

Choose a transcendence basis `B` of `R/Q`, choose `r in B`, and put

`A = Q(B \ {r})`,

`F = { z in C : z is algebraic over A }`.

Then `F` is an algebraically closed subfield of `C`. It is stable under complex conjugation because `A` is real. It contains the usual `Qbar` and is uncountable: `B` has the cardinality of `R`, since an algebraic extension of the rational function field on `B` has cardinality `max(aleph_0, |B|)`.

The chosen `r` is transcendental over `F`; in particular `r` does not belong to `F intersect R`. Also `C` is algebraic over `F(r)`: `R` is algebraic over `Q(B)`, which is contained in `F(r)`, and adjoining `i` gives `C`. Thus, for `t = i r`, the algebraic closure of `F(t)` inside `C` is all of `C`.

The segment `t + [0,1]` avoids `F`. Indeed if `z in F`, then

`Im(z) = (z - conjugate(z))/(2i)`

also belongs to `F`, since `F` is conjugation-stable and contains `i`. A point on the segment would have imaginary part `r`, contradicting `r notin F`.

Apply the continuation lemma with this uncountable `F` and with `k = C`. For each finite extension of `F(t)` and each finite family over it, the branch values and the images of the finitely many further bad points all lie in `F`. The same segment therefore supports continuation of every algebraic germ and smooth-proper transport for every family. Compatibility of germs in finite composita gives a field map `W_+` on all of `C`. Reversing the segment gives its inverse on all of `C`, since every complex number is algebraic over `F(t+1) = F(t)` and continuation followed by reverse continuation restores each germ. This proves surjectivity explicitly.

Thus `W_+` is an automorphism of `C` fixing `F` and sending `t` to `t+1`, together with a simultaneous integral tensor comparison on every smooth projective variety and algebraic correspondence over `C`. The embeddings `id_C` and `W_+` are different complex places, since `W_+` fixes `i` but moves `t`. They agree on `Qbar` as well.

No countability argument is being used at this step. The decisive geometric fact is the existence of the displayed path avoiding the entire algebraically closed constant field `F`.

### 6.2. Negative uncountable example

Let `k_-` and `sigma` be the countable negative example of section 3. Extend `sigma` to an automorphism `W_-` of `C`: choose a transcendence basis of `C/k_-`, extend `sigma` to the associated rational function field by fixing that basis, and extend to its algebraic closure `C`. The standard extension theorem for embeddings of algebraic fields gives an automorphism, not merely an embedding into a proper algebraic subfield; the image is algebraically closed and contains the base rational function field.

The two embeddings `id_C` and `W_-` fix `Qbar` and represent different complex places. If their full integral Betti diagrams over `C` had a natural isomorphism, restrict it to the base changes of `E`, its cyclic quotients, and the quotient isogenies from section 3. Its components would provide the forbidden integral comparison on that very diagram. Hence no such global isomorphism exists.

All finite diagrams still admit comparisons by Claim 1, since the two embeddings agree on the algebraic part `Qbar`. Thus Claim 4 holds in a stronger same-field form.

## 7. Quantifier and interpretation audit

| Issue | What has been proved |
|---|---|
| Actual fields inside `C` | Every example is a specified relative algebraic closure inside `C`, or `C` itself. No abstract identification is substituted for the required embeddings. |
| Agreement on the usual `Qbar` | Both countable examples and both uncountable examples fix it pointwise. |
| Chosen embeddings versus complex places | In every distinct-place example, the embeddings differ and both fix `i`; therefore they are not related by postcomposition with conjugation. |
| Finite diagrams | Arbitrary finite smooth-projective correspondence data descend to a finitely generated subfield. The negative example also has a direct finite-Galois-level proof. |
| Global finitely generated case | One path in the common generic locus works for all varieties and all maps. Finite transcendence degree alone is not used as a substitute. |
| Global positive algebraic-closure cases | A single path avoiding the algebraically closed constant field has compatible lifts to every finite extension. |
| Negative integral obstruction | Actual quotient-isogeny lattices rule out every `GL_2(Z)` comparison, not just the displayed completed one. |
| All diagram maps | Spreading, common refinements, and transport of resolved cycle classes cover all integral algebraic correspondences and the stated tensor/duality maps. |
| Rational projectors | Only the specified intersection or image lattices are transported; no integral splitting is assumed. |
| Finite and completed coefficients | Actual paths give finite-coefficient maps. Completed paths can act on completed lattices without preserving the original integral lattice. |
| Real spans | Obtained by scalar extension of the integral comparison in each positive case. |
| Hodge and labelled real structures | Not asserted, consistently with the packet. |
| Number-field injectivity | Still a separate obligation; none of the examples is a number field. |
| Historical paragraphs | Their precise wording and attribution were not independently checked in this exposure-limited run. |

## 8. Publication gates and final assessment

There is no unresolved mathematical gate for Claims 1–5 under the definitions in the packet. The following details should remain explicit in a publication:

1. A profinite monodromy matrix outside `GL_2(Z)` is insufficient by itself to disprove the existence of an integral comparison. The quotient-isogeny lattice argument in 3.4–3.5 is the necessary additional step.
2. The all-diagram positive comparison for an algebraic closure must specify compatible analytic continuation of every finite extension. The mere availability of finite-level paths does not prove it.
3. “Countable,” “finitely generated over the algebraic part,” and “finite transcendence degree” are different hypotheses, with different conclusions here.
4. A positive result for chosen embeddings is a positive result for different complex places only after checking the conjugation quotient. Fixing `i` while moving another element makes that check immediate in these constructions.
5. Any historical claim attached to “15:221” or “15:223” should be checked against the original text and its intended category independently. The proofs establish only the precise mathematical interpretations stated in the packet.

The report, source/exposure record, and audit metadata are frozen together by the SHA256 manifest in this directory before any supplied-proof comparison.
