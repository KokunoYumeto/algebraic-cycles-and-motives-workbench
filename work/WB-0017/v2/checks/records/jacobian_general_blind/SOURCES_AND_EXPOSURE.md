# Sources and exposure log

## Protocol and identity

- Reconstruction identity: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; numerical effort not exposed.
- Date: 30 November 2026, UTC.
- Label: same-model reconstruction, with local project-source blindness and disclosed incidental public snippets; neither human nor formal verification.
- Sole local project input: `/workspace/scratch/965af167b71f/VOL_III_A_MOTIVES_output/records/jacobian_handoff/STATEMENT_ONLY_GENERAL.md`.
- Expected and computed SHA256: `f60a8c752b9c0e774e7fbd7e46d6eb1bf4bd6fd643c9f3ce09ea63186e55578f`.
- Output writes and self-reads are confined to `records/jacobian_general_blind/`.
- No manuscript, candidate proof, previous checker output, sibling record, historical proof check, or other local project file was read before freeze.

## Published sources actually used

### S1. Voisin, published 2024 article

Claire Voisin, *Cycle classes on abelian varieties and the geometry of the Abel–Jacobi map*, Pure and Applied Mathematics Quarterly 20 (2024), no.5, 2469–2496.

URL: <https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/PAMQ-20-5-a14-VOISIN.pdf>.

Consulted the published PDF text, especially the introduction through p.2473 and §2 through p.2480. Exact locators: Definition 1.9 and the paragraph after Theorem 1.11, p.2473; Proposition 2.8, p.2479; Lemma 2.9 and its proof, pp.2479–2480. The published statement distinguishes splitness from a Jacobian direct summand and leaves the reverse implication open. Used to locate the exact missing obligation in G, not as authority that G is false. Published proofs of the known forward implications were visible. This is permitted external mathematical literature exposure.

The initial search also showed a snippet from the author's earlier PDF `abvaretcyclesrev.pdf` and the arXiv abstract 2212.03046. Those versions were not separately opened. The cited version is the published 2024 PDF.

### S2. Beckmann–de Gaay Fortman, published 2023 article

Thorsten Beckmann and Olivier de Gaay Fortman, *Integral Fourier transforms and the integral Hodge conjecture for one-cycles on abelian varieties*, Compositio Mathematica 159 (2023), no.6, 1188–1213. DOI: <https://doi.org/10.1112/S0010437X23007133>.

Publisher HTML: <https://www.cambridge.org/core/journals/compositio-mathematica/article/integral-fourier-transforms-and-the-integral-hodge-conjecture-for-onecycles-on-abelian-varieties/AC12934E24BDAA5B2CD04372A3090416>.

Exact locators: Theorem 1.1(i)–(iii), introduction; proof of Theorem 1.1 and Theorem 1.2 in §4.1 also appeared in a returned find window. Used only for the precise distinction between an integral Betti Fourier transform and integral algebraicity of its kernel. No rational Chow transform is treated as an integral one. The initial search also exposed the abstract of arXiv:2202.05230, which was not opened separately.

### S3. Mukai, 1978 original; original full text unavailable in this run

Shigeru Mukai, *Semi-homogeneous vector bundles on an Abelian variety*, Journal of Mathematics of Kyoto University 18 (1978), no.2, 239–272. DOI: <https://doi.org/10.1215/kjm/1250522574>.

Needed locators: Theorem 5.8; Propositions 6.2 and 6.18. These exact results were verified through S4's published restatement. Attempts at the DOI, Project Euclid full/PDF endpoints, its older download endpoint, and two guessed author-hosted PDF filenames did not provide the article body. A Project Euclid iframe led to a service notice. The log does not claim direct reading of the 1978 proof.

Unsuccessful or non-content endpoints included:

- <https://projecteuclid.org/journals/kyoto-journal-of-mathematics/volume-18/issue-2/Semi-homogeneous-vector-bundles-on-an-abelian-variety/10.1215/kjm/1250522574.full>
- <https://projecteuclid.org/download/pdf_1/euclid.kjm/1250522574>
- the same modern article URL ending in `.pdf`;
- an earlier attempted journal-name route using `journal-of-mathematics-of-kyoto-university`;
- `https://www.kurims.kyoto-u.ac.jp/~mukai/paper/semihomogeneous.pdf` and `.../1978semihomogeneous.pdf` (guessed filenames; no content retrieved).

### S4. Gross–Kaur–Ulirsch–Werner, published 2026 article

Andreas Gross, Inder Kaur, Martin Ulirsch and Annette Werner, *Semi-homogeneous vector bundles on abelian varieties: moduli spaces and their tropicalization*, Moduli 3 (2026), e8, 1–37. DOI: <https://doi.org/10.1017/S2949764726100228>. Published online 8 May 2026.

Publisher HTML: <https://www.cambridge.org/core/journals/moduli/article/semihomogeneous-vector-bundles-on-abelian-varieties-moduli-spaces-and-their-tropicalization/6C9081AB500C372415662A2B2ED3339D>.

Publisher PDF: <https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6C9081AB500C372415662A2B2ED3339D/S2949764726100228a.pdf/semihomogeneous_vector_bundles_on_abelian_varieties_moduli_spaces_and_their_tropicalization.pdf>.

Exact locators: Theorem 2.4 and Theorem 2.6, printed p.6; Lemma 2.9 and its proof, pp.6–7. The introduction on p.2 also states the total-Chern-class characterization. Both HTML and PDF were consulted. This published research article explicitly restates Mukai's decomposition for arbitrary semihomogeneous bundles, including unipotent factors with common rational slope, and the isogeny pushforward result for the simple factors. These are the only nontrivial algebraic classification inputs in H. No non-Archimedean result from later sections is used.

### S5. Atiyah, 1967 K-theory monograph

Michael F. Atiyah, *K-Theory*, notes by D. W. Anderson, W. A. Benjamin, 1967.

Consulted scan: <https://webhomes.maths.ed.ac.uk/~v1ranick/papers/atiyahk.pdf> (the older `www.maths.ed.ac.uk` URL redirects here).

Exact locators: §2.2 for periodicity; Theorem 2.7.15, printed p.112, and the following Künneth corollary, printed p.113. In the retrieved scan these are zero-based PDF page indices 116 and 117. The unitary-group discussion and Theorem 2.7.17 appear on printed pp.114–116. The retrieved page windows also displayed surrounding results on Thom isomorphisms, splitting principles and exterior power operations. Only Bott periodicity and the torsion-free product theorem are imported. The normalization of the circle Chern character and the torus exterior-basis deduction are written explicitly in the proof.

## Incidental apparent project-authored public snippets

The first search was too broad to guarantee zero public project-text exposure. Its results were printed in full by the search tool before any filtering. The following snippets were seen, and their full pages were **not** opened:

| Page | Exposure actually seen | Use and independence assessment |
|---|---|---|
| *A Conditional Reduction for Algebraic Kuga–Satake Correspondences*, Plectis Atlas, 10 September 2026 | A fragment about dualizing rational weight-one Hodge maps, multiplying to preserve integral lattices, the Hodge/abelian correspondence, rational Künneth projectors, and multiplication eigenvalues | General rational background only; no claimed integral converse in G was seen. Still logged as project-looking proof-fragment exposure, not merely a title. |
| *The rational Hodge conjecture for CM abelian varieties*, Plectis Atlas, 6 October 2026 | A wedge-ordering fragment counting 3+2+1 sign interchanges | Unrelated to the target proof; no use. |
| The same CM title on Valency Hub | The same wedge-sign snippet | Unrelated; no use. |
| *Secant Objects for Weil Classes on Abelian Varieties*, Preprints.org, November 2026 | The standard formula ch(E)=r exp(c₁(E)/r) for simple semihomogeneous bundles, plus an additivity statement for filtrations | No parity calculation or target obstruction was visible. The standard formula was later justified from the published Mukai structure theorem via S4. This exposure prevents a claim of zero project-text contamination. |

Exact URLs of these four incidental results:

- <https://wcook04.github.io/plectis-atlas/papers/A-Conditional-Reduction-for-Algebraic-Kuga-Satake-Correspondences-September-10-2026.html>
- <https://wcook04.github.io/plectis-atlas/papers/The-rational-Hodge-conjecture-for-CM-abelian-varieties-October-6-2026.html>
- <https://hub.valency.io/works/W_3taj3hyy_v1>
- <https://www.preprints.org/manuscript/202611.0672>

The parent was promptly informed of these incidental snippets. No source-comparison authorization was requested or inferred. No target proof from those pages was opened or adopted.

## Search and retrieval chronology

All entries below occurred on 30 November 2026. Query strings are recorded verbatim; result descriptions are paraphrases rather than copied abstracts. Every visible snippet in each returned batch counts as exposure, including irrelevant results.

### Q1: broad discovery (system2)

Queries:

1. `Mukai semi-homogeneous vector bundles abelian variety rank Chern character simple decomposition pdf`
2. `abelian variety integral first Kunneth projector direct summand product Jacobians Poincare integral Hodge`

This batch exposed the four project-looking snippets above, and snippets from all of the following additional results. None was opened at this stage:

- Voisin's earlier author PDF and published 2024 PDF; her arXiv:2212.03046 abstract.
- Alvarado's 2024 doctoral thesis, containing a reference to Mukai's Theorem 7.11.
- Mukai, *Abelian variety and spin representation*, author-hosted PDF.
- Oprea, *On a class of semihomogeneous vector bundles*, author-hosted PDF.
- O'Grady, *Modular sheaves on hyperkähler varieties*, publisher PDF and ResearchGate listing.
- O'Grady, *Modular sheaves on hyperkähler fourfolds of Kummer type*, ResearchGate listing.
- S4 publisher HTML, DOI redirect and an institutional mirror.
- *On direct summands of products of Jacobians over arbitrary fields*, arXiv:2507.09821 and two alphaXiv language listings; statement/abstract only.
- *Weak Brill–Noether on abelian surfaces*, Springer article and ResearchGate listing.
- Mukai 1978 metadata on ScienceOpen and AI.UPDF.
- An aiXiv problem page about the integral Hodge conjecture for abelian curve classes.
- S2 publisher HTML and arXiv:2202.05230 abstract.
- *On a Theorem of Ziv Ran concerning Abelian Varieties Which Are Product of Jacobians*, Wiley article snippet.
- *Wedderburn components, the index theorem and continuous Castelnuovo–Mumford regularity for semihomogeneous vector bundles*, ResearchGate listing.
- *Regularity on abelian varieties III: further applications*, Academia.edu snippet.
- Two MathOverflow pages, about simple Jacobian factors and about direct summands of Jacobians. Some explanatory rational/Hodge correspondence text was visible; these were not used as sources.
- Chaoli's abelian-variety lecture notes, Columbia-hosted.
- *Projectors on the intermediate algebraic Jacobians*, ResearchGate listing.
- *Abelian varieties with no power isogenous to a Jacobian*, arXiv:2401.06577 abstract.
- Wikipedia snippets for standard conjectures, Hodge theory, coherent sheaf cohomology and the Hodge conjecture. None was used as a source.

### R2: first primary-source retrieval

Opened S1's published PDF. The returned window covered the introduction, splitness definition, the open-converse statement, and part of §2. Attempted the first guessed Mukai author PDF; it failed. This is where the published distinction between splitness and Jacobian summands was first verified.

### Q3/R3: targeted primary verification (system1)

Query: `Mukai Semi-homogeneous vector bundles on an Abelian variety 1978 pdf Nagoya 69 55 71`, restricted to Cambridge, Project Euclid and the author's institutional domain. The query's guessed bibliographic fragments were not adopted; returned metadata correctly identifies J. Math. Kyoto Univ.18 (1978),239–272.

Exposed snippets from *Some notes on the moduli of stable sheaves on elliptic surfaces*; Mukai's 1981 duality article; S4; a bibliographic mirror of Mukai's 1984 symplectic paper; the Wedderburn article at Reference Global; and Mukai's homepage. Opened S2's publisher HTML and another window of S1 covering §2.1 and Proposition 2.8. No project-looking page appeared in this batch.

### R4: direct publisher and author-site attempts

Attempted a Project Euclid full-text route for Mukai, unsuccessful. Opened Mukai's author homepage, which showed bibliographic/navigation text; no target proof. Find windows in S2 displayed Theorem 1.1 and §4.1; find windows in S1 displayed Lemma 2.9 and Proposition 2.8, including their published proofs.

### Q5/R5: contemporary coverage and original-source search (system1)

Queries:

1. `"split" "Künneth" "Jacobians" abelian variety`, with a 730-day recency filter and publisher/arXiv/DOI domains.
2. `"Semi-homogeneous vector bundles on an Abelian variety" pdf Mukai 1978`, with Project Euclid/Kyoto domains.

The tool returned S1 again, a 2026 article *Singularities of theta divisors and the Tannakian Schottky problem* with an unrelated proof fragment, ScienceOpen metadata, Mukai's spin-representation PDF snippet, and Mukai's 1987 Fourier-functor article snippet. No returned result supplied the missing implication in G. None of these new article pages was opened. Opened S4's publisher HTML.

### R6: structure-theorem locators

Attempted the Mukai DOI and a Project Euclid download URL, both unsuccessful. Find windows in S4 supplied Theorems 2.4,2.6 and Lemma 2.9, as well as the common-slope and unipotent-factor statements. An author-name find also exposed a routine acknowledgements/reference window. These facts supplied the exact classification input used in H.

### Q7/R7: bibliographic verification (system2)

Queries:

1. `"1250522574" pdf`
2. `"Semi-homogeneous vector bundles" "6.18" "6.2" Mukai pdf`

This batch exposed S4's PDF/HTML/DOI and mirror, Mukai metadata on ScienceOpen and AI.UPDF, a primary AMS article about homogeneous-bundle representations, another AMS bibliographic entry, Magni's thesis, O'Grady's publisher PDF and ResearchGate entry, Hannah Dell's journal PDF, Luke Naylor's thesis, a Scispace 1978 journal list, an NSF-hosted Transactions paper, *Automorphisms of relative Quot Schemes*, a Scribd essay-title list, a Scispace elliptic-bundle citation list, Yoshioka semihomogeneous-sheaf listings on ResearchGate and KiP Hub, a Kummer-type Lefschetz-conjecture listing, the Wedderburn listing, *Regularity III*, a modular-sheaf listing, a relative Fourier–Mukai-transform listing, and a quasi-compact group-scheme listing. These were snippet-only and were not used for the target proof. No apparent project-authored result appeared in this batch.

Opened a S4 HTML window identifying its authors, publication date, journal volume and article number.

### R8: publisher PDF and original-source retries

The corrected Project Euclid full-text route returned only an iframe, and the corresponding PDF route failed. Opened S4's published PDF and verified Theorems 2.4 and 2.6 on printed p.6 and Lemma 2.9 on pp.6–7. The returned PDF text also included the introduction and the start of the moduli discussion; no later result was used.

### R9–R11: topological primary input

Opened S5's scan. The initial window included the title, contents and basic bundle definitions. Clicked the Project Euclid iframe; it led to a service notice and gave no Mukai article text. Find requests in S5 for `Kiinneth`, `Kunneth`, `2.6.14`, and `Chern character` exposed relevant and surrounding primary-text windows. The follow-up window verified the torsion-free product theorem on printed p.112 and its Künneth corollary on p.113, with nearby Bott/Thom and unitary-group material.

During this stage the older Euclid download endpoint again returned only an iframe, and the second guessed author-hosted Mukai PDF filename failed. No access-control bypass was attempted.

### R12: exact integral-Fourier statement

Opened S2's introduction window containing the journal metadata and all parts of Theorem 1.1. The full equivalence used in the gap discussion was verified there. The same window also showed related introduction statements, which were not used to assert G's missing converse.

## Other information received

The parent supplied the initial statement-only assignment and later requested that the torus Chern-character normalization and the all-dimensional G gap be made explicit. That follow-up contained no project proof. Outgoing progress messages described only this reconstruction's findings. A proposed auxiliary audit agent could not be spawned because the available thread limit was reached; no additional agent report was received.

## Freeze statement

The proof and verdict were fixed before any permission to compare with project sources. The accompanying manifest records their exact bytes. This log is intentionally candid about incidental snippets: local project-source blindness was maintained, while zero public-text exposure was not.
