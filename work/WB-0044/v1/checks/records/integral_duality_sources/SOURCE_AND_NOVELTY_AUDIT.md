# J2a: source and novelty audit of integral incidence autoduality

**Checker:** GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; numerical effort setting not exposed. **Date:** 30 November 2026 UTC. This is a primary-source, hypothesis, credit and bounded-literature audit. It is not a new independent re-proof of the candidate. No proof information was sent to the statement-only checker, and no manuscript was edited.

## Recommendation and precise scope

**Proceed with a focused paper presenting the characteristic-five arithmetic example, subject to the separately recorded independent proof gate.** The parent reports that this gate has now closed. The contribution should be the complete example and its arithmetic proof, without a first-example claim. The bounded search did not identify an opened source that states this exact example or an arbitrary-characteristic theorem of which it is an immediate special case. That finding does not establish priority.

The candidate concerns the generic monic septic hyperelliptic curve of genus three over

\[
K=\mathbb F_5(a_0,\ldots,a_6)^{\mathrm{perf}},\qquad
C:y^2=x^7+a_6x^6+\cdots+a_0,
\]

its Jacobian \(A\), and its universal regular codimension-two algebraic representative \(B=\operatorname{Ab}^2_{A/K}\). It excludes an **isomorphism of abelian varieties** \(B_{\bar K}\to B_{\bar K}^{\vee}\) whose pullback along every normalized integral algebraic family on an abelian parameter variety gives the prescribed incidence homomorphism. The exact all-families condition is essential to the statement. Abstract self-duality, rational incidence duality, and geometric isogenies are not excluded. The example is not a counterexample to the positive theorems of ACMV under their stated hypotheses, and it should not be presented as a correction of Grothendieck's literal Theorem 3.

The source read was `base/returns/HODGE_MEETS_OUR_AG/workbench/paper/sections/programme.tex`, lines 1–219, with the candidate and proof at lines 62–219. Whole-file SHA256: `22c7dcbcaf25d6277a7e23cce4265be72a61cdda2603b218f4cc2c2a0b123d57`. SHA256 of precisely the bytes of lines 62–219: `2e1eec6bff601b0fd09a913de2462ad559064c7990d7b11f28bd5db66507514e`.

## What is classical, and what remains the example's work

| Ingredient or claim | Opened antecedent and assessment |
| --- | --- |
| Incidence homomorphism and all-families compatibility | Beauville 1977, Definitions 3.4.1–3.4.2, printed p. 347, explicitly following Murre. These definitions are classical. Beauville allows general parameter varieties; the candidate's exclusion already uses abelian parameters. |
| Uniqueness of an incidence polarization | Beauville 1977, Remark 3.4.3(i), p. 347. The dominant/miniversal-family argument is classical, not a contribution of this example. |
| Incidence Picard varieties and complementary duality up to isogeny | Saito 1979, Theorem 3.6, pp. 110–111; §4.1–4.2 and Proposition 4.4, pp. 112–113; Corollary 4.5, p. 113. Integer multipliers are retained. These statements must not be silently promoted to an integral all-families-compatible isomorphism on the universal regular representative. |
| Generic complex abelian-threefold coniveau | ACMV 2017, Example 6.5, author PDF pp. 26–27, cites Tankeev. Tankeev's Theorem 1, English translation printed p. 180, is explicitly over \(\mathbb C\). It is a close characteristic-zero antecedent, not the needed positive-characteristic bound. |
| Distinguished morphisms and descent | ACMV 2025, Definition 12.1, p. 63, Lemma 12.3, pp. 63–64, and Remark 12.4, p. 64. The authors explain uniqueness/descent and why integral existence is not formal. Their cohomological formulation provides related modern context; it is not being identified without proof with every version of an incidence condition. |
| The specific characteristic-five exclusion | The opened sources do not supply the combination of the generic-family dimension bound, integral translation incidence calculation, and generic Galois two-torsion obstruction as a ready-made theorem. This combination, with full proof, is the defensible focus. |

The factor two by itself is a classical geometric calculation and is not a suitable novelty claim. The substantive arithmetic portion is the exclusion of the fourteen-dimensional primitive symplectic summand from the cohomology of the algebraic representative, followed by the obstruction to a degree-eight isogeny using the generic \(S_7\)-action on two-torsion. These steps use known inputs, but the argument is not a one-line specialization of an opened existing theorem. This is why the recommendation differs from the preceding Hodge-pair screen, which reduced directly to known theorems and was not recommended as a standalone paper.

## Exact main proof inputs

### 1. Algebraic representatives and the cohomological injection

Jeffrey D. Achter, Sebastian Casalaina-Martin and Charles Vial, *A functorial approach to regular homomorphisms*, **Algebraic Geometry 10** (2023), 87–129, DOI `10.14231/AG-2023-003`:

- Definitions 1.3, p. 92, and 1.7–1.8, p. 94: regular homomorphisms and algebraic representatives.
- Definition 4.2, p. 103, and Lemma 4.7, pp. 104–105: a miniversal cycle over the field, inducing multiplication by a positive integer. This is not a universal cycle of degree one.
- Theorem 5.10, p. 113: algebraic representatives commute with **separable** field extension, with the indicated automorphism equivariance. Since the candidate's \(K\) is perfect, its algebraic closure is a permitted separable extension.
- Theorem 6.1, p. 114: existence in codimension two over an arbitrary field in the smooth proper/projective setting used here.
- Theorem 8.1 and the setup to Proposition 8.2, pp. 119–120; Proposition 8.2, p. 120: for a chosen miniversal multiplier \(r\), a prime \(\ell\ne\operatorname{char}K\) with \(\ell\nmid r\) gives a Galois-equivariant injection \(T_\ell B\hookrightarrow H^3(A_{K^{\mathrm{sep}}},\mathbb Z_\ell(2))_{\tau}\). The subscript means the torsion-free quotient. An isomorphism in codimension two is not asserted by this proposition.

The published PDF and arXiv source `algrep-functor.tex` were compared at Theorem 5.10 and the setup/proof of Proposition 8.2 (source lines 2801–2844 and 3774–3824). Earlier numbering in the 2017 paper must not replace the 2023 locators. Selecting \(\ell\) additionally odd and different from 5 is harmless: only finitely many primes are excluded.

Primary URL: <https://api.algebraicgeometry.nl/Article/19846/2023-1-003.pdf>. Machine-readable source: <https://arxiv.org/src/1911.09911v2>.

### 2. Hyperelliptic monodromy and the septic chart

Achter–Pries, *The integral monodromy of hyperelliptic and trielliptic curves*, **Mathematische Annalen 338** (2007), 187–206:

- Theorem 3.4, author PDF p. 13: for an odd prime \(\ell\), over an algebraically closed field in which \(2\ell\) is invertible, the relevant hyperelliptic stacks have full mod-\(\ell\) symplectic monodromy.
- Corollary 3.5, author PDF p. 14: the corresponding \(\mathbb Z_\ell\)-monodromy is the full symplectic group.

The TeX source `tri8_06.tex`, lines 1190–1288, was opened and matched to the statements/proofs. The author's PDF p. 14 was also visually inspected. The paper itself credits an unpublished theorem of J. K. Yu and mentions independent work of C. Hall. Those historical originals were not opened in this audit; the cited proof is Achter–Pries.

Primary author PDF: <https://www.math.colostate.edu/~achter/math/trigonal.pdf>. Source: <https://arxiv.org/src/math/0608038v2>.

Edidin–Hu, *The integral Chow rings of the stacks of hyperelliptic Weierstrass points*, arXiv:2208.00556v2 (31 July 2024), provides supporting moduli descriptions: introduction pp. 1–2 for the finite étale cover obtained by marking a Weierstrass point; Proposition 3.1 and the ensuing quotient construction, pp. 5–6. Their standing characteristic assumption is that the characteristic does not divide \(2g+2\), which includes \(g=3\), characteristic 5. Source lines 139–151, 183–190 and 360–429 were opened. The source download is a gzip-compressed single TeX file, not a tar archive.

The candidate's precise monic-septic presentation and its connected group
\(\{(b,a,c):c^2=a^7\}\) remain an argument to give in the paper; they are not a verbatim theorem of either source. The displayed inverse \(s=c/a^3\) to \((a,c)=(s^2,s^7)\) verifies connectedness directly. Marking one of the eight branch points and passing to the connected atlas preserve the required geometric Zariski monodromy. The odd-\(\ell\) monodromy theorem is separate from the later elementary calculation of the Galois action on \(A[2]\).

### 3. Ordinary specialization and Frobenius integrality

Achter–Howe, *Hasse–Witt and Cartier–Manin matrices: A warning and a request*, **Contemporary Mathematics 722** (2019), 1–18, author PDF:

- §2.4, p. 7: the adjointness and transpose/Frobenius conventions.
- §2.5, p. 7: the congruence between the Frobenius characteristic polynomial and the appropriate iterated matrix product.
- §3.1, pp. 7–8: the hyperelliptic coefficient formula for a perfect field of odd characteristic, with squarefree polynomial of degree \(2g+1\) or \(2g+2\).

For \(y^2=x^7-x\) over \(\mathbb F_5\), the source convention gives the supplied matrix with rows \((0,0,1)\), \((0,3,0)\), \((1,0,0)\). Its determinant is 2 modulo 5. The polynomial is squarefree. Because the entries lie in the prime field, the Frobenius roots in the coefficient formula do not change them. The implication to ordinarity follows from the §2.5 characteristic-polynomial congruence: invertibility gives three unit roots, and the reciprocal pairing of Frobenius roots gives the other three slopes equal to one. The paper should make this short implication explicit if it does not cite a separate ordinarity criterion.

Primary URL: <https://www.math.colostate.edu/~achter/math/hwcm0618.pdf>. The correct arXiv identifier is `1710.10726`.

Milne, *Abelian Varieties*, corrected 2 January 2022, Theorem 19.1(a), pp. 40–41, gives the integral characteristic polynomial of Frobenius. Theorem 15.1, p. 27, gives exterior-algebra cohomology. These support the primitive-summand slope exclusion; a theorem about complex Hodge structures is not substituted here.

### 4. Integral factor two: the closed source gate

The independent reconstruction reported by the parent replaces the cohomological Poincaré-formula route by an integral cycle calculation. The relevant opened primary source is Milne, *Jacobian Varieties*, corrected 12 June 2021:

- Theorem 5.1(a), p. 16: \(C^{(r)}\to W^r\) is birational for \(r\le g\).
- Corollary 5.5, p. 19: \(C^r\to W^r\) has degree \(r!\).
- Immediately before Theorem 6.6, p. 21: \(\Theta=W^{g-1}\); Theorem 6.6 proves that \(\varphi_{\Theta}\) is an isomorphism.
- Summary 6.11, p. 24: this is explicitly the canonical principal polarization, with its normalized Poincaré-bundle formula.

For the hyperelliptic Abel curve based at its Weierstrass point, \(D=-D\). Hence the genus-three addition map gives \(D*(-D)=2\Theta\) as an integral cycle. The corresponding difference pullback on the parameter product produces the required factor two in the incidence homomorphism, with the sign fixed by the chosen incidence convention. The proof of this last correspondence calculation belongs in the paper. It requires no unverified Matsusaka reference and no assertion of a general Chow-ring Poincaré identity.

Primary URL: <https://jmilne.org/math/xnotes/JVs.pdf>. The corrected-PDF page numbers above are not the page numbers of the original 1986 book chapter.

### 5. Degree, kernel, and descent facts

Milne, *Abelian Varieties*, corrected 2022, provides:

- Corollary 2.2, p. 3: an origin-preserving morphism of abelian varieties is a homomorphism.
- Proposition 8.1 and the paragraph following it, p. 12: finite-kernel/equal-dimension isogeny criteria; degree equals the order of the kernel and is multiplicative.
- Theorem 8.2, p. 13: multiplication by \(n\) has degree \(n^{2g}\), and is étale when \(n\) is prime to the characteristic.
- Theorem 11.1, p. 18: the kernel of the dual isogeny is the Cartier dual of the kernel. In particular the degrees agree.
- Lemma 12.2, p. 20, and Theorem 12.5, p. 21: the relevant Tate-module faithfulness; these are not surjectivity assertions for arbitrary fields.

The generic-septic \(S_7\) Galois group and the irreducibility of the six-dimensional two-torsion permutation quotient are elementary arguments supplied in the candidate, not claims outsourced to an unopened reference. Perfecting the coefficient field does not change its étale Galois theory: Stacks, Theorem 59.45.2, Tag `04DZ`, applies to universal homeomorphisms. The opened Tag `023Q` (Lemma 35.13.7) supplies fpqc descent for representable functors if a separate morphism-descent statement is retained.

**Proof simplification:** the translation-family homomorphism \(u:A\to B\) is already defined over \(K\). Therefore, once the hypothetical geometric identity implies \(\deg u=8\), its kernel is \(K\)-defined and Galois stable. Descent of \(\rho\) is unnecessary for this contradiction. The supplied source's statement that descent of \(\rho\) is essential should be removed or weakened. This simplification was communicated by the parent after its own check and then independently reported by the frozen checker; this audit does not claim it as its own independent discovery.

## The precise modern boundary

ACMV, *Decomposition of the diagonal, intermediate Jacobians, and universal codimension-2 cycles in positive characteristic*, **Astérisque 455** (2025), was opened at Theorem 1, printed pp. xiv–xvi, and at Theorem 12.12, pp. 68–69. Theorem 1 gives a canonical purely inseparable symmetric isogeny for geometrically rationally chain connected threefolds; a universal-cycle construction under a full Bloch-map isomorphism hypothesis; and an isomorphism for geometrically stably rational threefolds. Theorem 12.12 makes the universal-\(CH_0\) hypotheses and prime-to-characteristic denominator condition precise. Question 13.4, pp. 74–75, concerns threefolds with universally trivial rational \(CH_0\). The abelian threefold here is outside these hypotheses.

The published PDF was compared with source `diagonal.tex` at the introduction's theorem (lines 387–417), Definition 12.1 and uniqueness/descent discussion (lines 3364–3415). This context must not be represented as an unrestricted claim of integral autoduality, or as an open problem solved by the example. Primary URL: <https://smf.emath.fr/system/files/filepdf/smf_ast_455.pdf>.

Peters, *Incidence equivalence, a survey*, arXiv:2607.22233v1 (24 July 2026), §5, especially Theorem 5.8, pp. 11–12, is recent forward context for Grothendieck–Lieberman–Saito incidence duality. It discusses an isogeny and a Poincaré correspondence with an integer multiplier. It supplies no verified exact generic characteristic-five example in the passages inspected. Its statements are not promoted to an integral all-families theorem.

## Search coverage, retrieval limits, and historical credit

`LITERATURE_SEARCHES.tsv` contains all **61** queries made in this screen (60 in the bounded screen and one subsequent required compatibility-source lookup), with dates, engine, venue/route, results, limits and follow-up. The routes include arXiv, primary author pages, journal/publisher archives, Saito/Murre/Beauville searches, explicit ECCC and Hexagon searches, and forward context through ACMV 2017/2025 and Peters 2026. Some engines returned other-domain or aggregate-listing results even under venue filters. Several early combined displays were partially truncated; only inspected portions were used. The absence of a matching item in these bounded searches is not a priority certification.

Two retrieval problems are recorded explicitly. Matsusaka 1959's original Appendix was not verified: the apparent PDF response was HTML, and the publisher page led to a security interstitial. It supports no proof input here. A search result attributed a `Remark 6.8, p. 77` to Murre while linking CWI file `13001D.pdf`; the actual fetched document is **G. E. Welters, Abel–Jacobi Isogenies for Certain Types of Fano Threefolds (1981)**. Its Remark 6.8, pp. 77–78, discusses incidence in a different characteristic-zero setting. The misattributed locator must not enter the bibliography as Murre 1973. Murre's historical contribution is credited through Beauville's explicit attribution unless the original is separately opened.

The exact historical event preserved in the supplied global ledger is: **22 November 2026, Claude Opus 5.5 at effort max, agent `a262249a0710a599b`, targeted-proof-check, scope the intake's J2a row**. Its outcome expressly says **Achter–Pries was not opened**. Evidence: `RESULTS_LEDGER_20261128/tables/CHECKS.tsv`, row 125515; historical pointer `results_register/horizontal/sweep3/SA14/INTAKE_RESEARCH_SA14_SA19_20261121_full_CHECK_EVENTS.tsv:34`. The original intake itself is not supplied; the preserved transcription and the inventory index were read. No historical targeted check is upgraded to an independent re-proof or complete source verification. The current primary-source checks above are separate.

All downloaded originals, source archives, extracted TeX and page renders remain under `/tmp/VOL_III_A_MOTIVES_sources/`, outside the deliverable tree. The source ledger records original-file hashes and the verified scope. Metadata-only retrievals, failed retrievals and search snippets support no mathematical theorem.

## Required correspondence-compatibility addendum

After the draft was assembled, the expert requested an explicit source for the identification of the miniversal Bloch realization with the cohomological action of its cycle. This gate is closed by ACMV, *On the image of the second l-adic Bloch map*, Proposition A.23, **author PDF pp. 40–41**. The statement and its entire diagram/proof were opened; they concern smooth projective varieties and give compatibility with correspondences, including the prime-to-characteristic Tate-module version used here. The adjacent specialization Proposition A.24 was also read, but is not needed to replace the paper's lisse-sheaf argument. Primary author PDF: <https://www.math.uni-bielefeld.de/~vial/blochmap.pdf>, SHA256 `9b6950b3d8e9010b9a966f58fc221d5f94779a5e9d356cea4dff6f1af43e0dff`. The arXiv landing page identifies version 2 as 18 February 2021; source `blochmap.tex`, lines 3203–3226, agrees.

The opened publisher metadata identifies the chapter as *Rationality of Varieties*, Progress in Mathematics **342** (2021), **15–73**, DOI `10.1007/978-3-030-75421-1_2`. The citation retains the verified **author-PDF** proposition pagination; it does not pretend that author pp. 40–41 are the published chapter pages. The source archive and extracted TeX are hashed in `VERIFIED_SOURCES.tsv`.

The alternative incidence-hypothesis argument cites ACMV 2025 §12.3.1, diagram (12.3), **printed p. 65**. That general cycle/cup-product diagram was opened completely. The full Bloch-map surjectivity hypothesis begins only in §12.3.2; it is not required for diagram (12.3). Theorem 4.4 was additionally opened at printed p. 22.
