# Independent statement-only check: surface reduction

## Status and exposure declaration

- Agent: `/root/surface_blind`.
- Date: 30 November 2026.
- Model identity supplied in the assignment: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode. A numerical effort setting was not exposed.
- Task: independently prove or refute the single supplied equivalence, including its fixed-field assertion and all simultaneous geometric and numerical requirements.
- Proof exposure before this report was frozen: **none**. I did not open the input bundle, `/workspace/scratch/965af167b71f/base`, another worker's record, a prior-run note, or a root proof. The only root follow-ups received before freezing concerned temporary disk-space management and contained no mathematical information.
- Permitted outside exposure: public search results and primary mathematical sources listed in `source_manifest.json` and `exposure_log.md`. Broad searches also exposed incidental snippets; none is being silently treated as a checked theorem.
- External source originals and extracted source text are outside the output tree, in `/tmp/VOL_III_A_MOTIVES_surface_blind_sources`.
- This report is a proof-construction record, not a review of an attached proof or a claim that the Tate conjecture has been proved.

## Verdict

**The statement is true as formulated.** I obtained an independent argument preserving the original finite field, valid also in characteristics 2 and 3, and imposing all the requested conditions at once. I found no need to weaken a hypothesis or change the quantifiers.

The substantial published reduction used is Yuan's fixed-finite-field reduction to surfaces with `H^1(O)=0`. The additional construction uses the Hilbert square, its finite geometric universal étale cover, two successive ample sections, and an explicit incidence-correspondence calculation. The cover's coherent `H^1` requires an argument; geometric simple connectedness alone would not supply it in positive characteristic. A characteristic-independent argument is given below.

The numerical tail is obtained on the same testing surface used in the Tate reduction. It is not a separate novelty claim.

## 1. Precise external inputs checked

The exact retrieved files and SHA-256 values are in `source_manifest.json`.

1. **Xinyi Yuan, _Positivity of Hodge bundles of abelian varieties over some function fields_, arXiv:1808.03960v1, 12 August 2018.** Theorem 1.6 in §1.4, and its proof in §4.2. This explicitly fixes one finite field. The TeX source has the theorem at lines 371–375 and the proof at lines 2034–2145 of the retrieved extraction. His convention in §1.6 makes a variety geometrically integral. Published as Compositio Mathematica 157 (2021), 1964–2000; the publisher landing page was checked, but the mathematical text used here is the identified arXiv source. URLs:

   - <https://arxiv.org/abs/1808.03960v1>
   - <https://arxiv.org/html/1808.03960v1>
   - <https://arxiv.org/src/1808.03960>

   The source contains an evident coefficient typo `Q_p` on the domain of the displayed ℓ-adic cycle map. This is not used as a change of coefficients. The intended divisor Tate assertion is clear from the target, terminology and Artin–Tate comparison. The fixed-ℓ application is explained in §2 below.

2. **Indranil Biswas and Amit Hogadi, _On the fundamental group of a variety with quotient singularities_, arXiv:1311.6086v1, 24 November 2013.** Theorem 1.1, Theorem 1.2 and, most directly, **Corollary 1.3**. Corollary 1.3 identifies the étale fundamental group of the Hilbert scheme of at least two points on a smooth projective surface over an algebraically closed field with the abelianization of the surface's fundamental group. There is no characteristic restriction. Published in IMRN 2015(5), 1421–1444. URLs:

   - <https://arxiv.org/abs/1311.6086v1>
   - <https://arxiv.org/html/1311.6086v1>
   - <https://arxiv.org/src/1311.6086v1>

3. **John Fogarty, _Algebraic families on an algebraic surface_, American Journal of Mathematics 90 (1968), 511–521.** Proposition 2.3 and Theorem 2.4, printed page 517; Corollary 2.6, printed page 518. These establish the connected smooth Hilbert scheme and Hilbert–Chow birational morphism. The construction preceding Proposition 2.3, printed pages 516–517, also describes the Chow form of the associated zero-cycle. The PDF was inspected at these exact locators. The characteristic-independent local Hilbert-square description used below is additionally checked directly in §4.

   - <https://pi.math.cornell.edu/~mike/7670-fa20/references/fogarty-1968.pdf>
   - DOI: <https://doi.org/10.2307/2373541>

4. **Bjorn Poonen, _Bertini theorems over finite fields_, arXiv:math/0204002v1, 29 March 2002; published Annals of Mathematics 160 (2004), 1099–1127.** Theorem 1.1. The author-hosted August 31, 2004 PDF was also opened and the theorem checked on PDF page 2. The positive limiting density gives smooth sections of every sufficiently large degree for a fixed projective embedding. Only smoothness is taken from this theorem; geometric connectedness of the ample sections follows separately.

   - <https://arxiv.org/abs/math/0204002v1>
   - <https://arxiv.org/src/math/0204002>
   - <https://math.mit.edu/~poonen/papers/bertini.pdf>

5. **SGA 2, Exposé XII, Corollaire 3.5**, in Yves Laszlo's recomposed and annotated edition. Printed page 120, original marginal page 152, PDF page 128 (zero-based page index 127). I checked both extracted text and the rendered page: the relevant depth bound is `≥3`, and regular local rings satisfy the purity requirement. Hence an ample smooth divisor in a smooth projective variety of dimension at least 3 induces an isomorphism on geometric étale fundamental groups. The same corollary gives connectedness.

   - <https://www.cmls.polytechnique.fr/perso/laszlo/sga2/sga2-smf.pdf>

The remaining ingredients are standard foundational properties used explicitly rather than unverified recalled specialized results: Kummer and Artin–Schreier sequences; finite generation of the Néron–Severi group; finite étale covers and the fundamental group; cohomology and intersection formulas for blowups along smooth centers; Serre duality and Serre vanishing; projection formulas; adjunction; and surface Riemann–Roch.

## 2. Reduction to a surface with vanishing coherent H^1

Write `T_ℓ(V)` for exactly the surjectivity assertion in the assignment. The forward implication in the proposed equivalence is immediate, since the testing surfaces are among all smooth projective geometrically integral surfaces over `k`.

For the reverse implication, Yuan's Theorem 1.6 reduces the problem, over the same field `k`, to establishing `T_ℓ(S)` for every smooth projective geometrically integral surface `S/k` with `H^1(S,O_S)=0`.

One must justify using Yuan's formulation for a single specified prime. For surfaces over finite fields, divisor Tate at one prime is equivalent to the usual pole-order formulation and hence to divisor Tate at every other prime. Here is the relevant linear-algebra reason, so this is not a hidden extra conjecture. If the fixed subspace of `H^2(1)` is generated by divisor classes, its intersection form is nondegenerate: the Néron–Severi form is nondegenerate by the Hodge index theorem, and the fixed subspace of the finite Galois action on that lattice remains nondegenerate. Therefore Frobenius cannot have a nontrivial Jordan block at eigenvalue 1. The dimension of its fixed space is then the multiplicity of 1 in its characteristic polynomial. That multiplicity is independent of ℓ, as is the rank of divisors over `k`; the cycle map is injective on the rational Néron–Severi group. This gives the stated equivalence. One can also read Yuan's §4.2 through the Artin–Tate/BSD comparison at the chosen prime.

Fix such an `S` for the rest of the construction.

## 3. A finite geometric fundamental group and descent of its cover

Let

`G = π_1^et(S_bar)^ab`.

This is a **finite abelian group of order prime to p**. Indeed, vanishing `H^1(O_S)` forces the identity component of the Picard scheme to be trivial, including its infinitesimal tangent space. Thus `Pic(S_bar)=NS(S_bar)` is finitely generated. For every prime `r≠p`, the Kummer sequence identifies the `r`-power characters of `G` with the corresponding torsion in `Pic(S_bar)`, so the prime-to-`p` part of `G` is finite. The Artin–Schreier sequence injects `H^1_et(S_bar,F_p)` into `H^1(S_bar,O)=0`; hence `G` has no nontrivial `p`-quotient. This proves the assertion.

Put `M = Hilb^2(S)`. By Fogarty it is a smooth projective geometrically integral fourfold; by Biswas–Hogadi Corollary 1.3,

`π_1^et(M_bar) = G`.

There is a finite étale cover `f:Z→M` **defined over k**, of degree `e=|G|`, whose geometric base change is the universal cover. No rational point on `M` is needed. The arithmetic exact sequence has finite kernel `G` and quotient `Gal(k_bar/k)=Zhat`. Choose an element above a topological generator of `Zhat`. Its powers give a continuous section `Zhat→π_1(M)`. The section image is an open subgroup of index `|G|` intersecting `G` trivially, and the corresponding connected finite étale cover is geometrically connected and geometrically simply connected. It is projective and smooth because it is finite étale over `M`.

This is a fixed-field construction. The intermediate geometric description in the next section is used to compute a geometric invariant; it does not extend the constants of the final cover.

## 4. The coherent H^1 of the cover, including characteristic 2

It would be incorrect to infer `H^1(Z,O_Z)=0` merely from `π_1(Z_bar)=1`. The following calculation supplies the missing assertion.

Work temporarily over `k_bar`. Let `T→S_bar` be the connected maximal abelian étale cover with group `G`. Let `B'` be the blowup of `T×T` along the disjoint graphs of all elements of `G`. It is the pullback of

`B = Bl_Δ(S_bar×S_bar)`

along the étale `G×G`-cover `T×T→S_bar×S_bar`. The group

`W=(G×G)⋊<σ>`

acts on `B'`, with `σ` interchanging the two factors. Define

`H = { (g,g^(-1)) : g∈G } ⋊ <σ>`.

It is the kernel of the homomorphism `W→G` given by multiplication of the two `G` coordinates.

The usual Hilbert-square description gives `B/<σ>=M_bar`. It is valid in characteristic 2, as is seen on a standard local chart: a length-two subscheme of an étale affine plane chart is given by

`(y-cx-d, x^2+a x+b)`.

Its universal family has coordinates `(x,a,c,d)` after eliminating `b`. On the ordered blowup chart put `x_2=x_1+t`, `y_2=y_1+ct`; the correspondence is

`a=-2x_1-t`, `b=x_1(x_1+t)`, `d=y_1-cx_1`.

These formulas identify the universal family with the blowup in every characteristic. The swap sends `(x_1,y_1,t,c)` to `(x_1+t,y_1+ct,-t,c)`; it fixes the exceptional divisor pointwise even when `p=2`.

Every stabilizer of the `W`-action on `B'` lies in `H`: an element without a swap can fix a point only if it is the identity; a swap element can fix a point only if its two group coordinates multiply to 1. Therefore the residual `G=W/H` action on `B'/H` is free. Consequently

`B'/H → M_bar`

is a connected étale cover of degree `|G|`, so it is isomorphic to `Z_bar`.

The blowup formula and coherent Künneth give

`H^1(B',O) = H^1(T,O) ⊕ H^1(T,O)`.

The anti-diagonal copy of `G` projects onto `G` in both factors. Since `|G|` is invertible in `k_bar`, averaging and étale descent give

`H^1(T,O)^G = H^1(S_bar,O)=0`.

It follows that `H^1(B',O)^H=0`.

There remains a potential wild-quotient issue when `p=2`, since `|H|` need not be invertible. It is resolved by the following elementary injectivity argument. If a finite group `H` acts on a proper connected variety `V` with `H^0(V,O)=k_bar`, and is generated by elements having fixed geometric points, then

`H^1(V/H,O) → H^1(V,O)`

is injective. Represent a kernel class by a `G_a`-torsor. Its pullback to `V` is trivial, so choose a section. The differences between its translates are constants `c_h∈k_bar`; they form a homomorphism `H→(k_bar,+)`. An element having a fixed point has `c_h=0`, by evaluating there. Hence all constants vanish. The section is invariant and descends to the quotient because the torsor is affine over the quotient and the quotient structure sheaf is the invariant subsheaf. The original class is zero.

Here each element `(g,g^(-1))σ` has fixed points on the exceptional divisor above the graph `x_1=g x_2`. On the normal bundle its action is multiplication by `-1`, so it fixes the projectivized normal bundle in every characteristic. These elements generate `H`. Apply the injectivity argument to `B'→B'/H`. Since the image is contained in the zero invariant subspace computed above,

`H^1(Z_bar,O)=0`, hence `H^1(Z,O_Z)=0`.

This step uses no assumption `p>2` or `p>3`, and no assertion that arbitrary wild quotients preserve coherent cohomology by averaging.

## 5. An incidence correspondence that detects every degree-two class

Return to `k`. Let `q:B=Bl_Δ(S×S)→M` be the universal degree-two family, and let `r_1,r_2:B→S` be the ordered projections. Define the algebraic correspondence

`j=q_*r_1^*: H^2(S_bar,Q_ℓ(1))→H^2(M_bar,Q_ℓ(1))`.

Because `q` is a generically Galois finite flat double cover with swap involution,

`q^*j(α)=r_1^*α+r_2^*α`.

This identity holds with rational ℓ-adic coefficients also for `ℓ=2` and in characteristic 2 (subject to `ℓ≠p`).

Choose a very ample divisor `h` on `S`. Let `E` be the exceptional divisor of `B`, and let `β=q_*E`, viewed as a Cartier divisor on smooth `M`. The cycle trace formula gives

`q^*β=2E`.

Using `β` in this form avoids the false identification of the reduced exceptional divisor with twice a class in every characteristic: in characteristic 2 its multiplicities behave differently. The class `j(h)` is the norm of the pulled-back line bundle and is pulled back from an ample Chow line bundle on `Sym^2(S)`. The line bundle `O_M(-β)` is relatively ample for Hilbert–Chow: its degree on the exceptional `P^1` is 2. Therefore, for a sufficiently large integer `a`,

`A=a j(h)-β`

is ample, and

`q^*A = a(h_1+h_2)-2E`.

Take `a` larger if necessary so that `a^2(h^2)-8>0`. Replace `A` by a positive multiple as needed to make its pullback `L=f^*A` very ample on `Z`. After this replacement write

`q^*A = a(h_1+h_2)-bE`,

where `a,b` are positive integers and

`c=a^2(h^2)-2b^2>0`.

For any two classes `α,γ∈H^2(S_bar,Q_ℓ(1))`, the blowup identities

`(Bl_Δ)_*E=0`, `(Bl_Δ)_*(E^2)=-[Δ]`

give the explicit pairing

`∫_M j(α)j(γ)A^2 = c∫_S αγ + 2a^2(∫_S αh)(∫_S γh).`  (★)

To check the coefficient: the nonexceptional part of the integral before division by `deg(q)=2` is `2a^2(h^2)(αγ)+4a^2(αh)(γh)`; the `E^2` term is `-4b^2(αγ)`. The terms linear in `E` push forward to zero. Thus (★) has exactly the displayed coefficients.

This is a direct correspondence calculation. It does not assume an unproved Lefschetz standard conjecture or a general assertion that Tate for an ample surface section automatically descends to an arbitrary higher-dimensional variety.

## 6. The testing surfaces and descent of Tate

Poonen's theorem produces, for sufficiently large `m`, a smooth divisor `V∈|mL|` on `Z` over `k`. Choose `m` sufficiently large that the coherent restriction also preserves `H^1=0`; this follows from the exact sequence for `O_Z(-mL)` by Serre duality and Serre vanishing. Geometric connectedness and the geometric fundamental-group isomorphism follow from SGA 2. Thus `V` is a smooth projective geometrically integral threefold with

`π_1(V_bar)=1`, `H^1(V,O_V)=0`.

Fix this `V`. For every sufficiently large `d`, Poonen gives a smooth surface

`Y_d ∈ |dL|_V|`

over `k`. The same connectedness, fundamental-group and coherent-cohomology arguments give

`π_1((Y_d)_bar)=1`, `H^1(Y_d,O)=0`.

Let `i:Y_d→Z` be the inclusion and set `u=i^*f^*j`. The transpose algebraic correspondence gives

`v=r_{1*}q^*f_*i_*:H^2((Y_d)_bar,Q_ℓ(1))→H^2(S_bar,Q_ℓ(1))`.

Since `[Y_d]=md L^2` on `Z`, formula (★) and projection formulas yield

`vu(α)=e md [c α + 2a^2(α·h)h].`  (★★)

All correspondences here are defined over `k` and take divisor classes to divisor classes. If `α` is Frobenius invariant and `T_ℓ(Y_d)` holds, then `u(α)` is the class of a `Q_ℓ`-linear combination of divisors on `Y_d`. Its image under `v` is algebraic on `S`. The second term of (★★) is already algebraic, and the scalar `e md c` is nonzero. Consequently `α` is algebraic on `S`. We have proved

`T_ℓ(Y_d) ⇒ T_ℓ(S)`.

No finite extension of constants, nor Tate over such an extension, is invoked at this step.

## 7. All numerical and canonical requirements on the same Y_d

Write `D=L|_V`, and put `κ=K_V`. Adjunction and the tangent exact sequence give

`K_{Y_d}^2 = d^3D^3 + 2d^2 κD^2 + d κ^2D`,

`c_2(Y_d) = d^3D^3 + d^2 κD^2 + d c_2(V)D`.

The leading coefficient `D^3` is strictly positive. It follows that

`c_2(Y_d)>0` eventually, `K_{Y_d}^2→∞`, and `K_{Y_d}^2/c_2(Y_d)→1`.

Furthermore, `K_V+dD` is very ample for all sufficiently large `d`, so its restriction `ω_{Y_d}` is very ample. By surface Riemann–Roch and `H^1(Y_d,O)=0`,

`p_g(Y_d) = [K_{Y_d}^2+c_2(Y_d)]/12 - 1 = (D^3/6)d^3+O(d^2)`,

which also tends to infinity. Therefore one sufficiently large `d` satisfies simultaneously

`ω_{Y_d}` very ample, `K_{Y_d}^2≥N`, `p_g(Y_d)≥N`, `c_2(Y_d)>0`, and `|K_{Y_d}^2/c_2(Y_d)-1|<ε`.

Poonen supplies smooth sections after every sufficiently large lower bound, so there is no conflict between these asymptotic requirements and working over the fixed finite field.

It is important that the threefold `V` is fixed before `d` grows. Letting both divisors in a fourfold grow at the same rate would give a different leading Chern ratio and would not establish the requested limit 1.

The assumed Tate statement for the prescribed class of surfaces now applies to this `Y_d`. By (★★), it gives Tate for `S`, and by Yuan's reduction it gives Tate for every smooth projective geometrically integral surface over the original `k`.

## 8. Checks, failed shortcuts and remaining limitations

The following points were actively checked rather than omitted:

- The geometric abelian fundamental group is finite and prime to `p`; vanishing rational `H^1_et` by itself would not suffice.
- The geometric universal cover descends over a finite field without requiring a rational point.
- A simply connected variety can have nonzero coherent `H^1` in positive characteristic. Section 4 supplies the needed proof here.
- The wild order-two quotient is handled with the fixed-point/`G_a`-torsor argument, not illegal averaging in characteristic 2.
- The reduced Hilbert-square boundary must not be assigned a characteristic-independent multiplicity. Using `β=q_*E` gives the uniform identity `q^*β=2E`.
- Tate descends through an explicit degree-two correspondence with a computed nonzero scalar; no standard-conjecture assumption is concealed.
- The final increasing-degree section is taken inside a fixed threefold, giving the exact Chern ratio 1 required by the statement.
- The geometric conditions, very ample canonical bundle, lower bounds, positive `c_2` and slope interval are all realized on this same final surface.

**Exact unresolved gaps:** none identified in this independent derivation. This conclusion relies on the verified external theorems listed in §1 and on the foundational algebraic-geometric identities explicitly used above. It does not certify the correctness of any proof that I have not seen, does not assess originality, and does not prove the Tate conjecture itself.

## 9. Freeze protocol

This report and its supporting metadata are to be frozen by recording their SHA-256 values in `FROZEN.json` before any comparison with another proof. Any later mathematical amendment should be a separately named, explicitly post-exposure record; this file should remain unchanged after freezing.
