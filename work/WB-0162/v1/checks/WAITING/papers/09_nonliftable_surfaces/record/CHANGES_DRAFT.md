# Paper 09 — change log draft

## Public version note

This revision of the supplied nonliftable-surfaces manuscript states the prescribed-Albanese results together at the beginning, supplies individual proof ideas, updates source credit and exact hypotheses, and preserves every original formal mathematical result. It strengthens smooth realization from conical to arbitrary nonempty Zariski open sets, includes the ambient-dimension-three endpoint of the divisor construction, and adds a proved pair of explicit \(\mathbf F_{27}\) examples distinguishing two isogeny classes in one Newton stratum. The scientific programs and their precise limits are documented with new isolated replays. The mathematical article remains standalone.

The full review found no false original numbered statement. Corrections to a misleading section heading, citations, credit and public presentation are distinguished below from strengthenings and added proofs. External-source corrections are version-specific and are documented separately; they must not be reported as refutations of the original manuscript's main theorems.

**Prepared by:** /root/recover_archive, GPT-6 Astra Pro; inherited effort setting, exact value not exposed.  
**Date:** 7 December2026 UTC.  
**Baseline:** original TeX SHA-2564cfc1b22a153df0228826efc49a554b2823e823d043937802de7a124f16565e0,93,004 bytes.  
**Fully reviewed mathematical revision:** candidate01, SHA-256b1e61b0b4f414f4be63f3f1aa8e4828214bf83d5ecaaefa2563c420337097f6c,111,881 bytes.  
**Final literal revision:** candidate03, SHA-256c95c540d2a82df99bd76de201bc2518f86899255cae7bb89b501ac2f122f4713,113,767 bytes; accepted in REFEREE_FINAL_LITERAL_ACCEPTANCE.md. Actual comparison timestamp2026-12-07T04:00:35.027828+00:00; report hash/time in its acceptance manifest.  
**Final public artifacts/production:** {{FINAL_PDF_BUILD_VISUAL_MANIFEST}}.  
**Final canonical findings/event counts:** {{FINAL_COUNTS_MANIFEST}}.

These placeholders await actual final manifest values. They are not outstanding mathematical questions.

## 1. Mathematical scope and proof changes

The Kind column uses only the FORMAT vocabulary. A “mathematics” row can be a strengthening or new proof rather than an error finding; the reason column says which.

| Location | Kind | Original | Revised | Reason | Check |
|---|---|---|---|---|---|
| Original Theorem10 → candidate Theorem4 | mathematics | Realization in a nonempty **conical** Zariski open of the algebraic surface-class span. | Realization in **every nonempty affine Zariski open**, without conicality. | Strengthening; the original assertion was correct. A polynomial family meets the open and therefore avoids its closed complement for all but finitely many integer twists. | Protected density report, frozen03:27:08.601842, SHAe9a85816…; root full acceptance; nonauthor candidate01§4.1. |
| Context of original Lemmas5–6 → candidate Lemmas13–14 | mathematics | Ambient \(g\ge4\). | \(g\ge3\), with \(d=g-2\ge1\). | Hypothesis removal; the \(d=1\) elementary-symmetric map is addition and the lower-rank stratum has codimension4>3. It includes the familiar smooth ample-divisor case, not a new low-dimensional obstruction. | PROPOSED_SCIENTIFIC_ADDITIONS.md§A; CITATIONS_PROPOSED_ADDITIONS_CHECK.md§A; protected density proof and candidate01 literal check. |
| New candidate Proposition16 | mathematics | Two supplied individual-Frobenius computations, without a corresponding numbered explanatory proposition. | Prove two explicit \(\mathbf F_{27}\) isogeny classes with the same polygon \(0^2,(1/3)^3,(2/3)^3,1^2\), but50 versus46 invariant quartet coefficients and opposite obstruction outcomes. | New proved example clarifies “some isogeny class in a stratum.” No original theorem is refuted. | Proposal SHA c054f257…; pre-integration check SHA1cc8b0eb…; exact polynomial/character/Honda–Tate proof and final fresh executions. |
| New Proposition16, positive direction | mathematics | Computational positive example. | Threefold polynomial \((T^2-3T+27)^3\), elliptic polynomial \(T^2+8T+27\); four exceptional coefficients come from fourfold factors. | Supplies a complete mathematical proof of algebraicity and incidence, not a numerical-eigenvalue inference. | Centre/index3, cubic trace−8 and Broe fourfold input checked before integration. |
| New Proposition16, negative direction | mathematics | Computational negative example. | Elliptic polynomial \(T^2+10T+27\); two quadratic characters are independent modulo torsion, so46 balanced quartets admit a fixed \((2,2)\) splitting. | Exact proof of the negative obstruction conclusion; no assertion that the variety or its surfaces lift. | Conjugate-one-quadratic-factor argument, count9+36+1 and frozen expert review. |
| Original Proposition17 → candidate Proposition9, following discussion | mathematics | Specific transfer from the van Dobben de Bruyn curve-based seed. | Preserve that proposition and briefly identify the general Picard-preserving seed transfer proved in the protected record. | Additional consequence of the same proof; no nonsmooth/disconnected kernel scope is added. Full argument stays available in PROPOSITION17_STATEMENT_ONLY_REPROOF.md§9. | Protected freeze03:26:31.291778; ROOT_FROZEN_REPORT_ACCEPTANCE.md; later literal record checks the exact sentence. |
| Original smaller-factor section heading | mathematics | Describes the resulting fivefolds as ordinary. | “Smaller supersingular factors and elliptic complements.” | Corrects a false surrounding description: these constructions can have supersingular factors/central slopes. Formal statements remain correct. | ROOT_FINDINGS.json OWN09-HEADING; Newton and factor-dimension checks. |
| Original Theorem12 algorithm → candidate Theorem6 | mathematics | Valid generic-rank criterion. | Retain its full proof and implementation; record an independently derived rational-elimination algorithm as verification. | Independent supporting proof, not a repair of the original rank method. Exact dominance/generic-smoothness argument was checked. | NEWTON_STATEMENT_ONLY_REPROOF.md; REFEREE_CANDIDATE_01.md§3. No new algorithm authorship is attributed to the revision. |

## 2. Source credit, exact locators and scope

| Location | Kind | Original | Revised | Reason | Check |
|---|---|---|---|---|---|
| Domination proof, Milne AV citation | credit and citation | I, Theorem3.1 in the cited v2.00. | I, Theorem3.2 and Lemma3.3 for everywhere-extension. | The original locator only removes codimension-one indeterminacy. Mathematical theorem use is valid. | Root actual pp16–18; ROOT_SOURCE_CORRECTION_CHECKS.md; final exact diff acceptance. |
| General Tate theorem/version | credit and citation |29 November2026/§3.3 proof reference. |5 December2026, Theorem3.1, §§3.4–3.5. | Current author version moved the deduction; §3.3 is applications. | Primary HTS SHA48ec2935…; protected Newton and citation-worker readings. |
| CM-Hodge input in introduction/body/bibliography | credit and citation | Omits the preceding OpenAI theorem. | Credit OpenAI Theorem1.1 and subsequent van Hoften–Sempliner TheoremI, with Milne1999 Theorem7.1 for the Tate implication. | Repair priority and exact dependency chain; no anonymous relabelling of author contributions. | Current primary papers, source reports and root verification. |
| van Hoften–Sempliner version | credit and citation | Version/date precision insufficient. |v2 dated18 October2026 in explicit version history; preserve conflicting15 October banner only in audit metadata. | Avoid reproducing the earlier audit note's corrected date assignment. | SOURCE_IMAGE_AND_SCOPE_ADDENDUM.md. |
| Finite-dimensional fivefold arithmetic | credit and citation | Source use can be mistaken for dependence on full all-dimensional Tate. | Explicitly retain Broe's fourfold theorem for exceptional coefficients. | Stronger dependency analysis, not a new theorem or claim to reprove imported Hodge inputs. | Candidate01§4.2; actual Broe Theorem1.1 and §7. |
| General polygon/divisor variants | credit and citation | General and divisor-only inputs juxtaposed. | State the full-span current Tate dependence separately from the exact divisor-span variant. | Readers can identify which theorem chain each answer uses. | Protected Newton proof and exact rank-test review. |
| Stabilizer section | credit and citation | Generic zero infinitesimal stabilizer without classical credit. | Credit Antonyan's Cartan-centralizer classification through Oeding; identify the retained calculation as an explicit integral witness. | Priority repair; no generic-classification novelty claim. | Primary translation §§3.1–3.2; full exterior-action check. |
| Common-isotropic ingredients | credit and citation | Classical ingredient lacks the later identified exact comparison. | Add Goldstein–Guralnick Corollary2.13 and Lemma5.1 credit. | Exact prior ingredient credit; simultaneous split-degeneration arguments remain. | Root's actual primary readings recorded in ROOT_SOURCE_CORRECTION_CHECKS.md; final literal diff. The present compiler does not claim an unsupported personal reading. |
| Saturation/upper-radical terminology | credit and citation | Does not locate the existing upper-radical language. | Cite Cardinali–Giuzzi–Pasini, §§1.2/2.3, equation(3), Note7. | Prior terminology/context credit; source does not supply the full codimension-three and real-conjugate conclusion proved here. | Root actual primary reading; final literal diff. |
| K-theoretic source locator | credit and citation | SGA6 location not maximally precise. | Normalize to the actual numbered formulas(7.13.5)/(7.13.10). | Exact primary locator refinement; no proof change. | Candidate02 manifest/diff and final targeted acceptance. |
| Smoothing mechanism | credit and citation | Kleiman cited within the construction. | Preserve explicit preparation/smoothing credit and all-characteristic signed-cycle scope. | The mechanism is prior; new realization scope is proved rather than credited as an entirely new smoothing method. | Kleiman §§3–5, Theorem5.2/5.8 and intervening proofs. External sign slip separately recorded. |
| van Dobben de Bruyn seed and name | credit and citation | Seed already used; supplied deposit note says “Raymond.” | Use **Remy van Dobben de Bruyn**; specify Construction6.1/Theorem6.3 and all-domination scope. | Correct author name and distinguish published seed from the new abelian-extension transfer. | Primary title/metadata, complete seed proof and protected Proposition17 report. |
| Torsor comparison | credit and citation | General composition literature may obscure the actual hypothesis used. | State that the construction uses one torsor under a smooth connected abelian variety; record withdrawal/replacement and precise comparison-source hypotheses. | Avoid importing a withdrawn or overbroad composition result. | Source reports; protected transfer proof. |
| Unused SGA4 bibliography item | presentation | Present in bibliography but not cited. | Remove unused entry if confirmed by final cited-key manifest. | Bibliographic cleanup; the source locator itself was real and relevant, not a fabricated-reference finding. | Source actual XIV, Corollary3.3; final key coverage. |
| Citation and source-error record | credit and citation | Historical supplied notes are not current source-proof evidence. | Add exact primary locators, versions, read/image boundaries, independent repair checks and final key coverage. | Completes the requested source audit without claiming all subsidiary theorems were independently reproved. | Named source reports, provenance JSON and root separate checks. |

## 3. Mathematical phrasing and public presentation

| Location | Kind | Original | Revised | Reason | Check |
|---|---|---|---|---|---|
| Title | presentation | Subject-list style. | Supersingular abelian varieties of dimension at least four are Albanese varieties of nonliftable surfaces. | Main finding becomes immediately visible with exact dimension scope. | Whole-paper referee; final title manifest. |
| Abstract | presentation | Overlong/old provenance and less explicit finding order. |150–200 words, main result first, source credit and exact strengthening/arithmetic limits. | Requested article format and reader orientation. | Final literal and word-count manifest; not an invented number in this draft. |
| Opening after definitions | presentation | Only the first main theorem stated in full. | All seven main theorems and two headline propositions stated in full early. | Readers can inspect exact conclusions/hypotheses before long proofs. | Original→candidate mapping in REVIEW_DRAFT.md and candidate manifest. |
| Numbering | presentation | Original1–17 in proof-development order. | Candidate1–18 with headline results first and new F27 Proposition16. | Coherent reading order; cross-reference changes are mechanical. | Full source read and final LaTeX reference gate. |
| Main results moved to opening | presentation | Original1,7,9,10,11,12,14,16,17 dispersed. | Candidate1,2,3,4,5,6,7,8,9 respectively. | Relocation, not a cut; every full proof remains in the body. | CANDIDATE_01_MANIFEST.json and exact label inventory. |
| Supporting result locations | presentation | Original2,3,4,5,6,8,13,15. | Candidate10,11,12,13,14,15,17,18 respectively. | Maintains proof dependencies after the headline relocation. | Same inventory; all numbered statements reviewed. |
| Supersingular “multiplicity” | presentation | “Multiplicity two or three” can be read as Newton height. | Factor dimension2 or3, hence slope-\(1/2\) height multiplicity4 or6. | Terminology clarification; no changed examples. | Original7/8 and protected geometry check. |
| Divisor products | presentation | “Products of divisors” potentially read as individual products only. | Their rational/scalar-extended linear span. | Matches the coefficient-space test actually proved. | Theorem6 and finite test definitions. |
| Newton versus isogeny quantifiers | presentation | Existing correct quantifiers may be missed. | Emphasize existence in some isogeny class versus every class in a negative stratum; include explicit F27 contrast. | Prevents a stronger false reading, without claiming the original quantified theorem was false. | Proposition16 proof and individual-polynomial output. |
| Picard wording | presentation | Full scheme conclusion can be mistaken for reduced Picard variety only. | Retain “isomorphism of group schemes” and explain geometric plus tangent kernels. | Essential characteristic-\(p\) scope. | Uniform Koszul proof and protected density/transfer checks. |
| Proper and inseparable domination | presentation | Technical scope embedded in long proof. | Keep smooth proper, possibly nonprojective sources, arbitrary rational/inseparable maps and all algebraically closed extensions explicit. | Prevent narrowing of a valid stronger original result. | Domination lemma/referee§4.3. |
| Linear sharpness | presentation | “Sharp” may be misread as geometric attainability. | State explicitly that saturation is a linear \((2,2)\)-extension, not a constructed geometric liftable dominator. | Preserves exact proved scope. | Protected Proposition16 proof. |
| Low-dimensional boundary | presentation | Boundary discussion distributed. | State no four-form obstruction in dimensions≤3; \(g=3\) realization remains valid. | Distinguishes realization from existence of the specific obstruction. | Alternating-form checks and g3 pre-integration report. |
| Title footnote/author field | presentation | Required audit authorship/provenance incomplete. | Exact model, inherited effort undisclosed, no human verification, requested licence/provenance; empty human-author attribution where required. | Transparent provenance; no invented model setting. | Literal audit and final source manifest. |
| Internal history | presentation | Earlier-construction, run and workspace labels in public prose. | Remove from article and public deposit description; retain exact artifacts in records. | Standalone mathematical paper register. | Root original findings and final literal diff. |
| Closing paragraph | presentation | Historical work narrative and less explicit remaining scope. | State what is proved, imported and computationally reproduced, and the general all-domination question left open. | Avoids falsely extending either linear sharpness or the separate curve-based family. | Whole-paper review; final literal scope check. |
| Public links/licence | presentation | Missing or obsolete requested public provenance fields. | Exact required public URLs and CC0/provenance statements. | Requested delivery format; final values checked literally. | Final source and deposit manifest. |

### Individual proof-idea insertions

Each row is a separate editorial addition; none replaces the original full proof.

| Location | Kind | Old | New | Reason/check |
|---|---|---|---|---|
| Original1 / candidate1 proof | presentation | No individual outline. | Guide to supersingular span, arbitrary complement, realization and Hodge obstruction. | Full original proof retained; candidate01 whole read. |
| Original2 / candidate10 proof | presentation | No individual outline. | Independent linear equations versus Grassmannian dimension. | Direct count and full proof retained. |
| Original3 / candidate11 proof | presentation | No individual outline. | Separate \(b=0,1,\ge2\) mechanisms. | Highlights essential elliptic mixed term. |
| Original4 / candidate12 proof | presentation | No individual outline. | Alteration, constructible cup-product datum and pure Hodge contradiction. | Makes proper/nonprojective scope understandable. |
| Original5 / candidate13 proof | presentation | No individual outline. | Roots-of-unity blocks and dense ample grid. | Full dominant-map argument retained. |
| Original6 / candidate14 proof | presentation | No individual outline. | Rank-drop geometry followed by Picard-scheme control. | First jets and tangent kernels still proved. |
| Original7 / candidate2 proof | presentation | No individual outline. | Torus blocks and fixed-plane codimension checks. | Both factor lists retained. |
| Original8 / candidate15 proof | presentation | No individual outline. | Connected torus upper bound and common-isotropic planes. | Classical ingredient credited. |
| Original9 / candidate3 proof | presentation | No individual outline. | Finite polygons and mixed-third simultaneous normal form. | Negative closure/spreading step retained. |
| Original10 / candidate4 proof | presentation | No individual outline. | Bundle preparation, polynomial open-set argument and uniform Koszul proof. | Stronger nonconical step fully checked. |
| Original11 / candidate5 proof | presentation | No individual outline. | Thirteen polygons, equality-case symmetry and fourfold arithmetic. | No expected-dimension-only inference. |
| Original12 / candidate6 proof | presentation | No individual outline. | Attaining Honda–Tate product and exact rank-incidence criterion. | Original generic-rank argument preserved. |
| Original13 / candidate17 proof | presentation | No individual outline. | Explicit eight-block certificate and trace involution. | Generic classification not claimed new. |
| Original14 / candidate7 proof | presentation | No individual outline. | Higher incidence bound, determinantal realization and exceptional endpoints. | Full ample-cone control retained. |
| Original15 / candidate18 proof | presentation | No individual outline. | Top-Chern nonvanishing versus strict dimension range. | Both exact computational derivations retained. |
| Original16 / candidate8 proof | presentation | No individual outline. | Surjective derivative, properness, disjoint/conjugate pairs. | Real clause not reduced to a dimension count. |
| Original17 / candidate9 proof | presentation | No individual outline. | Single abelian-kernel torsor, natural transgression and high ample cuts. | Published seed explicitly imported. |
| New candidate16 proof | presentation | No original formal proof. | Guide to two characters,50/46 coefficient spaces and isogeny-class distinction. | Pre-integration mathematical check and literal referee acceptance. |

## 4. Scientific program and audit-record changes

| Location | Kind | Original | Revised | Reason | Check |
|---|---|---|---|---|---|
| Nine scientific programs | presentation | Supplied executables with historical run references. | Preserve scientific algorithms, normalize delivered file/header references and document precise inputs. | Reproducible packaging, not an algorithmic rewrite. | Definition-by-definition nonauthor code inspection and original/delivered comparison. |
| check_four_forms.py | presentation | Documentation names the wrong command and an unused optional missing certificate branch. | Correct executable command; remove the unused unavailable branch while retaining the actual integral witness checks. | Resolves a concrete interface defect without inventing missing supplied files. | MISSING_HISTORICAL_INPUT.md; whole-archive file inventory; replay. |
| Missing supersingular certificate inputs | presentation | Old notes advertise supersingular_class_certificate.py/.json, absent from archive. | Explicit absence record; no supplied-run claim for them. | Honest evidence boundary. | Fresh archive-wide inventory and retained historical-note distinction. |
| Main replay driver | presentation | Archived results alone. | Deliver exact program/input manifest and new generated results, plus driver-level fresh-directory run. | Actual current reproducibility. |23 cases, all exit0/empty stderr; manifest SHA d0c0db7e…. |
| Newton table | presentation | Supplied finite table/output. | Reproduce all14 full/divisor runs \(g=4,\ldots,10\), with profile-decision reasons. | Clarifies what was actually executed and what counts mean. |8/13/20/31/47/70/103 polygons; full1/7/11/17/26/40/63; divisor1/5/8/13/20/31/47. |
| Generic-rank branch claims | presentation | Algorithm has modular and exact-symbolic branches. | Explicitly state that the delivered table did not invoke the second seed or symbolic fallback. | No false runtime-coverage claim; inspected exact logic remains distinguished from executed paths. | Per-profile output reasons and source inspection. |
| Individual Frobenius interface | presentation | Accepts polynomial inputs with elementary validations. | Explicit precondition: input is a valid Frobenius polynomial; interface is not a complete Honda–Tate validity checker. | Prevents overclaim of validation scope. | frobenius_incidence.py definitions and two exact F27 cases. |
| New adverse checks | mathematics | No delivered current collection of definition-based controls. | Retain actual false controls for source sign/group/index errors, stabilizer degeneracy, incidence thresholds and saturation endpoint. | Targeted verification of concrete risks, not broad mirror tests. Finite outcomes do not prove universal geometry. | adverse_checks.py and fresh input-only run; all outputs preserved. |
| Independent Newton program | mathematics | No statement-only alternative computation record. | Own exact enumeration/subset checker, independent of original programs, with checker and driver isolated replays. | Independent finite verification consistent with rational elimination proof. | Protected output SHA4d718e09…; final nested science output identical. |
| Protected report evidence | presentation | Historical notes do not establish this session's independent checks. | Preserve five freezes, exact packet boundaries, incidental-exposure disclosure and fresh second density proof. | Accurate independence claim; no human/different-model/formal-kernel verification invented. | Individual freeze JSON and ROOT_FROZEN_REPORT_ACCEPTANCE.md. |
| Expert and computation reviews | presentation | No current final-source-bound nonauthor review. | Freeze complete candidate01 review plus64 actual review/replay event rows; later revisions receive separate literal addenda. | Preserves chronology and exact-source binding. | REFEREE_CANDIDATE_01_FREEZE.json. |
| Source audit records | credit and citation | Citation presence/older notes alone. | Complete bounded source corrections, repaired proofs, primary version/hash/read locators, known-prior-error credit and rejected leads. | Required source verification with explicit limits. | Five source reports, Oort correction and root independent source-check report. |
| Administrative manifests | presentation | Incomplete current counts/build/page records. | Final consolidated REVIEW/CHANGES/DEPOSIT/events/findings and production manifests after actual gates. | Completion bookkeeping, not a scientific result. | Root-owned final counts/build/visual/hash records; placeholders in this draft. |

## 5. External-source corrections preserved outside the article

These rows describe additions to audit records. They are not changes to theorems attributed to the manuscript and are not an assertion that the inspected preprint and an uninspected journal version have identical errors. Each complete repair, adverse example and exact locator is given in REVIEW_DRAFT.md§6 and the source report named below.

| Source passage | Kind | Recorded correction/change | Reason and checking |
|---|---|---|---|
| Kleiman1969 Lemma5.4 | mathematics | Correct leading Chern sign \((-1)^{p-1}\); retain smoothing conclusion. | Source-image check, Cartier-divisor control and Newton identities. SOURCES_AND_PRIOR_ART.md. |
| Agugliaro Proposition3.2 | mathematics | Add \((g-1,1)\) cycle condition and full weak-approximation/infinitude repair. | Dihedral adverse subgroup; general two-transitivity proof. SOURCE_CHECKS_AFTER_0253.md. |
| Agugliaro Proposition5.12/Remark5.13 | mathematics | Restore missing \(g/2+1\) Hodge/valuation index. | Exact counts and actual image; intended theorem unchanged. |
| Oort2007 §15.9 | mathematics | gcd→lcm for local invariant denominators. | Actual quartic-centre Weil25-number/index2 counterexample; source's own correct§17.4(4). OORT_SOURCE_INDEX_CORRECTION.md. |
| Milne LEC20.5/21.10 | mathematics | Require coefficient order prime to residue characteristic. | Explicit supersingular elliptic Witt-lift counterexample; paper already has \(\ell\ne p\). |
| Liu Proposition4.13 proof | mathematics | Residual multiplicities0 and1, not1 and1. | Actual case hypotheses and image; compact application unaffected. SOURCE_IMAGE_AND_SCOPE_ADDENDUM.md. |
| Liu Theorem4.18 proof | presentation | Correct two contravariant Hom target subscripts. | Domain/codomain check and preceding formula. |
| Rössler–Schröer Proposition5.2 proof | mathematics | Replace false equality by valid inequality and check \(n=2\). | Actual revision/page and complete vanishing argument. |
| Rössler–Schröer Theorem5.1 proof | mathematics | Anticanonical, not canonical, is nef. | Matches actual invoked theorem. |
| van Dobben de Bruyn Lemma4.3 | mathematics | Ample degree-one bundle; sufficiently high powers are very ample. | Actual arXivv2 image and standard ample-power step. |
| Same Example5.5 | mathematics | Use prime-to-characteristic exponent for distinct factors. | Characteristic2 false control and exponent3 repair. |
| Same Theorem6.3 end | mathematics | \([X]=n[L]\). | Linear-system definition; rational generation unchanged. |
| Same Lemma5.2 | presentation | Other-factor index \(j\), not repeated \(i\). | Actual fibre and Betti-number countercheck. SOURCE_FINAL_LOCAL_CORRECTIONS.md. |
| Same Theorem4.1, Rosati | mathematics | Replace false polarization independence by split symplectic conjugacy over \(\overline{\mathbf Q}\) and rational-open density. | Explicit diagonal-polarization counterexample; full replacement proof. |
| Same Theorem4.1, matrix | mathematics | \(bab=+e_{n1}\); use unsigned cyclic shift \(x+bab\). | Direct matrix multiplication; all matrix units generated. |
| Same Lemma3.12 | presentation | Picard domains are product \(X_K,X_0\). | Type-correct mixed components and literal proof. |
| Achinger–Zdanowicz Proposition3.5 | mathematics | Require nondegenerate projective frame; prove strongest general-ring version. | Constant-map counterexample; unit-minor line-intersection induction. SOURCE_LOCAL_PROOF_REPAIRS.md and final addendum. |
| Same Proposition3.4 | mathematics | Use span of two lifted lines, not three collinear points. | Rank-three direct summand/unit-minor proof. |
| Same Proposition2.2 | mathematics | Restrict blanket Frobenius nonliftability to supported BTLM cases. | \(\mathbf P^1\times\mathbf P^1\) coordinate-power lift; actual BTLM images. |
| BMM Theorem10.1/Lemma11.3 | mathematics | Correct unshifted pole/holomorphy normalization to \((a+1)/2\) in sufficient nonboundary range. | Full residue/theta-formula reconciliation; needed \(U(2,1)\) instance checked. |
| BMM Proposition13.4 | mathematics | Source dimension \(m-2s_0+1\) and correct inequality. | Local lower bound gives equality. |
| BMM Proposition13.2 | mathematics | Bound \(a>m/3\), weighted dimensions and missing two-string justification. | Independent root proof of parity contradiction. |
| BMM Proposition13.3 | mathematics | \(3a>m+|p|\), not \(1+|p|\). | Largest-block shifted-pole argument. |
| Hazama7.11–7.12/7.13 | mathematics | Parity restrictions and direct rational Fourier repair. | Earlier van Hoften–Sempliner notice credited; explicit \(n=4\) counterexample. |
| Florence–Izquierdo–Lucchini Arteche4.2 | mathematics | Filtration, not split \(p\)-torsion; full induction/descent repair. | Supersingular \(E[p]\) tangent-dimension counterexample and complete source-scope proof. |
| Same2.6 proof | mathematics | Infinite Out possible; residual finiteness suffices in connected-reductive step. | \(\mathrm{GL}_2(\mathbf Z)\) control; precise no-infinitely-divisible-element argument. |
| Milne AV12.1 proof | presentation | Cup map target \(H^r\), not \(H^1\). | Degree/rank/rational/mod-\(\ell\) check. |
| Milne LEC21.3 proof | mathematics | Graph projects to \(Y\) and may be a union of components. | Disconnected trivial-cover control and full-faithfulness repair. |
| Hexagon version metadata | credit and citation | Correct prior audit-note v2 date to explicit18 October history. | Distinguish banner discrepancy from manuscript defect. |
| Demazure/Knop, Hazama prior notices, Milne erratum | credit and citation | Credit existing corrections; do not claim new discovery. | Exact prior primary source/errata checks in final source reports. |
| Withdrawn Antei–Biswas–Emsalem source | credit and citation | Record withdrawal and replacement; no imported theorem from withdrawn version. | Primary version history and actual torsor construction scope. |

The final source register may append separately checked adjacent findings after this draft. Root/source-worker manifest fields, not the number of rows above, determine the final canonical counts. No record should silently expand a connected-group repair to an unproved disconnected scope or label an ambiguous formula disproved when its representation-theoretic interpretation was not excluded.

## 6. Final integration and production closure

Candidate01's complete mathematical acceptance remains frozen at its exact hash. Candidate02/03 and any further literal revisions must be accepted in a separate hash-bound addendum. That addendum should list each actual diff and distinguish a locator/credit/wording change from a mathematical change. This draft must then receive the final source and report identifiers without retroactively editing the historical acceptance.

The completed public package needs the exact TeX/PDF hashes, actual three-pass build and actual page inspection. This draft makes no claim that an unseen PDF was built or viewed. Final event/findings counts are populated only after merging the actual sidecars while preserving original records and avoiding double counting. No further broad mathematical expansion or optional computation is proposed.


## 7. Exact candidate02→03 wording changes, now accepted

| Location | Kind | Old | New | Reason/check |
|---|---|---|---|---|
| Proposition9 conclusion | presentation | Smooth projective surface. | Smooth projective connected surface. | Connectedness is already proved by the cohomology and ample cuts; explicit statement refinement. |
| Theorem1 proof | presentation | q(S)=g=a+b. | b1(S)/2=g=a+b. | Removes possible characteristic-p ambiguity with coherent irregularity; same numerical conclusion. |
| Fourfold theorem proof idea | presentation | Specialization on a constant-Newton open. | Specialization in the nonsupersingular locus. | Matches the literal proof; stronger constant-Newton restriction is unnecessary here. |
| Higher-dimensional realization proof | presentation | Choose N>c. | Choose N sufficiently large, with N>c. | States the dominant realization map’s actual prerequisite; no changed dimension bound. |
| Closing scope | presentation | Exclusion of all liftable dominators remains open. | The present construction does not exclude all liftable dominators. | Restricts the claim to the proved method instead of asserting a global literature-status conclusion. |

These five edits, all candidate02 citation/credit/bibliography edits and the exact source hashes are accepted in REFEREE_FINAL_LITERAL_ACCEPTANCE.md. They do not alter any frozen proof report, scientific output or original-formal-statement verdict.
