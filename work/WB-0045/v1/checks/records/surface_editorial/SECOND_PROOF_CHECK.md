# Post-freeze Hilbert-square proof: elaboration and check

## Status and provenance

**Verdict:** the full proposed fixed-field equivalence is retained, with no identified mathematical gap or hypothesis correction. This document accompanies the self-contained LaTeX section `HILBERT_SECOND_PROOF.tex`; it is a post-freeze editorial elaboration, not a second independent attempt.

The independent report in `records/surface_blind/` was frozen at `2026-11-30T06:10:35.830722+00:00`. Its four frozen files are unchanged. The mathematical reconstruction in that report was made without access to the attached proof, the previous run, the root proof, or another worker's report. After freezing, the root read the report and authorized this elaboration. The root then supplied its own and an expert's feedback on the finite-pullback ampleness argument, the integral trace identity, and the relative-affine quotient construction. Those suggestions have been incorporated here. They do not belong to the independence claim of the frozen report.

This worker has not opened the base paper, current draft, root review, expert review, or another worker's mathematical report while preparing this section. A directory listing exposed only the names and sizes of other files in `surface_editorial`. Source coordination after freezing was limited to published-source URLs, exact locators, and cached filenames/hashes. The SGA 1 excerpt supplied through that coordination was read directly in the primary PDF before citation.

External source originals and extracted source text remain under `/tmp/VOL_III_A_MOTIVES_surface_blind_sources`, outside the output tree. New source hashes and locators are recorded in `HILBERT_SECOND_PROOF_SOURCE_MANIFEST.json`.

## Deliverables and integration contract

- `HILBERT_SECOND_PROOF.tex`: a self-contained section with the surface-testing proposition, its complete proof, and the full fixed-field equivalence as a corollary.
- `HILBERT_SECOND_PROOF_BIB.tex`: seven bibliography entries, with exact source locators and verified URLs.
- `HILBERT_SECOND_PROOF_SOURCE_MANIFEST.json`: original-source byte hashes, versions, locators, provenance, and derivation/source distinction.
- `HILBERT_STANDALONE_BUILD.json`: validation through the root's existing LaTeX builder, using a wrapper in `/tmp` and leaving the main draft unopened.
- `HILBERT_SECOND_PROOF_VALIDATION.json`: all 30 label names, cross-reference and citation checks, the successful build record, and verification that the frozen records remain unchanged.

Every newly introduced LaTeX label begins `type-surface-hilbert-`. The section uses only standard mathematical notation and the `proposition`, `lemma`, `remark`, `corollary`, and `proof` environments. It requires `amsmath`, `amssymb`, and `amsthm`; the bibliography snippets use `\url`.

**Remaining mathematical or cross-reference placeholders: none.** The ordinary ample-cut argument is printed in full and does not invoke the paper's fibration lemma. The final prime-independence argument is also printed in full. Root may replace that final duplicate argument and corollary with its existing prime lemma and a second proof of the existing main theorem, and may adapt labels and bibliography keys to the paper's naming conventions. These are integration choices, not missing hypotheses or unresolved gates.

## Delicate points checked

### 1. Universal family and characteristic two

The finite locally free quadratic universal algebra carries canonical conjugation `a ↦ Tr(a) − a`. Its two evaluations define the map to `S × S` before any coordinates are chosen. This is the gluing mechanism.

On the Hilbert chart

\[
I=(y-cx-d,\;x^2+sx+t),
\]

the universal family and the first blowup chart are related by

\[
s=-2x_1-\eta,\qquad t=x_1(x_1+\eta),\qquad
d=y_1-cx_1,\qquad u=x_1.
\]

The inverse is `x1=u`, `η=−s−2u`, `y1=cu+d`. These formulas are over the integers and remain valid in characteristic two. The second coordinate chart covers the remaining tangent directions. Étale coordinates on the smooth surface reduce to this calculation; the canonical map supplied by the universal property of the blowup is an isomorphism after the relevant faithfully flat étale localizations, so the local identifications glue.

The statement `B = universal family` is proved here, rather than attributed to a source whose exact all-characteristic locator was not checked. Fogarty is cited precisely for the smoothness, irreducibility, and Hilbert–Chow assertions that were directly verified.

### 2. The trace identity is an integral correspondence identity

`B ×_M B` is finite flat over either copy of `B`. Its top-dimensional cycle is the diagonal plus the graph of the swap, each with multiplicity one on the generically separable distinct-point locus. Flatness rules out top-dimensional vertical components and supplies Tor independence in the graph composition. Consequently

\[
q^*q_*=1+\sigma_*,\qquad q_*q^*=2
\]

hold as integral Chow-correspondence identities. Their realizations act on the whole cohomology space, including transcendental classes, and remain valid with `Q_2` coefficients.

This is not an inference from equality on algebraic cohomology classes. The proof expressly uses the fundamental cycle of the fibre product and correspondence composition.

### 3. Exceptional multiplicity in characteristic two

For the reduced nonreduced-subscheme divisor `D`, the two cases are distinguished:

| Characteristic | Local equation of `D` | Generic degree `E → D` | `β = q_*E` | `q^*D` |
|---|---|---:|---|---|
| Not two | `s²−4t=0` | 1 | `D` | `2E` |
| Two | `s=0` | 2, purely inseparable | `2D` | `E` |

Thus `q^*β = 2E` uniformly. The argument does not identify `β` with the reduced boundary in characteristic two and does not assert that every scheme-theoretic Hilbert–Chow fibre is reduced. The ampleness proof needs neither assertion.

### 4. Projectivity and ampleness

`j(h)=q_*r1^*h` and `β=q_*E` are integral classes in `CH¹(M)=Pic(M)`, since `M` is smooth. For `A0=a0 j(h)−β`,

\[
q^*A_0=a_0b^*(p_1^*h+p_2^*h)-2E.
\]

The line bundle `O(−E)=O(1)` is ample relative to the blowup and `h ⊠ h` is ample on the product. The right side is therefore ample for sufficiently large `a0`; finite surjective descent proves ampleness of `A0`. This is the root/expert's post-freeze simplification. The elaboration contains **no norm-line or naive tame symmetric-group descent step**.

After taking a common sufficiently large multiple, `L=f^*A` is very ample. The scalar multiplying the exceptional divisor is denoted `ν`, avoiding a collision with the blowup map `b`. With `a=ra0` and `ν=2r`, the positive coefficient is

\[
c=a^2h^2-2\nu^2=r^2(a_0^2h^2-8)>0.
\]

### 5. Finite abelian fundamental group

Vanishing of `H¹(O_S)` makes the identity component of the Picard scheme trivial, including nonreduced structure. The Kummer character groups are therefore bounded by the finite torsion of the finitely generated Néron–Severi group. Artin–Schreier excludes a quotient of order `p`. The abelianization `G` is finite of order prime to `p`.

Biswas–Hogadi Corollary 1.3 gives `π1(Hilb²(S_bar)) = G` with no characteristic restriction. This exact direct Hilbert-scheme statement is used; no characteristic-zero topological argument is substituted.

### 6. Arithmetic descent over the unchanged field

The exact sequence has finite geometric kernel `G` and quotient `Zhat`. Any lift of the topological generator of `Zhat` determines a continuous section; its closed image has finite index `|G|` and trivial intersection with the kernel. The associated finite étale cover `Z → M` is geometrically connected and geometrically simply connected over **the original `k`**.

This requires no rational point, no splitting of an arbitrary extension over a more general Galois group, and no finite extension of constants. The geometrically constructed quotient used below is identified with `Z_bar` only after this cover over `k` has been established. Coherent base change then transfers its `H¹(O)` vanishing back to `k`.

### 7. Existence of the wild quotient and its finite étale residual map

Over the algebraic closure,

\[
B'=\operatorname{Bl}_{\coprod\Gamma_g}(T\times T),\quad
W=(G\times G)\rtimes\langle\sigma\rangle,\quad
H=\ker(W\longrightarrow G).
\]

The composite `g:B'→M_bar` is finite, so the quotient is constructed directly as

\[
Q=\operatorname{Spec}_{M_{\bar k}}((g_*\mathcal O_{B'})^H).
\]

The invariant algebra is a finite module over the noetherian base. Thus `Q` exists, is finite over `M_bar`, and is projective. This handles the possibly wild `H` action before any free-quotient theorem is invoked. Its invariant affine patches also give the orbit description needed in the stabilizer argument. No exactness of `H` invariants is asserted.

Every `W` stabilizer lies in `H`; hence the residual `W/H=G` action on `Q` is free. The finite constant-group free-quotient theorem then makes `Q→M_bar` a finite étale torsor. Since its degree is `|G|` and `π1(M_bar)=G`, it is the geometric universal cover. Smoothness of `Q` follows at this stage; it is not assumed while constructing the wild quotient.

SGA 1 Exposé V's relative-affine quotient construction was directly read in the corrected edition: the repeated-number Corollary 1.8 immediately after Proposition 1.8, corrected p. 90 / PDF p. 106. The supporting finiteness statement is Corollary 1.5, corrected p. 89 / PDF p. 105.

### 8. Coherent first-cohomology injection without flat quotient descent

A separate lemma proves that `H¹(Q,O_Q)→H¹(V,O_V)` is injective whenever a finite group acting on a proper integral variety is generated by elements with fixed geometric points. A class in its kernel is a `Ga` torsor trivialized over `V`; differences of translated sections are constants. Fixed points kill the constants for the generators.

The invariant section is descended **on affine invariant-ring quotient patches**, where it is an invariant regular function. The proof does not use fpqc descent along a map that has not been shown flat.

For `B'`, the elements `(g,g⁻¹)σ` generate `H`, fix the corresponding graph, and act by scalar `−1` on its normal bundle. They therefore fix its exceptional projective bundle pointwise even in characteristic two.

The coherent blowup computation is also printed: a codimension-two regular-sequence blowup has a two-affine cover with zero degree-one Čech cokernel, and normality gives the zeroth direct image. Hence `H¹(B',O)=H¹(T,O)⊕H¹(T,O)`. The anti-diagonal `G` has zero invariants in both summands because `|G|` is invertible and `H¹(S,O)=0`. The injection then forces `H¹(Q,O)=0`.

### 9. Pairing and divisor trace

The only exceptional intersection identities needed are

\[
b_*E=0,\qquad b_*E^2=-[\Delta],\qquad b_*[B]=[S^2].
\]

They are proved integrally from the exceptional projective bundle and `O_E(E)=O_E(−1)`. The pairing is

\[
\int_Mj(\alpha)j(\gamma)A^2
=(a^2h^2-2\nu^2)\int_S\alpha\gamma
+2a^2(\alpha\cdot h)(\gamma\cdot h).
\]

The factors before division by `deg(q)=2` are printed: `2a²h²`, `4a²`, and `−4ν²`. The root separately reports an exact symbolic recomputation; this record does not treat that post-freeze computation as part of the blind reconstruction.

For `[Y]=mdL²` and `e=deg(f)`, the transpose maps are

\[
u=i^*f^*q_*r_1^*,\qquad v=r_{1*}q^*f_*i_*.
\]

Their degrees and Tate twists are stated. Their actions on divisor Chow groups defined over `k` are displayed explicitly. Projection formulas and Poincaré duality give

\[
vu(\alpha)=emd\{c\alpha+2a^2(\alpha\cdot h)h\}.
\]

Since `c>0`, divisor Tate for `Y` gives divisor Tate for `S` by subtracting the algebraic rank-one term and dividing in `Q_ell`. No higher-dimensional Tate statement, standard conjecture, or equality only on algebraic cohomology is used.

### 10. Ordinary ample cuts and numerical tail

The two cuts are ordinary divisors `V∈|mL|` and `Y∈|dD|`, with `D=L|_V`. The argument directly combines Poonen, coherent Serre vanishing, adjunction, and SGA 2's étale Lefschetz theorem. It does not invoke any lemma requiring a fibration.

The exact formulas printed in the section are

\[
K_Y^2=d^3D^3+2d^2K_VD^2+dK_V^2D,
\]

\[
c_2(Y)=d^3D^3+d^2K_VD^2+d\,c_2(V)D.
\]

Both have positive leading coefficient `D³`. With `H¹(O_Y)=0`, Noether's formula gives

\[
p_g(Y)=\frac{K_Y^2+c_2(Y)}{12}-1=\frac{D^3}{6}d^3+O(d^2).
\]

One sufficiently large `d` meets every bound, positivity condition, very-ampleness condition, and slope tolerance. Poonen's positive limiting density supplies a smooth hypersurface in each sufficiently large degree over `k`; geometric connectedness and irreducibility are proved by the negative-twist vanishing and smoothness.

### 11. Yuan and the fixed auxiliary prime

Yuan Theorem 1.6 has been verified in arXiv:1808.03960v1, with the fixed-field wording and the geometric-integrality convention checked. Its auxiliary-prime formulation is addressed by a printed surface prime-independence argument: the Frobenius-invariant Néron–Severi pairing is nondegenerate; Tate at one prime excludes a nontrivial eigenvalue-one Jordan block; the degree-two Weil polynomial is independent of the auxiliary prime; divisor rank supplies the matching lower bound at every other prime. Rational descent of invariant divisor classes uses the sum of conjugates over a finite extension, not an unproved integral descent assertion.

## Validation and limitations

The full mathematical claim is made, not merely a conditional outline. All delicate new steps requested by the root are printed. The remaining conventional inputs are the stated Hilbert-scheme and fundamental-group theorems, standard Picard/Kummer/Artin–Schreier facts, Serre duality and vanishing, intersection theory, Poincaré duality, finite-field Bertini, étale Lefschetz, surface Riemann–Roch, Hodge index, and the Weil polynomial; no new unverified specialized theorem is invoked.

The first direct `pdflatex` attempt found no default format. Tectonic could not download its uncached bundle (HTTP 403). An existing format compiled the section to DVI, confirming syntax; the root then supplied its established isolated builder, which is the authoritative build recorded in `HILBERT_STANDALONE_BUILD.json`. No system TeX configuration was changed. The standalone wrapper and compiled derivative stay under `/tmp/VOL_III_A_MOTIVES_surface_hilbert_compile`.

The root and expert retain responsibility for the final integrated-paper review. This record states this worker's completed elaboration and local verification; it does not preempt that final review or recast post-freeze feedback as independent evidence.

## Completed validation and integration handoff

The established isolated builder completed three PDF passes successfully: **PASS, 10 pages, no overfull boxes, no undefined references, and no missing glyphs**. The wrapper uses the installed Latin Modern package so that its T1 and text-symbol fonts have available vector-font mappings. No system configuration was changed. The compiled PDF SHA-256 is `22f4fe630be0d5864653514dd8e00ce133df4b9456a745e0e0a06f6ed9bc0813`.

The LaTeX section is byte-stable at SHA-256 `8cae4fd234d248052241a7f746b8c1e4478102f8518a123251b084e05d23239b`, the version the root says the expert read. After first posting, its only changes were renaming the exceptional scalar `b` to `ν`, correcting the text accent for “étale,” and making the repeated-number SGA 1 Corollary 1.8 locator explicit. No mathematical proof step was changed after first posting.

The root reports that its integrated paper has adapted label and bibliography conventions, replaced the duplicate final corollary and prime argument by a second proof of the existing theorem using its verified prime lemma, clarified that the two-cut lemma promises the displayed geometric and numerical conditions (the intended scope of “properties” in the standalone wording), and used the Hilbert polynomial for the equivalent `p_g` growth calculation. These are identified integration changes. This worker has not edited the integrated paper. The standalone section retains its audited bytes, and the full proposition and corollary carry the Tate implication explicitly.

All 30 internal labels use the requested prefix and are unique. Every internal reference and citation key resolves. There are no common-lemma placeholders. All four frozen independent-record hashes match the original freeze values.
