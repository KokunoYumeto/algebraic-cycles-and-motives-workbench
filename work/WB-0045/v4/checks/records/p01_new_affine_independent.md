# Statement-led reconstruction of the new affine-line results

**Date:** 6 December 2026. **Reviewer:** GPT-6 Astra, ChatGPT Pro mode; reasoning-effort setting not exposed by the runtime. **Task:** independent reconstruction before reading the proof in the newly supplied manuscript. This is a same-model AI check, not human or formal verification.

## 1. Exposure boundary and outcome

The statements were supplied in `tmp/p01_new_statements_only.tex`, whose header identifies incoming source SHA-256 `84cf95496181f2eba42e0dd4953fb9a5b1a2f9848ffa899d62c0a62ce3e7370a`. I did not open that incoming manuscript, including its proof lines 1249–1314, before freezing this record. I had previously reviewed the older merged manuscript and independently reconstructed its explicit characteristic-two example. That earlier exposure is not erased by this new statement-led phase.

The extracted file includes the statement of the finite-flat-cohomology lemma and some arguments inside later example environments. These were visible in a truncated initial read. Thus this is independence from the new **proofs**, not ignorance of all auxiliary statements. The reconstruction below does not use the example-internal arguments. Some web searches returned the author's own course pages or derivative mirrors; these were not used as independent sources.

**Outcome:** the affine-line torsor theorem and its constant-curve Brauer corollary are reconstructed completely from standard inputs, with the characteristic-primary comparison checked against a primary source. I also reconstruct the torsor assertions of the stronger theorem on arbitrary positive-dimensional affine bases. I do **not** claim here to have reconstructed its relative-Brauer assertion on singular bases, its bounded reduced remainder, the new surface-slope constructions, or the remaining new results.

Throughout, (k) is finite of characteristic (p), (S=\operatorname{Spec}k[t]), (A/k) is an abelian variety, and (D_p=\mathbb Q_p/\mathbb Z_p). Cohomology of finite non-smooth group schemes is fppf cohomology. For the smooth group (A), fppf and étale (H^1) agree.

## 2. Finite flat groups on the affine line

Let (G/k) be finite, commutative, and killed by (p). I reconstruct the needed assertions rather than assuming the extracted lemma.

### 2.1 Étale groups

A finite étale (\mathbb F_p)-group scheme is the fixed subgroup of a bijective semilinear Frobenius on a finite-dimensional (k)-vector space. Equivalently, twisting the usual Artin–Schreier sequence by its finite Galois representation gives an exact sequence

\[
0\longrightarrow G\longrightarrow\mathbb G_a^r
 \xrightarrow{\,F-M\,}\mathbb G_a^r\longrightarrow0,
\qquad M\in\mathrm{GL}_r(k).
\]

One can obtain this directly by Galois descent of the standard sequence for ((\mathbb Z/p)^r); the middle terms remain vector groups over the field. Higher cohomology of these quasi-coherent additive groups vanishes on an affine scheme. Hence (H^2(S,G)=0), and (H^1(S,G)) is the cokernel of the displayed additive polynomial on (k[t]^r).

Evaluation at zero splits off the constant-polynomial part. If (r>0), choose a nonzero vector (v\in k^r). The classes of (v t^m), for positive integers (m) not divisible by (p), are linearly independent over (\mathbb F_p) in the normalized cokernel: a nonzero finite linear combination has largest degree prime to (p), whereas ((F-M)(h)), for a nonconstant polynomial vector (h), has largest degree (p\deg h). Consequently (H^1_0(S,G)) has countably infinite (\mathbb F_p)-dimension.

This argument accommodates nontrivial Frobenius action. It does not replace an arbitrary finite étale (k)-group by a constant group without descent.

### 2.2 Multiplicative-type groups

Over (\bar k), such a (G) is a product of copies of (\mu_p). For (\bar S=\mathbb A^1_{\bar k}), the flat Kummer sequence gives

\[
H^1(\bar S,\mu_p)=0,
\qquad H^2(\bar S,\mu_p)=0.
\]

Here the units are (\bar k^\times), a (p)-divisible group; (\operatorname{Pic}(\bar S)=0); and (\operatorname{Br}(\bar S)=0) by regular-curve injection and Tsen. Also (G(\bar S)=0) in additive group notation. Hochschild–Serre therefore gives (H^1(S,G)=H^2(S,G)=0), including nonsplit multiplicative-type groups.

### 2.3 Local-local groups

A finite group scheme that is connected with connected Cartier dual has a finite filtration with factors (\alpha_p). The relevant structural assertion is recorded in Milne, *Arithmetic Duality Theorems*, Chapter III, §6, printed p.272, with the Demazure–Gabriel reference IV, §3.5. Over the perfect ground field this applies to the constant finite group schemes at hand.

The additive Frobenius sequence gives, on every affine (k)-scheme (X),

\[
H^1(X,\alpha_p)=\Gamma(X,\mathcal O_X)/F\Gamma(X,\mathcal O_X),
\qquad H^2(X,\alpha_p)=0.
\]

Induction through the filtration gives (H^2(X,G)=0). For nonzero (G), choose a quotient (G\twoheadrightarrow\alpha_p); vanishing of (H^2) of its kernel makes (H^1(S,G)\to H^1(S,\alpha_p)) surjective. A torsor under a finite connected group over the perfect field (k) is trivial, so these groups are normalized already. The quotient (k[t]/k[t]^p) has countably infinite (\mathbb F_p)-dimension, proving the same lower bound for (H^1_0(S,G)).

Combining the étale, multiplicative-type and local-local filtration pieces proves

\[
H^2(S,G)=0
\]

for every finite commutative (k)-group scheme killed by (p). This conclusion is special to the constant groups on the affine line in the stated form; no assertion that arbitrary finite flat groups have zero (H^2) on every affine base is being made.

## 3. Reconstruction of the affine-line torsor theorem

### 3.1 Torsion and absence of other primes

The restriction (H^1(S,A)\to H^1(k(t),A)) is injective: a generic section of an (A)-torsor extends across every point of the regular curve (S) by properness, and the extensions agree. Every torsor over the field (k(t)) acquires a point over a finite separable extension; restriction followed by corestriction is multiplication by its degree. Thus (H^1(S,A)) is torsion.

Every morphism (\mathbb A^1\to A) is constant. It extends to (\mathbb P^1) by properness, and abelian varieties contain no rational curves; Milne, *Abelian Varieties*, Corollary 3.8, gives this statement without a separability restriction. Therefore (A(S)=A(k)).

For (\ell\ne p), Kummer on (\bar S) gives (H^1(\bar S,A[\ell^n])=0): the finite étale group is constant there, and (H^1(\bar S,\mu_{\ell^n})=0) by the same units/Picard calculation. Hochschild–Serre then identifies (H^1(S,A[\ell^n])) with (H^1(k,A[\ell^n])). Since (H^1(k,A)=0), comparison of the two Kummer sequences gives

\[
H^1(S,A)[\ell^n]=0.
\]

The finite-field vanishing can also be seen directly: Frobenius minus the identity is a surjective separable isogeny of (A), so its cokernel on (A(\bar k)) is zero. Hence the torsor group is (p)-primary.

### 3.2 Divisibility and the canonical subgroup killed by (p)

The flat Kummer sequence and §2 give

\[
H^1(S,A)\xrightarrow{p}H^1(S,A)\longrightarrow H^2(S,A[p])=0.
\]

The group is therefore (p)-divisible. Since it is (p)-primary, it is divisible as an abelian group.

At the left end, the same sequence identifies (H^1(S,A)[p]) with

\[
H^1(S,A[p])/(A(k)/pA(k)).
\]

Evaluation at (t=0) splits pullback from (k). The field Kummer sequence and (H^1(k,A)=0) identify its constant summand with (A(k)/pA(k)). Consequently restriction of the Kummer map to the evaluation kernel gives the **canonical** isomorphism

\[
\ker\bigl[H^1_{\mathrm{fppf}}(S,A[p])\longrightarrow
H^1_{\mathrm{fppf}}(k,A[p])\bigr]
\xrightarrow{\sim}H^1_{\mathrm{et}}(S,A)[p].
\]

### 3.3 Infinite rank and classification

If the (p)-rank of (A) is positive, its étale (p)-torsion quotient is nonzero. The vanishing of (H^2) of the connected kernel makes normalized (H^1(S,A[p])) surject onto the normalized cohomology of this quotient. Section 2.1 gives infinite dimension.

If the (p)-rank is zero, (A[p]) and its Cartier dual are connected, and (A[p]\ne0) because (\dim A>0). Section 2.3 gives infinite dimension. Thus (H^1(S,A)[p]) has infinite (\mathbb F_p)-dimension in every positive dimension, including the ordinary and supersingular extremes.

All groups in question are countable. For finite flat torsors this follows directly from equations over the countable finitely generated (k)-algebra; for smooth-group torsors it follows from finite étale trivializing covers and their finite-presentation descent data. The classification of divisible abelian (p)-groups therefore gives

\[
H^1_{\mathrm{et}}(\mathbb A^1_k,A)
\simeq D_p^{(\aleph_0)}.
\]

The choice of this abstract direct-sum isomorphism is noncanonical; the normalized description of the subgroup killed by (p) is canonical.

## 4. Reconstruction of the constant-curve Brauer corollary

Let (C/k) be smooth, projective and geometrically connected, and (f:C\times S\to S). The Jacobian (J) has (H^1(k,J)=0), so the degree-one component of the Picard scheme has a (k)-point. The obstruction to representing this point by an actual line bundle lies in (\operatorname{Br}(k)=0). Thus (C) has a line bundle of degree one, whether or not (C(k)) is nonempty. Pullback splits the relative degree sequence

\[
\operatorname{Pic}_{C\times S/S}\simeq J_S\oplus\mathbb Z.
\]

The crucial all-prime input is Grothendieck, *Le groupe de Brauer III*, Corollary 3.2, printed p.98: for a proper flat morphism from a regular surface to a regular one-dimensional locally noetherian scheme with Japanese local rings and one-dimensional fibres, (R^i f_*\mathbb G_m=0) for (i\ge2). The statement was checked visually in the primary scan, *Alltenlectures.pdf*, PDF p.106, after inspecting its OCR text. All its hypotheses hold here. It contains no exclusion of the characteristic prime.

Milne, *Arithmetic Duality Theorems*, II, Proposition 2.1, pp.163–164, gives the exact sequence for an open arithmetic curve. Applied to (S=\mathbb P^1_k\setminus\{\infty\}), the single omitted local invariant map is an isomorphism, so

\[
H^2(S,\mathbb G_m)=H^3(S,\mathbb G_m)=0.
\]

The Leray sequence now identifies

\[
H^2(C\times S,\mathbb G_m)
\simeq H^1(S,\operatorname{Pic}_{C\times S/S})
\simeq H^1(S,J).
\]

The second isomorphism uses (H^1(S,\mathbb Z)=0) on the normal connected curve (S); no such vanishing is asserted for general singular bases. The left group is torsion because (C\times S) is regular, so it is its cohomological Brauer group. This proves the requested isomorphism at every prime. It is zero when (J=0) and has the displayed countable divisible form otherwise.

## 5. Stronger independent extension: torsors on all positive-dimensional affine bases

This verifies the **torsor portion** of `thm-brauer-wild-all-affines` and a uniform bounded-kernel assertion, without using that theorem's new proof.

Let (X/k) be any positive-dimensional affine scheme of finite type. Choose a positive-dimensional reduced irreducible component and a global function (t) separating its function field over (k); lift it to a function on (X). This gives (X\to\mathbb A^1) whose generic fibre on that component has a nonempty smooth open. That open has a closed point with residue field a finite separable extension (L/k(t)). Fix this point and put (n=[L:k(t)]).

For every constant abelian variety (A/k), any class killed by pullback (H^1(\mathbb A^1,A)\to H^1(X,A)) is killed over (L). Corestriction and the regular-curve generic injection imply that it is killed by (n). The same (n) works for every (A); it depends only on the chosen geometry of (X\to\mathbb A^1).

The image of (D_p^{(\aleph_0)}) under this pullback is divisible. Its kernel is killed by the (p)-part of (n). If that part is (p^e), multiplication by (p^e) induces a surjection from the image back onto (D_p^{(\aleph_0)}). Its divisible rank is therefore still infinite. Countability bounds it by (\aleph_0). The maximal divisible (p)-primary subgroup of (H^1(X,A)) is consequently (D_p^{(\aleph_0)}), and is an abstract direct summand because divisible groups are injective.

If (A) has (p)-rank zero, its (p)-kernel has an (\alpha_p)-filtration. Affineness alone gives (H^2(X,A[p])=0), even with nilpotents or singularities. Therefore (H^1(X,A)) is (p)-divisible. The (p)-primary torsion subgroup of a (p)-divisible group is itself (p)-divisible: a (p)-division of an element killed by (p^r) is killed by (p^{r+1}). This proves

\[
H^1(X,A)[p^\infty]\simeq D_p^{(\aleph_0)}
\]

in this case. No claim that all of (H^1(X,A)) is torsion on a singular affine base is needed or made.

**Bound of this reconstruction:** it does not establish the asserted relative Brauer identification over an arbitrary singular affine base, the description by a multiplicative defect, or boundedness of the reduced remainder for general (p)-rank. These require their own subsequent proof audit.

## 6. Controls and proof obligations kept explicit

- (A=0) and zero-dimensional bases show why the positive-dimension conditions matter.
- The finite flat groups (A[p]), (\alpha_p), and (\mu_p) require fppf cohomology; the resulting smooth (A)-torsors are étale-locally trivial.
- Frobenius twisting of finite étale groups is handled by descent, not ignored.
- Divisibility alone does not determine the rank; the explicit infinitely many normalized classes are required.
- The Brauer comparison for the affine line uses Artin's all-prime relative vanishing. Prime-to-characteristic proper base change alone would not prove it.
- A rational point on (C) is unnecessary; a degree-one line bundle exists by the finite-field argument. This is not a claim that every such (C) has a rational point.
- Full Brauer homotopy invariance cannot be invoked in characteristic (p); doing so would incorrectly force this newly computed Brauer group to vanish.
- The arbitrary-affine extension keeps only torsion when discussing a primary group and does not erase possible nontorsion torsors on singular schemes.

## 7. Primary sources and search record

1. Grothendieck, A. (1968). Le groupe de Brauer III: Exemples et compléments. In *Dix exposés sur la cohomologie des schémas*, pp.88–188. Theorem 3.1 and Corollary 3.2, printed p.98. Primary scan: https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/Alltenlectures.pdf . Downloaded to `reference_cache/p01_new_independent/Grothendieck_Alltenlectures.pdf`; the checked page is `Grothendieck_BrauerIII_print98_pdf106.png`. The browser open failed, but the file download and local visual inspection succeeded.
2. Milne, J. S. (2006). *Arithmetic Duality Theorems* (2nd ed.). II, Proposition 2.1, pp.163–164, and III, §6, p.272. Author source: https://www.jmilne.org/math/Books/ADTnot.pdf . Read in the existing primary-source cache `tmp/sources/p01_new_root/milne_adt.txt`; no reviewer notes or new manuscript proof were read from that directory.
3. Milne, J. S. (2012). *Abelian Varieties*. §3, Corollary 3.8 and proof. Existing primary-source cache `reference_cache/p01_brauer/brauer_MilneAV.txt`; the result explicitly covers rational maps to abelian varieties without a separability exception.

Searches, in order, concerned: “Brauer group product curve affine line finite field abelian variety torsors p divisible flat cohomology”; “Milne arithmetic duality Brauer group proper smooth curve relative Picard scheme R2 Gm curve finite field”; “Grothendieck Brauer III courbes R2 f G_m nul point section”; “Milne flat cohomology finite group scheme affine line H2 finite field alpha p multiplicative type”; “Grothendieck Brauer III R courbes pdf”; “R2 Gm Artin curves Brauer”; “Artin R G_m curves vanishing Brauer”; “Grothendieck Brauer III filetype:pdf 3.1”; and “Brauer group strictly Henselian curve proper Artin”. Search snippets from Ulmer and Tate identified the Artin theorem, then the original Grothendieck page was located and checked. Source discovery and proof verification are distinguished here. No exact-precedence claim is made from these searches.

**Freeze instruction:** this record ends the independent phase for these results. Subsequent exposure to the incoming manuscript belongs to the manuscript-led referee phase and must not be used to rewrite this record as a more independent or broader reconstruction than it was.
