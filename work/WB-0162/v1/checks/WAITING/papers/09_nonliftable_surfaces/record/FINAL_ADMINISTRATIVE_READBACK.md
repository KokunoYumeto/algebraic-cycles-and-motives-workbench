# Paper09 — final administrative readback

**Checker:** /root/recover_archive, GPT-6 Astra Pro.  
**Effort:** inherited setting; its exact value is not exposed by the runtime.  
**Actual check date:** 7 December2026 UTC. This readback followed the final literal acceptance completed at04:02:21.065113UTC. Individual readback calls were not clock-stamped; no more precise check timestamp is invented. The accompanying write manifest records the later persistence time.  
**Role:** read-only administrative comparison. No source, code, deposit, build or visual record was edited. This report persists the already completed checks; no new tests were run to create it.

## Verdict

The deposit sheet, build instructions, accepted TeX, delivered PDF and copied independent-checker files agree, with **one stale administrative field** at the time of inspection:

    posting_ready/BUILD_CHECK.json
    page_view_status = "pending actual individual inspection"

The actual final visual report certifies that all28 pages were viewed, inspection completed2026-12-07T04:00:45Z and report frozen2026-12-07T04:02:21.786033+00:00. Its file hash matches its freeze, and its source/PDF hashes match the delivered artifacts. The pending status therefore needs updating from that existing evidence. Root has undertaken that correction; this report does not pretend to have subsequently inspected the changed field.

No manuscript, mathematical or scientific-code issue was found in this readback. The finding is a stale production-status field, not a missing visual inspection.

## Exact artifact identities at inspection

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| DEPOSIT.md |4902|23fe5cac4d238a692076005bd6c45217b69f96002279ad54a86b8621a0fff669|
| posting_ready/BUILD.md |1972|049c124e9fd8698063530bcd7f533fdae463500e26376901613fec0030e84749|
| posting_ready/BUILD_CHECK.json, before the announced status correction |1713|90a52ed12da30efbfa7d8acd1eca9ac0c241c07f3832279a41fbdae5d6102152|
| posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_09.tex |113767|c95c540d2a82df99bd76de201bc2518f86899255cae7bb89b501ac2f122f4713|
| posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_09.pdf |532837|2aec3eeefe0157bc07fe4819d7c5e1105f104d336788df11a6307574970514d2|
| VISUAL_CHECK.md |12461|a33bfb5c9e3d53bddb47ea70b08b045906cbaedf648134e514f0f7cf4def6dd1|

The posting TeX is byte-identical to the accepted candidate03. REFEREE_FINAL_LITERAL_ACCEPTANCE.md, SHA-2566281c4921b655f93871624e345927ffa4ead8e1bf4745fc811d29318ef5e8223, supplies this reviewer's final source acceptance. The other full referee's final source addendum and the actual visual freeze were also read. These separate evidence layers support the deposit's description of two complete nonauthor manuscript readings, later literal checks and actual final rendered-page inspection.

## Deposit readback

1. **Title:** exact equality after replacing the TeX's forced line break by whitespace:
   “Supersingular abelian varieties of dimension at least four are Albanese varieties of nonliftable surfaces.”

2. **Abstract:** the deposit and TeX abstracts are equal after whitespace normalization. Both contain **182 whitespace-delimited words**. The formula parameters, Betti bound, fourfold/fivefold quantifiers, general Tate dependence, nonconical density conclusion and model-provenance sentence agree.

3. **Provenance:** the original GPT-6 Astra work, GPT-6 Astra Pro revision, undisclosed inherited effort, same-model checking, no human verification and CC0 wording are consistent with the final source and frozen records. No different-model or formal-proof verification is claimed. The protected reports' detailed incidental-exposure qualifications remain in their frozen evidence; the deposit does not claim that every search result was entirely unexposed.

4. **Public URLs:** both strings are unchanged across original TeX, final TeX and deposit:
   - https://github.com/KokunoYumeto/algebraic-cycles-and-motives-workbench
   - https://github.com/KokunoYumeto/mathematics-workbenches

5. **Classification:** math.AG with math.NT cross-list is plausible. The listed MSC subjects concern positive characteristic, abelian varieties, surfaces, étale cohomology, cycles and deformation methods and are relevant to the article. This is classification plausibility, not a new mathematical theorem or a proposed change to the article.

6. **Names and credit:** no author-name discrepancy was identified. Remy is the verified correction to the original notes. Pol van Hoften/Jack Sempliner, Goldstein/Guralnick and Cardinali/Giuzzi/Pasini agree with primary metadata checked by the source worker. This reader directly checked the local title text for Steven L. Kleiman, Dan Edidin/William Graham and Lionel Darondeau/Piotr Pragacz. The publisher metadata for [Goldstein and Guralnick](https://www.sciencedirect.com/science/article/pii/S0021869306004091) confirms Daniel Goldstein and Robert M. Guralnick. Several older primary title pages print initials, so this report does not claim that every expanded given name is literally printed on those title pages. The supplied expansions were confirmed consistent with the bibliography metadata by the citation worker.

7. **Scope:** the comments distinguish Newton strata, individual isogeny classes, entire connected Picard schemes, nonconical realization and the linear obstruction limit. The record-only general Picard-preserving transfer is accurately identified as retained evidence. No original-formal-theorem refutation or unproved geometric realization of the linear bound is claimed.

## Build and visual readback

The actual PDF metadata confirms **28 pages**, A4 size,532837 bytes. The exact source/PDF hashes match BUILD.md, BUILD_CHECK.json, the final source acceptance and the final visual freeze.

The three supplied captured outputs match the hashes in BUILD_CHECK:

| Pass | Output SHA-256 |
|---:|---|
|1|9aca11c4df9dccd37593e6f6ca387f1694f4a7de72172cfc74dbf0bb5ce84569|
|2|3e378a271c37eec293d30738f2db9308991c5a34769bf7cd7022691d3c54e7f0|
|3|3e378a271c37eec293d30738f2db9308991c5a34769bf7cd7022691d3c54e7f0|

All three recorded exit codes are0. The final captured output contains no undefined-reference/citation, overfull-box or rerun flags. The three command vectors, working directory and environment overrides in BUILD.md agree with BUILD_CHECK. No additional build was run by this reviewer.

VISUAL_CHECK.md explicitly records actual image viewing of every final page, including its treatment of an earlier truncated image return that was not counted. The current report hash matches VISUAL_CHECK_FREEZE.json. This readback verifies that evidence's identity and scope; it does not claim another personal viewing of all28 images.

BUILD.md correctly distinguishes the visual gate from compilation. Only BUILD_CHECK's pending page-view status was stale at inspection.

## Copied independent-referee code and evidence

The code/nonliftable_surfaces/independent_referee copies are byte-identical to their record originals and to the actual input inventory of the fresh run beginning03:54:44.410499UTC and ending03:54:47.829824UTC.

| Delivered input | Bytes | SHA-256, identical in copy, original and actual replay inventory |
|---|---:|---|
|REFEREE09_INDEPENDENT_EXACT_CHECKS.py|9260|b5eb8c3d035c565085bf05259bb6ee1027bd88094b5c8707725b9bfab2ad6250|
|REFEREE09_INDEPENDENT_EXACT_RESULTS.json|328019|2bd5952d2b01f18109b2df7cb8a0bdb6ed992c74ec66d5fa96388f654a5a8b43|
|REFEREE09_REPLAY.py|1366|d0f16d1e856a7e39292649b83199d1250d962fa34e1180619abb2b949e00c3b6|

The runner imports the unchanged local checker and redirects only its output pathname. Its comparison removes only elapsed_seconds from both JSON objects. The README accurately describes that behavior and the actual input-only replay. No scientific input, coefficient or rank decision is replaced by an expected result.

All four copied replay evidence files also match byte for byte:

| Evidence | SHA-256 |
|---|---|
|final_replay/MANIFEST.json|bc32a2cfdf432d74d9160dbfe7a33be98b2b4ed869cf3b9839bccf68f93657b6|
|final_replay/REPLAY_RESULT.json|9be686b0a32d9469c6ca483153583f2c7e5ca2614f00ed65d3a252909b530d93|
|final_replay/stdout.txt|d5e03a4bdf335b5ea7e6c9822188b41eb741bd9ae5775700d795a54467de6a12|
|final_replay/stderr.txt|e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855|

This is a copy-identity verification against already executed evidence, not a fresh scientific replay. The original source, frozen reference, prior reports and replay outputs remain unchanged.

## Disposition

Root should correct the single stale visual-status field using the already completed final visual record and record that administrative closure. All other requested readback items pass. No additional test, source edit, proof change or new literature sweep is requested.

