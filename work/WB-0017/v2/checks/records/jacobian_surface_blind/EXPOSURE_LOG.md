# Exposure and independence log

Date: 30 November 2026. Checker: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode. Numerical effort, temperature, and seed are not exposed.

## Local input boundary

The sole pre-freeze local mathematical input was:

`/workspace/scratch/965af167b71f/VOL_III_A_MOTIVES_output/records/jacobian_handoff/STATEMENT_ONLY_ADDITION.md`

It was read in full by a direct `cat` call. Its digest is recorded in `FREEZE.json`. The packet contained statements S and P, their conventions and hypotheses, and permission to use the classical factorization-of-2 bound. It contained no supplied proof.

No project manuscript, local source proof, project public note, prior check, sibling-agent report, or other existing local file was read. All generated records and the calculation script were authored by this checker under its assigned output directory. No external source file was downloaded to the output directory; web retrievals remained in tool responses. No external PDF, book, or extracted source text is included among the deliverables.

Task instructions and root's subsequent task-management message were visible. The latter requested a timely surface freeze and a separate record of the c3/higher-dimensional argument; it supplied no mathematics. Interim messages from this checker to root reported the developing argument. No proof comparison occurred before this freeze.

## Chronological external retrieval events

The following is a retrieval-event log. All snippets in each returned search response were visible to the checker, including incidental unrelated snippets. Only the mathematical sources explicitly marked as used below support the proof. Search-result reference prefixes identify the precise tool-response batches; the queries and URLs identify the external exposure independently of those session identifiers.

### E1: Initial literature search (system2)

Queries:

- `abelian surface integral Kunneth projector Jacobian direct summand integral Fourier transform`
- `abelian variety integral Hodge conjecture one cycles direct summand Jacobians Fourier Mukai integrality`

Returned batch prefix: `turn744332173`.

Substantive visible primary results included Beckmann–de Gaay Fortman (arXiv:2202.05230 and author/publisher PDFs), Voisin (arXiv:2212.03046 and author PDFs), `On direct summands of products of Jacobians over arbitrary fields` (arXiv:2507.09821), `Integral aspects of Fourier duality for abelian varieties`, and several unrelated primary papers. The search also displayed snippets from secondary indexes, MathOverflow, Wikipedia, research profiles, and video descriptions. None of those secondary items was opened or used as a proof premise. No result for the forbidden project public2611.01067 proof was opened or read.

Sources selected for direct opening:

- https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/abvaretcycles.pdf
- https://www.cambridge.org/core/journals/compositio-mathematica/article/integral-fourier-transforms-and-the-integral-hodge-conjecture-for-onecycles-on-abelian-varieties/AC12934E24BDAA5B2CD04372A3090416

### E2: Direct primary-source openings

Opened the two URLs just listed. Returned references: `turn336052299view0` (Voisin, 19-page author PDF), `turn336052299view1` (Beckmann–de Gaay Fortman publisher HTML). Visible opening extracts included Voisin's definition of splitness, main results, and introductory context. The publisher HTML first returned navigation and metadata. Clock tool at this stage returned `2026-11-30 09:16:21 UTC`.

### E3: Targeted finds in these sources

Finds:

- Voisin, `Proposition 2.8`: `turn288331852view0`.
- Voisin, `Fourier`: `turn288331852view1`.
- Beckmann–de Gaay Fortman, `Proposition 3.11`: `turn288331852view2`.
- Voisin, `surface`: `turn288331852view3`.

The visible Voisin extracts included Proposition 2.8 and Lemma 2.9 with their proofs, and incidental neighboring material involving universal zero-cycles and the Fano surface. The Beckmann–de Gaay Fortman extract included Propositions 3.11 and 3.12 and related proof text. This is explicit external proof exposure for the **classical reverse implication and background equivalences**, not exposure to any project proof. The latter equivalences are not used in the reconstructed forward argument.

### E4: Classical K-theory source search (system1)

Queries:

- `Mukai Duality between D(X) D(Xhat) application Picard sheaves 1981 Chern character Fourier transform pdf`
- `Fulton Intersection theory ch structure sheaf leading term codimension 18.3 1 cycle Chern character`

Returned batch prefix: `turn709012445`.

Visible results included Mukai's 1981 publisher article/PDF (`search0`, `search5`), a Stacks bibliography (`search1`), Fulton's authored textbook as textual mirrors (`search2`, `search4`), university notes (`search3`), and two Fourier–Mukai articles (`search6`, `search7`). Only the Mukai article and the search-returned textbook statements were relied on. The Fulton excerpts exposed Theorem 18.3(5), Corollary 18.3.1(c), and Example 3.2.3. They provided direct statement checks; no full book was opened.

Exact consulted textbook excerpt locations:

- https://djvu.online/file/87GFN2nbfbdF7
- https://djvu.online/file/Pl4avuZzLcI6I

### E5: Mukai publisher PDF opening

Opened `turn709012445search5`, yielding `turn344751348view0`:

https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BDBEBAC584BE15236C2D62C383A34245/S002776300001922Xa.pdf/duality-between-dx-and-with-its-application-to-picard-sheaves.pdf

Visible content included the introduction, Section 1 definitions and Proposition 1.4, Section 2 Proposition 2.1/Theorem 2.2, and some neighboring material on Picard sheaves. The exact dependency is the existence of integral derived pull/tensor/push and coherent bounded output, not Mukai's equivalence theorem.

### E6: Search triggered by the possible general-dimension consequence (system2)

Queries:

- `"split" "abelian varieties" "Chern" "Jacobian"`
- `"Künneth" "direct summand" "Fourier" abelian`
- `"split abelian" "Fourier"`

Returned batch prefix: `turn714237640`.

This produced Voisin indexes, unrelated abelian-variety/motive papers, lecture notes, generic references, and unrelated machine-generated research-site snippets. No result in this batch was opened or used as a proof premise. This search did not establish either novelty or absence from the literature.

### E7: Follow-up general-converse search (system1)

Queries:

- `"split" "abelian variety" "Fourier-Mukai"`
- `"split" "Künneth projector" "Chern"`

Returned batch prefix: `turn918995821`. Clock tool just before this retrieval returned `2026-11-30 09:21:27 UTC`.

Visible primary results included the published Voisin PDF (`search2`), a revised Voisin author PDF (`search5`), Brion (`search3`), Lombardi–Popa–Schnell (`search4`), and unrelated work. The revised Voisin snippet incidentally stated algebraicity of `2 delta_i` on surfaces, a distinct assertion from the packet's granted Jacobian-factorization bound. That snippet was not used. The published PDF was selected to check the precise historical statement.

### E8: Published Voisin PDF opening

Opened:

https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/PAMQ-20-5-a14-VOISIN.pdf

Returned reference: `turn168769745view0`, a 28-page published PDF. The opening response included metadata, introduction through the explicit open-question discussion on printed p. 2473, and material through the initial curve-class argument. This confirmed the journal details and the historical scope. It did not supply the partial Fourier–K-theory/Chern-class argument reconstructed here.

### E9: Published classical reverse-implication locators

Finds in `turn168769745view0`:

- `Proposition 2.8.` -> `turn461079074view0`.
- `Lemma 2.9.` -> `turn461079074view1`.

The returned text includes printed pp. 2479–2480 with both proofs and neighboring context. The exact source locators in the reconstruction were updated accordingly. The returned material again incidentally included the `2 delta_i` assertion. Clock tool returned `2026-11-30 09:27:33 UTC`.

No additional external mathematics was fetched after E9 and before freezing.

## Dependency summary

- Used classical facts: integral algebraic K-theory operations, finite locally free resolutions on a smooth projective variety, structure-sheaf leading term, Grothendieck–Riemann–Roch, Chern-character identities, integral Lefschetz (1,1), and basic Jacobian/abelian-variety duality.
- External classical reverse direction: explicitly exposed to Voisin Proposition 2.8(ii)/Lemma 2.9; a convention-specific version is reconstructed in the proof.
- Independently derived forward mechanism: partial transform bidegree calculation, integral `c_3` extraction of Q, and the resulting actual Jacobian summand.
- Independently derived restrictive calculation: lattice divisibility by 4, the exact `P c_2` coefficient, and the parity criterion.
- Granted factor-2 bound: seen in the packet but not needed in the final proof; the restrictive scope obtains 2 from its own divisor-product example.
- Search material not used: all secondary snippets and unrelated sources described above.

## Freeze protocol

The authored proof, audit, extension note, exposure log, script, and exact result file are listed by SHA256 in `MANIFEST.sha256`. `FREEZE.json` records the UTC timestamp, the input-packet SHA256, and the SHA256 of that manifest. All delivered records are made read-only at freeze. Any subsequent correction must be a separately named addendum rather than an edit of the frozen files. Root is notified only after the manifest and freeze receipt exist.
