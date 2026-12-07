# Targeted referee check: Totaro source-proof repairs

**Referee:** GPT-6 Astra Pro, `/root/recover_archive`; inherited effort (exact setting not exposed by runtime).

**Date:** 7 December 2026 UTC. This is a targeted check of an authored correction record, not a blinded statement-only reproof. No manuscript has been edited. No proof information has been sent to either protected independent worker.

**Decision:** **PASS for version 3**, with the detailed justifications and source-access limits below. The local corrections preserve the statements of Totaro's Proposition 2.2, Lemma 3.2 and Theorem 3.1. They do not establish that the published theorem is false. The deep geometric inputs remain imported theorems.

## 1. Exact objects reviewed

| Object | Bytes | SHA-256 | Disposition |
|---|---:|---|---|
| `TOTARO_SOURCE_PROOF_REPAIR.md` | 10,639 | `41d00882ad2a7c73c4a5f931ee6a7fcc3026a782cb62e846b1bfcf193a6de7fc` | Preserved initial candidate; its integral coefficient descent was not accepted. |
| `TOTARO_SOURCE_PROOF_REPAIR_v2.md` | 11,945 | `c4647046f9ecfe391f9caba4830dbb239de140dff9b9ca0bf95357102b8982dc` | Entire text read; full-lattice descent fixes the identified defect. |
| `TOTARO_SOURCE_PROOF_REPAIR_v3.md` | 12,802 | `845a5925d70b396a74da3f8911ef58bfeb83f214178d548244eefee5f5893e34` | Entire v2 text plus the complete literal v2-to-v3 diff read; accepted candidate. |
| Published Totaro PDF | 366,417 | `935c2781799c9b9243ff69ca528061990abf6ffd1f2e55ae61682c94c86b9341` | Primary mathematical source personally read. |

The three correction records are in this directory. The primary PDF is `/tmp/audit_geometry_inputs/sources/Totaro_infinite_Chow_2016.pdf`; its page-marked text is alongside it. I personally read the relevant mathematical text of §§1–3, especially printed pp. 365–374, including the field definitions, the coniveau argument, the continuous-cohomology argument and the isogeny argument. I also personally viewed the rendered publisher page at printed p. 372, physical PDF page 10, as `/tmp/audit_geometry_inputs/sources/Totaro_referee_p372.png`. The citation worker's additional image inspections are distinct evidence and are not represented here as my own image inspections.

The accepted correction is conditional only on the ordinary use of the identified deep published inputs: Bloch–Esnault's coniveau theorem, Hain's nonzero primitive Ceresa normal function, Merkurjev–Suslin's torsion/coefficient results, the algebraicity of the Lefschetz projector for abelian varieties, and the monodromy and arithmetic-group inputs already used by Totaro. This report does not reprove those independent source theorems.

## 2. The initial candidate's coefficient problem, and why version 3 fixes it

Let

\[
N=H^3(A_{\overline L},\mathbf Z_\ell(2)),\qquad M=P_*N\subset N.
\]

The original proposed repair used an Abel–Jacobi class with values in `M` and inferred an equality there from a Chow equality after applying the correspondence `P`. That implication needed justification: a Chow equality gives equality of the ordinary Abel–Jacobi classes in `H^1(F,N)`, whereas the inclusion

\[
H^1(F,M)\longrightarrow H^1(F,N)
\]

need not be injective. The subgroup `M` need not be saturated in `N`. Rational direct-summand statements do not imply this integral injectivity.

There is a concrete group-cohomological adverse example to the unqualified implication. For an odd prime `ell`, let `Gamma=Z_ell` act on `N=Z_ell` with a topological generator acting as multiplication by `1+ell`, and put `M=ell N`. Then

\[
H^1(\Gamma,N)=N/\ell N,\qquad
H^1(\Gamma,M)=M/\ell M,
\]

but the inclusion-induced map from the second group to the first is zero. This is an adverse control for the proposed inference, not a counterexample to Totaro's geometric theorem.

Version 3 avoids the issue completely. It first applies the actual algebraic correspondence to the Chow cycle and then uses the usual Abel–Jacobi map with the **full coefficient lattice**:

\[
\alpha=\operatorname{AJ}_N(P_*z),\qquad
\beta=\ell^a\operatorname{AJ}_N(P_*w_F).
\]

Every rational equivalence used in the proof now gives an equality directly in the same full-coefficient group. There is no hidden appeal to saturation, to an integral primitive direct-sum decomposition, or to the injectivity rejected above. The full lattice `N` is free and pure of weight `-1`, so the restriction argument applies to it just as it applies to the source's primitive image lattice. **This correction passes.**

## 3. Field of definition and nonzero Abel–Jacobi input

Totaro's `L` is the function field over `Q(zeta_N)` of the level moduli space of principally polarized abelian threefolds; it is finitely generated over `Q`. The curve-moduli function field `E` is a quadratic extension of `L`. The actual point-dependent Ceresa representative is defined only after a finite extension of `E`, whereas its reductions modulo powers of `ell` have the stated independence from that choice. These distinctions appear explicitly on printed pp. 365–366.

The correction chooses a finite extension `E_0/E` on which the chosen curve point and the actual cycle `z=2y` are defined. This makes `z` literally invariant under `G_{E_0}` as a Chow class. It does not confuse invariance modulo every `ell^r` with literal Chow invariance. Nor does it use the larger group `G_L`, on which the Ceresa sign character can be nontrivial.

The correspondence `P` is defined over `L`, hence over `E_0`, and acts functorially on cycles, cohomology and Abel–Jacobi classes. The rational primitive Ceresa class supplied by Hain is nonzero. Applying `P`, which is an isomorphism on the rational primitive summand, keeps it nonzero. The primitive rational summand is a direct summand of `N tensor Q_ell`, so passing to the full lattice does not erase the rational class. In particular,

\[
\alpha=\operatorname{AJ}_N(P_*z)\in H^1_{\mathrm{cont}}(E_0,N),
\qquad \alpha\otimes\mathbf Q_\ell\ne0.
\]

Taking the finite cover required to define the point does not destroy this input: a nonzero additive homomorphism on the Torelli group remains nonzero on any finite-index subgroup. Equivalently, after an actual class has been formed, the injective finite restriction proved below preserves nonvanishing. The geometric Hain input itself is being imported, not reconstructed from the field bookkeeping.

**Assessment:** the exact field and coefficient scope is correct. The repair needs neither a descent of the actual representative to `E` nor a claim of invariance under all of `G_L`.

## 4. Continuous degree-one cohomology and finite restriction

The following details justify the compressed reference to continuous inflation–restriction in version 3.

For `N_r=N/ell^r N`, the continuous-cohomology comparison in degree one has the exact sequence

\[
0\longrightarrow \varprojlim{}^1 H^0(G,N_r)
\longrightarrow H^1_{\mathrm{cont}}(G,N)
\longrightarrow \varprojlim H^1(G,N_r)\longrightarrow0.
\]

Every `H^0(G,N_r)` is finite. Its inverse system therefore satisfies the Mittag–Leffler condition, so the derived-limit term vanishes. No assertion that all the groups `H^1(G,N_r)` are finite is used; for these function fields such a blanket assertion would be unjustified. No all-degree inverse-limit comparison is needed either.

Consequently, a class divisible by every `ell^b` has zero image in every finite-level `H^1(G,N_r)`, since that group is killed by `ell^r`, and hence is zero. This proves precisely the separatedness required to choose `b>0` with `alpha` not in `ell^b H^1(E_0,N)`.

Now take a finite Galois extension `F/E_0`, let `H=G_F`, `G=G_{E_0}` and `Q=G/H`. Since `E_0` and `F` are finitely generated over `Q`, the good-reduction weight argument applies. The representation `N tensor Q_ell` has weight `3-2(2)=-1`; at a suitable closed finite-field point a Frobenius has eigenvalues of absolute value `q^(-1/2)`, so none is 1. Thus

\[
N^H=0.
\]

For finite coefficients, Hochschild–Serre gives

\[
0\to H^1(Q,N_r^H)\to H^1(G,N_r)
\to H^1(H,N_r)^Q\to H^2(Q,N_r^H).
\]

The finite groups `N_r^H` form an inverse system with limit `N^H=0`. A finite inverse system with zero inverse limit is pro-zero: at each fixed level the descending chain of images stabilizes, and its stable image is the projection of the inverse limit. Thus the transition maps into that level eventually vanish. Functoriality makes both outer cohomology systems pro-zero as well. Their limits vanish; the finite left-hand systems have zero derived limit. Passing to inverse limits, and using the degree-one comparison just proved, yields

\[
H^1_{\mathrm{cont}}(E_0,N)
\xrightarrow{\ \sim\ }
H^1_{\mathrm{cont}}(F,N)^{\operatorname{Gal}(F/E_0)}.
\]

In particular restriction is injective. This supplies both the existence of the descended class and the injectivity needed at the end of the contradiction. **The argument passes for the full lattice, without an integral primitive splitting.**

## 5. The rational-equivalence witnesses and the contradiction

Assume `ell^(a+b) w=z` in `CH^2(A_barL)`. Since the integral degree-four cohomology of an abelian variety is torsion-free and `z` is homologically trivial, `w` is homologically trivial. This is an integral implication, not merely a rational-homological assertion.

Choose a finite Galois extension `E'/E_0` defining `w`. For each `sigma` in its finite Galois group, literal invariance of `z` gives

\[
\ell^{a+b}(w-\sigma w)=0.
\]

The uniform torsion input

\[
\ell^a P_*\bigl(\mathrm{CH}^2(A_{\overline L})[\ell^\infty]\bigr)=0
\tag{T}
\]

therefore gives `ell^a P_*(w-sigma w)=0`. A rational equivalence is witnessed by finitely many subvarieties and rational functions. There are finitely many `sigma`, so all these witnesses, together with the original relation, are defined after one finite extension. Taking its Galois closure gives a finite Galois `F/E_0` containing `E'` on which all the equalities hold. Because `E'/E_0` was Galois, every element of `Gal(F/E_0)` acts on `w` through one of the already treated finite set of conjugates.

Applying the full-lattice Abel–Jacobi map now shows that

\[
\beta=\ell^a\operatorname{AJ}_N(P_*w_F)
\]

is invariant under `Gal(F/E_0)`. Section 4 supplies a unique `u` over `E_0` restricting to `beta`. The main rational equivalence over `F` gives

\[
\operatorname{res}_{F/E_0}(\ell^b u)
=\ell^{a+b}\operatorname{AJ}_N(P_*w_F)
=\operatorname{res}_{F/E_0}(\alpha).
\]

Injectivity of restriction implies `ell^b u=alpha`, contradicting the selected `b`. Thus `z` is not divisible by `ell^(a+b)` over the algebraic closure, as required.

**Assessment:** every equality used before descent is established over an actual finite field of definition. No equality is moved from a geometric Chow group to an arithmetic Abel–Jacobi group without descending its rational-equivalence witness. The proof passes.

## 6. Coniveau: coefficient compatibility, proper rational span and a uniform bound

The extra paragraph in version 3 addresses two logically distinct issues in printed pp. 367–368: properness of the rational inverse-limit span, and passage from rational control to a uniform exponent at all finite levels.

Write `D=Q_ell/Z_ell`, `b_3=rank N`, and

\[
C=N^1H^3(A_{\overline L},D(2))\subset H^3(A_{\overline L},D(2))\simeq D^{b_3}.
\]

For an abelian variety, integral cohomology is torsion-free. The coefficient exact sequence therefore identifies `H^3(A,Z/ell^r(2))` with the `ell^r`-torsion of `H^3(A,D(2))`. At the function field `K=barL(A)`, Merkurjev–Suslin's norm-residue comparison makes `H^2(K,D(2))` ell-divisible. Equivalently it is the direct-limit group described by `K_2^M(K) tensor D`. The coefficient exact sequence then makes

\[
H^3(K,\mathbf Z/\ell^r(2))\longrightarrow H^3(K,D(2))
\]

injective. Taking kernels of restriction to the function field gives the **coefficient-compatible identity**

\[
N^1H^3(A,\mathbf Z/\ell^r(2))=C[\ell^r].
\tag{C}
\]

Under (C), the inverse-limit transition corresponds to multiplication by `ell` on the torsion subgroup, so the inverse limit is `T_ell C`. This is not an assumption that all coniveau transition maps are surjective.

A subgroup `C` of `D^(b_3)` has Pontryagin dual a quotient of `Z_ell^(b_3)`; exactness here follows from the divisibility, hence injectivity, of `D`. Thus its dual is a finitely generated `Z_ell`-module, and

\[
C\simeq D^r\oplus F
\]

for a finite ell-primary group `F`. This is an abstract decomposition; no canonical splitting is asserted. Its Tate module records precisely the divisible summand.

Bloch–Esnault gives properness of the finite-level coniveau subgroup at `ell`. By (C),

\[
r\leq \dim_{\mathbf F_\ell}C[\ell]
<b_3.
\]

It follows that `T_ell C tensor Q_ell` is a proper rational subspace. This implication would not follow merely from properness of the reduction of an arbitrary nonsaturated integral lattice: for example `ell Z_ell^b` has full rational span despite zero reduction in `Z_ell^b/ell`. The identity (C) and the cofinite structure of `C` are the essential additional information.

The rational Tate subspace contains the theta summand and is Galois invariant. The irreducibility of the primitive monodromy representation then forces this proper subspace to equal the theta summand. The correspondence `P` annihilates it. Since the ambient integral Tate module is free, the map induced by `P` on `T_ell C` is already zero integrally. A map from a finite-corank divisible ell-group to `D^(b_3)` is determined by its map on Tate modules, so `P` kills the divisible part of `C`. Its remaining image is the image of the finite group `F`, and is killed by a fixed `ell^a` independent of the level.

Merkurjev–Suslin identifies Bloch's injective map on `CH^2[ell^infinity]` with this coniveau subgroup and is compatible with algebraic correspondences. The uniform bound (T) follows. This proves exactly the strength required in Section 5, including `ell=2`; no prime-to-2 argument was inserted.

**Assessment:** version 3 closes both the saturation/properness inference and the uniform-bound inference. It neither assumes an unjustified surjectivity of coniveau transition maps nor claims a vanishing finite residual group.

## 7. Other source corrections

### 7.1 Isogeny formulas, including inseparable isogenies

For a finite flat isogeny `f:A->B` of degree `d`, the correct projection formula is

\[
f_*f^*=d\,\mathrm{id}\quad\text{on }\mathrm{CH}^*(B).
\]

The fiber product `A x_B A` is identified with `A x ker(f)`. Flat base change and its fundamental cycle give

\[
f^*f_*=
\sum_{a\in\ker(f)(k)}
\operatorname{length}(\mathcal O_{\ker(f),a})\,t_a^*
\quad\text{on }\mathrm{CH}^*(A).
\]

The direction of translation is immaterial to the sum because inversion permutes the kernel points with their lengths. The length factors are required if the kernel group scheme is not reduced. A degree prime to `ell` need not be prime to the field characteristic, so separability cannot be silently assumed in the lemma's arbitrary-characteristic statement.

Translation changes a Chow class by an algebraically trivial class. Over an algebraically closed field, the algebraically trivial subgroup is divisible, so that difference vanishes modulo `ell^c`. Both composites are therefore multiplication by `d` modulo `ell^c`, and, for `gcd(d,ell)=1`, `d^(-1) f_*` is a two-sided inverse to `f^*`. The displayed groups and composites in the correction are the correct ones. Principal polarizations are not used in this local lemma, but no additional strengthening is required for its application.

### 7.2 Cosets

From the stabilizer equality for the hyperelliptic divisor, `g_1 D=g_2 D` holds precisely when `g_2^(-1)g_1` belongs to `Sp(6,Z)`. The orbit is therefore indexed by the right cosets `Sp(6,Q)/Sp(6,Z)`. The reverse quotient printed at the end of p. 372 is a slip; the continuation on p. 373 has the correct quotient. The repair agrees with the actual group action.

### 7.3 Weight and all-degree comparison

The conventional weight formula is `q^(m/2)`, so the relevant weight `m=-1` gives `q^(-1/2)`, not `q^(-1)`. The no-invariants argument needs only that the absolute value differs from 1, so the correction changes no conclusion. The source's all-degree continuous-cohomology assertion is not needed; Section 4 above supplies the exact degree-one statement actually used.

### 7.4 Field-name slip and substantive field scope

The `L'` in the sentence defining `w` on printed p. 371 is a variable-name slip for `E'`. The use of all of `Gal(barL/L)` in the subsequent Ceresa equality is a separate substantive scope issue because of the quadratic sign character. Version 3 treats these separately and resolves the substantive issue by choosing `E_0` and descending the finite witnesses.

## 8. Consequence for paper08 and credit

The proof of the paper08 fourfold seed uses Totaro's infinite `CH^2/ell` input, Merkurjev–Suslin's finiteness of `CH^2[ell]`, and Schoen's exterior-product injection. The correction accepted here supports the local source argument for the first input. It does not replace the independently checked finite-torsion-to-`Q_ell/Z_ell` lemma or the paper08 quotient-survival argument.

Totaro's Corollary 0.2, printed p. 364, already constructs infinite ordinary-Chow ell-torsion by the same abelian-threefold/very-general-elliptic exterior product. That construction deserves explicit prior credit. The further claim that a generic member survives with infinite order in the paper08 quotient is a separate argument; this report does not attribute that conclusion to Totaro or Schoen.

No additional computation is required for these symbolic correction steps. In particular no numerical experiment could certify the Galois descent, Tate-module comparison, or generic normal-function input. The existing code package is not represented as testing these theorems.

## 9. Sources and access limits

Totaro, B. (2016). Complex varieties with infinite Chow groups modulo 2. *Annals of Mathematics, 183*(1), 363–375. https://doi.org/10.4007/annals.2016.183.1.7 . Publisher PDF: https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n1-p07-p.pdf . Primary PDF and mathematical text were personally inspected as specified above.

Merkurjev, A. S., & Suslin, A. A. (1983, English translation of 1982 original). K-cohomology of Severi–Brauer varieties and the norm residue homomorphism. *Mathematics of the USSR-Izvestiya, 21*(2), 307–340. https://doi.org/10.1070/IM1983v021n02ABEH001793 . Corollary 18.1 and §18.4, printed pp. 338–339, were personally read through MathNet's primary English PDF. The current successful web PDF URL was https://www.mathnet.ru/links/200c3da5ab8bec1f54d746fe993ce400/im1657_eng.pdf . The successful web retrieval exposed the needed text, but a complete local PDF was not obtained; no local PDF hash or personal image inspection of those pages is claimed. The citation worker separately retains a clearly identified text extract rather than falsely labeling it a PDF.

The deep source results named in Section 1 remain imported at their identified source scope. The citation worker's bounded correction-notice search is not an independent search performed by this referee. No claim is made that no erratum, alternative proof, or subsequent discussion exists anywhere.

**Final targeted disposition:** version 3, SHA-256 `845a5925d70b396a74da3f8911ef58bfeb83f214178d548244eefee5f5893e34`, is mathematically accepted for the local repair and for the subsequent use of the repaired source argument. Earlier manuscript acceptances remain bound to their own hashes. Any revised manuscript containing these additions still needs a literal integration check at its final source hash.
