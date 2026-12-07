# Literal preintegration review of the stronger paper08 candidate

## Decision, exact object, and exposure

**Mathematical decision: PASS for the changed statements and proofs, relative to the expressly cited primary theorems.** The literal candidate proves the strengthened existence clause of Theorem C, all of strengthened Theorem D, Lemmas 9.1–9.2, and the general, integral Proposition 10.1. No unresolved mathematical clause in that scope is marked proved. The closing discussion should receive the scope correction described below before publication; it is an editorial overstatement of what remains unclassified, not a defect in the constructions.

The object reviewed was **STRONGER_MANUSCRIPT_CANDIDATE.tex**, 90,987 bytes, 1,147 lines, SHA-256 **bca66bbc6dbc6160e2b3b23a88b4b349ec1ee2a05c0101c96cdecda41db76ab2**. The unchanged accepted baseline was **posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_08.tex**, SHA-256 **5fe08fab7cb0a2bb096ce5b359a38c73373d197c4fb0da4d04a07c1cfb766752**. Line references throughout this report refer to the candidate with that hash.

Reviewer: GPT-6 Astra Pro, agent /root/albanese_cd_independent; inherited effort setting, exact value not exposed. The earlier protected statement-only C/D attempt remains separately frozen and untouched. This is a new, manuscript-visible literal proof review, **not** a fresh statement-only proof. Authorization explicitly permitted the candidate and all paper08 records after the earlier freeze.

I read the complete candidate, both parts of the complete unified diff, the fourfold targeted-check report, the earlier one-cycle rationalization targeted-check report, and the source-provenance record. The latter rationalization report concerns an earlier argument through the one-cycle defect; it is not substituted for checking the stronger literal Proposition 10.1. I checked the relevant newly used primary statements personally. I contacted only /root, requested no mathematical hints, and used no additional model, human, or formal proof checker.

After the mathematical reading and source checks, /root supplied a possible subsequent Scavia substitution. No Scavia source was opened and no part of that proposed substitution is used in this review. Any such change needs its own later check. This report is bound only to the exact Totaro-based candidate above.

## 1. Complete change inventory and downstream consistency

The diff changes the title and PDF title, abstract, introductory construction credit, main C/D ranges and whole-class conclusion, description of the former Friedlander–Walker route, proof overview, Sections 9–10, final scope paragraph, method-record description, and four bibliography entries. The separate check-row file records the constituent assertions.

Sections 3–8, from “Moving cycles into an affine parameter” through the projective-bundle proof, are byte-for-byte identical to the accepted baseline. Sections 11–13, from surface parameters through the arbitrary-product degree corollary, are also byte-for-byte identical. The mathematical new work therefore does not alter A/B, the sheaf arguments, rectangles, the regular Walker defect, the support proposition, or the Ottem–Suzuki example. I nevertheless read these retained sections and checked compatibility with the new results.

The retained endpoint statements do not conflict with the new examples. The initial counterexample is a one-cycle family in codimension three on an abelian fourfold without the support hypothesis in Proposition 13.3. Its rational target has dimension six and codimension four, hence consists of two-cycles. The stable birational assertions for codimension two and for one-cycles therefore do not force this new rational-target defect to vanish. Proposition 10.1 never invokes those later invariance theorems.

All numerical occurrences agree: general targets have i≥3 and d≥i+1, and rational targets have i≥4 and d≥i+2. The former sixfold and rational-eightfold proof is explicitly identified as an alternative retained in the record. It is not accidentally left as a dependency for the new C/D proof. The two Walker maps continue to be distinguished.

## 2. Lemma 9.1: the actual quotient by all generated relations

The statement at lines 449–450 and proof at lines 452–488 are valid as written. The following are the critical points.

**The family is a homomorphism in ordinary Chow.** For an elliptic curve, e↦[e]−[0] identifies E(C) with CH₀(E)⁰. Applying Z as a correspondence proves additivity of w before taking any quotient. This stronger property is used twice later; it would not follow merely from additivity of u_Z in P for an arbitrary abelian parameter.

**A relation is a finite collection of arbitrary defining generators.** The displayed expression uses any smooth connected projective T_j and its actual Albanese kernel, with no restriction to a preferred class of product relations or fixed parameter. Membership in N supplies finitely many such data and finitely many rational-equivalence witnesses. These can be defined over a finitely generated K/k₀ containing the embedded function field k₀(E). No assertion that N is represented by an algebraic group or by a finite collection of parameters is needed.

**Spreading includes the equality, not just its cycles.** Models of the support points, pointed Albanese maps, zero-sum equations, correspondences, and the finite rational equivalences give the equality in the Chow group of an open B×X. Continuity/localization permits the shrink. Refined fibre restriction then gives the required identity at every fibre of that open. This is the necessary justification for later evaluation on an entire curve.

**No finite Albanese kernel is lost.** The morphism between the two integral R¹ étale local systems is an isomorphism at a geometric generic point. For each prime it remains so on the same connected smooth base. On a fibre the induced Albanese homomorphism consequently has equal dimension and induces an isomorphism on that prime's Tate module. It is an isogeny whose kernel has no primary part at that prime. Taking all primes on this already fixed base removes every finite kernel in characteristic zero. The text correctly avoids replacing this with only a rational H¹ isomorphism, and correctly avoids an infinite intersection of newly selected opens.

**A curve exists without a prime-to-ℓ degree condition.** A closed point of the generic fibre B→E has finite residue extension of k₀(E). Normalizing its closure, shrinking, and completing yields C⁰→B and a finite nonconstant C→E. This is a multisection argument, not an assertion that the relation already descends to k₀(E).

**The compactification yields fixed projective parameters.** A projective family over C⁰ embeds over that curve in a relative projective space; closure over C and characteristic-zero embedded resolution give a smooth projective S_j while preserving the original smooth open. Włodarczyk's actual Theorem 1.0.2 has precisely the needed preservation and smooth-strict-transform properties. Localization extends the correspondence. Each support section extends to C by the valuative criterion, since its source is a smooth curve and its target is proper.

**Roitman is applied where its hypothesis holds.** The weighted section sum has zero Albanese class on C⁰, because it first has zero class on the smooth fibre and then maps to S_j. The resulting morphism C→Alb(S_j) vanishes everywhere. Thus V_j maps CH₀(C)⁰ to the full Albanese kernel. For a primary torsion input τ, V_jτ is both torsion and Albanese-zero in CH₀(S_j); Bloch's proof of Roitman's theorem, Theorem 4.2, makes it zero. No claim that an arbitrary Albanese-kernel input is torsion is used.

**The homomorphism identity is unaffected by boundary choices.** Every degree-zero divisor class on C can be moved into C⁰ by Riemann–Roch. Evaluate the spread identity on such a representative. The constant Z₀ terms cancel because its total degree is zero. Consequently

\[
n\,w\circ f_{C,*}=\sum_j\overline W_{j,*}\circ V_{j,*}
\]

holds on all CH₀(C)⁰. One need not assert any particular identity on individual boundary fibres.

**Both multiplicative obstructions are genuinely removed.** For δ=deg(f_C), the identity f_*f^*=[δ] and divisibility of E[ℓ∞] imply surjectivity of f_* on the entire primary torsion group, including when ℓ divides δ. More explicitly, choose b with δb=a and use f^*b. The homomorphism identity then gives nw(a)=0 for every primary torsion a. Choose b with nb=a in the same divisible group; additivity gives w(a)=nw(b)=0. This also covers ℓ dividing n. Finite-order points decompose into their primary parts.

The contraposition proves infinite order in P at every point generic over k₀ as stated. It does **not** prove that the originally nonzero torsion value itself survives in P, and the manuscript correctly makes no such assertion.

## 3. Lemma 9.2 and the fourfold seed

### Group-theoretic extraction

Lines 491–505 correctly handle the distinction between nonzero reduction modulo ℓ and a nonzero tensor with Qℓ/Zℓ. Write K=ker(c). Its quotient in G is free of finite rank, so the exact sequence splits as abstract groups. Therefore K/ℓK is infinite and K[ℓ] is finite.

The direct-limit calculation is correct: z⊗(1/ℓ) vanishes exactly when ℓ^(r−1)z belongs to ℓ^rK for some r≥1. Equivalently z lies in ℓK+K[ℓ∞]. The kernel from K/ℓK is therefore the stated quotient.

For T=K[ℓ∞], take any finite independent set of classes in T/ℓT and a finite ℓ-subgroup T₀ containing its representatives. Independence persists modulo ℓT₀ because ℓT₀⊂ℓT. Its size is at most

\[
\dim_{\mathbf F_\ell}(T_0/\ell T_0)
=\dim_{\mathbf F_\ell}T_0[\ell]
\leq\dim_{\mathbf F_\ell}K[\ell].
\]

Thus T/ℓT is finite. The tensor map has finite kernel and infinite domain, so has a nonzero value. The split inclusion K→G keeps it nonzero after tensoring. In particular the proof does not incorrectly use nondivisibility alone in the presence of arbitrary primary torsion.

### The primary inputs match the application

Totaro's Section 1 identifies the algebraic closure of the function field of the level moduli space over Q(ζ_N), and Theorem 3.1 proves the required infinite quotient there. This is a countable algebraically closed field embeddable in C, not merely an unspecified very general complex point. Merkurjev–Suslin Corollary 18.1 applies to the smooth projective A over this algebraically closed field and gives finiteness of CH²(A)[ℓ]. Its prime-to-characteristic condition is automatic.

The integral Betti cohomology of a complex abelian variety is finite-rank and torsion-free, so the cycle map has finite-rank free image. The lemma supplies a class with **zero integral** class, not merely zero rational class, and nonzero required tensor.

Schoen's Theorem 0.2 applies with W=A over the original k and E over C, since j(E) is transcendental over k. A chosen direct summand Qℓ/Zℓ of E[ℓ∞] gives the nonzero exterior product. A split summand remains a summand after tensoring, so this is not an unjustified injection obtained by tensoring an arbitrary subgroup inclusion.

The later enlargement to k₀ is correctly postponed until after this application. No attempt is made to apply Schoen over a field over which j(E) has become algebraic.

### The family has the advertised whole-class and quotient properties

X₀=E×A_C is a smooth projective **abelian fourfold**. The family has codimension 1+2=3 on E_param×X₀. Its origin fibre is zero in Chow. Its integral class is

\[
\operatorname{cl}(\Delta_E-E_{\rm param}\times\{0\})
\boxtimes\operatorname{cl}(z)=0.
\]

This proves vanishing of the entire class without an integral Künneth decomposition or an inference from vanishing of the H¹ cylinder component. The nonzero torsion Chow value supplies exactly Lemma 9.1's premise, so a generic value has infinite order in the full P³ quotient. Such complex generic points exist because k₀ is countable. Hence u⊗Q is nonzero.

For m=d−4 and j=i−3, the stated general range gives m≥0 and 0≤j≤m. Pullback and multiplication by h^j have integral left inverse obtained by multiplication by h^(m−j) and pushforward. These operations preserve normalization, the whole zero integral class, and infinite-order quotient values. This completes the actual strengthened Theorem C.

Credit is accurate: Totaro's Corollary 0.2 already attributes the exterior-product construction to Schoen. The new text expressly separates this predecessor from the extraction of an integral homologically trivial factor and the proof of survival modulo N.

## 4. Proposition 10.1 and rational Theorem D

The proposition at lines 531–558 proves more than the earlier one-cycle-defect rationalization: it gives split injections on **all the stated Chow groups and P groups**, using no birational invariance assumption for P.

General n+1 sections of a very ample bundle have no common zero. Their map f₀ to Pⁿ is proper with zero-dimensional fibres: a positive-dimensional proper fibre cannot carry a line bundle that is both ample and trivial. Hence f₀ is finite, and its image, of dimension n, is all Pⁿ.

The remaining ratios of a basis of sections generate C(X) over K=C(Pⁿ). The finite extension is separable. For each pair of distinct K-embeddings into a normal closure, equality of a complex linear combination imposes a proper complex linear subspace on its coefficients. Finitely many such subspaces can be avoided. Thus the selected θ is primitive. The separately stated trivial-extension case θ=0 handles X=Pⁿ and other appearances of degree one; no absent extra section is required.

Adding that section gives a finite map to P^(n+1), by the same ampleness argument, with the same function field as its integral hypersurface image H. A finite birational normal source is its normalization. Embedded resolution of H in the projective ambient gives a smooth strict transform Y in a smooth projective rational (n+1)-fold M. The map Y→H factors through the normalization because Y is normal and dominates H. This is the decisive reason a **morphism** a:Y→X exists.

As both varieties are smooth and a is proper birational, refined pullback and the projection formula give a_*a*=1 on every CH^r(X), integrally: a_*[Y]=[X]. This is not the generally false reverse identity a*a_*=1. Both maps are graph correspondences and preserve the full generated N.

The center Y×{o} in M×P¹ has codimension two. Its blow-up R is smooth projective and rational, of dimension n+2. With exceptional divisor j and projective-line bundle q, the displayed maps have correct codimensions:

\[
I=j_*q^*a^*:CH^r(X)\longrightarrow CH^{r+1}(R),
\qquad L_R=-a_*q_*j^*.
\]

The exceptional normal bundle is O_D(−1). Consequently \(j^*j_*=-\xi\) and \(q_*\xi=1\) give \(L_RI=1\) with the displayed minus sign. This works also at r=0 and r=n, and for n=1. The proof does not assume an embedding of the original X as a smooth hypersurface or use weak factorization.

Each operator is an integral correspondence. Applying it relative to a smooth projective parameter commutes with refined fibre restriction; the left-inverse identity remains valid on the product. Naturality of the integral cycle class then preserves a zero entire family class. This verifies the full relative clause, not merely the induced abstract map of quotient point groups.

Apply this to n=4,r=3. The resulting rational sixfold has a normalized codimension-four family with zero entire integral class and a retained infinite-order P⁴ value. CH⁴(P⁶)_alg=0, whereas P⁴(R) has that value, so the quotient distinguishes these birational varieties.

Finally m=d−6 and j=i−4 satisfy 0≤j≤m precisely in the stated rational construction range. The same projective-space left inverse propagates all properties. The stronger Theorem D passes without dependence on any unproved seed or additional quotient hypothesis beyond the checked Section 9 argument.

## 5. Editorial and newcomer observations

**E1 — Correct the final scope sentence (line 1096).** Saying that the converse “outside the proved ranges remains open here” is too broad alongside the affirmative endpoint and support results later in the paper. Recommended substance: these are construction ranges; neither minimality nor a classification outside them is asserted, and the fixed-target/support results describe affirmative cases. This correction does not change any theorem.

**E2 — The initial target can be called abelian.** Lines 518–523 construct E×A_C, so the main C existence statement and abstract may explicitly say that the initial fourfold is abelian. This is already proved by the reviewed argument. It does not require the proposed future Scavia substitution.

**E3 — Distinguish the two K_T symbols (lines 114 and 655).** The first is a group kernel on degree-zero Suslin homology; the second is a sheaf kernel on a representable sheaf with transfers. The local redefinition is mathematically explicit, but using a calligraphic symbol for the latter would reduce avoidable rereading.

**E4 — Expand one group-theoretic sentence if space permits (line 504).** The finite-dimensional argument is sound; specifying that the independent classes are in T/ℓT and that dimensions are over F_ℓ would make it easier to follow. This is optional.

**E5 — Say “projective line” in the overview (line 111).** The later construction is explicitly M×P¹. Naming the projective line there avoids a momentary ambiguity about properness. This is optional.

The new proof is readable as a standalone argument. Its strongest expository choices are the explicit finite-witness requirement, the caution about all-prime Albanese specialization, the separation of the two fields in Schoen's theorem, and the normalization factorization in Proposition 10.1. The unchanged later notation distinguishes the regular Walker map from the old Lawson-homology morphic map sufficiently clearly.

## 6. Verification performed and practical limits

I independently recomputed both input hashes and checked the complete diff. A static scan found no duplicate labels, undefined cross-references, or undefined citation keys. The exact unchanged-block comparisons described above passed.

An isolated compilation was attempted with latexmk, writing only under /tmp/albanese_cd_independent_literal_build. It stopped before processing the source because this runtime lacks the pdflatex.fmt format. Therefore this review does **not** claim a successful build or inspection of the rendered PDF. This is an environment limitation, not an observed LaTeX source error. No environment repair or manuscript edit was made.

The mathematical checks are written proof checks against imported primary theorems. The static scan is not formal verification, and no new numerical experiment is claimed. In particular a finite computation cannot establish the infinite Chow quotient, the generic-relation lemma, or embedded resolution. Those conclusions use the stated proofs and published inputs.

## 7. Primary-source locators personally checked

The following locators support the new argument; no third-party PDF or extracted source text is included with this report.

- Bloch, S. (1979). Torsion algebraic cycles and a theorem of Roitman. *Compositio Mathematica, 39*(1), 107–127. Theorem 4.2, printed p.119 / physical PDF14; Proposition 3.9, pp.118–119. https://www.numdam.org/item/CM_1979__39_1_107_0.pdf. Personally opened the primary PDF and located the theorem.
- Merkurjev, A. S., & Suslin, A. A. (1983). K-cohomology of Severi–Brauer varieties and the norm residue homomorphism. *Mathematics of the USSR-Izvestiya, 21*(2), 307–340. Corollary 18.1, printed p.338 / physical PDF32. https://doi.org/10.1070/IM1983v021n02ABEH001793. The English PDF was accessed through the MathNet primary landing page: https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=1657&wshow=paper. Its direct-link first attempt failed, but the landing-page PDF link returned the theorem.
- Schoen, C. (2000). On certain exterior product maps of Chow groups. *Mathematical Research Letters, 7*(2–3), 177–194. Theorem 0.2, p.177; Proposition 2.1, pp.181–182. https://doi.org/10.4310/MRL.2000.v7.n2.a4. Personally opened the publisher PDF at https://intlpress.com/site/pub/files/_fulltext/journals/mrl/2000/0007/0002/MRL-2000-0007-0002-a004.pdf.
- The Stacks Project Authors. (2026). *The Stacks Project*. Tags 0B1P (finite projection), 0B1Q(1) (birational projection near a smooth point), and 035Q(4) (factorization through normalization). https://stacks.math.columbia.edu/tag/0B1P; https://stacks.math.columbia.edu/tag/0B1Q; https://stacks.math.columbia.edu/tag/035Q. All three primary pages were opened and their actual statements read. The candidate also gives its own finite-projection argument.
- Totaro, B. (2016). Complex varieties with infinite Chow groups modulo 2. *Annals of Mathematics, 183*(1), 363–375. Section 1, p.365 (countable moduli-field formulation); Theorem 3.1, pp.371–372; Corollary 0.2, p.364 (prior Schoen product consequence). https://doi.org/10.4007/annals.2016.183.1.7. Primary PDF: https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n1-p07-p.pdf.
- Włodarczyk, J. (2005). Simple Hironaka resolution in characteristic zero. *Journal of the American Mathematical Society, 18*(4), 779–822. Theorem 1.0.2, p.781 / physical PDF3; subsequent remarks, p.782. https://doi.org/10.1090/S0894-0347-05-00493-5. Personally opened the author-hosted published PDF at https://www.math.purdue.edu/~wlodarcz/singularities/Resolution.pdf.

The integral intersection-theoretic identities reused here are those of Fulton, *Intersection Theory* (2nd ed., 1998), Theorem 3.3, the refined pullback/projection formula of Chapter 6, and the exceptional self-intersection formula. They were checked in my earlier independent C/D proof; their new compositions and relative applications were checked again above.

**Final review scope:** mathematical acceptance of this exact stronger candidate's changes and affected uses, with E1 recommended before publication and E2–E5 separated as improvements. The original protected freeze is unchanged. Subsequent manuscript changes, including any explicit replacement of the Totaro seed, are outside this hash-bound acceptance.
