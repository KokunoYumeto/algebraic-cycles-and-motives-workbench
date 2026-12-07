# Paper 09: separately protected re-proof of original Proposition 17

## Decision

**PASS.** The stated conclusion follows from an explicitly identified published non-domination theorem, together with the complete Picard-scheme, abelian-extension, and hyperplane-section arguments below. The proof applies to the actual homomorphism in the statement, without replacing the prescribed ambient abelian variety by an isogenous one.

The non-domination seed is credited to van Dobben de Bruyn. It is an imported theorem, not an independently rediscovered theorem claimed by this audit. The arguments transferring that seed to the prescribed ambient abelian variety, proving the full connected Picard-scheme isomorphism, and retaining dominance after cutting to a surface are supplied in detail. No manuscript proof or other paper09 worker's proof was read before this freeze.

Reviewer: GPT-6 Astra Pro, /root/albanese_cd_independent. Effort setting: inherited; exact setting not exposed. This is a same-model mathematical re-proof relative to the primary results stated below. No human, different-model, or formal verification is claimed.

## 1. Statement received and exposure boundary

The additional statement-only task was received from root before 2026-12-07T03:10:34Z. The message's exact delivery timestamp was not exposed. Its mathematical content is:

> Let k be algebraically closed of characteristic p>0, let C/k be a smooth supersingular curve of genus at least two, and write J=Jac(C). Suppose an abelian variety A admits a surjective homomorphism f:A→J³ whose kernel is a smooth connected abelian variety. Then A contains a smooth connected projective surface S whose embedding, up to translation, is its Albanese morphism and induces an isomorphism Pic⁰_A→Pic⁰_S of the full connected group schemes. After every algebraically closed extension, no smooth proper variety rationally dominating S admits a smooth proper lift to characteristic zero. In particular any abelian variety may be adjoined as a direct factor to J³.

This is a normalized transcription of the mathematical statement, not a purported byte-for-byte export of the message transport. Root supplied neither its proof nor a source hint.

A supersingular curve is used in the standard sense of a smooth projective curve with supersingular Jacobian. If an open model is intended and its genus and Jacobian mean those of its smooth projective completion, the same proof is applied to that completion, with the given J unchanged.

The only paper09 manuscript material read before that message was the neutral packet MAIN_STATEMENTS_GEOMETRY_ONLY.md, 5,557 bytes, SHA-256 95f11f99b627ad30922d9ae5d8d335b0b6c5a0133b477daf8981576079e7ed2b. The separate report covering statements 1, 7, 10, and 14 was frozen at 2026-12-07T03:17:21.542687Z:

- GEOMETRY_STATEMENT_ONLY_REPROOF.md, SHA-256 54c81713da3cc42afa1ae5b786b31d8ef11480d8d527810e795c203cc7a4e92a.
- GEOMETRY_STATEMENT_ONLY_REPROOF_FREEZE.json, SHA-256 202f7d3adb17acd4da3d8c863c7c61624ae15492a12c2e5be0168c22df50f312.

No paper09 original source, draft proof, notes, programs, bibliography, root proof report, or other worker's proof was opened. That restriction remained in force through this separate freeze.

## 2. Precisely delimited primary imports

### 2.1. Published seed theorem

We import the following consequence of van Dobben de Bruyn (2021), in the exact scope of arXiv:1902.07885v2, Lemma 4.3 (p. 19), Proposition 5.3 (p. 21), Construction 6.1 and Theorem 6.3 (p. 22; proof pp. 22–24):

For the given C over any algebraically closed characteristic-p field, there is a very ample line bundle L on C³ such that, for every sufficiently large n, a nonempty open subset of |Lⁿ| consists of smooth integral surfaces T with this property: after any field extension, no smooth proper variety rationally dominating T lifts to characteristic zero.

The original theorem has this general-field scope; restricting it to the algebraic closure of a finite field is unnecessary. The construction permits increasing n. These are exactly the facts imported from this source.

The relevant original statements and the proof of Theorem 6.3 were personally read. The long proof of its lifting-of-morphisms theorem is not reproduced or presented as a new independent result here.

### 2.2. Standard geometric inputs

The Abel–Jacobi map C→J associated with a point of C is a closed immersion and induces an isomorphism Pic⁰(J)→Pic⁰(C). Exact primary locators are Milne's Jacobian Varieties, Proposition 2.3, p. 7; Theorem 6.6 and Lemma 6.9, pp. 21–23; Lemma 9.3, p. 31. The Picard functor represented by the Jacobian includes infinitesimal test schemes; this is a group-scheme assertion.

We use coherent cohomology and flat base change, the Leray spectral sequence, Serre duality, relative Serre vanishing, the tangent-space identification Lie(Pic)=H¹(O), and the algebraic Bertini smoothness theorem for a very ample embedding. Relative Serre vanishing is Stacks Project, Lemma 30.16.2, Tag 02O1. Flat cohomological base change is §30.5, Tag 02KE. Milne's Abelian Varieties, Theorem 4.2, pp. 6–7, gives the needed proper cohomology/base-change facts; Remark 9.4(c), p. 16, gives the tangent-space identification for abelian varieties.

We also use the Barsotti–Weil identification of an abelian variety's dual with extensions by the multiplicative group: Milne, Abelian Varieties, Proposition 11.3 and the ensuing sheaf version, p. 18. The precise consequence needed is derived in §5.4. No exactness assertion about finite nonreduced kernels is substituted for the stated smooth connected kernel.

## 3. A Picard-scheme criterion

We will use the following elementary criterion repeatedly.

**Lemma 3.1.** Let P be an abelian variety of dimension q over k, let G be the connected Picard group scheme of a smooth connected projective variety, and let u:P→G be a homomorphism. Suppose:

1. the kernel has no nonidentity geometric point; and
2. the tangent map at the identity is an isomorphism.

Then u is an isomorphism of group schemes.

**Proof.** The kernel is a proper finite-type group scheme with zero-dimensional support, hence finite. Condition 2 gives zero tangent space at its identity. Translation makes it unramified everywhere, so it is finite étale over the algebraically closed field. Condition 1 then makes it the trivial group scheme.

Thus u is a monomorphism; since P is proper and G is separated, it is a proper monomorphism and therefore a closed immersion. The target's tangent dimension is q. Its local dimension at the identity is at least q because it contains the image of P, and at most q because local dimension is bounded by tangent dimension. The local ring is regular, so G is smooth at the identity and hence everywhere by translations. A connected smooth algebraic group is irreducible; the q-dimensional closed image is all of G. This proves the lemma.

The proof explains why equality of rational first Betti numbers, or an isogeny on Picard varieties, would not suffice.

## 4. Sufficiently high ample sections preserve the full Picard scheme

**Lemma 4.1.** Let W be a smooth connected projective variety of dimension d≥3, assume Pic⁰(W) is smooth, and let H be ample. For every sufficiently large n, a general divisor D∈|Hⁿ| is smooth and connected, and restriction
\[
 \operatorname{Pic}^0(W)\longrightarrow\operatorname{Pic}^0(D)
\]
is an isomorphism of the full connected group schemes.

**Proof.** Choose a point of W, and use the normalized Poincaré line bundle over W×Pic⁰(W). The parameter variety is proper and Noetherian. Applying relative Serre vanishing to the Poincaré bundle tensored with the relative canonical line bundle and Hⁿ, then applying Serre duality on W, gives a single n₀ such that, for all n≥n₀ and all P∈Pic⁰(W)(k),
\[
 H^i(W,P\otimes H^{-n})=0 \qquad (i=0,1,2). \tag{4.1}
\]
Indeed the dual cohomological degrees are d,d−1,d−2, all positive. Increasing n₀ also makes Hⁿ very ample. General members are smooth: this is Bertini for an embedding, valid in every characteristic. One can equivalently prove it by the first-jet incidence dimension count.

For any smooth member D, the exact sequence
\[
 0\longrightarrow P\otimes H^{-n}
 \longrightarrow P\longrightarrow P|_D\longrightarrow0
\]
and (4.1) give
\[
 H^i(W,P)\xrightarrow{\sim}H^i(D,P|_D)
 \quad(i=0,1). \tag{4.2}
\]
With P trivial this says H⁰(D,O_D)=k, proving connectedness, and identifies the tangent spaces of the two Picard schemes.

A nontrivial algebraically trivial line bundle P has H⁰(W,P)=0. Otherwise its section either trivializes P or has a nonzero effective divisor, whose positive intersection with a power of an ample divisor contradicts numerical triviality. Thus (4.2) also says that no nontrivial P restricts trivially to D. Lemma 3.1 applies because Pic⁰(W) is a smooth connected proper group, hence an abelian variety. It proves the full group-scheme isomorphism, including reducedness of Pic⁰(D).

Smoothness and connectedness imply that D is integral: the irreducible components of a regular scheme cannot meet, and disconnected components would contradict H⁰(D,O_D)=k. This completes the proof.

## 5. Pulling a Picard-preserving subvariety through an abelian extension

We prove a general transfer lemma independently of supersingularity.

**Lemma 5.1.** Let
\[
 0\longrightarrow K\longrightarrow A\xrightarrow{f}B\longrightarrow0
 \tag{5.1}
\]
be an exact sequence of abelian varieties, with the displayed kernel equal to the scheme-theoretic kernel. Let T⊂B be a smooth connected projective subvariety such that
\[
 \operatorname{Pic}^0(B)\xrightarrow{\sim}\operatorname{Pic}^0(T)
 \tag{5.2}
\]
is an isomorphism of group schemes. Put Z=A×_B T. Then Z is smooth and connected, and restriction
\[
 \operatorname{Pic}^0(A)\xrightarrow{\sim}\operatorname{Pic}^0(Z)
 \tag{5.3}
\]
is an isomorphism of group schemes.

### 5.1. The torsor and its structure sheaf

Since f is a surjective homomorphism with smooth kernel K, it is a smooth faithfully flat K-torsor. Explicitly,
\[
 A\times K\longrightarrow A\times_B A,\qquad
 (a,x)\longmapsto(a,a+x)
\]
is an isomorphism. The pullback π:Z→T is the same kind of torsor. It is smooth, proper, and has geometrically connected fibres, each geometrically isomorphic to K. In particular
\[
 f_*O_A=O_B,\qquad \pi_*O_Z=O_T. \tag{5.4}
\]
These equalities can be checked after a faithfully flat trivializing cover, where they reduce to H⁰(K,O_K)=k.

Since T and K are smooth, Z is smooth. Equation (5.4) gives H⁰(Z,O_Z)=H⁰(T,O_T)=k, so Z is connected and hence integral.

### 5.2. Why the first higher direct image is constant

Translations act trivially on H¹(K,O_K). To justify this as an algebraic, not just pointwise, statement, the translation action induces a morphism
\[
 K\longrightarrow\operatorname{GL}\big(H^1(K,O_K)\big).
\]
Its target is affine and its source is proper and connected, so the morphism is constant; at the identity it equals the identity matrix. This construction may be made using the translation automorphism over K of K×K and flat cohomological base change, so it gives the claimed algebraic representation.

After a faithfully flat cover trivializing either torsor, its first higher direct image is the constant vector bundle with fibre H¹(K,O_K). The descent transformations are precisely translations, which have just been shown to act trivially. Consequently
\[
 R^1f_*O_A\simeq H^1(K,O_K)\otimes_k O_B,\qquad
 R^1\pi_*O_Z\simeq H^1(K,O_K)\otimes_k O_T. \tag{5.5}
\]
The identifications are compatible with pullback from B to T. This step requires the actual smooth abelian kernel; an arbitrary finite group-scheme kernel is not being treated as an abelian-variety torsor.

### 5.3. The tangent map is an isomorphism

The low-degree Leray sequence for f gives
\[
 0\to H^1(B,O_B)\to H^1(A,O_A)
 \to H^1(K,O_K)\xrightarrow{d_2}H^2(B,O_B).
\]
Write b=dim B and h=dim K. The first three dimensions are b, b+h, and h. Exactness therefore forces the third arrow to be onto and d₂=0.

For π, the corresponding sequence begins
\[
 0\to H^1(T,O_T)\to H^1(Z,O_Z)
 \to H^1(K,O_K)\to H^2(T,O_T).
\]
Pullback gives a morphism between the two sequences. By (5.2), the left vertical map
\[
 H^1(B,O_B)\to H^1(T,O_T)
\]
is an isomorphism. The right vertical map on H¹(K,O_K) is the identity by (5.5). Surjectivity in the top sequence implies surjectivity in the bottom one. The resulting diagram of short exact sequences shows that
\[
 H^1(A,O_A)\xrightarrow{\sim}H^1(Z,O_Z). \tag{5.6}
\]
Thus the full Picard pullback has an isomorphism on tangent spaces. No injectivity assertion about H²(B,O_B)→H²(T,O_T) has been assumed.

### 5.4. There is no nontrivial geometric kernel point

For (5.1), the left-exact part of the dual sequence is
\[
 0\longrightarrow B^\vee\xrightarrow{f^*}A^\vee
 \longrightarrow K^\vee. \tag{5.7}
\]
Here is enough justification for precisely this assertion. Apply the Hom/Ext exact sequence with target G_m to (5.1) in fppf sheaves. There are no characters K→G_m, because K is proper and connected. The Barsotti–Weil identification identifies Ext¹ by G_m with the dual abelian scheme. Thus the kernel of restriction A^\vee→K^\vee is exactly the image of f^*:B^\vee→A^\vee, with f^* injective. This is the only dual-exact-sequence assertion used below.

Let L∈Pic⁰(A)(k) restrict trivially to Z. Choose a k-point t∈T and a point z in its fibre. The fibre is z+K. An algebraically trivial line bundle on A is invariant under every translation, so the triviality on z+K implies L|_K≅O_K. By (5.7), L=f^*Q for a unique Q∈Pic⁰(B)(k).

Its restriction to Z is π^*(Q|_T). If this is trivial, then (5.4) and the projection formula give
\[
 Q|_T\simeq\pi_*\pi^*(Q|_T)\simeq\pi_*O_Z\simeq O_T.
\]
The injectivity in (5.2) implies Q≅O_B, so L≅O_A. Thus the kernel of Pic⁰(A)→Pic⁰(Z) has no nonidentity geometric point.

Combining this with (5.6), Lemma 3.1 proves (5.3). This completes the transfer lemma, including all infinitesimal issues.

## 6. A seed surface with exactly the required Picard scheme

Choose c₀∈C(k) and use the associated Abel–Jacobi embedding
\[
 a:C\hookrightarrow J.
\]
Set W=C³ and B=J³, with the product closed embedding W⊂B.

The induced map Pic⁰(B)→Pic⁰(W) is an isomorphism of group schemes. For clarity about the product, external tensor product gives an embedding of the three curve Picard varieties into Pic⁰(W), split by restriction to the three coordinate curves. Künneth gives
\[
 h^1(W,O_W)=3g(C).
\]
The source also has dimension 3g(C), so the same dimension/tangent argument as in Lemma 3.1 proves that it is the entire connected Picard scheme and that this scheme is smooth. Combining the three Abel–Jacobi pullback isomorphisms gives the assertion.

Take L from the seed theorem in §2.1. Choose n sufficiently large for both that theorem and Lemma 4.1 applied to W and L. The two conditions hold on nonempty open subsets of the same irreducible projective parameter space |Lⁿ|, so they can be imposed simultaneously. There is no countable-intersection or uncountability assumption.

We obtain a smooth connected surface T⊂C³⊂J³ satisfying
\[
 \operatorname{Pic}^0(J^3)\xrightarrow{\sim}\operatorname{Pic}^0(T), \tag{6.1}
\]
and the imported universal non-domination property. The composite is a closed embedding. Thus the required Picard property is an additional conclusion proved here from a high ample section; it has not been silently attributed to the seed theorem.

## 7. Construction inside the prescribed A

Let K=ker(f), and set h=dim K. Form
\[
 Z=f^{-1}(T)\subset A.
\]
It is the scheme-theoretic inverse image, not a selected component. Lemma 5.1 and (6.1) show that Z is a smooth connected projective variety of dimension h+2, and
\[
 \operatorname{Pic}^0(A)\xrightarrow{\sim}\operatorname{Pic}^0(Z). \tag{7.1}
\]

If h=0, the smooth connected zero-dimensional kernel is trivial and f is an isomorphism. We take S=Z.

Assume h>0. Choose a very ample line bundle H on A. Starting with Z, successively choose h smooth divisors, each in a sufficiently high positive power of H restricted to the preceding variety:
\[
 Z=W_0\supset W_1\supset\cdots\supset W_h=S.
\]
Before every cut, the current dimension is at least three. Lemma 4.1 applies inductively; its conclusion ensures that the Picard scheme remains smooth for the next step. Every W_i is smooth and connected, and each map on the full connected Picard schemes is an isomorphism. Consequently S is a smooth connected projective surface embedded in the original A, with
\[
 \operatorname{Pic}^0(A)\xrightarrow{\sim}\operatorname{Pic}^0(S). \tag{7.2}
\]

### 7.1. The surface still dominates T

Suppose the successive divisor powers are H^{m₁},...,H^{m_h}. In the Chow group of Z,
\[
 [S]=\left(\prod_{i=1}^{h}m_i\right)c_1(H|_Z)^h\cap[Z].
\]
The proper pushforward along π:Z→T is
\[
 \pi_*[S]
 =\left(\prod_{i=1}^{h}m_i\right)
   \deg\!\left(c_1(H|_K)^h\cap[K]\right)[T]. \tag{7.3}
\]
The degree is the top ample intersection on a fibre. Fibres are translates of K, so their degrees agree. It is a positive integer. Formula (7.3) is nonzero, proving that S→T is dominant, and therefore generically finite. In the case h=0 the same formula is interpreted with empty product and degree equal to one.

This verifies a necessary point: retaining the ambient Picard scheme would not by itself ensure that the cut surface still maps dominantly to the obstruction surface.

### 7.2. The embedding is the Albanese morphism

Choose s₀∈S(k). The inclusion, translated by −i(s₀), factors through the Albanese map of (S,s₀):
\[
 S\longrightarrow\operatorname{Alb}(S)\longrightarrow A.
\]
The dual of the second morphism is exactly the pullback (7.2). Duality therefore makes the second morphism an isomorphism. Under this identification the translated inclusion is the Albanese morphism. The conclusion concerns an actual isomorphism of abelian varieties and an actual closed immersion; it is stronger than an Albanese isogeny.

## 8. Universal non-domination

Let k⊂k' be any algebraically closed extension. The morphism S_{k'}→T_{k'} remains dominant. If a smooth proper k'-variety Y admitted a dominant rational map to S_{k'} and a smooth proper lift to characteristic zero, composing with S_{k'}→T_{k'} would give a dominant rational map
\[
 Y\dashrightarrow T_{k'}.
\]
This contradicts the seed property in §2.1.

The argument covers arbitrary dimension of Y, nonprojective smooth proper Y, inseparable rational domination, and every allowed mixed-characteristic DVR. It does not assume that the map to S, the homomorphism f, or the ambient abelian variety lifts.

For any abelian variety B' over k, take A=J³×B' and let f be the first projection. Its kernel is B', a smooth connected abelian variety, so the direct-factor clause follows immediately.

## 9. A separately identified natural extension of the argument

The transfer mechanism does not use supersingularity. More generally, suppose B contains a smooth connected projective subvariety T of dimension t≥2 with Pic⁰(B)≅Pic⁰(T), and suppose T has a property inherited by varieties dominating it after field extension. For every exact abelian extension (5.1), its inverse image Z has Pic⁰(A)≅Pic⁰(Z). After dim K sufficiently high ample cuts, one obtains a smooth connected t-fold S⊂A with the same full Picard isomorphism and a dominant, generically finite map S→T. The proofs are §§4–7, with 2 replaced by t; every pre-cut dimension is at least t+1≥3, and the same positive top intersection proves dominance.

In particular, universal non-domination by liftable smooth proper varieties transfers in this general setting. This is a consequence of the present complete argument, not a classification of all abelian varieties that admit such subvarieties.

## 10. Adverse cases and limits actually checked

1. **Nonreduced Picard schemes.** Both the high-section and torsor arguments separately prove geometric-kernel triviality and tangent-space isomorphism. The concluding regularity argument proves smoothness of the entire connected target. Rational ell-adic cohomology is not used as a substitute.
2. **Nontrivial abelian extensions.** No splitting, section of f, or replacement of A by K×J³ is assumed. The calculation of R¹ uses faithfully flat torsor descent.
3. **Zero-dimensional kernel.** A smooth connected abelian kernel of dimension zero is trivial. The construction then consists of the seed surface with its Picard refinement; no cut is performed.
4. **Large kernels.** The number of cuts is exactly dim K; each source has dimension at least three, so the cohomological range in Lemma 4.1 is available until the final surface.
5. **The final curve case is excluded.** The argument deliberately stops at dimension at least two. A further cut from a surface to a curve would not preserve the needed H¹ by the same vanishing argument.
6. **Dominance after cutting.** It is proved by the positive fibre intersection (7.3); it is not inferred from a genericity slogan.
7. **Characteristic two and countable fields.** The coherent-cohomology arguments and Bertini for embeddings are characteristic-free. Only finitely many nonempty Zariski open conditions are imposed, so an algebraically closed field need not be uncountable.
8. **Arbitrary algebraically closed k.** The primary seed theorem used here has this scope. A supersingular curve has not been assumed to descend to a finite field.
9. **Arbitrary dominator dimension and inseparability.** The imported seed theorem is stated for smooth proper rational dominators and all field extensions. The subsequent composition imposes no new condition.
10. **Kernel hypothesis.** The proof does not authorize replacing the smooth connected kernel by an arbitrary finite nonreduced group scheme or merely assuming an isogeny factor. Such an extension of scope would require a separate argument.
11. **Genus hypothesis.** Genus at least two is used in the imported seed. The proof does not assert an analogous result for an elliptic curve in its place.
12. **No stronger lifting category asserted.** The conclusion concerns the smooth proper mixed-characteristic lifting notion in the task. This audit makes no assertion about merely formal lifts or lifts only to W₂(k).
13. **Provenance.** The obstruction surface is a published construction and is credited accordingly. The full prescribed-Albanese extension is established here without any reading of paper09's proof.

## 11. Primary-source and exposure record

### 11.1. Public sources personally inspected

- van Dobben de Bruyn, R. (2021). A variety that cannot be dominated by one that lifts. Duke Mathematical Journal, 170(7), 1251–1289. https://doi.org/10.1215/00127094-2020-0055 . The exact version inspected is arXiv:1902.07885v2, dated March 12, 2019: https://arxiv.org/pdf/1902.07885v2 . Exact locators used are given in §2.1. The author's institutional publication list confirms the journal metadata: https://webspace.science.uu.nl/~dobbe012/research.html .
- Milne, J. S. (1986; corrected author version January 2, 2022). Abelian varieties. In G. Cornell & J. H. Silverman (Eds.), Arithmetic geometry (pp. 103–150). Springer. https://jmilne.org/math/xnotes/AVs.pdf . Relevant personally read passages: Theorem 4.2, pp. 6–7; Proposition 9.2, p. 15; Remark 9.4(c), p. 16; Proposition 11.3 and its sheaf formulation, p. 18.
- Milne, J. S. (1986; corrected author version June 12, 2021). Jacobian varieties. In G. Cornell & J. H. Silverman (Eds.), Arithmetic geometry (pp. 167–212). Springer. https://jmilne.org/math/xnotes/JVs.pdf . Relevant personally read passages: Proposition 2.3, p. 7; Theorem 6.6 and Lemma 6.9, pp. 21–23; Lemmas 9.3–9.5, pp. 31–32.
- The Stacks Project Authors. (2026, accessed December 7). Lemma 30.16.2, Tag 02O1, https://stacks.math.columbia.edu/tag/02O1 ; §30.5, Tag 02KE, https://stacks.math.columbia.edu/tag/02KE . The relevant entries were opened and read.

### 11.2. Timing and local-source bytes

The full seed paper was first read for this Proposition 17 task after the original four-statement freeze at 03:17:21.542687 UTC. Previously only its abstract had been read, although its PDF had been retrieved. The exact first full-text tool-call wall clock was not captured; it occurred after that freeze and before the successful fresh download completed at 03:19:34.580001 UTC.

The fresh source download is /tmp/paper09_prop17_independent_sources/van_Dobben_de_Bruyn_1902.07885v2.pdf:

- URL: https://arxiv.org/pdf/1902.07885v2
- Retrieved at 2026-12-07T03:19:34.580001+00:00
- 845,657 bytes
- SHA-256 c94d84d7e15e2c573ca69f2f288e7c6d27c1417a99a8d20a095690fee19f988f

This was a new retrieval after the reported loss of the old /tmp source directory. No old temporary file is claimed to have survived. The PDF and its working text extraction are in the reviewer's own temporary source directory; no third-party PDF or source extract was placed in deliverables.

### 11.3. Incidental public search exposure

The original four-statement report records the earlier unrequested rStation snippets about a Kleiman realization. That exposure remains part of this reviewer's known context; it is not erased by assigning the present separate task. No such page was opened.

During the present primary-source search for abelian duality and torsor cohomology, one unrequested result was https://riemann.tamnd.com/learn/abelian-varieties/ (event turn250949775search11). It was not opened or used as a source. The snippet contained general background assertions about line-bundle cohomology on abelian varieties, dual abelian schemes, and the relation between their Lie algebras and first coherent cohomology. It contained no displayed statement or argument concerning Proposition 17. Its exact search-call time was not recorded; it occurred between the original freeze at 03:17:21.542687 UTC and the directly recorded clock reading 03:20:58 UTC. This event is disclosed rather than silently classified as no exposure. The proof above was checked using the primary sources listed in §11.1 and the explicitly supplied arguments.

No identified paper09 workbench page, original manuscript proof, or other audit worker's mathematics was read.

## 12. Final check rows

| Clause | Result | Exact proof basis |
|---|---|---|
| Prescribed ambient A, with the stated smooth connected kernel | Proved | Actual inverse image and torsor descent, §§5 and 7 |
| Smooth connected projective embedded surface | Proved | Smooth torsor, high ample cuts, §§4–7 |
| Whole connected Picard group schemes are isomorphic | Proved | Geometric kernel plus tangent criterion, §§3–7 |
| Inclusion is the Albanese morphism after translation | Proved | Duality applied to actual Picard pullback, §7.2 |
| No liftable smooth proper rational dominator after every algebraically closed extension | Proved relative to the precisely stated published seed | Dominance formula (7.3), composition, §8 |
| Any abelian direct factor may be adjoined | Proved | Projection J³×B'→J³, §8 |
| Nontrivial extensions and arbitrary kernel dimension | Proved | No splitting used; Leray and induction apply, §§5–7 |
| Additional general transfer statement | Proved | Same proofs for any seed dimension t≥2, §9 |

There is no unresolved clause in the assigned statement. The distinction between the imported published seed and the independent prescribed-Albanese transfer proof is part of this frozen decision.

