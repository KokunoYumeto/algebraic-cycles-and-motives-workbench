Hexagon version note — v3, 3 December 2026: proves an effective uniform common multiple for the minimum field exponent in terms of the CM center's class number and geometric division index; gives the exact base-extension simplicity criterion and a second correction to Thakur's paper; clarifies context and records new proof/source checks.

# Changes from public 2611.01439v2

1. Replace the former conditional Proposition7.2 by a proved statement. The CM case of Axiom Math Theorem1.4 excludes the quadratic Hecke exceptional zero in Odlyzko's proof. The explicit estimate for 1−beta_1 supplies his g(m)=1 input. His effective exponential class-number estimate gives an effective degree bound C(H), including all degrees below its large-degree threshold. The conclusion is the divisibility n_min | n0 | 2 H d lcm(1,…,C(H)), stronger than the old inequality. No sharp constant is asserted.
2. Add Remark6.1 with the exact base-extension multiplicity e_N=[Q(pi):Q(pi^N)] ind(D_pi)/ind(D_piN). The existing F_3 threefold has degree/index pairs (6,1) and (2,3) after cubing, so remains simple despite its Frobenius field decreasing. This refutes Thakur2020Proposition1.2 and its following absolute-simplicity claim. The proof uses the precise root-power map of DKRV§3.4 and Honda–Tate. Original section6lemmas are renumbered6.2–6.4; their mathematical content is unchanged.
3. Update the abstract, introduction, prime-half-degree consequence and final open questions to use the proved uniform bound. The sharp bound and the cost of the radical factor tests remain undetermined.
4. Spell out the comparison with Marseglia by the actual map from a subfield model to its geometric isogeny class. Explain the ordinary geometrically simple specialization d=1 by its vanishing local Brauer invariants.
5. Preserve the title, empty author line, CC0 dedication, workbench links, historical GPT-6Astra/ClaudeOpus5.5 credit, and both contextual references added in public v2. Remove internal run wording and record the precise checks on3December2026. A separate same-model blind reconstruction covers Theorems1.1–1.2; the other new reviews are labeled targeted or exposed full referee reads.
6. Add exact references to Axiom Math Theorem1.4 and OdlyzkoTheorem2/§4, with Wong's parallel proof at equations3.3–3.5. All original cited sources were opened at their relevant locators. No third-party source files are delivered.

## Basis and checks

The diff is against the exact currently public source at `https://hexagonmath.org/src/2611.01439v2`, SHA256 `0dbdf5228af546a0402b61f5037a07ff0609e6f632d5313bd86f8da5bd3e8caf`. The attached v1 was superseded before editing. The two original exact-arithmetic programs were rerun successfully. The new analytic deduction and source-correction remark were separately targeted checked before insertion, and root read the complete revised source as an exposed referee. See the parent review folder's VERDICTS.tsv, CHECK_EVENTS.tsv, SOURCES.tsv, independent reproof and referee reports.

The complete standalone source and PDF are delivered together. BUILD.md records exact engine and commands; the build and actual page inspection records are in ../checks/.
