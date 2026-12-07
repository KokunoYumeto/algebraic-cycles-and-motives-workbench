# Albanese paper: literal integration acceptance

**Reviewer:** GPT-6 Astra Pro, `/root/recover_archive`. **Effort:** inherited from the coordinating session; the exact effort setting is not exposed by the runtime. **Date:** 7 December 2026 (UTC).

## Candidates and decision

The immutable whole-paper report `REFEREE_albanese.md` reviews the 79,092-byte candidate with SHA-256 `7465dae770855db53aef94b7fa6e20467d5ddc5ed88e6e07bedb3aee3a4776d7`, frozen in `record/REFEREE_CANDIDATE_7465dae7.tex`. That report itself has SHA-256 `c58532213458e0016f033891403ce87a1193f9e1e342d88ce57b16544b2b5a53`.

This addendum checks the complete literal diff from that frozen source to `posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_08.tex`, 79,632 bytes, SHA-256 **`5fe08fab7cb0a2bb096ce5b359a38c73373d197c4fb0da4d04a07c1cfb766752`**. Both hashes were independently recalculated at review time. The diff was read in full, twice. The revision is also described in the coordinator's `record/SECOND_REVISION.json`.

**Mathematical and editorial integration: PASS.** Every requested change is correctly integrated. There is no unresolved mathematical issue in this candidate from my full review or this targeted review. The changes do not weaken Theorems A–D or alter their proofs. The strengthened Corollary 13.5 is valid at its new exact hypothesis. This is a manuscript proof review, not a claim that the separate statement-only re-proof, final compilation or PDF visual gates have been completed by me.

## Point-by-point response

| Original point | Exact integrated change | Targeted outcome |
|---|---|---|
| R1: Ghosh–Krishna comparison | The opening of §4 states the smooth projective compactification hypothesis, identifies the Serre–Albanese torsion isomorphism, and explains why the arbitrary-parameter proof remains necessary in positive characteristic. The bibliography gives Theorem 1.7, §9.2, the journal publication, DOI and the inspected arXiv version. | **PASS.** This matches the primary theorem and the opening assumptions of its proof. It makes no claim that the result applies to all smooth parameters or that its semiabelian target is the ordinary target without explanation. |
| R2: strongest natural source condition | Corollary 13.5 now assumes that every integral degree-four Hodge class of the smooth projective source Y, including torsion, is algebraic. It quantifies over every nonempty smooth projective complex V. The previous projective-bundle sources remain explicit examples. | **PASS.** This is precisely Z⁴(Y)=0, the hypothesis actually used in the proof. The source condition is stronger in generality than the original geometric source description, and the proof is unchanged in substance. |
| R3: known Z⁴ invariance and focus | The proof cites Suzuki, Remark 4.5, for known stable birational invariance. It retains the projective-bundle endpoint computation and an explicit pointer to the full proof and odd-annihilator variant in the audit record. | **PASS.** The removed argument survives in the immutable frozen candidate and `record/EVEN_DEGREE_EXTENSION_AUTHOR.tex`. The displayed integral convention still includes torsion. The short application now focuses on the degree obstruction. |
| R4: precise Fulton locator | The blow-up argument and bibliography now cite Proposition 6.7(e), together with Theorem 3.3. | **PASS.** This is the split-sequence locator in the second edition, as opposed to the separate proper-transform formula called Theorem 6.7. |
| R5–R10, already satisfied in the frozen source | Saito and Ayoub–Barbieri-Viale credits, the explicit support dimension, the original-source access limitation and the computation scope remain intact. | **PASS.** The diff does not undo any of these dispositions. |

## Detailed mathematical check of the strengthened corollary

The convention is

\[
Z^4(Y)=\operatorname{Hdg}^4(Y,\mathbf Z)/H^4_{\mathrm{alg}}(Y,\mathbf Z),
\qquad
\operatorname{Hdg}^4(Y,\mathbf Z)=\{v:v_{\mathbf C}\in H^{2,2}(Y)\}.
\]

Every torsion class belongs to the numerator. The revised hypothesis therefore really says Z⁴(Y)=0; it does not mean merely the vanishing of the rational Hodge defect. This distinction is maintained in the exact statement and proof.

For a rational generically finite dominant map Y ⇢ W×V, resolve to a morphism g:R→W×V with R smooth projective and birational to Y. The known birational invariance gives Z⁴(R)=0. Pullback of the integral Hodge class pr_W*β is then an algebraic integral class. The integral push-pull identity g_*g^*=d on cohomology makes d pr_W*β algebraic. The regular embedding W×{v}→W×V permits refined cycle pullback, so dβ is algebraic on W. The fixed parity functional of Proposition 13.4 takes an odd value on β and even values on algebraic classes. Hence d is even.

No torsion-freeness of H*(V, Z), no special elliptic curve, and no transcendence hypothesis on V occur in this argument. The nonemptiness of V supplies a complex point. The transcendental j-invariant remains necessary only for the separate explicit torsion cycle obtained using Schoen; the article expressly distinguishes the two conclusions.

For a projective bundle over a smooth projective base of dimension at most two, the degree-four decomposition uses only H⁴ of the base, H²(−1), and H⁰(−2). H⁴ is zero or is generated by point classes; integral Hodge classes in H² are divisor classes by the integral Lefschetz (1,1) theorem, including torsion; H⁰ is generated by component classes. The decomposition and cycle compatibility are integral. Thus these bundles satisfy Z⁴=0, as do their smooth projective birational models. This verifies the retained geometric subclass without any unproved torsion simplification.

The audit-record variant with an odd annihilator t of Z⁴(Y) is also correct: the same pullback/pushforward/restriction argument makes tdβ algebraic, so td is even and d is even. This variant is preserved in the record and need not enlarge the stated corollary.

## Primary-source identity and scope

Ghosh, M., & Krishna, A. (2023). Zero-cycles on normal projective varieties. *Journal of the Institute of Mathematics of Jussieu, 22*, 2241–2295. https://doi.org/10.1017/S1474748022000032. The mathematical text inspected is [arXiv:2012.11249v3](https://arxiv.org/abs/2012.11249v3), dated 14 January 2022, Theorem 1.7 and §9.2. The local PDF has SHA-256 `bed7c82171fbfb5df382d681851003c45ffc285cec03ee39cc67932422fd955e`. The smooth projective compactification premise is present both in the theorem and when its proof begins.

Suzuki's Remark 4.5 was directly checked in `Suzuki_remark_1805_01067.pdf`, SHA-256 `c7040867f78bcd30fd753b23cd5ab71818d0e7e95ee2b0f8b18b820236eb50ba`. It identifies the known stable birational invariance being used. The Fulton split-sequence locator was personally checked in the second-edition p.115 facsimile `Fulton_2ed_scan_129.webp`, whose provenance is in `Fulton_2ed_facsimile_manifest.json`.

No additional mathematical change is hidden in the diff. The fifteen numbered statements remain the same list, with only Corollary 13.5 gaining the validated general source hypothesis. The final build, PDF inspection and protected independent main-theorem attempt must retain their own actual outcomes; this addendum does not substitute for them.
