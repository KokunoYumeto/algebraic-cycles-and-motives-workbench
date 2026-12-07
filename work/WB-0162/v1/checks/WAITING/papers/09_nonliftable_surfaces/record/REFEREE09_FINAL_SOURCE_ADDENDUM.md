# Final source acceptance and referee-report erratum

## Decision

**Accept manuscript_candidate_03.tex for the completed mathematical, statement, literature-credit, editorial and newcomer-reading gates.** All eighteen formal statements and proofs retain the PASS verdict from the full referee report. No mathematical clause is unresolved. The actual final-PDF visual check is recorded separately and is not presumed in this source acceptance.

Final source: 113,767 bytes, 799 lines, SHA256 `c95c540d2a82df99bd76de201bc2518f86899255cae7bb89b501ac2f122f4713`.

Final PDF announced for subsequent inspection: `posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_09.pdf`, 532,837 bytes, 28 pages, SHA256 `2aec3eeefe0157bc07fe4819d7c5e1105f104d336788df11a6307574970514d2`.

Reviewer remains GPT-6 Astra Pro, inherited effort undisclosed by the runtime. No human, different-model, or formal verification is claimed. Neither the manuscript nor the previously frozen review was edited by this reviewer.

## Exact comparison history

The full report `../REFEREE_09_nonliftable_surfaces.md` was frozen against candidate01 at 2026-12-07T03:53:54.670868+00:00, SHA256 `ffea5791c0e95be9832e78a4e100098c1c053a68b4621586863564d2c63a119e`. Its complete line ledger covers lines1–791. It remains immutable.

Candidate02, 113,707 bytes, SHA256 `118a423345fa0d9531e31e538a13ca9b64df1f88d7eda1840ffe347846a0e7e2`, was first exposed to this reviewer at 2026-12-07T03:54:43.852222+00:00. Its complete diff was read. The new Goldstein–Guralnick and Cardinali–Giuzzi–Pasini paragraphs credit the exact established ingredients without assigning the full new geometric statement to those sources. The Milne locator correction, precise SGA6 locators, published bibliographic data and retained-general-transfer sentence are acceptable. The Florence–Izquierdo–Lucchini Arteche Theorems1.2 and4.1 were also opened in the primary v3 PDF: their hypotheses support the contextual sentence, and neither theorem is imported into the manuscript's single-torsor proof.

Candidate03 was first exposed at 2026-12-07T03:56:02.527733+00:00. Its complete five-change diff was read. It adds connectedness already proved for the extension surface; replaces q(S) by b₁(S)/2; aligns the proof overview with specialization in the nonsupersingular locus; makes the sufficiently-large N choice explicit; and states the actual scope of the general-four-form construction without a blanket assertion that every stronger approach is open. Each change is accepted.

An independent literal comparison found eighteen statement environments and eighteen proof environments in both the original reviewed candidate and final candidate03. The statements are byte-identical after the single exact insertion of “connected” into the extension surface statement. The proofs are byte-identical after these four exact substitutions:

1. Milne AV I Theorem3.1 → I Theorem3.2.
2. SGA6 exposéX (7.13.10)–(7.13.12) → (7.13.5) and (7.13.10).
3. q(S)=g=a+b → b₁(S)/2=g=a+b.
4. “Choose N>c” → “Choose N sufficiently large, with N>c.”

The literal comparison is recorded in `REFEREE09_FINAL_SOURCE_ROWS.json`. It supplements, rather than substitutes for, the full proof audit. All recommendations E1–E8 of that report are now addressed; optional style suggestions need no further change.

## Correction to the immutable referee report

**The sentence in §9 of the frozen referee report saying “The dimensions are20 and28” is incorrect and is explicitly withdrawn.** The correct dimensions are

\[
 \dim\operatorname{Gr}(4,10)=4(10-4)=24,
 \qquad \dim\operatorname{Gr}(4,12)=4(12-4)=32.
\]

For g=5, the bundle rank is C(6,2)=15 and the insertion is h⁹, giving degree24. For g=6, the bundle rank is C(8,2)=28 and the insertion is h⁴, giving degree32. The candidate manuscript and the actual checker already used precisely these correct dimensions: in the program, m=2g−4, r=m(m−1)/2, and delta=4m−r. The integers785148 and1408575168, all residues, and both repeated exact localization calculations are unaffected. This is a mistake in the referee's explanatory prose, not a defect in the manuscript or numerical evidence. The coordinator identified it while reading the frozen report; this addendum records and corrects it transparently without silently rewriting the earlier record.

## Final fresh-directory replay of the delivered checker

The independent scientific checker was replayed after its delivery, in a newly created directory containing only these delivered inputs:

- `REFEREE09_INDEPENDENT_EXACT_CHECKS.py`, SHA256 `b5eb8c3d035c565085bf05259bb6ee1027bd88094b5c8707725b9bfab2ad6250`.
- `REFEREE09_REPLAY.py`, SHA256 `d0f16d1e856a7e39292649b83199d1250d962fa34e1180619abb2b949e00c3b6`.
- `REFEREE09_INDEPENDENT_EXACT_RESULTS.json`, SHA256 `2bd5952d2b01f18109b2df7cb8a0bdb6ed992c74ec66d5fa96388f654a5a8b43`.

The fresh directory was `/tmp/paper09_referee_final_replay_x7za5k2g`. The exact executable path, Python/SymPy versions, before-and-after inventory, file hashes, timestamps and command arguments are in `REFEREE09_FINAL_REPLAY/MANIFEST.json`. The command was Python with:

```
REFEREE09_REPLAY.py --output REPLAY_RESULT.json --expected REFEREE09_INDEPENDENT_EXACT_RESULTS.json
```

The runner changes only the original checker's output destination before invoking its unchanged main function. It introduces no mathematical data or different algorithm. Start: 2026-12-07T03:54:44.410499+00:00. End: 2026-12-07T03:54:47.829824+00:00. Exit status0; stderr is empty. The output JSON is exactly equal to the frozen reference after removing only the elapsed_seconds field. Every determinant, exact integral, profile margin, polygon count, and stored rank certificate agrees. No sampled deficient rank is used as a proof of deficiency.

Evidence retained:

| File | SHA256 |
|---|---|
| `REFEREE09_FINAL_REPLAY/MANIFEST.json` | `bc32a2cfdf432d74d9160dbfe7a33be98b2b4ed869cf3b9839bccf68f93657b6` |
| `REFEREE09_FINAL_REPLAY/REPLAY_RESULT.json` | `9be686b0a32d9469c6ca483153583f2c7e5ca2614f00ed65d3a252909b530d93` |
| `REFEREE09_FINAL_REPLAY/stdout.txt` | `d5e03a4bdf335b5ea7e6c9822188b41eb741bd9ae5775700d795a54467de6a12` |
| `REFEREE09_FINAL_REPLAY/stderr.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The frozen original mathematical results, original checker and protected proof reports are unchanged. Runtime libraries are dependencies, not undeclared manuscript inputs.

## Newcomer assessment for the final candidate

The complete source reading and separate newcomer assessment in §13 of the full report carry forward after reading every changed passage of candidates02 and03. The final opening defines the lift and full Picard conventions before they are used, explains prescribed Albanese embeddings, distinguishes strata from isogeny classes, and states the exact deep input for the general affirmative Newton direction. The proof overview explains why neither the rational map nor the selected subspace must lift. The stronger ample-cone assertion is explicitly about every defining bundle and is actually established by the symmetric-polynomial/grid construction. The final sections clearly separate the limit of a linear argument from the independently imported curve-based construction excluding every liftable dominator.

The added prior-work paragraphs improve the placement of the linear ingredients. The five precision edits remove the only notation and scope ambiguities identified in that reading. No further prose expansion or style polishing is requested. This is a completed newcomer reading of the final mathematical text through an entire-source reading plus an exact review of all subsequent changes, not a claim of being unexposed to the earlier independently proved statements.
