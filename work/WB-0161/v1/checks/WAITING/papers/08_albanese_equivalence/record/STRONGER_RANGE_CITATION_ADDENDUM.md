# Paper08: post-freeze stronger-range citation and priority audit

**Status:** The additional named primary-source checks and literature registration are complete, subject to the explicit access and scope limits below. This report does not certify a later integrated manuscript hash that has not yet been supplied for literal checking. The earlier acceptance at source SHA256 5fe08fab7cb0a2bb096ce5b359a38c73373d197c4fb0da4d04a07c1cfb766752 remains unchanged.

**Checker:** /root/cyclotomic_citations, GPT-6 Astra Pro; inherited effort setting, exact value not exposed. Completed on 2026-12-07T02:17:38+00:00. No manuscript file was edited. No proof or source hint was sent to the still protected second independent worker.

## 1. Scope and provenance

The trigger was the frozen independent re-proof, SHA256 257fd11f30527546681058be90d287a622dd8ef3f2bd86c611015285b78196e9, whose §6 gives a fourfold/codimension3 seed by combining Totaro, Merkurjev–Suslin, Schoen and a generic-relation torsion test. That proof was read only after its freeze. The root's earlier rationalization note has SHA256 dd237a7832567692ab296d21e8f8ca33e81c11ca5b83f2ffd5605fd910a5d655. The later finite-projection/normalization construction was communicated by the root and was source-checked as explained below.

All third-party PDF, text, HTML and image artifacts remain outside deliverables, under /tmp/audit_geometry_inputs/sources. The detailed artifact register, exact URLs, byte lengths, SHA256 values, physical/printed page locators, personal versus inherited checks, and access limits are in STRONGER_RANGE_SOURCE_PROVENANCE.json. The original CITATION_AUDIT.md and SOURCE_PROVENANCE.json were not rewritten. Their acceptance does not silently expand to newly added mathematics.

The global literature register now contains **97 entries**: the preceding79 rows were preserved byte-for-byte,17 records were appended, then the newly inspected Colliot-Thélène–Schreieder2026 record was appended. Both append controls preserve all preceding Markdown and BibTeX bytes as well. This block includes all requested independently consulted sources and actual opened contemporary comparisons; it does not pretend that every listed source was a theorem input.

## 2. Positive source conclusions and precise prior credit

The stronger construction has sound named source inputs, with several important precedents that should be stated explicitly.

| Construction component | Exact prior source | Scope of what is already known |
|---|---|---|
| Infinite mod-ell Chow group on a generic abelian threefold | Totaro2016, Theorem3.1; §1 p365 | The result is available over the countable algebraic closure of a level-moduli function field, not just as an unspecified complex existence statement. |
| Passage from infinite mod-ell codimension2 Chow group to a large torsion tensor | Schoen2000, Proposition3.1 and Lemma3.2, printedp185/PDF9 | The finite-torsion group-theoretic extraction is already explicitly proved. |
| Nonzero tensor inside the integral homological kernel | Colliot-Thélène–Schreieder2026, TheoremA.1, pp30–31 | Every subgroup with finitely generated cokernel in the generic genus3 Jacobian's CH² has nonzero tensor with Qell/Zell. |
| Abelian fourfold exterior product | Schoen2000, Corollary3.4, printedp185; Totaro2016, Corollary0.2, p364 | The ordinary-Chow fourfold product construction is already published; calling the product an abelian fourfold is also prior. |
| Exterior-product injection | Schoen2000, Theorem0.2 and complete §2 proof | The injective object is the tensor with elliptic-curve torsion. This alone does not establish survival modulo all Albanese relations. |
| Explicit Fermat-cubic triple-product alternative | Schoen2002, as explicitly restated in Scavia2024 Theorem1.1; Scavia Theorem1.2 | Prime7 belongs to Schoen's earlier congruence class. Scavia broadens the bound to every prime>5. |
| Projective-bundle propagation | Schoen2000, Corollary3.3; Stacks02TX; Fulton | This dimension/codimension propagation is standard and already used in the nearest ordinary-Chow constructions. |
| Embedded resolution | Włodarczyk2005, Theorem1.0.2, printedp781/PDF3 | Smooth projective ambient resolution with smooth strict transform; its full resolution algorithm is imported. |
| Finite birational hypersurface projection and normalization factorization | Stacks0B1P,0B1Q(1),035Q(4) | These standard primary lemmas provide all geometric existence steps for the proposed n+2 rational realization. |

Within the inspected sources, the new connecting claim remains the generic-point argument that survives **every** generated Albanese-kernel relation, followed by its integral split transfer to a rational variety of dimension n+2. No inspected source was found that already states that exact combination. This is a bounded literature conclusion, not proof of global absence.

### 2.1 Totaro: statement, nearest proof and exact repaired use

The full mathematical argument in §§1–3, printedpp364–374, was read. The paper's generic field setup is explicit on p365. Theorem3.1 proves the required infinite quotient CH²(A)/ell; Corollary0.2 already performs the exterior-product construction giving ordinary-Chow ell-torsion on fourfolds. The latter requires explicit credit.

The nearest proof contains local formula and field-scope defects. Their complete corrected treatment is in TOTARO_SOURCE_PROOF_REPAIR_v3.md, SHA256 845a5925d70b396a74da3f8911ef58bfeb83f214178d548244eefee5f5893e34. The separate targeted referee accepted that literal version in TOTARO_SOURCE_PROOF_REPAIR_TARGETED_CHECK.md, SHA256 70bcac849745210dc8addc1a900c0464f46ed6b73183959131a58ac7e1018363.

For an isogeny f:A→B of degree d, the corrected identities are f_*f^*=d on CH(B) and f^*f_* equal to the sum of kernel translations on CH(A), with local kernel-scheme multiplicities in inseparable characteristic. The correct coset space is Sp(6,Q)/Sp(6,Z). Frobenius absolute values at weight m are q^(m/2), so for H³(2) the relevant value is q^(-1/2), not q^(-1). The finite field carrying the actual Ceresa representative must be fixed before invoking literal Galois invariance.

The repair also makes the integral coefficient bookkeeping explicit. Its first version mistakenly used a possibly nonsaturated sublattice M=P_*N to infer an equality in H¹(M) from a Chow equality after applying P. That failed version is preserved at SHA256 41d00882ad2a7c73c4a5f931ee6a7fcc3026a782cb62e846b1bfcf193a6de7fc. The accepted version applies the ordinary Abel–Jacobi map to P_*cycles and works throughout in the full free N=H³(Abar,Zell(2)). Weight−1 gives vanishing of invariants over finite extensions and the required restriction/descent isomorphism. Finite rational-equivalence witnesses are first defined over a common finite Galois extension. Thus no injectivity H¹(M)→H¹(N) is assumed.

The preceding uniform coniveau-torsion bound is justified using C=N¹H³(Abar,Qell/Zell(2)), whose finite-level parts are C[ell^r]. A subgroup of the finite-corank ambient torsion cohomology has a finite divisible-corank part plus a finite group. Properness of C[ell] forces its Tate module to have proper rational span; theta inclusion and primitive monodromy irreducibility then give the theta summand. P kills that divisible summand and its remaining torsion image has bounded exponent. This supplies the saturation/coefficient bridge suppressed in the source.

These are repairs of the nearest source proof, not claims that Totaro's stated main theorem is false. Bloch–Esnault, Hain, Borel, and the Lefschetz-standard-conjecture input remain imported results.

### 2.2 Merkurjev–Suslin: exact hypotheses and access limit

The English primary text §18, printedpp338–339/physicalPDF32–33, was actually opened and read through web retrieval. Corollary18.1 gives finiteness of CH²[n] for a smooth projective variety over an algebraically closed or finite field, with n invertible. Therefore it applies to the countable algebraically closed characteristic-zero field in the seed argument. The finite-field clause is not needed.

The immediately preceding discussion, together with §§18.2–18.4, connects Chow torsion to coniveau cohomology through the norm-residue result and Bloch's construction. Its coefficient consequences were also checked for the Totaro repair. This is not a new proof of the norm-residue theorem.

Repeated local PDF requests returned HTML or503; web screenshot calls yielded only placeholders. Hence this audit claims **no local PDF hash and no visual formula inspection**. The preserved artifact Merkurjev_Suslin_1983_web_primary_extract.json, SHA256 6ce5d34dd9ac594d643b05037f3d6a41d3093dbfb28340a3dda29f43dac05e3e, is an actual primary-web text retrieval and is labelled accordingly. The Cor18.1 statement was clear; some later formulas have OCR omissions. The referee independently read the same English primary section and likewise did not obtain a local PDF.

### 2.3 Schoen2000: the elementary extraction and abelian-fourfold construction are prior

The original audit had personally read Theorem0.2 and its complete §2 proof, printedpp181–184/PDF5–8. This closes the frozen independent worker's historical full-PDF access limit at team level without modifying that frozen report.

The later targeted read additionally covered printedp185/PDF9 in full and inspected its actual image. Proposition3.1 proves that infinite CH²(W)/ell implies CH²(W)⊗Qell/Zell has infinite corank, using Merkurjev–Suslin's torsion injection. Lemma3.2 proves the exact abstract-group reduction from A/ell infinite and A_tors/ell finite. The proof passes to the torsion-free quotient and uses its flatness; the ell-torsion in its tensor with Qell/Zell is the mod-ell quotient.

Corollary3.3 applies the projective-bundle formula. The paragraph following it gives the Fermat cubic triple product for ell≡1 modulo3. Corollary3.4 explicitly constructs an **abelian fourfold** from that triple product and a transcendental elliptic curve over an algebraically closed field of transcendence degree1. Therefore neither the basic tensor extraction nor the label “abelian fourfold” is new to the proposed article. Its separately supplied proof can be retained as a useful self-contained argument, with this exact credit.

The publisher-deposited Crossref metadata records issue2 for this article. Many later papers cite the combined issue2–3. The old register's issue2 is preserved and the discrepancy is disclosed; no unverified bibliographic correction was imposed.

### 2.4 Colliot-Thélène–Schreieder2026: exact recent predecessor

The introduction, Lemma2.1 with proof, and complete AppendixA were actually read. TheoremA.1 states that for a very general genus3 Jacobian X and any M⊂CH²(X) with finitely generated cokernel, M⊗Qell/Zell is nonzero for every prime. Its proof uses Totaro, coniveau, and Merkurjev–Suslin. Taking M to be the integral homological kernel gives an exact precursor for the seed extraction: CH²(X)/M is a subgroup of the finitely generated free group H⁴(X,Z(2)), so the tensor map from M to CH²(X) is injective.

The source has a false intermediate phrase on p31: Griff²(X) is said to have finite index in A²(X)=CH²(X)/algebraic equivalence. In fact
\[
A^2(X)/\operatorname{Griff}^2(X)
=\operatorname{im}\bigl(\mathrm{cl}:A^2(X)\to H^4(X,\mathbf Z(2))\bigr).
\]
That image is finitely generated and free, but nonzero: a theta-square class has nonzero intersection with theta. Consequently the index is infinite. Delete the unused finite-index phrase, or replace it by “has finitely generated free cokernel.” The subsequent argument only needs that A²(X)[ell∞] lies in Griff²(X)[ell∞], which follows from torsion-free cohomology, and their established finiteness. The theorem's proof then goes through. Both this worker and the referee inspected the actual p31 image.

This work is arXiv2605.22494v1, submitted21May2026; the downloaded author PDF is dated22May2026, despite its URL containing21May. No journal publication is claimed. The exact quotient-survival or rational(n+2)-fold assertion was not found in the named inspected passages.

### 2.5 Scavia: explicit alternative, correctly credited and version-limited

The entire mathematical text of arXiv2307.05729v2, §§1–7/PDF1–16, was read. Theorem1.2 gives CH²(E_F³)/ell infinite for the Fermat cubic and all ell>5 over every algebraically closed characteristic-zero F. Thus F=Qbar and ell=7 work.

Prime7 lies in the earlier Schoen congruence class, restated as Scavia Theorem1.1. The original Schoen2002 mathematical PDF could not be opened; the directly inspected restatement and independent Totaro attribution are the precise evidence. Scavia's publisher metadata is verified, but the mathematical copy inspected is arXivv2: the journal PDF returned403. Local v2 defects are therefore not asserted to persist in the publication.

SCAVIA_SOURCE_CHECK.md gives exact repaired formulas for the CH³/CH² introductory error; the Galois-action scope for nonnormal finite subfields; the left/right vertical arrow identification in(4.1); the unsupported ell=5 endpoint of the supplied Lemma5.2/Prop5.4 proof; the Definition6.1(v) restriction target; the extension-degree direction; and the primitive-point selection needed for condition(vi). Theorem1.2's strict ell>5 bound is preserved.

The sentence in the proof of Corollary1.4 that immediately injects G/ell by Schoen's theorem has more strength than the formal tensor theorem alone supplies. No Fermat-specific torsion-divisibility theorem was established in the focused check, and that particular injection is not declared false. The sufficient infinitude deduction is already proved by Schoen Proposition3.1/Lemma3.2 and the finite-kernel/tensor argument. The manuscript's proof uses the latter; no unresolved stronger injection is imported.

## 3. Exact source support for rational(n+2)-fold realization

The complete proofs of Stacks Tags0B1P,0B1Q(1) and035Q(4) were personally read. The root's proposed geometric construction has the following source-supported form over an algebraically closed characteristic-zero field.

Embed a smooth projective integral n-fold X in P^N. Projection from a point outside the current projective image is finite by Tag0B1P: its fibres are proper and affine, hence finite. When n<N−1, Tag0B1Q(1) allows the center to be chosen so that the projection is an isomorphism near a specified smooth point. It is consequently birational. That chosen smooth point remains smooth in the image, so the argument iterates until the target is P^(n+1). The resulting integral image H is a hypersurface, and X→H is finite birational.

Because X is normal, X is H's normalization: on affine charts its finite coordinate algebra is the integral closure in their common function field. Apply Włodarczyk Theorem1.0.2 to H⊂P^(n+1). The resulting smooth projective ambient M remains rational, and the strict transform Y of H is smooth projective. Its proper birational map to H factors through a proper birational morphism a:Y→X by the normalization universal property, Tag035Q(4).

For smooth projective X,Y, refined pullback and the projection formula give a_*a^*=1 on integral Chow groups: a_*[Y]=[X] has degree1. The same identity passes to any quotient stable under the indicated correspondences, including the already established P in the manuscript.

Embed Y as Y×{o} in M×P¹. This is a smooth codimension2 center. Let R be its blow-up, D the exceptional divisor, j:D→R and p:D→Y. Write xi=c1(O_D(1)). The maps
\[
\Phi=j_*p^*a^*,\qquad \Psi=-a_*p_*j^*
\]
send CH^i(X) to CH^(i+1)(R) and back. The normal bundle O_D(−1) gives j^*j_*=-xi, and p_*(xi p^*(-))=1. Hence \(\Psi\Phi=a_*a^*=1\) integrally. These identities use the exact projective-bundle and blow-up intersection formulas, not an unspecified rational decomposition.

R is smooth projective, rational, and of dimension n+2 because it is birational to M×P¹. Correspondence stability supplies the identical split transfer on P and preserves any zero cohomological cylinder map under composition. This paragraph checks the standard-source links and the explicit split identity; the root/referee separately own the full new theorem integration.

For Tag02TX, one local source phrase calls the localization remainder a k-cycle on P_Y. The displayed projective-bundle summands all have dimension k+r−1, so that remainder must be a **(k+r−1)-cycle**. The rest of the induction and formula use the correct degree. Tag0FVA is used for its blow-up excess/intersection identity, not misdescribed as the full additive Chow decomposition.

## 4. Independent-proof and scope sources

The frozen independent report consulted de Jong1996, Milne's1998 notes, Stacks02TX/0FVA, ACMV2023, Schoen1993, Kahn2021, Peskine–Gruson2010 and Encinas–Hauser2002. Each has now been registered with what this worker actually inspected. Deep imported theorems are not relabelled as independent re-proofs.

De Jong Theorem4.1/Remark4.2 gives the generically étale alteration and regular projective compactification over a perfect field; only its cited statement and initial reductions were checked here. Milne's exact extension/rigidity proofs were read. The correct physical locator for Milne1998 Lemma3.9/Prop3.10 is PDF20–21, rather than19–20 in the frozen report; the report itself is left untouched.

The Peskine report explicitly states the classical projection-to-ordinary-double-points fact but does not supply a full proof. It is registered as the historical eightfold route, superseded in the root's stronger construction by the fully inspected finite-projection lemmas. Encinas–Hauser provides an alternative strong-resolution formulation; its complete algorithm was not audited.

The ACMV2026 incomplete-Albanese-base-change article was originally a discovery-only lead from the referee. This worker subsequently obtained its published PDF and personally read the introduction/main statement interfaces. That is a bounded comparison, not a full check of Theorems5.1/5.6/6.3. ACMV2023 concerns regular homomorphisms/algebraic representatives and does not identify P with one. Kahn's codimension3 nonexistence discussion is explicitly conjectural; the new quotient argument neither assumes nor settles it.

Schreieder2025 studies Griffiths groups and CH modulo algebraic equivalence. Scavia–Suzuki2023 studies integral continuous ell-adic cycle maps. Their actual quotient conventions were read before making any comparison. Scavia–Suzuki Lemma5.1's tensor construction is relevant prior context but not the all-relations quotient-survival theorem. In its intermediate base-change paragraph on p14, the variety must be Y, not the as-yet undefined X=Y×E, in the Chow/cohomology groups and in the definition of alpha'. This is a local variable/formula correction; its tensor proof remains valid.

## 5. Bounded current-literature conclusion and remaining limits

The search used the stronger primary-source search system for exact titles, alternative terms involving Albanese equivalence, generic torsion, exterior products, regular homomorphisms, rationalization, and finite projection. Publisher/author pages and arXiv histories were opened. The exact recorded query list is in STRONGER_RANGE_SEARCH.json; the referee's separate late search is in REFEREE_LATE_LITERATURE_SEARCH.json.

The positive predecessors are material: Schoen already supplies the tensor lemma and abelian-fourfold construction; Totaro supplies the all-prime generic seed and ordinary-Chow extension; CTS2026 supplies the homological-kernel tensor predecessor; Scavia supplies the explicit Fermat alternative and cites Schoen's earlier range. These are credited rather than treated as newly discovered mathematics.

No exact predecessor to the all-generated-relations quotient-survival lemma or the rational(n+2)-fold split realization was found in the inspected primary works. This search does not certify absence from all literature. The native Hexagon endpoint remained inaccessible earlier in the audit; indexed domain searches were only a bounded substitute. No source was claimed personally read merely because its metadata or a secondary citation was found.

The original Bloch–Srinivas full-text exception remains exactly as recorded in the accepted audit. New narrow limits are: MS local PDF unavailable despite genuine primary-web reading; original Schoen2002 mathematical text unavailable despite direct primary restatements; Scavia journal text unavailable while arXivv2 is fully available. The Fermat-specific stronger natural injection in Scavia Cor1.4 is not imported.

A later integrated manuscript should be checked for these exact credits and scope qualifications against its own source hash. That is the only manuscript-level gate this report leaves open; it does not ask for more optional searching.

## 6. Per-work check register

### TotaroInfiniteChow2016

Totaro, Burt (2016). *Complex varieties with infinite Chow groups modulo 2*. https://doi.org/10.4007/annals.2016.183.1.7

**Inspected:** Complete mathematical §§1–3, printed pp364–374; Corollary0.2 p364; countable function-field setup §1 p365; Proposition2.2, Lemma2.3, Theorem3.1, Lemmas3.2–3.3. Actual page images369,371–373 additionally inspected.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; MAIN_SEED_INPUT_WITH_EXPLICIT_PRIOR_CREDIT.

**Limits:** Local formula and descent defects have exact repairs in TOTARO_SOURCE_PROOF_REPAIR_v3.md (845a5925...). Referee accepted v3; v1 and v2 remain preserved. Bloch–Esnault, Hain, Borel, and the Lefschetz-standard-conjecture input are imported, not independently re-proved. No erratum found in bounded publisher/author search.

- Totaro_infinite_Chow_2016.pdf: 366417 bytes; SHA256 935c2781799c9b9243ff69ca528061990abf6ffd1f2e55ae61682c94c86b9341.

### MerkurjevSuslinK1983

Merkurjev, Alexander S. and Suslin, Andrei A. (1983). *K-cohomology of Severi–Brauer varieties and the norm residue homomorphism*. https://doi.org/10.1070/IM1983v021n02ABEH001793

**Inspected:** English primary PDF, §18, printed pp338–339 / physicalPDF32–33; Corollary18.1 and §§18.2–18.4 primary text actually read through web retrieval.

**Status/use:** VERIFIED_PRIMARY_WEB_STATEMENT_AND_SECTION_TEXT; LOCAL_PDF_UNAVAILABLE; MAIN_FINITE_TORSION_INPUT.

**Limits:** Local PDF download failed (HTML or503), and screenshot calls returned only text placeholders. No PDF hash or visual formula check is claimed. The hashed artifact is an actual primary-web text retrieval, not a PDF. Cor18.1 wording was directly read; OCR incompleteness limits some §18 formulas. The norm-residue theorem is imported, not re-proved.

- Merkurjev_Suslin_1983_web_primary_extract.json: 24549 bytes; SHA256 6ce5d34dd9ac594d643b05037f3d6a41d3093dbfb28340a3dda29f43dac05e3e.

### WlodarczykResolution2005

Włodarczyk, Jarosław (2005). *Simple Hironaka resolution in characteristic zero*. https://doi.org/10.1090/S0894-0347-05-00493-5

**Inspected:** Published Theorem1.0.2 p781/PDF3 and Theorem1.0.3 p782/PDF4; §2.4 and Proposition2.5.1 pp786–788/PDF8–10; final assembly §§5.5–5.6 p818/PDF40, opening §§5.7–5.8 p819/PDF41. Author2010 version title and Theorems1.0.2–1.0.3 PDF2–3 checked separately.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; RATIONALIZATION_AND_COMPACTIFICATION_INPUT.

**Limits:** Published PDF downloaded earlier by referee, independently read and rehashed here. The detailed resolution algorithm in §§3–4 is imported rather than independently reconstructed. The2010 author version is an additional version of the same work, not a second published theorem.

- Wlodarczyk_embedded_resolution_2005.pdf: 544827 bytes; SHA256 bb2d56aa9b250c1aecaabbd053efa0f49ffa315d88e414fc4fbed0a2d65abf2f.

- Wlodarczyk_simple_Hironaka_2010.pdf: 329184 bytes; SHA256 db5e2913958918ec648af16227943fd8079c0448bc03ed8c59550aacef9c2421.

### DeJongAlterations1996

de Jong, Aise Johan (1996). *Smoothness, semi-stability and alterations*. https://www.numdam.org/item/PMIHES_1996__83__51_0.pdf

**Inspected:** Theorem4.1 and Remark4.2 printedp66/PDF17; opening proof/reductions4.3–4.10 pp66–67.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; FROZEN_INDEPENDENT_PROOF_INPUT.

**Limits:** The cited statement and opening proof reductions were personally read after the independent proof froze. The complete alteration construction is not re-proved or claimed fully audited.

- deJong_alterations_1996.pdf: 5538966 bytes; SHA256 9e4e7dab2525e9a0fb0820752434c5a168914873b6118f5a967fcccae257ffb7.

### MilneAbelianVarieties1998

Milne, James S. (1998). *Abelian varieties*. https://www.jmilne.org/math/CourseNotes/AV110.pdf

**Inspected:** Version1.1 title/date; Theorem3.2 and Lemma3.3 complete proofs, printedpp16–17/PDF18–19; Lemma3.9 and Proposition3.10 complete proofs printedpp18–19/PDF20–21.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; FROZEN_INDEPENDENT_PROOF_INPUT.

**Limits:** Author course notes, distinct from the already registered1986 chapter. The frozen report is not edited; its one-page physical-locator discrepancy is disclosed here.

- Milne_AV110_1998.pdf: 1143426 bytes; SHA256 d67f407faffaea329565f000ba33923a29778d28c29a4fd0e0d808a8fa816e4c.

### StacksProjectiveBlowup02TX0FVA

The Stacks Project Authors (2026). *The Stacks Project: projective bundle and blow-up formulas*. https://stacks.math.columbia.edu/tag/02TX

**Inspected:** Tag02TX/Lemma42.36.2 and Tag0FVA/Lemma42.59.11, complete statements and proofs as served during this run.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; FROZEN_INDEPENDENT_PROOF_INPUT.

**Limits:** Live text pinned by hashes. Tag02TX localization paragraph incorrectly says k-cycle; the class has dimension k+r−1. This local dimension correction leaves the formula and induction valid. Numbering is access-version dependent; tags are stable locators.

- Stacks_02TX.html: 19175 bytes; SHA256 cae2c878ac1e2e5c1e0b6d8b63d3d15c5a260f9911ca1afede7e4be32488f59f.

- Stacks_0FVA.html: 16331 bytes; SHA256 72f72fc5d19872db2ac10b6a98d05683b6088874c609f2619179ccb694f1db1b.

### ACMVRegular2023

Achter, Jeffrey D. and Casalaina-Martin, Sebastian and Vial, Charles (2023). *A functorial approach to regular homomorphisms*. https://doi.org/10.14231/AG-2023-003

**Inspected:** Author final version §§7.2–8.2, PDF28–31: Lemma7.6, Theorems7.7/7.9, Proposition7.13, Theorem8.1 and Proposition8.2, with nearby proofs; arXiv history opened.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; SCOPE_COMPARISON_IN_FROZEN_INDEPENDENT_PROOF.

**Limits:** Only the named sections and arguments were personally read, not all40 pages or every imported comparison theorem.

- ACMV_regular_2023.pdf: 384810 bytes; SHA256 5d290d53221c243434624865deeb545faf228e395b364ba3e15f7484ce708f23.

### SchoenNonrepresentability1993

Schoen, Chad (1993). *On Hodge structures and non-representability of Chow groups*. https://www.numdam.org/article/CM_1993__88_3_285_0.pdf

**Inspected:** Introduction/Theorems0.3–0.8 pp285–289/PDF2–6; Definitions1.5–1.6 p291/PDF8; Lemma1.8, Proposition1.10 and Lemma1.11 with proofs pp291–294/PDF8–11; Corollary1.17 p295/PDF12.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; BOUNDED_PRIORITY_COMPARISON.

**Limits:** The named early sections were read; no complete-paper or exhaustive-priority claim is made. Conditional results remain conditional.

- Schoen_nonrepresentability_1993.pdf: 2572989 bytes; SHA256 fb312aae14dbdb6cef4086137a0fd5af9e7c8c1f43b4960cad13ae8387c17344.

### KahnRegular2021

Kahn, Bruno (2021). *On the universal regular homomorphism in codimension 2*. https://doi.org/10.5802/aif.3408

**Inspected:** Entire five-page author manuscript, including Lemmas1–2 and proofs, Remarks2–3, and Conjecture1 on authorPDF4; arXiv history opened.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; BOUNDED_PRIORITY_AND_TERMINOLOGY_COMPARISON.

**Limits:** Published metadata verified; mathematical text read is the author manuscript. Universal regular homomorphisms are not silently identified with P.

- Kahn_regular_2021.pdf: 365536 bytes; SHA256 bdc03c48fc224b45dcc17f55be849fc0304f30bb70faeaebbf531efe111f3460.

### ACMVAlbaneseBaseChange2026

Achter, Jeffrey D. and Casalaina-Martin, Sebastian and Vial, Charles (2026). *A complete answer to Albanese base change for incomplete varieties*. https://doi.org/10.5802/aif.3721

**Inspected:** Published introduction pp789–793/PDF2–6, main statements(A)/(B)/(C) referencing Theorems5.1,5.6,6.3; publisher dates and arXiv history.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; SCOPE_ONLY_NOT_A_MANUSCRIPT_PROOF_INPUT.

**Limits:** Referee originally supplied a discovery-only lead. This worker subsequently downloaded and personally read the named primary introduction, but has not read complete proofs5.1/5.6/6.3. No inherited discovery is relabelled as a full proof check.

- ACMV_Albanese_base_change_2026.pdf: 1572818 bytes; SHA256 275d7fa1700b7cfa0c231054487a41eb0f6fe4208e592364c809da459be9a71f.

### PeskineGrusonSecant2010

Peskine, Christian (2010). *The k-secant lemma*. https://doi.org/10.4171/OWR/2010/27

**Inspected:** Joint-work attribution to Laurent Gruson and opening statement, printedp1593/PDF21 of the complete Oberwolfach report.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; HISTORICAL_INDEPENDENT_ROUTE_SUPERSEDED_BY_N_PLUS_2_CONSTRUCTION.

**Limits:** The primary research report states this classical fact without a complete proof. No full proof is claimed here; the later root rationalization uses the fully inspected Stacks finite-projection lemmas instead.

- Peskine_Gruson_k_secant_2010.pdf: 446722 bytes; SHA256 323aeb36e0ab4972e86825b984ecf5c0ca5bf9844306fce70a68d1a16888dfcb.

### EncinasHauserResolution2002

Encinas, Santiago and Hauser, Herwig (2002). *Strong resolution of singularities in characteristic zero*. https://doi.org/10.1007/PL00012443

**Inspected:** arXivmath/0211423v1 pp1–3: complete strong-resolution formulation and proof overview; publisher metadata and arXiv history opened.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; ALTERNATIVE_BACKGROUND_IN_FROZEN_INDEPENDENT_PROOF.

**Limits:** No full resolution-algorithm verification is claimed. Włodarczyk2005 is the direct rationalization input. Publisher metadata verified, local mathematical text is arXivv1.

- Encinas_Hauser_strong_resolution_2002.pdf: 241739 bytes; SHA256 b6c3b43058a6ccf62ee2053094d5b2d2d34a9418132650ac7c0c8ced5173963e.

### StacksFiniteProjectionNormalization

The Stacks Project Authors (2026). *The Stacks Project: finite projection and normalization*. https://stacks.math.columbia.edu/tag/0B1P

**Inspected:** Complete proofs of Tags0B1P/Lemma43.23.1,0B1Q/Lemma43.23.2(1), and035Q/Lemma29.55.5(4).

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; EXACT_PRIMARY_SUPPORT_FOR_N_PLUS_2_RATIONALIZATION.

**Limits:** All dimensional hypotheses are explicitly applied at each projection. Live primary HTML is pinned by hashes. No exhaustive novelty claim follows from these standard lemmas.

- Stacks_0B1P.html: 14585 bytes; SHA256 0436150f0073a11090982e4f90f0c05292745ba0563e7e9125d749f36dded46e.

- Stacks_0B1Q.html: 16396 bytes; SHA256 342a6f32755431f5dbffef9741f15b943999302e1dd47862863d5d1a7a74f471.

- Stacks_035Q.html: 26531 bytes; SHA256 5e61b2665633f37a030a1848e08311c12ac0cc65f29292be7120c95cc56b86d1.

### ScaviaChowPrimes2024

Scavia, Federico (2024). *Varieties over Qbar with infinite Chow groups modulo almost all primes*. https://doi.org/10.1112/jlms.12994

**Inspected:** Full mathematical arXivv2 §§1–7/PDF1–16 and references; Theorem1.1 (Schoen), Theorem1.2 and Corollary1.4/PDF1–2; full final proof/PDF15–16. Actual page images2,5,11,13 additionally viewed; arXiv history and publisher metadata opened.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; VERIFIED_EXPLICIT_FERMAT_ALTERNATIVE_AND_PRIORITY_CREDIT.

**Limits:** Local mathematical source is arXivv2; journal PDF returned403. Local source-formulation corrections are separated in SCAVIA_SOURCE_CHECK.md. The new ell≡2 mod3 case imports Farb–Kisin–Wolfson and Schoen; these deep inputs are not independently re-proved. The proof of Cor1.4 asserts a stronger natural mod-ell injection than follows formally from Schoen0.2 alone; its necessity/possible extra torsion input remains separately scoped, and the manuscript uses its own finite-torsion tensor argument.

- Scavia_Chow_mod_primes_2024.pdf: 300559 bytes; SHA256 d0853e4e4592c733b23f59378a4fe7776b27c8f76b0152a9e8225fdfa537b1e6.

### SchreiederGriffithsTorsion2025

Schreieder, Stefan (2025). *Infinite torsion in Griffiths groups*. https://doi.org/10.4171/JEMS/1419

**Inspected:** Published introduction §§1.1–1.4 pp2571–2575/PDF1–5, Theorems1.1/1.3, Corollaries1.2/1.4 and proof outline; arXiv history.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; BOUNDED_CURRENT_LITERATURE_COMPARISON.

**Limits:** Introduction and argument outline only; the complete refined-unramified-cohomology proof was not audited and is not an input.

- Schreieder_Griffiths_torsion_2025.pdf: 438439 bytes; SHA256 1aec2eb3941265e3df30f78779eb3fc65ccc6f7fb655f83bccab3b11dd089d53.

### ScaviaSuzukiCycleClass2023

Scavia, Federico and Suzuki, Fumiaki (2023). *Noninjectivity of the cycle class map in continuous ell-adic cohomology*. https://doi.org/10.1017/fms.2023.1

**Inspected:** Published introduction pp1–3; Lemma5.1 and full proof pp13–14; arXiv history.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; BOUNDED_CURRENT_LITERATURE_COMPARISON.

**Limits:** The named theorem statements and Lemma5.1 argument were read, not the entire paper. In Lemma5.1 the intermediate coefficient/base-change paragraph writes X where Y is required, before defining X=Y×E; the correction is recorded separately and has no effect on the tensor construction.

- Scavia_Suzuki_cycle_class_2023.pdf: 501493 bytes; SHA256 4d198716fe3ca00e2370c83715f07ee8efae2c2a01293d54c0b26ed96eca0ad6.

### SchoenChowModN2002

Schoen, Chad (2002). *Complex varieties for which the Chow group mod n is not finite*. https://doi.org/10.1090/S1056-3911-01-00291-0

**Inspected:** Original theorem locator0.2(i) inherited through Scavia2024 Theorem1.1 and its references. Author institutional metadata actually opened; original mathematical PDF access failed.

**Status/use:** VERIFIED_PRIMARY_METADATA; ORIGINAL_MATHEMATICAL_LOCATOR_UNINSPECTED; RESTATEMENT_INSPECTED; PRIORITY_CREDIT_WITH_EXPLICIT_ORIGINAL_ACCESS_LIMIT.

**Limits:** Original proof and theorem page were NOT personally inspected. AMS local request403 and primary web open internal error; the dated Duke author list has no PDF. Do not label this an original-source proof check or infer a PDF hash. The directly inspected mathematical source is Scavia Theorem1.1.

### ColliotTheleneSchreiederDivisibility2026

Colliot-Thélène, Jean-Louis and Schreieder, Stefan (2026). *Divisibility phenomena in motivic Bloch–Ogus theory*. https://arxiv.org/abs/2605.22494

**Inspected:** Introduction pp1–6, Lemma2.1 with proof pp6–7, AppendixA TheoremA.1 and complete proof pp30–31, CorollaryA.2 p32. Actual page31 image viewed. arXiv history opened.

**Status/use:** VERIFIED_NAMED_LOCATORS_AND_NEAREST_ARGUMENT; EXACT_RECENT_PRIORITY_FOR_TENSOR_EXTRACTION.

**Limits:** Downloaded by referee and independently read/rehashed here. Source date22May2026 differs from URL21May and arXivsubmission21May; all are recorded. The proof incorrectly says Griff² has finite index in CH²/algebraic equivalence; the quotient is instead the finitely generated free cycle-class image, nonzero for a theta-square class. Deleting the unused finite-index claim repairs the proof. Only named sections were inspected, not the complete40-page motivic paper. No result settling the Fermat torsion-divisibility question is claimed.

- ColliotThelene_Schreieder_divisibility_2026.pdf: 706260 bytes; SHA256 b5bee6f48365dbb903ec9acd12d78475bd9284062a51bbcde632fe0f150762c9.


## Final literal candidate acceptance and29-key coverage

Completed 2026-12-07T02:24:56+00:00 by /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed. Candidate3 SHA256 `8df2148c8b97e6225ea3b1c480d231a3311eef561e7fbef3a61032bffa7233a2` and candidate4 SHA256 `0d3d085e79dbfa3e2288bd9ab6ce1fbb91f473c804f3a5b8cff1f83d0c16f748` receive **PASS for citation, source-hypothesis, version and priority scope**. This acceptance is hash-specific and supplements, rather than overwrites, the historical5fe08 audit.

Every one of the29 cited keys has a defined bibliography entry and a97-row global-register mapping; there are no unused bibliography entries or undefined citation keys. The full row-by-row evidence, exact primary locators, source hashes and access limits are in `STRONGER_CITATION_KEY_COVERAGE.json` and its Markdown companion. Candidate4 differs from3 only by promoting the already proved explicit Fermat-cube alternative into MainC; the hypothesis “every E with transcendental j over Qbar” matches the primary inputs. Its proofs, citations and bibliography are unchanged.

The generic Totaro seed is taken over its explicit countable field; Schoen is applied before enlarging that field to contain E. MS18.1 supplies only fixed-order torsion finiteness. Schoen2000 Proposition3.1/Lemma3.2/Corollary3.4 and CTS2026 TheoremA.1 receive the required existing-construction and tensor credit, with the complex/countable-field distinction explicit. Prime7 in the Fermat alternative is correctly attributed to Schoen through the inspected primary restatements. The manuscript uses a finite-kernel tensor proof and does not import the stronger unqualified Scavia injection inference. The standard projection/normalization and embedded-resolution inputs have the required characteristic-zero hypotheses. No minimality or exhaustive novelty claim is introduced.

The17 additional findings now have explicit location, kind, wrong statement, corrected statement, evidence and scope fields in `STRONGER_FINDINGS_STRUCTURED.json`, with a readable companion. The old compact finding file is preserved. The audit-created Totaro-v1 nonsaturated-lattice mistake is explicitly separated from external-source errors and supplied-manuscript defects. The original source reports and all97 global-register rows were left byte-for-byte unchanged. The stronger citation-event sidecar now contains39 rows: its original37 preserved rows plus these two actual final checks.

Remaining limits are access and bounded-review limits, not unreported manuscript blockers: original Bloch–Srinivas Proposition1 and Schoen2002 mathematical pages remain uninspected; the needed former form is proved in the manuscript and the latter input is read in primary restatements. MS18.1 was read through primary web text without a local PDF or actual page image. Scavia defects are only established for arXivv2, and the recent CTS item is a preprint. Native Hexagon search remained unavailable. The deep imported theorems and full resolution algorithms are not claimed recursively re-proved. No further broad search was performed for this final acceptance.
