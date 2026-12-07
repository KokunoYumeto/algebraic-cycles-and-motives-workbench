# Paper 01: independent reconstruction of the arithmetic corank and two-boundary theorems

## Status, scope, and exposure declaration

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode. The inherited reasoning-effort setting is not exposed and is not asserted. Date: 6 December 2026.

This record is frozen before reading the supplied proofs of `thm-brauer-arithmetic-corank` and `thm-brauer-two-boundary`. The exact statement-and-definition extraction used is `tmp/p01_arithmetic_regulator_statements_only.tex`, SHA-256 `4300af8912376f9696e76d00a46fd307d5880a2333049d30ef98209b47f99049`. The incoming manuscript is `incoming/telegram_001/01_2612.00004v4/VOL_III_A_MOTIVES_papers_tate_brauer.tex`, SHA-256 `84cf95496181f2eba42e0dd4953fb9a5b1a2f9848ffa899d62c0a62ce3e7370a`.

**Exposure:** I had audited incoming lines 2650–3654; I had seen a structural `rg` inventory of later section headings and statement labels, and the bibliography at lines 4100–4301. The parent had mentioned the number-ring corank formula, the names of the boundary constructions, published-source checks, and small numerical controls. I had already used the corrected global-duality theorem for the preceding affine-curve audit. I had not read either supplied proof in lines 3655–4100, nor a proof outline extracted from those regions. This is a statement-led independent reconstruction with that disclosed background, not a claim of complete prior isolation.

**Outcome:** Both statements admit the proofs below. No counterexample or remaining mathematical obstruction was found. The arithmetic calculation uses corrected Cassels–Tate duality, including the completion convention. The boundary calculation uses two ordinary Gysin sequences rather than requiring a general weight spectral sequence. Its surface splitting is canonically supplied by the intersection pairing on the entire geometric Néron–Severi space. These proofs do not assume finiteness of a Tate–Shafarevich group, the Tate conjecture, or Frobenius semisimplicity.

The exact published inputs opened are listed in the source ledger. “Reconstructed” means that the new deductions and their interfaces were checked; it does not mean that all of global duality, purity, higher-Chow localization, or the Hodge index theorem were re-proved. For the regulator I use the conventional compatibility of the étale cycle realization with localization and Gysin maps, as furnished by the motivic comparison and Gysin construction; I did not reconstruct Bloch's cycle map at the level of individual étale cochains.

## 1. Number-ring corank theorem

### 1.1 Statement and notation

Let \(K\) be a number field, \(S=\operatorname{Spec}\mathcal O_K[1/N]\), and let \(\ell\mid N\). Let \(A/S\) be an abelian scheme of dimension \(h\), with dual \(A^t\). Write \(\Sha(A)\) for the kernel of localization of \(H^1(K,A_K)\) at **all** places.

Set
\[
 P=\left(\prod_{v\mid\ell}A^t(K_v)^\wedge_\ell\right)
       \otimes_{\mathbf Z_\ell}\mathbf Q_\ell,\qquad
 C=\operatorname{im}\bigl(A^t(K)\otimes\mathbf Q_\ell\to P\bigr),
\]
\[
 d=[K:\mathbf Q]h,\qquad c=\dim_{\mathbf Q_\ell}C.
\]
The compact Selmer group
\(\mathcal S=\varprojlim_n\operatorname{Sel}_{\ell^n}(A^t/K)\)
and its Kummer sequence induce
\[
 \delta:T_\ell\Sha(A^t)\otimes\mathbf Q_\ell\longrightarrow P/C.
\]
The claim is that \(H^1(S,A)[\ell^\infty]\) has finite cotype and corank
\[
 d-c+\dim_{\mathbf Q_\ell}\ker\delta.
\]
It is finite exactly when \(\Sha(A)[\ell^\infty]\) is finite and \(c=d\).

### 1.2 Identify the global classes with allowed local support

The generic restriction \(H^1(S,A)\to H^1(K,A)\) is injective. For example, on the étale site the abelian scheme is the direct image of its generic fibre: properness gives the extension property for sections over étale schemes over \(S\). The low-degree generic Leray sequence gives injectivity and identifies its image with classes unramified at the finite places belonging to \(S\). At such a place \(v\), Lang's theorem over the finite residue field and henselian lifting give \(H^1(\mathcal O_v,A)=0\). Thus these are precisely the global classes locally trivial at every finite \(v\in S\). Passing between henselian and completed local torsor groups in this assertion is harmless; the **local-point duality theorem below must use completions**.

Let \(D\) consist of all finite places over the prime divisors of \(N\), together with the archimedean places. Inclusion of archimedean places is needed because \(H^1(S,A)\) imposes no local triviality condition there. At a real place, use the Tate-reduced degree-zero local point group, namely the quotient by the identity component. Complex places contribute zero.

Write
\[
 L_D=\prod_{v\in D}H^0(K_v,A^t)^\wedge_\ell,
\]
where \(H^0\) denotes the ordinary point group at finite places and the reduced group at real places. Let \(I_D\) be the image of the compact \(\ell\)-Selmer group in \(L_D\).

The corrected Cassels–Tate dual exact sequence, restricted to classes supported on \(D\), gives
\[
 0\longrightarrow\Sha(A)[\ell^\infty]
 \longrightarrow H^1(S,A)[\ell^\infty]
 \longrightarrow(L_D/I_D)^D\longrightarrow0. \tag{A1}
\]
Here the superscript \(D\) means Pontryagin dual, not the set of places. To see the support restriction directly, global duality identifies the image in the direct sum of all local \(H^1\)'s with the annihilator of the compact Selmer image. A local tuple supported on \(D\) annihilates that image exactly when it annihilates its projection \(I_D\) to \(L_D\). A global preimage of this tuple is locally trivial outside \(D\), hence belongs to \(H^1(S,A)\). This proves both the right-hand image and surjectivity in (A1).

The source is González-Avilés and Tan's abelian-variety dual sequence, with the correction in their published 2009 article, Theorem 1.1 and Remark 1.2. The arXiv v3 file of the latter lacks the numbered remark, so it is not the appropriate witness for that locator.

### 1.3 Compute the local rank

For \(v\mid\ell\), the \(\ell\)-adic Lie group \(A^t(K_v)\) has an open finite-index subgroup isomorphic to \(\mathcal O_{K_v}^{\,h}\) as a topological group. Consequently,
\[
 \operatorname{rank}_{\mathbf Z_\ell}A^t(K_v)^\wedge_\ell
       =h[K_v:\mathbf Q_\ell].
\]
For a finite \(v\nmid\ell\), an open subgroup is pro-residue-characteristic and its \(\ell\)-adic completion is zero; the remaining completion is finite. At real places the reduced group is finite, including for \(\ell=2\). Thus
\[
 L_D\otimes\mathbf Q_\ell=P,\qquad
 \operatorname{rank}_{\mathbf Z_\ell}L_D
       =h\sum_{v\mid\ell}[K_v:\mathbf Q_\ell]=d. \tag{A2}
\]
Milne, *Arithmetic duality theorems*, I, Theorem 3.2 and Lemma 3.3, supplies the local duality and the open Lie subgroup used here.

### 1.4 Finite cotype and compact Selmer rank

Milne, II, Proposition 5.1(a), already proves that the primary part \(H^1(S,A)[\ell^\infty]\) has finite cotype when \(\ell\) is invertible on \(S\). This checks that part of the claimed theorem directly. It also implies finite cotype for its subgroup \(\Sha(A)[\ell^\infty]\), and likewise for \(A^t\).

Equivalently, finite-level Selmer finiteness gives finite \(\Sha(A)[\ell]\); for a discrete \(\ell\)-primary group this means its Pontryagin dual is a finitely generated \(\mathbf Z_\ell\)-module. Česnavičius, Theorem 3.2 and Example 3.4, gives a modern statement of the required finite-level finiteness. Mordell–Weil and the finite-level Kummer sequences give
\[
 0\longrightarrow A^t(K)^{\wedge_\ell}
 \longrightarrow\mathcal S
 \longrightarrow T_\ell\Sha(A^t)
 \longrightarrow0. \tag{A3}
\]
The inverse-limit exactness on the left follows from the surjectivity of the transition maps on the Mordell–Weil quotients. The compact groups in (A3) are finitely generated \(\mathbf Z_\ell\)-modules, so \(I_D\) is closed and finitely generated.

After tensoring (A3) with \(\mathbf Q_\ell\), the local map on the first term has image \(C\). Dividing its image out defines precisely the map \(\delta\) appearing in the statement. Hence
\[
 \operatorname{rank}_{\mathbf Z_\ell}I_D
       =c+\operatorname{rank}_{\mathbf Q_\ell}\delta. \tag{A4}
\]
This also checks that \(\delta\) is canonical: changing a Selmer lift changes its local image by an element of \(C\).

### 1.5 Equality of the two Tate–Shafarevich coranks

Put \(t_A=\dim_{\mathbf Q_\ell}T_\ell\Sha(A)\otimes\mathbf Q_\ell\), and similarly \(t_{A^t}\). A polarization over \(K\) supplies a \(K\)-isogeny \(A\to A^t\). An isogeny in the reverse direction can be chosen so that the composites are multiplication by a positive integer. The induced maps preserve local triviality and therefore act on the two Tate–Shafarevich groups. On rational Tate modules these maps are inverse up to a nonzero scalar. Therefore
\[
 t_A=t_{A^t}. \tag{A5}
\]
This isogeny argument does not assume finiteness of either group. In particular, replacing compact Selmer by the completed Mordell–Weil group without accounting for \(T_\ell\Sha\) would not be justified.

Taking coranks in (A1) and using (A2)–(A5) gives
\[
\begin{aligned}
 \operatorname{corank}_{\mathbf Z_\ell}H^1(S,A)[\ell^\infty]
 &=t_A+d-c-\operatorname{rank}\delta\\
 &=d-c+\dim_{\mathbf Q_\ell}\ker\delta.
\end{aligned}
\]
This proves the formula.

### 1.6 Finiteness and edge cases

Both summands in the final expression are nonnegative because \(C\subset P\). Corank zero forces \(c=d\). Then \(P/C=0\), so \(\ker\delta\) is the entire rational Tate module of \(\Sha(A^t)\). Thus its dimension is zero, and (A5) and finite cotype imply that \(\Sha(A)[\ell^\infty]\) is finite. The converse follows by reversing the argument. Finite archimedean and non-\(\ell\)-adic local factors cannot change either the corank or this finiteness equivalence.

The theorem correctly uses the rank of the **local closure** \(c\), which can be smaller than the Mordell–Weil rank. Substituting the global rank would produce wrong expressions when global points have \(\ell\)-adic relations. The lower bound \(d-c\) follows without a Tate–Shafarevich finiteness hypothesis. If \(h=0\), all the spaces and groups in the calculation are zero; if \(c=d\) but \(\Sha[\ell^\infty]\) has positive corank, the formula correctly retains that corank.

## 2. Two-boundary regulator theorem

### 2.1 Statement and conventions

Let \(k\) be finite, \(\ell\ne\operatorname{char}k\), and \(r\ge2\). Let \(Y=\mathbf P_k^{2r}\). Let \(D_1,D_2\) be smooth positive-degree hypersurfaces meeting transversely in smooth \(S\), and set \(U=Y\setminus(D_1\cup D_2)\). Write \(a=\deg D_1\), \(b=\deg D_2\), and \(h=c_1(\mathcal O(1))\).

Let
\[
 V=\mathrm{CH}^{r-1}(S)\otimes\mathbf Q_\ell,\quad
 C=\bigl(\mathrm{CH}^{r}(D_1)\oplus\mathrm{CH}^{r}(D_2)\bigr)
       \otimes\mathbf Q_\ell,\quad
 Gz=(i_{1*}z,-i_{2*}z),
\]
\[
 H=H^{2r-2}(\bar S,\mathbf Q_\ell(r-1))^\Gamma.
\]
All Chow groups are of the indicated schemes over \(k\). Write \(g\) for the signed geometric cohomological Gysin map to the two hypersurfaces, and put \(H_0=\ker(g|_H)\). The choice of order fixes the sign convention for the double residue. Let \(R_U\) be the cokernel of the regulator in the statement.

### 2.2 Cohomological calculation by two Gysin sequences

Set \(X=Y\setminus D_1\) and \(T=D_2\setminus S\), so \(U=X\setminus T\).

Weak Lefschetz and Poincaré duality give
\[
 H^{2r-2}(\bar D_a,\mathbf Q_\ell(r-1))
       =\mathbf Q_\ell h_{D_a}^{r-1},\qquad
 H^{2r}(\bar D_a,\mathbf Q_\ell(r))
       =\mathbf Q_\ell h_{D_a}^{r}.
\]
The Gysin maps to the adjacent even cohomology groups of \(Y\) are nonzero maps of one-dimensional spaces: in the hyperplane bases they multiply by the positive degree of the hypersurface. They are therefore isomorphisms over \(\mathbf Q_\ell\), even if \(\ell\) divides a degree.

The localization sequence for \(D_1\subset Y\) consequently gives
\[
 H^{2r}(\bar X,\mathbf Q_\ell(r+1))
    \simeq H^{2r-1}(\bar D_1,\mathbf Q_\ell(r)),\qquad
 H^{2r+1}(\bar X,\mathbf Q_\ell(r+1))=0. \tag{B1}
\]
The nonzero group on the right of (B1) is pure of weight \(-1\), by Deligne's theorem for smooth projective varieties.

Localization for \(T\subset X\) shows that the residue map
\[
 H^{2r}(\bar U,\mathbf Q_\ell(r+1))
   \longrightarrow H^{2r-1}(\bar T,\mathbf Q_\ell(r))
\]
is surjective, with kernel a quotient of the weight-\(-1\) group in (B1). Localization for \(S\subset D_2\) similarly identifies the residue image of \(H^{2r-1}(\bar T,\mathbf Q_\ell(r))\) with
\[
 \ker\!\left[
 H^{2r-2}(\bar S,\mathbf Q_\ell(r-1))
    \xrightarrow{i_{2*}}
 H^{2r}(\bar D_2,\mathbf Q_\ell(r))
 \right].
\]
Its kernel is a quotient of \(H^{2r-1}(\bar D_2,\mathbf Q_\ell(r))\), also pure of weight \(-1\).

It follows that the double residue is surjective onto \(\ker i_{2*}\), with a kernel having no Frobenius eigenvalue \(1\). If \(F-1\) is invertible on the kernel of a short exact sequence of Frobenius modules, taking \(F\)-invariants gives an isomorphism onto the invariant quotient: an arbitrary lift of an invariant vector is corrected uniquely by solving an equation with \(F-1\). This is an elementary lifting argument, not an assumption that invariants are always exact.

For \(\alpha\in H^{2r-2}(\bar S,\mathbf Q_\ell(r-1))\), set
\[
 t(\alpha)=\int_{\bar S}\alpha h_S^{r-1}.
\]
The projection formula gives
\[
 i_{1*}\alpha=\frac{t(\alpha)}a\,h_{D_1}^{r},
 \qquad
 i_{2*}\alpha=\frac{t(\alpha)}b\,h_{D_2}^{r}. \tag{B2}
\]
In particular, their kernels coincide. The double residue therefore induces a canonical isomorphism, with the chosen sign convention,
\[
 H^{2r}(\bar U,\mathbf Q_\ell(r+1))^\Gamma
       \xrightarrow{\ \sim\ } H_0. \tag{B3}
\]
This proof uses only smooth-pair purity, ordinary localization, weak Lefschetz, and projective purity of weights. A normal-crossings weight spectral sequence would give the same answer, but is unnecessary here.

Finally,
\[
 t(h_S^{r-1})=\int_{\bar S}h_S^{2r-2}=ab\ne0,
\]
so subtracting a multiple of this algebraic class places any element of \(H\) in \(H_0\). Thus
\[
 H=H_0+\operatorname{cl}_V(V). \tag{B4}
\]

### 2.3 Exact image of the higher-Chow double residue

Put \(D=D_1\cup D_2\). There is an exact sequence of Bloch cycle complexes
\[
 0\to z^{r-1}(S,*)\xrightarrow{(i_{1*},-i_{2*})}
 z^r(D_1,*)\oplus z^r(D_2,*)
 \to z^r(D,*)\to0. \tag{B5}
\]
Indeed, an integral cycle on \(D\times\Delta^n\) lies in one of the two components. A cycle occurs in both exactly when it is supported on \(S\times\Delta^n\). The codimension shift in (B5) is precisely the difference between \(\dim S\) and \(\dim D_a\), and the admissibility inequalities along every face agree under that shift. The cycle boundary maps are compatible with the proper push-forwards. Thus this is a degreewise exact sequence, not a descent assertion requiring resolution of singularities.

Its homology sequence shows that
\[
 \mathrm{CH}^{r}(D,1)_\ell\longrightarrow V
\]
has image \(\ker G\). Bloch localization for \(D\subset Y\) gives
\[
 \mathrm{CH}^{r+1}(U,2)_\ell
 \longrightarrow\mathrm{CH}^{r}(D,1)_\ell
 \longrightarrow\mathrm{CH}^{r+1}(Y,1)_\ell. \tag{B6}
\]
The final group is zero. By the projective bundle formula it is a sum of groups \(\mathrm{CH}^j(k,1)\otimes\mathbf Q_\ell\). For \(j>1\), the degree-one cycle group is zero by dimension; for \(j=0\), its degree-one homology is zero; for \(j<0\), it is zero by definition. For \(j=1\), it is \(k^\times\otimes\mathbf Q_\ell=0\), since \(k\) is finite. Thus no general conjectural vanishing of higher \(K\)-groups or higher Chow groups is being used.

Consequently, the composite double residue from \(\mathrm{CH}^{r+1}(U,2)_\ell\) has image **all of** \(\ker G\). Compatibility of the regulator with localization and proper Gysin maps, together with (B3), gives
\[
 R_U\simeq H_0/\operatorname{cl}_V(\ker G). \tag{B7}
\]
For the published foundations I checked Mazza–Voevodsky–Weibel, Properties 17.4(2) (localization, with the corrected Bloch 1994 reference), Theorems 15.12 and 15.15 (projective bundle and Gysin), Theorem 19.1 (higher Chow comparison), and Theorems 10.2–10.3 (étale comparison). The localization/Gysin compatibility of the usual realization is the formal input connecting these constructions.

### 2.4 Linear algebra gives the asserted exact sequence

By (B4), the map \(H_0\to H/\operatorname{cl}_V(V)\) is surjective. Modulo \(\operatorname{cl}_V(\ker G)\), its kernel is
\[
 \frac{H_0\cap\operatorname{cl}_V(V)}
      {\operatorname{cl}_V(\ker G)}. \tag{B8}
\]
Let \(W=\{z\in V:\operatorname{cl}_V(z)\in H_0\}\). Commutativity of the cycle/Gysin square gives
\[
 G(W)=\operatorname{im}G\cap\ker\operatorname{cl}_C.
\]
The group in (B8) is \(W/(\ker G+\ker\operatorname{cl}_V)\). Applying \(G\) identifies it with
\[
 \frac{\operatorname{im}G\cap\ker\operatorname{cl}_C}
      {G(\ker\operatorname{cl}_V)}.
\]
All the maps respect the selected ordering. In conjunction with (B7), this proves the exact sequence in the statement.

### 2.5 Why the surface direct sum is canonical

Now let \(r=2\). Put
\[
 E=H^2(\bar S,\mathbf Q_\ell(1)),\qquad
 L=\operatorname{NS}(\bar S)\otimes\mathbf Q_\ell\subset E.
\]
The surface Hodge index theorem makes the intersection pairing on \(L\) nondegenerate. Hence the intersection pairing on \(E\) yields the **canonical**, Frobenius-equivariant orthogonal decomposition
\[
 E=L\oplus L^\perp. \tag{B9}
\]
This uses the whole geometric Néron–Severi space. It is not a choice of a complement and does not rely on the Tate conjecture. The rational Kummer exact sequence identifies \(E/L\) with \(V_\ell\operatorname{Br}(\bar S)\), so (B9) identifies \(L^\perp\) canonically with that Brauer Tate module.

Over the finite field \(k\), \(\operatorname{Pic}^0(S)(k)\) is finite, so
\[
 \operatorname{cl}_V:\operatorname{Pic}(S)\otimes\mathbf Q_\ell
          \longrightarrow E^\Gamma
\]
is injective. Its image is \(L^\Gamma\). For the latter assertion, take a finite extension over which a finite set of geometric divisor generators is defined and use the norm: on any invariant linear combination the norm is multiplication by the extension degree, which is invertible in \(\mathbf Q_\ell\). This argument handles geometric divisor classes without assuming a \(k\)-point on \(S\).

Equation (B2) says \(H_0=E^\Gamma\cap h^\perp\). Since \(h\in L^\Gamma\), (B9) gives
\[
 H_0=(L^\Gamma\cap h^\perp)\oplus(L^\perp)^\Gamma. \tag{B10}
\]
The subgroup \(\operatorname{cl}_V(\ker G)\) lies in the first factor. Its quotient in that factor identifies through the injective \(\operatorname{cl}_V\) and then \(G\) with \(\operatorname{im}G\cap\ker\operatorname{cl}_C\). The second factor is the invariant Brauer Tate module. Therefore
\[
 R_U\simeq
 (\operatorname{im}G\cap\ker\operatorname{cl}_C)
 \oplus\bigl(V_\ell\operatorname{Br}(\bar S)\bigr)^\Gamma.
\]
This is the asserted canonical direct sum. The reason that taking invariants causes no hidden Kummer cokernel here is precisely the equivariant splitting (B9).

If both \(\mathrm{CH}^2(D_a)_\ell\) cycle maps are injective, the first factor vanishes. The second vanishes exactly when \(E^\Gamma=L^\Gamma\), which is the divisor Tate assertion over \(k\). This proves the final equivalence.

## 3. Controls, failed shortcuts, and hypothesis use

1. **Nonexact invariants are a real false control.** If \(F\) on a two-dimensional vector space is the nontrivial unipotent matrix with columns \((1,0)\), \((1,1)\), and \(K\) is the first coordinate line, then both \(K\) and the quotient are fixed but \(E^F\to(E/K)^F\) is zero. Thus one cannot simply take invariants of an arbitrary residue or Kummer sequence. The weight-\(-1\) argument and the orthogonal splitting above resolve the two separate instances.
2. **Hyperplane calibration.** If \(D_1,D_2\) are hyperplanes, \(S=\mathbf P^{2r-2}\), \(G\) is injective on its one-dimensional relevant Chow group, \(H_0=0\), and \(R_U=0\). This agrees with \(U\simeq\mathbf G_m\times\mathbf A^{2r-1}\), whose relevant degree-\(2r\) cohomology is zero for \(r\ge2\).
3. **Degrees divisible by \(\ell\).** The divisions by \(a,b,ab\) are legitimate over \(\mathbf Q_\ell\). An integral \(\mathbf Z_\ell\) version would need a separate analysis and does not follow from this proof.
4. **Only one boundary.** Equation (B1) has weight \(-1\), so its relevant invariant cohomology vanishes. The double boundary is the mechanism producing weight zero; discarding it loses the surface contribution.
5. **No shrinking argument.** Everything is calculated on the given \(U\). Shrinking \(U\) may kill cohomology classes and cannot replace the calculation.
6. **No automatic global-rank substitution.** In the arithmetic theorem \(c\) is a local closure rank, not necessarily \(\operatorname{rank}A^t(K)\). The Selmer correction cannot be dropped without a reason to kill its rational Tate–Shafarevich part.
7. **No Frobenius semisimplicity assumption.** Invertibility of \(F-1\) on lower weights suffices for (B3). The surface splitting is supplied by the nondegenerate divisor intersection pairing.
8. **Hypotheses:** the abelian scheme and good reduction identify allowed local support; \(\ell\mid N\) makes \(\ell\) invertible on \(S\) and includes all \(\ell\)-adic places among the missing places. Finite \(k\), positive-degree hypersurfaces, smoothness/transversality, and \(\ell\ne p\) supply respectively weights and finite units, weak Lefschetz, smooth-pair Gysin sequences, and prime-to-characteristic purity/Kummer. No substantive unused hypothesis was found in the stated scopes.

The companion `code/2612.00004v4/variable/check_arithmetic_regulator_controls.py` records exact finite linear-algebra/rank checks and a deliberately false invariants shortcut. These controls are corroboration only; the general statements are established by the arguments above.

## 4. Source ledger and bibliography

External PDFs and images remain in `tmp/sources/`; no scan or source-image copy is included in this report directory. Local paths and SHA-256 values refer to the exact files inspected.

| Input and exact locator opened | Local witness and SHA-256 | Access and scope |
|---|---|---|
| González-Avilés & Tan (2007), main theorem; published correction González-Avilés & Tan (2009), Theorem 1.1, p. 828, Remark 1.2, p. 829 | `tmp/sources/p01_new_root/gt_support.pdf`, `5c207c77d58896b0d870f9f530ce29aa5143265f5ab0a785bce524a8d62acbac`; `tmp/sources/p01_new_variable/gt_correction_published.pdf`, `dafc5aaff6703210ab03d10ee4d23b7ec6cddc8b6c84eb3c29fd5b9afe55e7cd` | Exact statements and completion correction opened. The earlier uncorrected henselization wording is not used. |
| Milne (2006), I, Theorem 3.2 and Lemma 3.3, p. 41; II, Proposition 5.1(a), pp. 197–198 | `tmp/sources/p01_new_root/milne_adt.pdf`, `2c6195ec76a974f3f336c77cb71cc3845b018aad2d43136716b3477a3bc5fb31` | Local duality, local Lie rank, global finite cotype, and generic-section extension opened. |
| Česnavičius, *p-Selmer growth in extensions of degree p*, Theorem 3.2 and Example 3.4, PDF p. 8 | `tmp/sources/p01_new_variable/ces_selmer.pdf`, `40c49772e5163ebbbecddfdbba81b67d40ac193dfeb04efacfbe7c1f76680791` | Finite isogeny-Selmer input opened. The cited arXiv source is 1408.1151. |
| SGA 4, XIV, Corollary 3.3 and following discussion; XVI, Theorem 3.7 and Corollaries 3.8–3.9 | Supplied French `current/14/14.tex`, `bf345df2968a737865b4f447385f58a09dae833817a082ca9cde9368e0e47c4c`; `current/16/16.tex`, `0907d928e10be000d04400cdb6eed8e1c7ee2551f9fdf4cd8f34d4a1e500e048` | Exact statements opened. Weak Lefschetz is obtained from the displayed Gysin form by duality; smooth-pair purity suffices. No disputed absolute-purity generality is needed. |
| Deligne (1974), Theorem 1.6, p. 277 | `tmp/sources/deligne_weil_1974.pdf`, `8392b345d4854e6dc55fb42cfc0b616d941935983723627237239a87348f42e5` | Exact projective weight statement opened. |
| Mazza, Voevodsky, & Weibel (2006), Theorem 4.1/Corollary 4.2, p. 25; Theorems 10.2–10.3, pp. 75–76; Theorems 15.12/15.15, pp. 123–124; Properties 17.4(2), p. 136; Theorem 19.1, p. 159 | `tmp/sources/p01_new_root/mvw.pdf`, `1197e239873e2a7f7f4dcbd1d115af67281a6d0867eff8816cc630b86b67f020` | Exact statements opened, including attribution of corrected localization to Bloch (1994). Formal compatibility of the standard realization is used, not a newly constructed cochain-level regulator. |
| Kleiman (1994), §5, p. 17 | `tmp/sources/kleiman_standard_1994.pdf`, `0fca42935d8908ded002bb36675a3fe0863fce18279af36ab0fd33b879591ecf`; existing external image `tmp/sources/kleiman_p15.png` shows printed p. 17 | Printed page viewed. It states the surface Hodge index result in arbitrary characteristic and discusses nondegeneracy of the algebraic pairing. |

### Bibliographic entries and primary access links

Česnavičius, K. (2017). p-Selmer growth in extensions of degree p. *Journal of the London Mathematical Society, 95*(3), 833–852. https://doi.org/10.1112/jlms.12038. Preprint: https://arxiv.org/abs/1408.1151. Exact theorem/example locators above refer to the downloaded arXiv version, not an unverified publisher pagination; journal metadata was checked against the publisher and the author's publication list.

Deligne, P. (1974). La conjecture de Weil. I. *Publications Mathématiques de l'IHÉS, 43*, 273–307. https://www.numdam.org/item/PMIHES_1974__43__273_0/

González-Avilés, C. D., & Tan, K.-S. (2007). A generalization of the Cassels–Tate dual exact sequence. *Mathematical Research Letters, 14*(2), 295–302. Preprint: https://arxiv.org/abs/math/0608587. Apply the 2009 correction.

González-Avilés, C. D., & Tan, K.-S. (2009). The generalized Cassels–Tate dual exact sequence for 1-motives. *Mathematical Research Letters, 16*(5), 827–839. Published PDF: https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1806604805575438338-1806604805575438338-fe67207966aeb8faabb890ab8fd04116.pdf.

Grothendieck, A., Artin, M., & Verdier, J.-L. (1973). *Théorie des topos et cohomologie étale des schémas: SGA 4, Tome 3* (Lecture Notes in Mathematics, Vol. 305). Springer. Exact supplied French exposé locators and hashes are above.

Kleiman, S. L. (1994). The standard conjectures. In U. Jannsen, S. Kleiman, & J.-P. Serre (Eds.), *Motives* (Proceedings of Symposia in Pure Mathematics, Vol. 55, Part 1, pp. 3–20). American Mathematical Society. The previously downloaded primary scan is the witness used here; no new URL is inferred.

Mazza, C., Voevodsky, V., & Weibel, C. (2006). *Lecture notes on motivic cohomology* (Clay Mathematics Monographs, Vol. 2). American Mathematical Society and Clay Mathematics Institute. https://www.claymath.org/library/monographs/cmim02.pdf. The publisher-hosted PDF was also opened through web retrieval.

Milne, J. S. (2006). *Arithmetic duality theorems* (2nd ed.). BookSurge. Author PDF: https://www.jmilne.org/math/Books/ADTnot.pdf.

### Search and independence notes

For localization I searched published-source titles and opened Mazza–Voevodsky–Weibel directly. A search result for Levine's 1994 paper described the historical gap in Bloch's first localization proof; I did not rely on that snippet as a theorem. The exact corrected-localization statement and Bloch (1994) attribution were read in MVW, Properties 17.4(2). A search for a normal-crossings weight spectral sequence produced an irrelevant modern roadmap result, which was not used. The direct two-Gysin derivation above avoids reliance on it.

No supplied proof from incoming lines 3655–4100 was opened before this record was saved.
