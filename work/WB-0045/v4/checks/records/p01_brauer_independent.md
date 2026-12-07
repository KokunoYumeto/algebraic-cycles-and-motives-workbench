# Independent statement-only audit: Brauer–Kummer–torsor claims

## Scope, independence, and runtime disclosure

Date: 6 December 2026. Assigned agent: `/root/p01_brauer_independent`.

I worked from the three statements supplied in the parent task. I did not read the waiting paper, its `paper.tex`, its joined text, a parent proof, or any later waiting paper. The parent clarified one compressed statement: the conclusion for a general finite-type morphism in claim B assumes that pullback induces an isomorphism on global units.

The runtime instructions identify the assistant as GPT-6 Astra Pro. The assignment requests ChatGPT Pro mode. I have no independent control or introspection confirming a distinct product-mode switch. The inherited reasoning-effort setting is not exposed and is therefore not claimed to have any particular value.

Status: **no counterexample to the correctly qualified main statements was established**. Claim A has a coherent independent proof reconstruction below. Some foundational inputs and the compatibility between Poincaré Chern classes and the section Kummer map still require a line-by-line source check before this record should be treated as a finished publication proof. For B and C, I establish several reductions and implications, identify precise proof hazards, and leave the general singular-base finiteness step explicitly unproved.

## 1. Main findings and highest-priority proof checks

1. The equality between section tensoring and rationalized ℓ-adic completion is valid by a short group-theoretic argument combined with Lang–Néron. It does not require the full torsor finiteness conjecture, normality of the original base, or properness.
2. There is a credible unconditional route to A's Γ-equivariant rational splitting through the Poincaré bundle on the dual abelian scheme, the multiplication-by-m decomposition of Leray cohomology, and splitting of the Picard Chern-class subspace for smooth varieties. It uses Hodge index and alterations, rather than a blanket Frobenius-semisimplicity assertion.
3. Finite-level abstract splitting of Kummer sequences does **not** by itself imply Γ-equivariant splitting. Gillibert and Gillibert explicitly give a Galois-equivariance counterexample in another setting; their general splitting theorem cannot replace the geometric argument in A.
4. Once A's rational splitting is established, finite kernel/cokernel of arithmetic-to-geometric-invariant restriction follows from the rational Kummer diagrams and finite-coefficient cohomological finiteness. One should not try to deduce it from `cd_ℓ(Γ)=1` for the non-torsion discrete section group: `H²(Γ,Z)=Q/Z` is a direct warning.
5. In A, “either torsor group” must refer to the arithmetic ℓ-primary group and the **Γ-invariants** of the geometric ℓ-primary group. The full geometric group can be infinite even when arithmetic finiteness is known.
6. On arbitrary singular bases, the standard regular-base identification `Br(C)/Br(S) ≅ H¹(S,J)` needs extra justification. Keller's relevant results have regularity hypotheses. Fortunately, the finite-generation implication needed for C can use the Leray filtration and a section; it does not require this full identification or `R²f_*G_m=0`.
7. `H¹_et(S,Z)=0` is false for general nonnormal schemes. An irreducible split nodal rational curve gives `H¹_et(S,Z) ≅ Z`. A pointed relative Picard sequence should be split as `J ⊕ Z`; discarding its Z-term by normal-base reasoning is not valid in the proposed scope.
8. Finiteness for each fixed ℓ is insufficient to conclude finiteness of all prime-to-p torsion. An integral argument controlling all but finitely many primes is necessary in B and C.
9. The unproved part in this independent reconstruction is the full singular-base theorem controlling `H²_et(S,G_m)[1/p]` modulo units, especially its non-torsion quotient. Ordinary Kummer cohomology only controls prime-to-p torsion and cannot establish this quotient's finite generation by itself.
10. The supplied SGA4 source distinguishes proper finiteness (XIV 1.1–1.2) and nonproper characteristic-zero finiteness (XVI §5). For nonproper finite-type schemes over finite fields, cite SGA 4½, *Finitude*, 1.1, or an appropriate later constructibility theorem; extend to nonseparated schemes by finite affine-cover descent.

## 2. Claim A: independent reconstruction

Write `k=F_q`, `kbar=Fbar_q`, `Γ=Gal(kbar/k)`, and `M=A(Sbar)`. All ℓ's in this section satisfy `ℓ≠p`.

### 2.1 Nilpotents are harmless away from p

For a square-zero thickening with ideal I, the kernel of reduction for a smooth commutative group is the additive sheaf `Lie(A)⊗I`, hence is killed by p. Local lifts of a section differ by this sheaf; multiplication by p kills the difference, so a p-multiple of a section on the reduction lifts globally. A finite nilpotent filtration therefore makes the kernel and cokernel of

`A(S) → A(S_red)`

p-primary of bounded exponent. In particular reduction induces isomorphisms after tensoring with `Q_ℓ`, and on the quotients by `ℓ^n`. The étale sites and prime-to-p torsion group schemes also have the usual nilpotent invariance. The same argument applies geometrically.

This reduction should be stated instead of silently assuming that every section lifts across a nilpotent thickening. Smoothness gives local lifting; global lifting can have an obstruction.

### 2.2 The section lattice and completion

Assume S reduced. Restriction to its finitely many generic points is injective for sections of the separated S-scheme A. This remains true when S is nonseparated: two sections agreeing generically on every irreducible component agree on the reduced scheme, because their equalizer is closed and contains every generic point.

For the function field K of a geometric irreducible component, Lang–Néron gives

`A_K(K) / Tr_{K/kbar}(A_K)(kbar)`

finitely generated. Every point of an abelian variety over kbar is torsion, since it is defined over a finite field. Consequently `A_K(K)/tors` is finitely generated. It follows that

`M/M_tors ↪ ∏_η A_η(kbar(η))/tors`

is finitely generated. Normalization is a convenient implementation, but restriction to the generic points already explains the injection.

Also `M[ℓ]=H⁰(Sbar,A[ℓ])` is finite: the finite étale group scheme A[ℓ] has only finitely many possible sections on a finite-type scheme with finitely many connected components. Thus the ℓ-primary torsion in M is a finite direct sum of Prüfer groups plus a finite group. In particular, its ℓ-adic completion has zero rationalization.

Since the torsion-free quotient of M is a finite-rank free abelian group, the abstract extension by the torsion subgroup splits. Therefore the natural map is an isomorphism

`M⊗_Z Q_ℓ → (lim_n M/ℓ^n M)⊗_{Z_ℓ} Q_ℓ`.

This is the desired comparison, not an identification of integral tensoring with integral completion. The nilpotent reduction above restores the general case.

Every finite set of geometric sections descends to a finite extension of k. Since the quotient lattice is finitely generated, Γ acts on `M⊗Q_ℓ` through a finite quotient. Its Γ-representation is therefore semisimple.

Over k itself the same generic-point argument and Mordell–Weil–Lang–Néron give finite generation of `A(S_red)` as an abelian group. Hence `A(S)⊗Z[1/p]` is finitely generated over `Z[1/p]`.

### 2.3 Passing Kummer to the inverse limit

For each n, multiplication by `ℓ^n` on an abelian scheme is finite étale and surjective, so Kummer gives

`0 → M/ℓ^n M → H¹_et(Sbar,A[ℓ^n]) → H¹_et(Sbar,A)[ℓ^n] → 0`.

Finite-coefficient étale cohomology is finite here. The inverse systems thus satisfy the required Mittag–Leffler conditions. Passing to the inverse limit and then tensoring with Q_ℓ gives

`0 → M⊗Q_ℓ → H¹_cts(Sbar,V_ℓ A) → V_ℓ H¹_et(Sbar,A) → 0`.

All maps are Γ-equivariant. This proves exactness and the stated interpretation of the left term. Exactness alone says nothing about an equivariant complement.

### 2.4 A smooth Picard-subspace splitting lemma

The following lemma is sufficient for the genuinely geometric step:

> If Y is a smooth quasi-projective variety over a finite field, the subspace generated by Chern classes of geometric line bundles is a Γ-direct summand of `H²(Ybar,Q_ℓ(1))`.

Independent proof route:

* For smooth projective Y, the Hodge index theorem for divisors makes the intersection pairing on `NS(Ybar)⊗Q` nondegenerate. Its orthogonal complement in ℓ-adic cohomology is Γ-stable. Numerical equivalence and algebraic equivalence differ only by torsion for divisors, so this gives the desired rational splitting without assuming the Tate conjecture.
* If `Y=Yc\D` with Yc smooth projective and D a strict normal-crossings divisor, the kernel of `H²(Ycbar,Q_ℓ(1))→H²(Ybar,Q_ℓ(1))` is generated by the boundary divisor classes. It lies in the Néron–Severi summand. The remaining cokernel has strictly larger weights, by localization and the weight theorem. Distinct Frobenius eigenvalue absolute values split this extra portion. Since every line bundle on the regular open Y extends as a divisor to Yc, this gives the lemma in this case.
* For general smooth quasi-projective Y, de Jong provides a proper generically finite alteration `Y'→Y` such that Y' has such a compactification. Pullback on rational cohomology is injective by the degree trace formula. Pullback of the Picard subspace sits in the Picard subspace of Y'. The latter is a finite-Γ representation, so averaging over its finite Galois quotient gives a projection onto the former. Compose this with the already constructed cohomological projection on Y'.

This proof should use the characteristic-free divisor Hodge index theorem (SGA6 XIII 7.4). A citation only to Skorobogatov–Zarhin (2008), Proposition 2.5, would need care: that proposition is stated with extra alternatives, including a dimension or characteristic restriction, or a Tate/semisimplicity assumption. The underlying characteristic-free Hodge-index input is preferable here.

Checks still required for a polished proof: the exact trace reference for a proper generically finite map between smooth varieties; the explicit localization weight bound; and handling geometric components by a finite extension/induction argument. These are standard inputs but have not all been checked against original page images in this record.

### 2.5 Poincaré and the multiplication decomposition

Shrink to a dense disjoint union U of smooth affine opens, one in each reduced irreducible component. Shrink further so that the abelian scheme on each component is projective. Write `π:A^t_U→U` for its dual.

On the Leray spectral sequence for `H²(A^t_Ubar,Q_ℓ(1))`, multiplication by an integer `m>1` acts on `R^jπ_*Q_ℓ` by `m^j`. The different weights of this auxiliary multiplication operator kill the Leray differentials and split the filtration in total degree 2. Its m-eigenspace is naturally

`H¹(Ubar,R¹π_*Q_ℓ(1)) = H¹(Ubar,V_ℓ A)`.

A section of A defines a rigidified Poincaré line bundle on `A^t_U`. Its Chern class lies in this m-eigenspace, because its pullback by [m] is its m-th tensor power. Compatibility of the relative Chern-class construction with Kummer identifies this class with the section Kummer class.

Apply the smooth Picard-subspace splitting lemma to the total space `A^t_U`. A Γ-equivariant projection from its full Chern-class subspace onto the subspace of these section classes exists, since the former has finite Γ-action. Restriction to the m-eigenspace produces a Γ-equivariant retraction

`H¹(Ubar,V_ℓ A) → A(Ubar)⊗Q_ℓ`.

The precise Poincaré/Kummer compatibility is an essential commutative-diagram input, not a fact established solely by matching dimensions. Kahn's Lang–Néron proof, Lemmas 1–3 and Remark 2, supplies a closely related Picard/Leray framework; it is not itself a published statement of the entire splitting asserted here.

### 2.6 Return to arbitrary S

Restriction induces an injection

`A(Sbar)⊗Q_ℓ ↪ A(Ubar)⊗Q_ℓ`.

Both spaces have finite Γ-action, so choose a Γ-equivariant projection from the latter to the former. Compose

`H¹(Sbar,V_ℓ A) → H¹(Ubar,V_ℓ A) → A(Ubar)⊗Q_ℓ → A(Sbar)⊗Q_ℓ`.

By naturality of Kummer this is a retraction of the section Kummer map. This argument needs neither injectivity of `H¹(Sbar,V_ℓ A)→H¹(Ubar,V_ℓ A)` nor a Néron mapping property on singular S.

Thus the nonnormal and nonseparated cases do not create an additional splitting obstruction once the smooth argument is available.

### 2.7 Arithmetic descent and finite error

The module `H⁰(Sbar,V_ℓ A)` has no Frobenius eigenvalue 1. Evaluate on a closed point of each relevant component: its appropriate Frobenius power embeds into the Tate module of an abelian variety over a finite field, whose eigenvalues have weight −1 (equivalently the reciprocal convention has absolute value `q^(1/2)`). Hence `F−1` is invertible.

Continuous Hochschild–Serre then gives an isomorphism

`H¹(S,V_ℓ A) ≅ H¹(Sbar,V_ℓ A)^Γ`.

Descent/finite averaging gives

`A(S)⊗Q_ℓ ≅ (A(Sbar)⊗Q_ℓ)^Γ`.

Take Γ-invariants of the **split** geometric rational Kummer sequence and compare it with the arithmetic sequence. The two isomorphisms above yield

`V_ℓ H¹(S,A) ≅ (V_ℓ H¹(Sbar,A))^Γ = V_ℓ(H¹(Sbar,A)[ℓ∞]^Γ)`.

Both displayed torsion groups have finite ℓ-torsion, by finite-coefficient Kummer finiteness. An ℓ-primary torsion group with finite ℓ-torsion is a finite group plus finitely many copies of `Q_ℓ/Z_ℓ`. For a map between such groups, an isomorphism on rational Tate modules gives finite kernel and cokernel. This proves the claimed finite-error restriction and equivalences with the corresponding rational Kummer isomorphisms.

Do not replace this argument by the false blanket assertion that `H²(Γ,A(Sbar))=0`. Γ has cohomological dimension 1 on torsion discrete modules; it does not annihilate higher cohomology of a section lattice.

## 3. Claim B: established implications and the unresolved general step

### 3.1 Basic algebra and functoriality

Let `R=Z[1/p]`, `D=(Q/Z)[p']`, `B_S=H²_et(S,G_m)⊗R`, and let `C_S` be the cup-product image stated in the task. Because `O(S)^×⊗D` is divisible, C_S is divisible. Naturality of the arithmetic character and Kummer maps gives `f*C_S⊂C_X` for every F_p-morphism.

If pullback on units is surjective, then `f*C_S=C_X`. Thus the proposed isomorphism-on-units hypothesis is stronger than needed for the formal implication once `Br(X)[p']/C_X` is finite:

`Br(X)[p']/im Br(S)[p']`

is then a quotient of the finite group `Br(X)[p']/C_X`. Similarly `B_X/f*B_S` is a quotient of `B_X/C_X`, so is finitely generated if the latter is.

For a smooth proper geometrically connected curve family, `f_*O_X=O_S` universally, hence units agree. This formally gives the curve-family consequence from the asserted global theorem.

Using F_p rather than F_q to define the character causes no loss: for `q=p^r`, the character restricts with the multiplier r, and multiplication by r is surjective on D. The image subgroup is unchanged by that finite-field normalization.

### 3.2 Converse by pencils

The asserted finite-cokernel condition for all smooth proper curve families implies T_p using only families with a section over open subsets of `P¹`:

1. For a smooth projective surface, pass to a finite constant extension and choose a sufficiently ample pencil with smooth geometrically connected generic member and a rational base point.
2. Blow up the base locus. The exceptional divisor over the rational base point is a section of the resulting fibration over P¹.
3. Restrict to a nonempty open U over which the family is smooth.
4. The Brauer group of the smooth proper blown-up surface injects into that of the smooth open total space.
5. Its intersection with the image of `Br(U)` is zero: pull back along the section, and use `Br(P¹)=0` over a finite field.
6. Therefore the proper surface's prime-to-p Brauer group injects into the assumed finite cokernel. Classical Artin–Tate then gives divisor Tate for the surface. Descend from the finite extension by trace/averaging.

Blow-up invariance, the regular open-restriction injection, and Artin–Tate are essential inputs. This is a genuine implication of the proposed condition and does not use arbitrary singular bases.

### 3.3 Smooth-base route under T_p

For a smooth open in a smooth projective variety with strict normal-crossings boundary, the natural route is localization/residues. Under divisor Tate, the proper Brauer group is finite away from p. Arithmetic residue characters along boundary components give the potential divisible part. Relations among these characters are the divisor-class relations of the boundary components; over a finite field the Picard-variety points contribute only torsion, so the resulting divisible subgroup is generated by global units cupped with the arithmetic character.

One must prove the resulting residual error is finite uniformly over all primes, using integral divisor lattices and integral étale cohomology, not merely identify the Q_ℓ-vector spaces one prime at a time.

For a general smooth variety, one alteration with a smooth projective normal-crossings compactification should suffice. Pullback and norm show that any remaining quotient by C_S is annihilated by the alteration degree times the finite error upstairs. A bounded-exponent prime-to-p quotient is finite because C_S is divisible and each finite-level Kummer group is finite.

This describes a plausible proof, but I have not supplied every integral residue comparison and norm compatibility needed for a fully checked proof here.

### 3.4 General singular schemes: what remains unproved

The difficult scope extension is not settled by the above smooth argument. In particular, the implication

`Br(S)[p']/C_S finite ⇒ B_S/C_S finitely generated over R`

requires control of the non-torsion quotient of `H²_et(S,G_m)[1/p]`. Kummer sequences alone do not provide this control.

A sufficient additional unconditional theorem would be finite generation of the non-torsion quotient over R, or an appropriately strong finite-generation theorem for the kernel of restriction to a dense smooth open. A complete proof also needs to show that new units on the dense open cannot create an uncontrolled divisible subgroup in the image of Br(S).

Known non-torsion singular examples do not refute the claim: the statement permits a finite-rank free R-part. Esser's work demonstrates why the distinction is real and why regular-scheme torsion assertions cannot simply be transported to singular schemes. It does not supply the needed full finite-generation theorem in all dimensions.

Nonreduced schemes can be reduced after inverting p. Nonseparated finite-type schemes can then be treated by finite affine-cover Mayer–Vietoris, provided the required separated singular theorem and finite generation of the corresponding Picard/section groups have been established. These reductions do not themselves prove the separated singular theorem.

## 4. Claim C: reduction through pointed curves and converse

### 4.1 A Leray argument that survives singular bases

Let `f:C→S` be a smooth proper geometrically connected curve family with section, and `J=Pic⁰_{C/S}`. The section gives `Pic_{C/S}≅J⊕Z`.

Consider Leray for G_m. The section makes `f*:H^i(S,G_m)→H^i(C,G_m)` injective in every degree. Therefore every spectral-sequence differential ending in the q=0 row vanishes. In total degree 2 this gives

`F¹H²(C,G_m) / f*H²(S,G_m) ≅ H¹(S,Pic_{C/S})`.

Here `F¹` is the appropriate Leray-filtration subgroup; no assertion that `F¹=H²(C,G_m)` is required. After tensoring with R, `H¹(S,J)⊗R` is a direct summand of a quotient of a submodule of

`B_C/f*B_S`.

Since R is Noetherian, finite generation of the latter implies finite generation of `H¹(S,J)⊗R`. This proves the pointed-Jacobian portion of C from B's full equal-units conclusion even for singular S.

### 4.2 General abelian schemes: plausible local Jacobian reduction

A route to arbitrary A is to work étale locally where the abelian scheme is polarized/projective, choose a smooth relative complete-intersection curve through the zero section, and obtain A as an isogeny factor of its relative Jacobian. Finite flat prime-to-p isogeny kernels have finite relevant étale cohomology over finite-type finite-field bases; p-primary kernels disappear after localization at p. Finite generation can then be descended using the Čech spectral sequence: its low-degree section terms are finitely generated over R by the section argument of §2.2, and only finitely many cover intersections are needed in degree 1.

This is a proof program rather than a completed proof in this record. The required local polarization theorem, relative Bertini construction over arbitrary possibly singular bases, construction of the isogeny factor, and exact descent argument must be supplied with their hypotheses. In particular, global projectivity/polarizability of every abelian scheme over an arbitrary singular base should not be assumed without a theorem.

Once finite generation over R is proved, the structure assertion is formal because R is a PID: its torsion subgroup is finite, and its quotient is finite-rank free over R. The original prime-to-p torsion injects into the localization and is therefore finite. This does not claim that the unlocalized group modulo all torsion is a free abelian group.

### 4.3 Converse: Jacobians over opens in P¹ suffice

Take the pointed smooth part of the pencil in §3.2. The base U is a regular curve, so the usual Brauer–Jacobian comparison is available in its legitimate regular setting. Finiteness of `H¹(U,J)[p']` makes the relevant quotient of prime-to-p Brauer groups finite. The same section/intersection argument yields finiteness of the original proper surface's prime-to-p Brauer group, hence T_p.

Thus the proposed restricted converse is independently well motivated and reduces to classical surface geometry. It does not need the disputed singular-base extensions of the direct implication.

## 5. Counterexample controls and boundary cases

### 5.1 Units hypothesis is necessary

For `G_m→Spec F_p`, the source Brauer group is zero while

`Br(G_m)[p'] ≅ (Q/Z)[p']`.

The divisor of the coordinate t has opposite residues at 0 and ∞, and the arithmetic cyclic classes `χ_n∪δ_n(t)` generate this subgroup. Hence `B_Gm` is not finitely generated over R. This refutes the deliberately overbroad version with no units hypothesis, but it does not refute the actual statement clarified by the parent.

### 5.2 The full geometric torsor group need not be finite

For a constant elliptic scheme `E×C→C`, with C a smooth projective curve, the geometric H¹ with Tate-module coefficients contains `H¹(Cbar,Q_ℓ)⊗V_ℓE`. Section classes occupy the Hom-of-Jacobians subspace. Unless that subspace exhausts the whole tensor product, the geometric torsor group has a nonzero divisible ℓ-primary part. Arithmetic invariant finiteness can still hold, as it does for products of curves by Tate's theorem for homomorphisms of abelian varieties.

### 5.3 A split nodal curve has nonzero H¹_et(Z)

Let S be an irreducible split nodal rational proper curve, `ν:P¹→S` its normalization, and `i:s→S` the node. There is an exact sequence of étale sheaves

`0→Z_S→ν_*Z_{P¹}→i_*Z_s→0`,

where the last map is the difference of the two branches. On global sections the difference map is zero. Since `H¹(P¹,Z)=0`, this gives `H¹(S,Z)≅Z`. This is a direct test of any proof that deletes the degree-lattice contribution to relative Picard cohomology.

### 5.4 Singular torsor groups can have a non-torsion part

A useful stress-test construction is a union of two projective cones over an elliptic curve E, meeting along their common base E. A morphism from either cone to the constant elliptic curve is constant: it is constant on every ruling P¹, and all rulings meet the vertex. In contrast, maps from E to itself include its endomorphisms. The closed-cover gluing sequence for the constant smooth group E injects the quotient of `E(E)` by the two cone-section groups into `H¹(S,E)`. It therefore detects a non-torsion endomorphism lattice.

This supports the need for the free R-part in C and rules out the stronger assertion that H¹ is torsion on every singular base. For a publication-ready use of this example, explicitly construct the projective union and verify the closed-cover exact sequence; it is a stress-test derivation, not a borrowed theorem.

### 5.5 Fixed-ℓ finiteness does not imply prime-to-p finiteness

The abstract torsion group `⊕_{ℓ≠p} Z/ℓ` has finite ℓ-primary subgroup for every ℓ and is nevertheless infinite. Any proof of B or C that stops after proving the rational Kummer criterion separately for each ℓ leaves this gap.

## 6. Primary sources checked or located

The following are literature inputs, not evidence that the full proposed claims already appear in the literature. Web source IDs are included for the parent to reopen if it wants rendered citations.

* **Lang, S., & Néron, A. (1959).** Rational points of abelian varieties over function fields. *American Journal of Mathematics, 81*, 95–118. Primary bibliographic record: https://www.mathnet.ru/eng/mat199 (`turn350971365search6`). For a directly readable modern primary proof with exact locators, see Kahn below.
* **Kahn, B. (2009).** Démonstration géométrique du théorème de Lang–Néron. In *Motives and algebraic cycles: A celebration in honour of Spencer J. Bloch* (Fields Institute Communications, Vol. 56, pp. 149–155). Theorem 1; Lemmas 1–3; Remark 2. Author preprint (4 pages, 2007): https://webusers.imj-prg.fr/~bruno.kahn/preprints/Lang-Neron.pdf (`turn521842570view0`). This proves the finite section lattice modulo trace and supplies the related Picard/Leray construction.
* **de Jong, A. J. (1996).** Smoothness, semi-stability and alterations. *Publications Mathématiques de l'IHÉS, 83*, 51–93. Theorem 4.1 and Remark 4.2; also introduction pp. 51–52 on proper hypercovers. https://www.numdam.org/item/PMIHES_1996__83__51_0.pdf (`turn521842570view1`). DOI: 10.1007/BF02698644.
* **Deligne, P. (1980).** La conjecture de Weil: II. *Publications Mathématiques de l'IHÉS, 52*, 137–252. Theorem 3.3.1 (weight bounds) is the intended input. https://archive.numdam.org/articles/10.1007/BF02684780/ (`turn350971365search3`). The metadata was checked; the PDF open failed in this session, so exact theorem text remains to be verified.
* **Berthelot, P., Grothendieck, A., & Illusie, L. (Eds.). (1971).** *Théorie des intersections et théorème de Riemann–Roch (SGA6)* (Lecture Notes in Mathematics, Vol. 225). Springer. Exposé XIII, Corollary 7.4 is the characteristic-free divisor Hodge-index input. Its text was located in a modern online transcription; that transcription is not substituted for the original primary volume. A primary research paper independently citing this locator is Carney (2020), §4.1, https://msp.org/pjm/2020/309-1/pjm-v309-n1-p03-p.pdf (`turn836824024search7`).
* **Skorobogatov, A. N., & Zarhin, Y. G. (2008).** A finiteness theorem for the Brauer group of abelian varieties and K3 surfaces. *Journal of Algebraic Geometry, 17*, 481–502. §2.2 for finite ℓ-torsion/Tate-module criteria; Lemma 2.3 and Proposition 2.5 for precisely stated splitting hypotheses; Corollary 2.6 for the almost-all-primes integral step. https://arxiv.org/pdf/math/0605351 (`turn367439571view1`, `turn556932416view0`, `turn556932416view1`).
* **Gillibert, J., & Gillibert, P. (2019).** On the splitting of the Kummer exact sequence. *Publications Mathématiques de Besançon. Algèbre et Théorie des Nombres*, 19–27. Corollary 1.2 proves abstract splitting; §1.4 and Proposition 1.4 exhibit failure of Galois-equivariant finite-level splitting in another arithmetic setting. https://arxiv.org/pdf/1705.08195 (`turn919475076view1`, `turn556932416view2`). DOI: 10.5802/pmb.34. Publication pagination should be rechecked before final bibliography use.
* **Keller, T. (2016).** On the Tate–Shafarevich group of abelian schemes over higher dimensional bases over finite fields. *Journal of Number Theory, 167*, 217–248. Author version: https://www.timo-keller.de/articles/TateShafarevich.pdf (`turn919475076view4`, `turn499595392view1`). Theorem 2.14 and Corollaries 2.16/2.18 have regularity hypotheses; Theorem 3.3 and Proposition 4.1 likewise use regularity. Theorem 4.29 discusses alteration descent. The author PDF also contains assertions whose proofs should not be imported uncritically into this audit; only the stated scopes are being used here.
* **Milne, J. S. (1975).** On a conjecture of Artin and Tate. *Annals of Mathematics, 102*, 517–533. Theorems 4.1 and 6.1 are identified by the author's publication page: https://www.jmilne.org/math/articles/1975a.html (`turn936062239search4`). This is the classical surface Brauer–Tate equivalence input; exact original text remains to be checked as needed.
* **Esser, L. (2023).** Non-torsion Brauer groups in positive characteristic. *Proceedings of the American Mathematical Society, 151*(2), 527–531. Theorem 2.3 supplies normal singular examples over larger fields; Theorem 2.4 proves torsion for integral normal surfaces over Fbar_p. https://web.math.princeton.edu/~le3339/NonTorsionBrauerGroups.pdf (`turn367439571view3`). DOI: 10.1090/proc/16140. These results prevent overclaiming either a counterexample over finite fields or a regular-scheme torsion theorem in higher dimension.

### Supplied SGA sources actually inspected

* `/workspace/scratch/26bba572f9b0/AUDIT_WAITING_PAPERS_20261206/latex_sources/SGA4_FR/current/14/14.tex`: XIV 1.1 and 1.2 are proper finiteness statements. A modern editorial note explicitly points to SGA4½ *Finitude* 1.1 for the relevant nonproper finite-type situation over a regular base of dimension ≤1.
* `/workspace/scratch/26bba572f9b0/AUDIT_WAITING_PAPERS_20261206/latex_sources/SGA4_FR/current/16/16.tex`: §5 is labelled the finiteness theorem in characteristic zero. It must not be cited without qualification for the finite-field assertion.

## 7. Search and access log

All searches were for published literature or foundational sources; none searched or opened the waiting-paper directory. The supplied `latex_sources` directory was inventoried, and the two SGA4 files above were searched with `rg`.

Search batches (query strings abbreviated only by deleting exclusion domains):

1. “Brauer group arbitrary schemes finite fields units Tate conjecture finitely generated abelian schemes Kahn”; “abelian scheme finite field Kummer sequence Galois equivariant splitting Lang Neron Tate Shafarevich”.
2. “Kummer split abelian scheme finite field”; “Brauer group units finite field Kahn”; “H^1 abelian scheme non-normal torsors finite field”.
3. “Bruno Kahn Brauer group arbitrary schemes finite fields units cohomology Gm”; “Brauer unités corps finis Kahn”; “Kummer sequence Galois split finite fields abelian schemes”; “abelian scheme finite fields singular torsors”.
4. Targeted primary-host searches for Lang–Néron/Kahn, Galois-equivariant Kummer, higher-dimensional Tate–Shafarevich groups, and Milne's Brauer–Tate results.
5. “Kummer sequence semisimple finite fields”; “Kummer sequence Galois-equivariant abelian”; “Tate-Shafarevich singular finite fields”; “Brauer group unit group finite field”.
6. “Brauer unités schéma fini Kahn”; “H^2 G_m finitely generated singular finite fields”; “Brauer non-torsion finite field”; “Weil-etale units Brauer group”.
7. “Louis Esser Non-torsion Brauer groups positive characteristic pdf arxiv”; “On the splitting of the Kummer exact sequence arxiv”; “A finiteness theorem for the Brauer group Skorobogatov Zarhin pdf”; “Brauer group finitely generated Z[1/p]”.
8. “Skorobogatov Zarhin 2.3 Hodge index”; “Néron-Severi non-degenerate any characteristic pairing”; “Hodge index theorem divisors arbitrary characteristic higher dimensional”; “Kummer split Pic finite field”.
9. “SGA 6 XIII 7.4 Hodge”; “Kummer sequence splits smooth finite fields”; “Pic Galois-equivariant direct summand smooth Brauer”.
10. Primary-locator searches for de Jong Theorem 4.1, Deligne Weil II 3.3.1, SGA6 XIII 7.4, and the original Lang–Néron article.
11. “R^2 G_m curve henselian Brauer”; “R^2 G_m smooth curve arbitrary scheme”; “Brauer relative curve singular base”; “abelian scheme Jacobian etale locally”.
12. “Brauer modulo torsion finitely generated”; “H2 Gm finitely generated finite field schemes”; “Brauer-Grothendieck finitely generated finite field”; “cohomology G_m singular finite fields Kahn”.

Search results from recent autogenerated-looking course sites, mirrors, and problem aggregators were not used as mathematical authorities. Several arXiv/Numdam PDF opens failed and were replaced by author or primary archive URLs where available. No inaccessible source was represented as read.

## 8. Overall independent verdict

The correctly qualified statements are consistent with all concrete tests performed. Claim A admits the independent proof architecture above, and the broad-base extension can be handled without a singular Néron mapping theorem. B's strongest all-schemes finite-generation assertion remains the key unproved bridge in this record. Assuming that bridge, the equal-units and curve-family consequences are formal, and the pointed-Jacobian part of C follows from a singularity-safe Leray-filtration argument. The converse to T_p reduces to regular pencils over open subsets of P¹ and is substantially easier.

This record is **not a certification that all three claims have been completely re-proved**. It distinguishes deductions I can justify, plausible routes requiring completed lemmas, source-scope hazards, and deliberate stronger false controls.
