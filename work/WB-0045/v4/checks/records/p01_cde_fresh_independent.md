# Paper01: independent reconstruction of statements C, D, and E

## 0. Independence, scope, and verdict

**Frozen independent reconstruction; 6 December 2026.** The mathematical input supplied by the manuscript was only `/workspace/scratch/26bba572f9b0/tmp/p01_main_cde_statements_only.tex`. I have not opened the manuscript proofs, a manuscript PDF, another reviewer's proof, or a root audit record. This file is written before any such exposure. The parent supplied two bibliographic leads, Jaffe's *Picard groups of singular varieties* and Bhatt–Scholze's *Projectivity of the Witt vector affine Grassmannian*, and subsequently asked that the uniformity and strict-local descent in my proposed formal Picard argument be made explicit. Those disclosures are recorded; neither supplied a manuscript argument. In researching the first lead I independently found the more directly applicable Jaffe result recorded below. No Bhatt–Scholze descent theorem is used here.

The runtime identifies this instance as GPT-6 Astra Pro. The numerical reasoning-effort setting is not exposed to this instance. This record makes no stronger claim about that setting.

**Assessment.** I reconstruct proofs of C, D, and E, including the direction from the surface Tate hypothesis to finite generation of the *whole* localized Brauer quotient on arbitrary finite-type bases and then of the *whole* localized abelian-torsor group. The main additional argument is the uniform relative-Picard injection in §5. It is proved here, rather than invoked as an unidentified published theorem. No remaining mathematical gap was identified in this reconstruction. This is a fresh proof attempt, not a claim that a second person has checked every step of this new argument.

The points requiring the most scrutiny in a comparison are:

1. The single thickness in §5 is uniform in line bundles and étale localization.
2. Formal triviality is descended to an actual trivialization over a strict henselization, rather than confused with étale-local triviality.
3. Alteration degrees are **not** inverted in `Z[1/p]`. Their prime-to-p factors give bounded torsion kernels, which are finite for a separate reason.
4. The simultaneous-prime smooth-open argument uses Katz–Lang and an integral intersection matrix. Separate finiteness for each prime would not suffice.
5. The proof of E retains nontorsion classes in `H^1(S,A)`; §9 gives a concrete source of them.

Put `R=Z[1/p]`, `D=(Q/Z)[p']`, `U(S)=Γ(S,O_S^×)`, `B(S)=H^2_et(S,G_m)⊗R`, and `C(S)=im(U(S)⊗D→B(S))`, with exactly the Frobenius/cup convention in the supplied statement. `Br(S)` denotes the torsion subgroup of `H^2_et(S,G_m)` when the latter need not be torsion.

## 1. Published inputs and exact locators

The following are used with their stated hypotheses. A verified preprint locator is distinguished from published numbering where necessary.

| Input | Exact locator and scope used |
|---|---|
| Picard finite generation after `1/p` | Jaffe (1997), *Coherent functors, with application to torsion in the Picard group*, published Theorem 9.6. The text actually opened was [arXiv:alg-geom/9410009v1](https://arxiv.org/pdf/alg-geom/9410009), **Theorem 10.11, printed p. 43**, with the convention “arbitrary noetherian scheme” on p. 3. For every finite-type `F_p`-scheme `X`, `Pic(X)≅H⊕⊕_{n≥1}F`, with `H` finitely generated and `F` a finite p-group. Thus `Pic(X)⊗R` is finitely generated without regularity, reducedness, or separatedness. Proposition 10.8, p. 42, also supplies finite generation of units on reduced finite-type `Z`-schemes. |
| Good alterations | de Jong (1996), [*Smoothness, semi-stability and alterations*](https://www.numdam.org/item/PMIHES_1996__83__51_0.pdf), **Theorem 4.1, p. 66**, with Remark 4.2. Applied to a proper compactification and its boundary, it supplies a proper generically finite alteration whose open source has a smooth projective compactification with strict normal-crossing boundary, after a finite constant extension if needed. No claim about inverting its degree is part of this input. |
| Divisor-class retraction and surface reduction | Kahn (2023), [*Sur la conjecture de Tate pour les diviseurs*](https://arxiv.org/pdf/2205.05287), **Lemma 2, preprint p. 4**, and **Theorem 2, pp. 8–9**. The first gives a Galois-equivariant retraction of the divisor-class subspace for a smooth projective variety; the second reduces divisor Tate to smooth projective surfaces over the prime field. The surface reduction is a deep input, not a naive weak-Lefschetz argument. |
| Uniform prime-to-p geometric Brauer finiteness | Qin (2024), [*On the Brauer groups of fibrations*](https://link.springer.com/article/10.1007/s00209-024-03487-8), **Theorem 1.9, second bullet**. Divisor Tate for all smooth projective varieties over `F_p` implies finiteness of `Br(X_{K^s})^{G_K}[p']` for every smooth projective X over every finitely generated `K/F_p`. Only the finite-field special case is used. |
| Simultaneous-prime arithmetic characters | Katz and Lang (1981), [*Finiteness theorems in geometric classfield theory*](https://web.math.princeton.edu/~nmk/old/AbsFinThm.pdf), **Theorem 1, printed p. 295** (PDF page 11 including cover). For smooth geometrically connected `V/k` with k finite, `ker(π_1(V)^ab→G_k^ab)` is the product of a finite group and a pro-p group. Thus `H^1(V,D)/H^1(k,D)` is finite. |
| Lang–Néron | Conrad (2006), [*Chow's K/k-image and K/k-trace, and the Lang–Néron theorem*](https://virtualmath1.stanford.edu/~conrad/papers/Kktrace.pdf), **Theorem 7.1 and Corollary 7.2, author PDF p. 23**. The first assumes `K/k` finitely generated and regular; the second gives Mordell–Weil finite generation over a field finitely generated over its prime field. |
| Open-variety weights | Deligne (1980), *La conjecture de Weil II*, **Corollary 3.3.5**, printed p. 206. Only the consequence that `H^1(V_bar,Q_l)` for smooth `V/F_q` has weights at least 1 is needed. Kahn's opened proof records the relevant boundary-weight application in Proposition 2. |
| Birational morphisms as blowups | EGA III_1, **Proposition 2.3.5 and Corollary 2.3.6**, printed pp. 106–107. An integral projective birational morphism is the blowup of a coherent fractional ideal; if the base has an ample invertible sheaf, an ordinary coherent ideal suffices. Our base is affine. These exact statements were read in the supplied EGA source. |
| Uniform Serre vanishing | EGA III_1, **Theorem 2.2.1(ii)**, printed p. 100: proper morphism, relatively ample invertible sheaf, fixed coherent sheaf. |
| Formal full faithfulness | EGA III_1, **Corollary 5.1.3 and following paragraph; Theorem 5.1.4**. Coherent sheaves and their maps on a proper scheme over an adic noetherian ring are determined by completion. Applied after completing a strict henselization. |
| Stein factorization | EGA III_1, **Theorem 4.3.1**, flat base change, and the geometric-fibre version. The finite Stein factor is a universal homeomorphism when the original geometric fibres are connected. |
| Finite pushforward | [Stacks Project, §59.55, Proposition 59.55.2](https://stacks.math.columbia.edu/tag/03QN): finite pushforward is exact for **all** abelian étale sheaves. Lemma 59.55.1 identifies global sections on a strictly henselian local scheme with the closed geometric stalk. |
| Moving curves | [Stacks Project, Lemma 43.24.3, Tag 0B1U](https://stacks.math.columbia.edu/tag/0B1U), with the finite-collection form of the same proof; alternatively Fulton, *Intersection Theory*, §11.4. Apply over the algebraic closure, then define the finitely many cycles and rational equivalences over a finite extension. |
| Relative Picard and `φ_L` | Poonen and Rains (2011), [*Self cup products and the theta characteristic torsor*](https://arxiv.org/pdf/1104.2105), **§3.1, equation (13), preprint p. 6**. For any abelian scheme the kernel of `Pic_{A/S}→Hom(A,A^∨)`, `L↦φ_L`, is `A^∨`. Only this kernel statement on the étale site is needed, not fppf surjectivity transferred without justification. |
| Relative curve Brauer vanishing | Grothendieck, *Le groupe de Brauer III*, **Corollary 3.2**; the application `R^2f_*G_m=0` is recalled in Qin (2024), **§1.3**, for curves. Used only over the regular curve bases in the converse, not asserted for general singular bases. |

Other standard inputs are Kummer, Hochschild–Serre, finite cohomology for finite prime-to-p étale coefficients, purity/residues on regular schemes, global reciprocity for curves over finite fields, Néron–Severi finite generation and numerical/algebraic equivalence up to torsion for divisors, and ordinary Bertini over an algebraic closure. Finite-coefficient finiteness follows from SGA 4½, *Théorèmes de finitude*, **Théorème 1.1**, and Hochschild–Serre; a finite affine cover and Mayer–Vietoris give the nonseparated case. Ancillary classical inputs are sometimes cited at this standard-theorem level rather than assigned an invented pinpoint. The nonstandard all-base step is proved in full below.

## 2. Elementary algebra and the arithmetic-unit subgroup

### 2.1. Torsion after localization and finite n-torsion

For every abelian group M, the torsion subgroup of `M⊗R` is naturally `M[p']`. Indeed, p-primary torsion is killed by localization and prime-to-p torsion maps injectively. If `x/p^a` is torsion in `M⊗R`, some nonzero integer n and some `b≥0` satisfy `p^b n x=0`; hence x is torsion. Decompose x into its p-primary and prime-to-p parts.

If C is a divisible subgroup of an abelian group B, then `B[n]→(B/C)[n]` is surjective. A representative x of an n-torsion quotient class has `nx∈C`; choose `c∈C` with `nc=nx` and replace x by `x-c`.

For every finite-type `F_p`-scheme S and n prime to p, Kummer and finite-coefficient finiteness give `|H^2_et(S,G_m)[n]|<∞`. The domain of the unit cup map is divisible, so C(S) is divisible. Consequently

`|(B(S)/C(S))[n]| < ∞.                                    (2.1)`

This converts kernels killed by an alteration degree into finite groups. It does not assert finiteness of the entire prime-to-p torsion subgroup before Tate.

### 2.2. Units modulo p-primary groups

For reduced finite-type `S/F_p`, U(S) is finitely generated (Jaffe, Proposition 10.8). One can also prove this by restricting injectively to finitely many dense normal affine opens, one in each irreducible component. On a normal projective compactification of each open, the divisor of a unit is supported on the finite boundary-divisor set. The kernel consists of constants in finite fields; hence units modulo a finite subgroup embed into a finite free divisor lattice.

For a nilpotent thickening the kernel sheaf on units is `1+I`, killed by a fixed p-power since `(1+x)^{p^a}=1+x^{p^a}`. Both the kernel and cokernel on global units are therefore p-primary of bounded exponent. In particular `U(S)⊗R` is finitely generated, and `U(S)⊗D≅D^{r(S)}`, where `r(S)=dim_Q(U(S)⊗Q)` is finite. Nilpotent units cause no prime-to-p or rational ambiguity.

### 2.3. The cup map has finite kernel

**Lemma.** For every finite-type `F_p`-scheme S, `c_S:U(S)⊗D→B(S)` has finite kernel.

**Proof.** Reduce to S reduced. Use the normal affine opens and compactifications of §2.2. Choose finitely many divisorial valuations `v_1,…,v_t` for which `u↦(v_i(u))` on `U(S)/tors` has full rank. Vanishing of every divisor makes a unit constant on every component; those constants belong to finite fields, which proves this rank assertion.

Let `d_i` be the degree over `F_p` of the constant field in `κ(v_i)`. The residue of the cyclic cup is

`∂_{v_i}(χ_n∪δ_n(u)) = v_i(u) χ_n|_{κ(v_i)}`,

up to the single convention-dependent sign. To verify the formula, write `u=π^a v` in a henselian discrete valuation ring. The unit term is unramified with residue zero; the uniformizer cup has residue the unramified character. Thus the relevant map on constant characters multiplies by `d_i` on D before injecting into `H^1(κ(v_i),D)`.

In a basis of the free unit lattice, the composite of c_S with these residues is the valuation matrix with its rows multiplied by `d_i`. It has full column rank. Smith normal form makes its kernel on `D^{r(S)}` finite. Therefore the kernel of c_S is finite. ∎

### 2.4. The sharp rational-units criterion, unconditionally

For every finite-type morphism `f:X→S`, independently of Tate,

`f^*C(S)=C(X) ⇔ U(S)⊗Q→U(X)⊗Q is onto.                   (2.2)`

If the rational map is onto, its cokernel is torsion. Tensoring that cokernel with D gives zero, so the map on `U⊗D` and then on cup images is onto.

Conversely, if cup images agree, the quotient `(U(X)⊗D)/im(U(S)⊗D)` is a quotient of the finite kernel of c_X. It is finite and divisible, hence zero. Smith normal form on the finite-rank unit lattices now makes the rational map onto. This proves precisely the stated criterion, including primes dividing finite unit-lattice indices.

### 2.5. A gluing observation

Suppose a diagram gives middle exactness of `U(S)→U(Y)⊕U(Z)→U(E)` and the cohomological segment

`Pic(E)→H^2(S,G_m)→H^2(Y,G_m)⊕H^2(Z,G_m)→H^2(E,G_m)`.

If `B(Y)/C(Y)` and `B(Z)/C(Z)` are finitely generated over R, then so is `B(S)/C(S)`. Here is the divisible-group detail. Remove bounded p-primary unit groups; all the remaining unit groups are finitely generated. Tensoring their middle-exact sequence with D has finite middle homology: break it into short exact sequences and use that `Tor_1(F,D)` is finite for finitely generated F. Finite cup kernels then give

`ker(C(Y)⊕C(Z)→C(E))/im C(S)` finite.

Thus the kernel of the map from `B(S)/C(S)` to `(B(Y)/C(Y))⊕(B(Z)/C(Z))` is an extension of a quotient of `Pic(E)⊗R` by a finite group. Jaffe controls the first; the image is a submodule of a finitely generated module over the noetherian ring R. This proves the observation. It applies to conductor and two-open Mayer–Vietoris sequences below.

## 3. Proof of C: rational Kummer splits on every base

Fix `k=F_q`, `Γ=Gal(k_bar/k)`, and `l≠p`.

### 3.1. The section lattice and its completion

Put `M=A(S_bar)`. On a reduced base, restriction to the generic points of its finitely many components is injective, because A is separated. A nilpotent thickening adds only a group killed by a fixed p-power: filter by square-zero ideals, whose section kernels are additive groups of Lie-algebra sections. The cokernels in reduction are likewise killed by a fixed p-power, from cohomology of those kernels.

The function field of a geometrically integral component over k_bar is a finitely generated regular extension of k_bar. Lang–Néron makes its rational-point group modulo the image of the trace's k_bar-points finitely generated. Every k_bar-point of an abelian variety is torsion: both the variety and the given point are defined over a finite field. Hence the generic rational-point group modulo all its torsion is finitely generated. Restriction proves

`M/M_tors` is a finite free abelian group.                  (3.1)

Also M[l] is finite: prime-to-p torsion in an abelian scheme is finite étale, and a section on a connected component is determined by one geometric fibre. Thus `M[l^∞]` is a finite direct sum of `Q_l/Z_l` and a finite group; its l-adic completion is finite. Other primary torsion is l-divisible. Split (3.1) as abstract abelian groups to obtain the natural isomorphism

`M⊗_Z Q_l ≅ M_l^∧⊗_{Z_l}Q_l`.                            (3.2)

The finite-dimensional space `N=M⊗Q_l` has finite Γ image: choose finitely many sections spanning it and a finite field extension defining all of them. The generic-point argument over the ground field, using Conrad's Corollary 7.2, also makes `A(S)⊗R` finitely generated. Finally

`A(S)⊗Q_l ≅ N^Γ`.                                       (3.3)

For surjectivity, express an invariant vector using sections defined over one finite extension and average/norm, dividing its degree in Q_l. No integral surjectivity is asserted.

### 3.2. Divisor classes split on a smooth separated variety

**Lemma.** For smooth separated finite-type `Y/k`, `Pic(Y_bar)⊗Q_l→H^2(Y_bar,Q_l(1))` is injective and has a Γ-equivariant retraction.

**Proof.** First take `Y=Z\D` with Z smooth projective and D strict normal crossing. Divisor localization gives `⊕Z[D_i]→Pic(Z_bar)→Pic(Y_bar)→0`. The k_bar-points of the reduced Picard variety are torsion, so rational Picard classes are rational Néron–Severi classes. Kahn's Lemma 2 retracts `H^2(Z_bar,Q_l(1))` Γ-equivariantly onto them, using the nondegenerate pairing of divisors with algebraic 1-cycles. It fixes the boundary span and descends after quotienting by that span.

Remove the double-intersection locus of D from Z. Codimension at least two makes this leave H² unchanged. The remaining boundary components `D_i^o` are disjoint smooth opens. Localization injects the cokernel of `H^2(Z_bar,Q_l(1))→H^2(Y_bar,Q_l(1))` into `⊕H^1(D_i,bar^o,Q_l)`, of weights at least 1. The former proper H² has weight 0. Disjoint Frobenius spectra split this extension by primary decomposition for the Frobenius operator. Combine with the divisor retraction.

For general Y, compactify and apply de Jong to obtain a proper generically finite `π:Y'→Y`, where Y' is such a good open. Rational Picard pullback is injective: proper pushforward of divisor classes, or field norm on principal divisors, makes pushforward after pullback multiplication by the generic degree; both schemes are regular. Its image in `Pic(Y'_bar)⊗Q_l` is a Γ-stable subspace of a finite-dimensional representation with finite Γ action, so Maschke gives a Γ-equivariant projection onto it. Compose cohomological pullback, the retraction for Y', this projection, and inverse Picard pullback. If constructions were made after a finite constant extension, average the retraction over its finite Galois group. ∎

Only the algebraic subspace has been made semisimple. No semisimplicity conjecture for the complementary cohomology representation appears.

### 3.3. Extracting Kummer by multiplication eigenvalues

First suppose S smooth separated. Put `f:B=A^∨→S`, with zero section, and choose an integer `m>1`. On `R^j f_*Q_l(1)`, `[m]^*` is multiplication by `m^j`. Every Leray differential therefore vanishes, its source and target having different eigenvalues. In degree 2 the eigenvalues are `1,m,m²`; the m-eigenspace identifies canonically with

`H^1(S_bar,R^1f_*Q_l(1))=H^1(S_bar,V_l A)=W`.              (3.4)

This sheaf equality is the canonical duality between the Tate module of A and first cohomology of its dual.

The zero section makes `0→Pic(S_bar)→Pic(B_bar)→Pic_{B/S}(S_bar)→0` exact: the possible Brauer obstruction vanishes since pullback on H²(G_m) is split by the section. The action of `[m]^*` is 1 on the first term, m on `Pic^0_{B/S}(S_bar)=A(S_bar)`, and m² on the quotient by Pic⁰. Therefore the m-eigenspace of `Pic(B_bar)⊗Q_l` is precisely N. Apply §3.2 to the smooth separated total scheme B, project its Picard retraction to the m-eigenspace, and restrict to (3.4). This retracts Kummer Γ-equivariantly.

Compatibility here is canonical: the Poincaré line bundle on `B×_S A` associates to a section of A the corresponding degree-zero relative bundle on B; Kummer applied to this bundle and the degree (1,1) Leray edge map gives its section Kummer class. Distinct eigenvalues split the two filtrations, so no additional lift choice is involved.

### 3.4. Removing every base hypothesis

For arbitrary S choose a dense smooth affine open in each component of `S_red`, disjoint from the other components, and let V be their union, defined over k. Restriction injects `N_S→N_V`; the nilpotent kernel before rationalization is p-primary. Both representations have finite Γ image. Choose a Γ-equivariant projection `N_V→N_S`. Then

`H^1(S_bar,V_l A)→H^1(V_bar,V_l A)→N_V→N_S`

retracts Kummer by the smooth case and functoriality. No injectivity of cohomological restriction is claimed.

Kummer, finite-coefficient finiteness, and Mittag–Leffler give `0→M_l^∧⊗Q_l→H^1_cts(S_bar,V_l A)→V_lH^1(S_bar,A_bar)→0`. Use (3.2) to get exactly C's split geometric sequence.

### 3.5. Arithmetic comparison

Evaluation on finitely many closed fibres embeds `H^0(S_bar,V_l A)` into a sum of fibre Tate modules after a finite constant extension. Frobenius on an abelian-variety Tate module has no eigenvalue 1, nor does any positive power. Consequently `H^1_cts(Γ,H^0(S_bar,V_l A))=0`. Rational Hochschild–Serre and the finite field's l-cohomological dimension 1 give

`H^1_cts(S,V_l A)≅W^Γ`.                                  (3.5)

Arithmetic Kummer and (3.3), compared with invariants of the split geometric sequence, identify

`V_lH^1(S,A)≅(V_lH^1(S_bar,A_bar))^Γ`.                    (3.6)

Invariants commute with the inverse limit defining Tate modules and then with rationalization of their lattice. The right side is thus `V_l(H^1(S_bar,A_bar)[l^∞]^Γ)`.

Both torsion groups in C's restriction map have finite l-torsion, by Kummer and finite H¹ of `A[l]`. An l-primary group with finite l-torsion is of finite cotype. A map between such groups inducing an isomorphism on rational Tate modules has finite kernel and cokernel. Apply (3.6). Finally, for a finite-cotype group, finiteness is equivalent to zero rational Tate module. Arithmetic Kummer, (3.5), and the comparison give all four equivalences. The argument includes l=2 and does not assume Tate. **C is proved.**

## 4. Surface Tate and good smooth opens, uniformly in primes

### 4.1. Smooth projective varieties

Assume `T_p`. Kahn's Theorem 2 gives divisor Tate at the fixed prime `l_0` for every smooth projective variety over a finite field of characteristic p. This implies the assertion at every `l≠p`: the characteristic polynomial of Frobenius on H² is independent of l, and the rational Néron–Severi Frobenius representation is defined over Q. Its divisor subspace has a Frobenius-equivariant retraction. If the complement has no fixed vectors at l₀, it has no eigenvalue 1 there, including as a generalized eigenvalue. Thus the multiplicity of eigenvalue 1 in the l-independent characteristic polynomial is exactly the dimension of invariant divisor classes. At every other l the same equality forces surjectivity of the divisor map. Apply this after every finite constant extension.

Qin's Theorem 1.9 now gives finiteness of `Br(Y_bar)^Γ[p']` for every smooth projective `Y/k`. The kernel of `Br(Y)→Br(Y_bar)^Γ` is finite: Hochschild–Serre bounds it by `H^1(k,Pic(Y_bar))`; Lang handles Pic⁰, and a finite-action Néron–Severi lattice has finite H¹. Hence

`Br(Y)[p'] is finite for every smooth projective Y/k.       (4.1)`

This is the simultaneous-prime projective input.

### 4.2. A good open `V=Y\D`

Let Y/k be smooth projective geometrically connected and `D=∪_{i=1}^rD_i` strict normal crossing. We prove

`Br(V)[p']/C(V) is finite.                                (4.2)`

A finite constant extension can make all boundary components and finitely many auxiliary classes below defined and geometrically connected. The conclusion descends: restriction followed by norm multiplies by the finite constant degree; norm preserves the arithmetic-unit subgroup. Its kernel on the quotient is finite by (2.1). No constant degree is inverted.

Remove the double locus of D and write `D_i^o` for the resulting smooth opens. Purity injects `Br(V)/Br(Y)` into `⊕H^1(D_i^o,Q/Z)`. Katz–Lang makes the prime-to-p part of each target modulo its arithmetic-constant character subgroup D finite. Thus the subgroup of classes with all residues arithmetic constant has finite index in `Br(V)[p']`. Such a class has a residue vector `c=(c_i)∈D^r`.

Set `L=ker(Z^r→Pic(Y))`, where `(a_i)↦O_Y(Σa_iD_i)`. Divisor localization identifies L with the image of `U(V)→Z^r`. Accordingly the residue image of C(V) is `L⊗D`. The degree of k over F_p multiplies the constant character by a nonzero integer; divisibility leaves this image unchanged.

Choose finitely many 1-cycles detecting numerical equivalence on the subspace spanned by the D_i. Move them to meet the boundary properly and avoid its double locus. The moving lemma over k_bar gives this for the finite collection of boundary strata; the proof with dimension excess works for a finite collection of different dimensions as well. Define the finite resulting data over a finite extension and normalize the integral curve components. These are smooth projective curves mapping to Y, meeting only one boundary component at each boundary point. Negative cycle coefficients cause no difficulty since the relations below are linear.

Let `M=(D_i·C_j)_{j,i}` be their integer intersection matrix. Numerical triviality of a rational divisor class is algebraic triviality up to torsion; Pic⁰(Y)(k) is finite. Hence

`ker(M:Q^r→Q^s)=L⊗Q`.                                   (4.3)

Restrict a Brauer class with residue vector c to each punctured curve. Residue functoriality multiplies c_i by the local intersection multiplicity. Global reciprocity gives `Mc=0`. Normalization does not change this argument: the orders of the pulled-back Cartier divisor are the intersection numbers.

Smith normal form and (4.3) imply

`ker(M:D^r→D^s)/(L⊗D)` is finite.                         (4.4)

Indeed, saturate L. Its image on D stays the same, and the quotient lattice is free. The induced matrix has full column rank, so its kernel on D is killed by finitely many nonzero invariant factors. The kernel of all residues is the finite group in (4.1); the nonconstant-residue quotient was finite by Katz–Lang; (4.4) treats the remaining residues modulo units. This proves (4.2). Dimension 1 is the degree/global-reciprocity case, and dimension 0 is immediate. Regularity makes full `H^2(G_m)` torsion here, so `B(V)/C(V)` is finite as well.

## 5. Central all-base lemma: one thick exceptional divisor controls relative Picard

This is the independent reconstruction's main technical step.

### 5.1. Precise statement

Let T be integral, normal, affine, and finite type over F_p. Let `q:Y→T` be projective birational, with Y integral and `q_*O_Y=O_T`; the latter holds when Y is normal, as in the application. Then there are a proper closed `Z_N⊂T` and `E_N=Y×_T Z_N`, both of dimension strictly less than dim T, and an injection of étale sheaves

`R^1q_*G_m → i_*R^1h_*G_m`,                              (5.1)

where `i:Z_N→T` and `h:E_N→Z_N`. If q has geometrically connected fibres, so does h.

The same **single integer N** below works for every line bundle and every étale base change. This is a relative-Picard sheaf injection, not an absolute Picard injection on arbitrary global opens.

### 5.2. A thickness independent of the line bundle

EGA III 2.3.5–2.3.6 writes q as `Bl_I(T)→T` for a nonzero coherent ideal I. If q is an isomorphism there is nothing to prove. Otherwise put `E=V(I O_Y)`, with `O_Y(-E)=I O_Y`. E is effective Cartier and `O_Y(-E)` is q-ample. Set

`Z_n=V(I^n)⊂T`,  `E_n=Y×_T Z_n=V(O_Y(-nE))`.

All are proper closed subsets of their integral ambient schemes, so their dimensions are smaller than dim T.

Apply relative Serre vanishing to the fixed proper map `E→T`, fixed sheaf O_E, and relatively ample `O_E(-E)`. There is `N≥1` such that

`R^1(E→T)_* O_E(-nE)=0` for every `n≥N`.                  (5.2)

There is no line bundle in this choice. Flat base change preserves (5.2); hence it holds after every étale localization and strict henselization of T. On such an affine local base R it gives

`H^1(E_R,O_{E_R}(-nE))=0` for all `n≥N`.                  (5.3)

### 5.3. Triviality on `E_N` gives compatible formal triviality

Fix a geometric point t in V(I), and let `R=O_{T,t}^{sh}`. R is noetherian and normal. The proper scheme Y_R has `H^0(Y_R,O)=R` by flat base change. Suppose L on Y_R is trivial on E_{N,R}.

For `n≥N`, the square-zero thickening `E_{n,R}⊂E_{n+1,R}` has kernel ideal `O_{E_R}(-nE)`. Its exact sequence of units and (5.3) show both that

`Pic(E_{n+1,R})→Pic(E_{n,R})` is injective,

and that

`Γ(E_{n+1,R},O^×)→Γ(E_{n,R},O^×)` is surjective.

Inductively L is trivial on every higher thickening. Choose trivializations compatibly: after extending the triviality to level n+1, lift the unit measuring its discrepancy from the chosen level-n trivialization and adjust. Restrict to obtain compatible trivializations also at lower levels. Thus the I-adic formal completion of L is trivial.

### 5.4. Formal triviality descends to an actual strict-local trivialization

Let R_hat be the I-adic completion of R. Since I is in the maximal ideal, `R→R_hat` is faithfully flat. Let `Y_hat=Y_R×_R R_hat` be the **actual proper scheme** over R_hat, not just its formal completion.

EGA III 5.1.3–5.1.4 applies over this adic noetherian ring. Its full faithfulness turns the compatible trivializations on thickenings into an isomorphism

`L|_{Y_hat}≅O_{Y_hat}`.                                  (5.4)

An fpqc-locally trivial line bundle need not be globally trivial, so one further argument is essential. Put `P=H^0(Y_R,L)`. Properness makes P a finite R-module. Flat cohomology base change and (5.4) give

`P⊗_R R_hat ≅ H^0(Y_hat,L_hat) ≅ H^0(Y_hat,O)=R_hat`.

Faithfully flat descent makes P a rank-one finite projective module; R is local, so P≅R. The evaluation `q_R^*P→L` becomes an isomorphism after R_hat: in a trivialization of L_hat it is the ordinary evaluation O→O. Faithful flatness makes the original evaluation an isomorphism. Therefore L≅O on Y_R.

This proves actual strict-local triviality. It does not substitute a formal trivialization for an étale one or invoke an unproved approximation/effectivity statement.

### 5.5. Passage to the étale relative-Picard sheaf

The geometric stalk of `R^1q_*G_m` at t is Pic(Y_R), by the strict-local higher-direct-image formula and the limit theorem for line bundles. The target stalk in (5.1) is Pic(E_{N,R}); quotienting the strict henselization by I^N gives the corresponding strict henselization of Z_N. Sections 5.3–5.4 prove injectivity at all t in V(I). Off V(I), q is an isomorphism, so the source stalk is zero. This proves (5.1).

N came solely from the single relative-Serre statement (5.2). It is independent of all line bundles, and all required étale base changes are flat. This supplies both the uniformity and the sheaf-local conclusion.

## 6. Proof of D(i) ⇒ D(ii) on every finite-type base

Induct on dimension. Dimension zero reduces by nilpotent invariance to finite fields, with zero Brauer group and finite units. Assume the assertion for **all** finite-type schemes of dimension less than d, including nonreduced and nonseparated ones.

### 6.1. Proper connected maps in smaller dimension

Let `h:E→Z` be proper surjective with geometrically connected fibres, both schemes of dimension less than d. Its finite Stein factor `Z'→Z` is a universal homeomorphism: a geometric fibre with two points would split the original geometric fibre into nonempty clopen pieces. Its residue extensions are therefore purely inseparable.

A finite universal homeomorphism in characteristic p induces an isomorphism on units after tensoring with R. Locally a sufficiently high Frobenius power of the finite algebra lands in the base algebra; nilpotents are killed by another p-power. Thus kernel and cokernel on units are killed by a p-power. The same argument applies to étale sheaves. Since h_*O is this finite Stein algebra,

`h_*G_m⊗R≅G_m,Z⊗R`, and `U(Z)⊗R≅U(E)⊗R`.                (6.1)

Thus `C(Z)→C(E)` is onto with finite kernel: use the isomorphism on `U⊗D` and the finite cup kernels. The kernel K of `B(Z)→B(E)` has finite intersection with C(Z), while its image in `B(Z)/C(Z)` is a submodule of a finitely generated R-module by induction. Hence K is finitely generated.

Low-degree Leray and (6.1), with étale cohomology commuting with localization, show that `H^0(Z,R^1h_*G_m)⊗R` is an extension of a quotient of `Pic(E)⊗R` by K. Jaffe controls the first, so

`H^0(Z,R^1h_*G_m)⊗R` is finitely generated.                (6.2)

### 6.2. Normal affine schemes of dimension d

Let S be normal affine integral of dimension d. Choose a good alteration `π:Y→S`, with Y smooth and admitting the compactification in §4. Since Y is quasi-projective over the ground field and proper over affine S, the map is projective. Its Stein factorization is `Y --q--> T --g--> S`. Here T is integral, normal, finite over S, and affine: global functions on the normal integral Y over an affine base open form an integrally closed ring in its function field. The map q is projective birational, `q_*O_Y=O_T`, and its geometric fibres are connected. The generic degree of π is the degree of g.

Apply §5 to q. The injection (5.1) has target formed from `h:E_N→Z_N`, a proper surjective geometrically connected map whose source and base have dimension less than d. Global sections, localization, and (6.2) make `H^0(T,R^1q_*G_m)⊗R` finitely generated. Leray for q, with `q_*G_m=G_m`, gives

`ker(B(T)→B(Y))` finitely generated.                       (6.3)

Equality `q_*O=O` gives equality of global units, so `C(T)→C(Y)` is onto. The kernel of `B(T)/C(T)→B(Y)/C(Y)` is therefore a quotient of (6.3); its target is finite by §4. It follows that

`B(T)/C(T)` is finitely generated.                         (6.4)

For `g:T→S`, field norm of units extends over normal affine schemes: a norm of an integral unit and its inverse are integral, hence lie in the normal base ring. This is compatible with étale localization and defines `g_*G_m→G_m`. Exact finite étale pushforward gives the norm on H²; norm after pullback multiplies by `a=[k(T):k(S)]`. The projection formula for the arithmetic character gives `Nm_g(C(T))⊂C(S)`.

Hence `ker(B(S)/C(S)→B(T)/C(T))` is killed by a. Its p-part is irrelevant in an R-module; its prime-to-p part is finite by (2.1). Its image is a submodule of (6.4), proving finite generation for S. The alteration is never called an isomorphism after inverting p. The degree's other prime factors are retained and controlled by finite n-torsion.

### 6.3. Reduced affine schemes and the conductor

For reduced affine S, let `ν:T→S` be the finite normalization, a finite disjoint union of normal affines already treated. Let Z be the conductor subscheme and `E=T×_S Z`. They have dimension less than d, and the conductor square is a fibre product of rings. It gives an exact sequence of étale sheaves

`1→G_m,S→ν_*G_m,T × i_*G_m,Z→(νi)_*G_m,E→1`.              (6.5)

For the last surjectivity pass to a strict henselization of S. The finite normalization is semilocal and the conductor ideal is in its Jacobson radical at a point of the conductor locus. Units lift from this quotient. The first two terms are exact from the fibre-product description. Exact finite pushforward makes (6.5) give the unit and Picard/Brauer sequences of §2.5. Induction applies to Z and E; the normal-affine result to T. The gluing observation proves the assertion for S.

### 6.4. Nilpotents

For `S_red→S`, the étale sites are equivalent and `1→1+I→G_m,S→G_m,S_red→1` has kernel killed by a fixed p-power. Its cohomology is killed by the same power. Thus `B(S)≅B(S_red)`, and §2.2 identifies the cup subgroups. This proves all affine cases.

### 6.5. Separated, then nonseparated schemes

First treat separated S by induction on the size of a finite affine cover. Intersections of affine opens are affine. Write `S=V∪U` with U affine and V covered by one fewer affine open. Their intersection is also covered by one fewer affine open. The units and cohomological Mayer–Vietoris sequences have the form in §2.5, which completes the cover induction.

For arbitrary finite-type S, again use a finite affine cover and induction on its size. The intersection of an affine open with a finite union of affine opens is a quasi-compact open in an affine scheme, hence separated and finite type. The preceding paragraph already treats it. Mayer–Vietoris and §2.5 finish the argument. This closes the dimension induction and proves D(i) ⇒ D(ii) in its full stated generality.

## 7. The remaining parts of D

### 7.1. D(ii) ⇒ D(iii) ⇒ D(i)

The torsion subgroup of `B(S)/C(S)` is `Br(S)[p']/C(S)`: divisibility of C lifts a torsion quotient class to a torsion representative as in §2.1. Finitely generated R-modules have finite torsion, so (ii) implies (iii).

For a smooth projective geometrically connected surface Y over a finite field, units are finite and C(Y)=0. Thus (iii) makes `Br(Y)[l_0^∞]` finite. Kummer, Hochschild–Serre, and the equivariant divisor-class retraction identify this with surjectivity of the l₀-adic divisor cycle class map. Hence (iii) implies T_p.

### 7.2. The morphism criterion

Assume now universal finite generation in D(ii). If `f^*C(S)=C(X)`, then `B(X)/f^*B(S)` is a quotient of the finitely generated `B(X)/C(X)`. Also the prime-to-p Brauer cokernel is a quotient of the finite group `Br(X)[p']/C(X)`.

Conversely put `D_f=C(X)/f^*C(S)`, divisible torsion. The extra intersection `(C(X)∩f^*B(S))/f^*C(S)` is a subgroup of the image of `B(S)/C(S)`, hence finitely generated; being torsion, it is finite. If `B(X)/f^*B(S)` is finitely generated, the quotient of D_f by this finite subgroup is a finitely generated torsion subgroup thereof, and is also divisible. It is zero. Then D_f itself is finite divisible, so zero. If instead the prime-to-p Brauer cokernel is finite, use the same argument with `Br(S)[p']/C(S)`.

Thus (a), (b), and (c) are equivalent; §2.4 gives (c) ⇔ (d), unconditionally. For a smooth proper morphism with geometrically connected fibres, `f_*O_X=O_S` universally. The units agree, so the criterion applies in every relative dimension. In particular (ii) implies (iv).

### 7.3. D(iv) ⇒ surface Tate: a pencil with a section

For a smooth projective geometrically connected surface Y, pass to a finite constant extension and choose a pencil in a sufficiently ample complete linear system with distinct rational base points and smooth geometrically connected general member. Ordinary Bertini over the algebraic closure supplies it; the finite defining data descend to a finite field. Blow up the base points to obtain smooth projective Y' and `π:Y'→P^1` with a section. Above a nonempty open U, `f:X→U` is smooth proper with geometrically connected curve fibres.

There is an injection

`Br(Y')[p']→Br(X)[p']/f^*Br(U)[p']`.                       (7.1)

If the restriction of α is f*β, the section, which extends to `P^1→Y'`, gives β=0 since `Br(P^1)=Br(k)=0`. Restriction from the regular integral Y' to X is injective, so α=0. D(iv) makes the target finite. Blowup invariance gives finiteness of `Br(Y)[l_0^∞]` over the finite extension. Tate follows there and descends by restriction and norm on divisor classes, dividing the constant degree only in Q_l. No Lefschetz condition on singular fibres, and hence no special characteristic-2 pencil assertion, was needed. **D is proved.**

## 8. Proof of E: the entire localized torsor group

### 8.1. A section gives the needed whole-group injection

Let `A/S` be any abelian scheme, put `f:B=A^∨→S`, and use its zero section e. We have `f_*G_m=G_m`. Pullback and e split `G_m,S→Rf_*G_m,B` in the derived category. Let K be the complementary cone; then `H^0(K)=0`, `H^1(K)=P=R^1f_*G_m=Pic_{B/S}` on the étale site. The truncation triangle `P[-1]→K→τ_{≥2}K` gives an injection

`H^1(S,P)→H^2(S,K)=H^2(B,G_m)/f^*H^2(S,G_m)`.             (8.1)

Indeed `H^1(S,τ_{≥2}K)=0`. This avoids assuming degeneration of a G_m Leray spectral sequence; equivalently the section kills the transgression into the base's third cohomology.

### 8.2. Controlling the relative Néron–Severi contribution

The map `P→Hom(B,A)`, `L↦φ_L`, has kernel `A=Pic^0_{B/S}`. Define `N_S` to be its image as an étale sheaf. Then `0→A→P→N_S→0` is exact and N_S embeds in Hom(B,A). No claim that N_S is locally constant is made; Picard ranks may jump.

The group Hom_S(B,A) is finitely generated. For reduced S, restriction to its finitely many generic points is injective, since B is reduced and A separated. Nilpotent reduction introduces no new homomorphisms: rigidity, or the unramifiedness of the Hom functor for abelian schemes, makes restriction to S_red injective. Each generic Hom group of abelian varieties is finite free over Z. Thus N_S(S), as a subgroup of their finite product, is finitely generated.

The cohomology sequence makes the kernel of `H^1(S,A)→H^1(S,P)` a quotient of N_S(S). It controls the **entire** kernel, not just torsion.

### 8.3. T_p implies E(ii)

Under T_p, D applies. Units on B equal those on S, so D's morphism criterion makes

`Q=(H^2(B,G_m)/f^*H^2(S,G_m))⊗R`

finitely generated. Equation (8.1) makes `H^1(S,P)⊗R` a submodule of Q, and §8.2 controls the kernel coming from A. Therefore

`H^1(S,A)⊗R` is finitely generated.                       (8.2)

No assertion that torsors on S have finite order was used. Nor was a global polarization needed: use the dual abelian scheme and the Hom sheaf, not a chosen ample line bundle. No additional prime is inverted.

By §2.1 the torsion subgroup of (8.2) is naturally `H^1(S,A)[p']`. It is finite; the quotient is finite free because R is a principal ideal domain. This proves E(ii) ⇒ E(iii) and the extra lattice assertion. E(iii) ⇒ E(iv) is immediate.

### 8.4. E(iv) ⇒ surface Tate

Use the pencil with section from §7.3. For the smooth proper curve `f:X→U`, with U open in P¹, let J be its relative Jacobian. The section gives a degree-one relative divisor, so `Pic_{X/U}≅J⊕Z`. The regular connected curve U has `H^1_et(U,Z)=0`: a continuous homomorphism from a profinite fundamental group to discrete torsion-free Z is zero. The curve case of `R^2f_*G_m=0`, with the section killing the transgression, gives

`Br(X)/f^*Br(U)≅H^1(U,J)`.

Combining with (7.1) embeds `Br(Y')[p']` in `H^1(U,J)[p']`. E(iv) makes it finite. Blowup invariance and finite-extension descent as in §7.3 prove T_p. **E is proved.**

## 9. Extreme cases and failed shortcuts

### 9.1. The unit obstruction is necessary

For `S=G_m/F_q`, the coordinate t has cyclic cup classes with arbitrary prime-to-p denominators. The residue sequence for `P^1\{0,∞}` identifies their subgroup with D: residues at 0 and infinity are opposite arithmetic characters. The prime-to-p Brauer group is infinite, while its quotient by C(S) is finite (indeed zero). Universal finiteness of `Br(S)[p']` without the unit quotient would be false.

### 9.2. Singular finite-field bases admit infinite-order abelian torsors

Let E be an elliptic curve over a finite field k. Let C be the split rational nodal curve identifying 0 and infinity on P¹, put `S=E×C`, and let A be the constant elliptic scheme `E×S→S`.

Its normalization/conductor square has normalization `Y=E×P^1`, conductor base `Z=E`, and conductor preimage `E⊔E`. The descent sequence for the smooth group sheaf A is exact on étale stalks: over a strictly henselian local ring a section of a smooth scheme over the conductor quotient lifts, so the difference map on branch sections is sheaf-surjective. It gives an injection

`coker(A(Y)⊕A(Z)→A(E⊔E))→H^1(S,A)`.

Every morphism `E×P^1→E` is constant in the P¹ direction. Both restrictions from Y agree; the map from Z is diagonal too. Thus the cokernel is Mor_k(E,E), containing End_k(E) and its infinite cyclic subgroup generated by the identity. Concretely, glue the trivial torsor along the two branches by translation by the identity map `E→E`. Its multiples glue by multiplication maps. They cannot be trivial because a trivialization on `E×P^1` has equal restrictions at 0 and infinity.

Therefore H¹(S,A) can contain an infinite-order element even for a projective reduced finite-type finite-field scheme. E's free R-part is meaningful; a Tate-module-only argument cannot prove E(ii).

### 9.3. Nilpotent and nonseparated cases

For `Spec F_q[ε]/(ε^m)`, infinitesimal sections and units may contribute p-primary groups. They disappear after 1/p by the actual nilpotent-power calculation. On nonseparated S, §6.5 gives an explicit finite-open gluing argument; no unavailable compactification or global separatedness is silently assumed.

### 9.4. Whole H²(G_m) is not interchangeable with its torsion subgroup

Normal singular schemes may have nontorsion H²(G_m). Esser (2023), *Non-torsion Brauer groups in positive characteristic*, discusses the distinction; its **Theorem 2.4** is specifically a normal-surface assertion over F_p_bar, not an arbitrary-dimensional or arbitrary-base theorem. Here the possible nontorsion contribution is controlled by relative Picard, Jaffe, and conductor/open gluing. It is not discarded.

### 9.5. Alteration degrees and the prime 2

An alteration with degree divisible by `l≠p` need not induce an isomorphism after tensoring with R. The argument retains the degree as an annihilator and uses finite n-torsion to get a finite kernel. Rational splitting in C can divide arbitrary nonzero integers in Q_l, also at l=2. The integral arguments D and E invert only p.

## 10. Completion status and comparison boundary

The reconstruction covers all assertions in the supplied statements:

- **C:** completion comparison; Γ-equivariant geometric splitting; finite arithmetic/geometric kernel and cokernel; all four equivalences; no Tate or complementary-semisimplicity hypothesis.
- **D:** all four universal equivalences; simultaneous-prime surface-Tate implication on arbitrary bases; the full localized H²(G_m) quotient; the four morphism conditions; unconditional rational-units criterion; smooth proper families in every relative dimension.
- **E:** finite generation of the entire localized torsor group, including its possible free part; both torsion-finiteness formulations and the restricted Jacobian test; natural torsion identification and finite free quotient; no global polarization.

Deep published inputs are used only where identified, especially Kahn, Qin, de Jong, Katz–Lang, and Jaffe. The proper-birational all-base step is supplied rather than assumed. The uniform formal-Picard proof in §5 and its induction in §6 most deserve a separate line-by-line check. An inability to source a new theorem was not hidden by naming it: the required claim is proved here. The source table distinguishes directly verified versions from customary published locators and acknowledges standard ancillary inputs where a new pinpoint was not verified.

This file is to be frozen and hashed before any manuscript-proof exposure. It must remain unchanged after first exposure; later corrections or comparisons belong in a separate dated file.

## References

Conrad, B. (2006). Chow's K/k-image and K/k-trace, and the Lang–Néron theorem. *L'Enseignement Mathématique, 52*(1–2), 37–108. https://virtualmath1.stanford.edu/~conrad/papers/Kktrace.pdf

de Jong, A. J. (1996). Smoothness, semi-stability and alterations. *Publications Mathématiques de l'IHÉS, 83*, 51–93. https://doi.org/10.1007/BF02698644

Deligne, P. (1980). La conjecture de Weil II. *Publications Mathématiques de l'IHÉS, 52*, 137–252. https://doi.org/10.1007/BF02684780

Esser, L. (2023). Non-torsion Brauer groups in positive characteristic. *Proceedings of the American Mathematical Society, 151*(2), 527–531. https://doi.org/10.1090/proc/16140

Grothendieck, A. (1968). Le groupe de Brauer III: Exemples et compléments. In *Dix exposés sur la cohomologie des schémas* (pp. 88–188). North-Holland.

Grothendieck, A., & Dieudonné, J. A. (1961). Éléments de géométrie algébrique III: Étude cohomologique des faisceaux cohérents, première partie. *Publications Mathématiques de l'IHÉS, 11*, 5–167.

Jaffe, D. B. (1997). Coherent functors, with application to torsion in the Picard group. *Transactions of the American Mathematical Society, 349*(2), 481–527. https://doi.org/10.1090/S0002-9947-97-01616-4 (Version directly verified: https://arxiv.org/pdf/alg-geom/9410009, 1994.)

Kahn, B. (2023). Sur la conjecture de Tate pour les diviseurs. *Essential Number Theory, 2*, 83–92. https://doi.org/10.2140/ent.2023.2.83

Katz, N. M., & Lang, S. (1981). Finiteness theorems in geometric classfield theory. *L'Enseignement Mathématique, 27*, 285–319. https://web.math.princeton.edu/~nmk/old/AbsFinThm.pdf

Lang, S., & Néron, A. (1959). Rational points of abelian varieties over function fields. *American Journal of Mathematics, 81*, 95–118.

Poonen, B., & Rains, E. (2011). Self cup products and the theta characteristic torsor. *Mathematical Research Letters, 18*(6), 1305–1318. https://doi.org/10.4310/MRL.2011.v18.n6.a18

Qin, Y. (2024). On the Brauer groups of fibrations. *Mathematische Zeitschrift, 307*, Article 18. https://doi.org/10.1007/s00209-024-03487-8

The Stacks Project Authors. (2026). *The Stacks Project*. Tags [03QN](https://stacks.math.columbia.edu/tag/03QN) and [0B1U](https://stacks.math.columbia.edu/tag/0B1U).
