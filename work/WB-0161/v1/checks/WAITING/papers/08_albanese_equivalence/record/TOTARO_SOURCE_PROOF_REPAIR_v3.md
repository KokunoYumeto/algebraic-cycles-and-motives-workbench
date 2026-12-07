# Totaro 2016: exact local source corrections and a field-explicit proof repair — version 3

**Status:** Corrected citation-worker formulation, submitted for a separate targeted referee check. Version 1 remains unchanged at `TOTARO_SOURCE_PROOF_REPAIR.md`, SHA256 `41d00882ad2a7c73c4a5f931ee6a7fcc3026a782cb62e846b1bfcf193a6de7fc`. Version 2 is preserved separately at SHA256 `c4647046f9ecfe391f9caba4830dbb239de140dff9b9ca0bf95357102b8982dc`. The referee /root/recover_archive found that version 1 incorrectly inferred an integral cohomological equality in the possibly nonsaturated sublattice M=P_*N from a Chow equality after applying P. This version works throughout in the full free lattice N and does not use injectivity of H¹(F,M)→H¹(F,N). This record concerns the published source, not a mathematical defect in the supplied paper08 manuscript. It does not claim that Totaro's Theorem3.1 is false. No manuscript edit is made here.

**Checker:** /root/cyclotomic_citations, GPT-6 Astra Pro; inherited effort setting, exact value not exposed. Actual inspection and writing:7December2026UTC. The frozen independent paper08 proof was read only after its freeze. No information has been sent to the protected second independent worker.

## Primary text and inspection

Burt Totaro, *Complex varieties with infinite Chow groups modulo2*, Annals of Mathematics183(1)(2016),363–375, DOI10.4007/annals.2016.183.1.7. Publisher PDF: https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n1-p07-p.pdf . Local file `/tmp/audit_geometry_inputs/sources/Totaro_infinite_Chow_2016.pdf`,366417bytes,SHA256 `935c2781799c9b9243ff69ca528061990abf6ffd1f2e55ae61682c94c86b9341`.

The full mathematical argument in §§1–3, printedpp364–374, was read, including Proposition2.2, Lemma2.3, Theorem3.1 and Lemmas3.2–3.3. Actual publisher-page images were additionally viewed for printedpp369,371–373 (physicalPDF7,9–11). Imported results of Bloch–Esnault, Hain, Merkurjev–Suslin, Borel, and the Lefschetz standard conjecture for abelian varieties are imported results; this is not a new independent proof of those theorems.

The arXiv history1502.02071 was opened: onlyv1,6February2015, is listed. The publisher page and the author's publications page were searched for a correction notice; none was located in that bounded search. Absence of a search hit is not a certification that no correction exists.

## 1. Definite formula and notation corrections

### T08-TOTARO-ISOGENY — mathematics

In the proof of Lemma3.2, printedp372/PDF10, the displayed source/target Chow groups and the second push–pull composite are interchanged. For an isogeny \(f:A\to B\) of degree \(d\), the exact identities are
\[
 f_*f^*=d\,\mathrm{id}_{\mathrm{CH}^*(B)},\qquad
 f^*f_* =\sum_{a\in\ker(f)(k)}
       \operatorname{length}(\mathcal O_{\ker(f),a})\,t_a^*
       \quad\text{on }\mathrm{CH}^*(A).
\]
The multiplicities are1 in the characteristic-zero application. They must be retained for the lemma's literal arbitrary-characteristic scope, since an isogeny of degree prime to ell need not be separable in characteristic different from ell.

Translations act as the identity modulo algebraic equivalence. The subgroup of algebraically trivial cycles over an algebraically closed field is divisible, and hence is contained in \(\ell^c\mathrm{CH}^*\). Thus both composites are multiplication by \(d\) after reduction modulo \(\ell^c\). If \(d\) is prime to \(\ell\), this multiplication is invertible, and \(d^{-1}f_*\) is a two-sided inverse to
\[
 f^*: \mathrm{CH}^*(B)/\ell^c\longrightarrow
        \mathrm{CH}^*(A)/\ell^c.
\]
This is a complete correction of the local proof; the stated lemma survives.

### T08-TOTARO-COSETS — mathematics

At the bottom of printedp372/PDF10, the set is printed \(\mathrm{Sp}(6,\mathbf Q)\backslash\mathrm{Sp}(6,\mathbf Z)\). The required right-coset set is
\[
 \mathrm{Sp}(6,\mathbf Q)/\mathrm{Sp}(6,\mathbf Z),
\]
as is correctly written in the continuation on printedp373. The stabilizer statement in Lemma3.3 gives \(g_1D=g_2D\) precisely when \(g_2^{-1}g_1\in\mathrm{Sp}(6,\mathbf Z)\), which proves the correction.

### T08-TOTARO-WEIGHT — mathematics

Printedp369/PDF7, the explanation of weight \(m\) gives Frobenius absolute value \(q^m\). With the paper's stated \(m=-1\) for \(H^3(2)\), the correct absolute value is
\[
 q^{m/2}=q^{-1/2}.
\]
The only fact used in the proof is that the weight is nonzero, so there are no invariants over a finite extension. The factor-of-two error does not change that conclusion.

### T08-TOTARO-FIELDS — mathematics, with a notational subcase

Printedp371/PDF9 introduces a finite extension \(E'/E\) defining \(w\), then writes \(w\in\mathrm{CH}^2_{\mathrm{hom}}(A_{L'})\). This \(L'\) should be \(E'\). This isolated name mismatch is presentation.

More substantively, the next sentence takes \(\sigma\in\operatorname{Gal}(\overline L/L)\) and sets \(P_*(z-\sigma z)=0\). Section1 describes a nontrivial Ceresa sign character for the quadratic curve field \(E/L\), so the assertion over the whole group is not justified and has the wrong scope. Restriction to a field where the chosen Ceresa representative is actually defined repairs the argument completely, as follows. Merely knowing that the chosen point-dependent representative is invariant modulo every \(\ell^r\) is not silently treated as literal Chow invariance.

## 2. Complete field-explicit replacement for the nondivisibility contradiction

Retain the geometric objects and the earlier inputs of Proposition2.2. In particular let
\[
 N=H^3(A_{\overline L},\mathbf Z_\ell(2)).
\]
The lattice \(N\) is a finitely generated free \(\mathbf Z_\ell\)-module. Retain the uniform integer \(a\ge0\) obtained earlier in the proof, with
\[
 \ell^a P_*\bigl(\mathrm{CH}^2(A_{\overline L})[\ell^\infty]\bigr)=0.
 \tag{R1}
\]
Here and below \(\operatorname{AJ}_N\) is the usual Abel–Jacobi map with coefficients in the full integral lattice \(N\). We first apply the algebraic correspondence \(P\) to the cycle and then take its ordinary Abel–Jacobi class. Thus every rational equivalence used below gives an equality directly in cohomology with coefficients in \(N\). No assertion about a nonsaturated sublattice is needed.

Choose a finite extension \(E_0/E\) over which the curve has the chosen rational point and the actual cycle \(z=2y\) is defined. The Hain/nonzero-normal-function input used by Totaro gives
\[
 \alpha=\operatorname{AJ}_N(P_*z)\in H^1_{\mathrm{cont}}(E_0,N),
 \qquad \alpha\otimes\mathbf Q_\ell\ne0.
 \tag{R2}
\]
The source's Hain input concerns precisely this nonzero rational primitive Abel–Jacobi class; the rational primitive summand is a direct summand of \(N\otimes\mathbf Q_\ell\), so passage to the full lattice does not erase it. One may enlarge \(E_0\) further if desired. The weight argument used for Lemma2.3 applies to the whole \(N\): for every finite extension \(F/E_0\), \(N^{G_F}=0\) because \(N\otimes\mathbf Q_\ell\) has pure weight \(-1\). The continuous inflation–restriction sequence therefore gives an isomorphism \(H^1(E_0,N)\simeq H^1(F,N)^{\operatorname{Gal}(F/E_0)}\) when \(F/E_0\) is finite Galois, and in particular injective restriction. Nonvanishing consequently persists under finite extension. No descent of the actual Chow representative to \(E\) is needed.

The degree-one continuous-cohomology comparison gives
\[
 H^1_{\mathrm{cont}}(E_0,N)\cong
 \varprojlim_r H^1(E_0,N/\ell^rN).
 \tag{R3}
\]
Indeed, the possible derived-limit term is \(\varprojlim^1 H^0(E_0,N/\ell^rN)\), which vanishes because these groups are finite. Therefore the group in(R3) is ell-adically separated: an element divisible by every \(\ell^b\) maps to zero at every finite level and is zero. Choose \(b>0\) with
\[
 \alpha\notin \ell^b H^1_{\mathrm{cont}}(E_0,N).
 \tag{R4}
\]

Suppose for contradiction that \(\ell^{a+b}w=z\) in \(\mathrm{CH}^2(A_{\overline L})\). The torsion-free cohomology and \(\operatorname{cl}(z)=0\) imply \(\operatorname{cl}(w)=0\). Choose a finite Galois extension \(E'/E_0\) defining \(w\). For \(\sigma\in\operatorname{Gal}(E'/E_0)\), literal invariance of \(z\) gives
\[
 \ell^{a+b}(w-\sigma w)=0
       \quad\text{in }\mathrm{CH}^2(A_{\overline L}).
\]
By(R1),
\[
 \ell^a P_*(w-\sigma w)=0
       \quad\text{in }\mathrm{CH}^2(A_{\overline L}).
 \tag{R5}
\]

All of these finitely many rational-equivalence witnesses, together with the witness for \(\ell^{a+b}w=z\), descend to a finite extension. Enlarge to a finite Galois extension \(F/E_0\) containing \(E'\) and those witnesses. Since \(E'/E_0\) is Galois, the actions on \(w\) are indexed by the finite group \(\operatorname{Gal}(E'/E_0)\); thus(R5) holds over \(F\) for every relevant automorphism. It follows that
\[
 \beta=\ell^a\operatorname{AJ}_N(P_*w_F)
   \in H^1(F,N)^{\operatorname{Gal}(F/E_0)}.
\]
The full-lattice inflation–restriction argument just given supplies a unique
\(u\in H^1(E_0,N)\) restricting to \(\beta\). Applying Abel–Jacobi to the relation over \(F\) gives
\[
 \operatorname{res}_{F/E_0}(\ell^b u)
   =\ell^{a+b}\operatorname{AJ}_N(P_*w_F)
   =\operatorname{res}_{F/E_0}(\alpha).
\]
Restriction is injective by that same full-lattice argument, hence \(\ell^b u=\alpha\), contradicting(R4). Consequently
\[
 z\notin\ell^{a+b}\mathrm{CH}^2(A_{\overline L}),
\]
which is precisely the nondivisibility input needed in Theorem3.1.

This replacement uses the source's already imported nonzero Abel–Jacobi input and uniform torsion bound. It repairs the descent bookkeeping; it does not purport to replace Hain, Bloch–Esnault, or Merkurjev–Suslin with a new proof.

## 3. Two precision points in the earlier cohomological argument

The sentence on p369 asserting the inverse-limit comparison for all cohomological degrees is not needed. Formula(R3) in degree1 follows directly from finite invariants and is all that Lemma2.3 and the contradiction require. No blanket all-degree comparison is being certified here.

The uniform bound(R1) can be justified without assuming that arbitrary coniveau inverse systems are levelwise surjective. Let
\(C=N^1H^3(A_{\overline L},\mathbf Q_\ell/\mathbf Z_\ell(2))\).
For the abelian variety, integral cohomology is torsion-free. Merkurjev–Suslin's coefficient comparison in §18.4, using ell-divisibility of \(H^2(\overline L(A),\mathbf Q_\ell/\mathbf Z_\ell(2))\), identifies the finite-level coniveau subgroup with \(C[\ell^r]\). The group \(C\) is a subgroup of a finite direct sum of \(\mathbf Q_\ell/\mathbf Z_\ell\); its Pontryagin dual is a quotient of a finitely generated \(\mathbf Z_\ell\)-module. Hence \(C\) is a direct sum of a divisible group of finite corank and a finite ell-group. Its Tate module records its divisible part. This also supplies a missing saturation justification for the preceding inference on printed p367: Bloch–Esnault makes the finite-level coniveau subgroup \(C[\ell]\) proper in the ambient \(\ell\)-torsion. If the divisible corank of \(C\) is \(r\), its divisible summand already contributes an \(r\)-dimensional subspace of \(C[\ell]\), so \(r\leq\dim_{\mathbf F_\ell}C[\ell]<b_3(A)\). Thus \(T_\ell(C)\otimes\mathbf Q_\ell\) is a proper rational subspace. Properness of an arbitrary mod-ell image alone would not have justified this inference, because a nonsaturated sublattice can have full rational span; the coefficient-compatible identification with \(C[\ell^r]\) is essential. The theta part lies in coniveau, and irreducibility of the primitive monodromy representation then identifies this proper rational Tate subspace with the theta part annihilated by \(P\). Therefore \(P\) kills the divisible part of \(C\), while its remaining image is finite and killed by some \(\ell^a\). The Merkurjev–Suslin identification of Chow torsion with this coniveau subgroup gives(R1). This supplies the group-theoretic justification for the compressed finite-index-to-uniform-bound passage on pp367–368.

## 4. Priority and use in paper08

Corollary0.2 on p364 already constructs infinite ell-torsion using the generic abelian threefold times a very general elliptic curve and SchoenTheorem0.2. Paper08 should credit this exterior-product construction explicitly. Its new quotient-survival argument must be distinguished from this ordinary-Chow result. The countable algebraic-closure-of-function-field formulation is explicit in §1p365 and in the opening of the proof of Theorem3.1; no unstated descent from an arbitrary complex very-general point is needed.

The nearest proof supports the stated Totaro theorem after the precise local corrections above. A separate referee's acceptance of this corrected version remains to be appended; no final manuscript acceptance at a later hash is claimed by this record.
