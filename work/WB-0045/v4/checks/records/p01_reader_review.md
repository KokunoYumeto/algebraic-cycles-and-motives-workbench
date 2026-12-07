# Paper 01: final reader-facing editorial review

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; inherited effort setting not exposed. Date: 6 December 2026.

Reviewed merged source:

audit_work/drafts/01_2612.00004v4/AUDIT_WAITING_PAPERS_20261206_2612.00004v4.tex

SHA-256, unchanged at the end of this pass:

86e60154cc5a9d3ab49e3e6883281d58ac11d8795587e48b9ce196b03f1ec190

This was an editorial reading of the whole merged text, including the Brauer part as a specialist arriving from the surface argument. It was not a new certification of the Brauer proofs. No source was edited, no literature search was performed, and no later paper was inspected.

## Overall assessment

The merged paper has a coherent progression. The main statements are introduced before the proofs, and their scopes are distinguishable:

| Statement | Reader-facing scope |
|---|---|
| Theorem A | One fixed finite field and one prime different from its characteristic; the construction preserves that field. |
| Corollary B | The restricted criterion over every finite field of the chosen characteristic gives the finitely generated field formulation. |
| Theorem C | Unconditional equivariant rational Kummer splitting and comparison with finite errors; it does not assert universal torsor finiteness. |
| Theorem D | Equivalence of the universal surface condition with simultaneous prime-to-characteristic Brauer formulations. |
| Theorem E | Full localized torsor-module finite generation under that condition, together with a converse detected by sectioned curves. |
| Theorem F | Explicit characteristic-two obstruction, outside the prime-to-characteristic scope of C–E. |

The definitions of divisor Tate, coherent irregularity, the numerical invariants, the torsion convention for the cohomological Brauer group, Tate modules versus completions, tensor-product conventions, R, D, the arithmetic unit cups, and the universal surface condition precede their main uses. The distinctions between one-prime finiteness and whole prime-to-p finiteness, between torsion and full localized cohomology, and between unconditional comparisons and conditional finiteness are maintained after the merge.

## Recommended small changes

| Location | Finding | Action |
|---|---|---|
| Section 1, “The unconditional comparison,” immediately before Theorem C | The base change \(\bar S\) is defined, but \(\bar A\) is subsequently used without an explicit definition. Its meaning is standard and unambiguous. | Add \(\bar A=A\times_S\bar S\), and say that the Tate-module sheaf on \(\bar S\) is the corresponding pullback. |
| Section 1, Brauer notation paragraph | “For an abelian group M in characteristic p” is awkward: an abstract abelian group is not itself a scheme in characteristic p. | Replace with “For an abelian group M and the fixed prime p.” |
| Section 9 opening, “Elementary cohomological controls” | The transition from the completed surface proof to the Brauer proofs is correct but abrupt. The reader has not used the introductory R, D, and cup notation for many pages. | Add a short bridge: “We now turn to Theorems C–F. Retain the notation \(R=\mathbf Z[1/p]\), \(D=(\mathbf Q/\mathbf Z)[p']\), \(\mathcal B_S\), and \(C_S\) from Section 1.” Then retain the existing purpose sentence. |
| Example 16.2, last Weil-pairing display; label ex-brauer-h2-constant | The dual abelian variety is written \(J^t\) here, although earlier notation is \(J^\vee\). The superscript t is not separately defined. | Use \(J^\vee\), or explicitly define \(J^t\) as the dual. A notation-only change suffices. |
| Title footnote and “Method and availability” | These are the only instances of computational “runtime” language found in the paper. | Use “reasoning-effort setting unavailable,” matching the abstract, while retaining the required model/mode and review-scope disclosures. |
| “Method and availability,” paragraph beginning “This revision brings…” | The phrase “two corrections to printed source arguments” no longer accurately summarizes the merged text. The paper discusses at least the printed SGA7 inclusion, Keller's closure step, and the Moonen-duality sign. | Remove the numerical count or enumerate the intended corrections. |

These are editorial refinements, not changes to mathematical statements.

## Optional refinements

- **Corollary 14.3, fixed-prime equivalences:** its final prime-independence paragraph re-establishes the independence of the universal surface condition via Theorem D. A direct pointer to Lemma 3.1 would be shorter and would remove the appearance of a dependency loop. The present argument is not identified here as logically circular.
- **Section 13 opening:** perfection and the v-topology are the largest change of technical language for a reader coming from surfaces. A sentence before Lemma 13.1 defining the perfection notation and naming Zariski covers and proper surjections as the examples of v-covers used here would improve navigation. The proof currently supplies that information later.
- **Unsubscripted cohomology:** a brief convention that scheme cohomology without a topology subscript is étale, with coherent, continuous, fppf, and v-cohomology marked where appropriate, would make the mixed notation easier to scan.
- **Proof-heading style:** the surface part uses “Proof idea,” and the Brauer part uses “Idea of proof.” Either is clear; using one consistently would make the merge less visible.
- **Bibliography:** the surface entries mostly use initials and emphasized titles, whereas many Brauer entries use full names and a different title style. Harmonizing this would be cosmetic; the locators themselves are readable.

## Section purposes and proof-outline coverage

Every substantive numbered section begins with a purpose sentence, except Section 2, whose title “Proof overview” and immediate subsections already make its role clear. If a literal purpose-sentence rule is required, add one sentence before its first subsection.

I checked the proof environments and the surrounding explanatory paragraphs. Every substantial Brauer proof has a motivated outline. The longer surface proofs also have them. The first transfer proof of Theorem A is the remaining borderline case, and the parent has already planned an explicit proof idea for it. The short Corollary B proof directly identifies Ambrosi and the norm descent; the short normalization, relative-curve-with-section, constant-case, and final second-proof deductions do not need additional prefatory paragraphs.

Credit is present where the outlines depend on prior work: Yuan and Poonen in the surface cuts; Fogarty and Biswas–Hogadi in the Hilbert-square introduction; Lang–Néron and Ertl–Keller–Qin in the Kummer arguments; Kahn, de Jong–Morrow, Qin, and Riou in the smooth Brauer stage; Bhatt–Scholze and Jaffe in descent; and Grothendieck or Kahn before the relevant concluding examples. The new constructions are distinguished from those inputs.

## Internal-language and scope check

No scratch path, audit filename, checkpoint filename, shell command, transient artifact identifier, or agent/task identifier occurs in the manuscript body. The archival “scan” numbers are public primary-source locators explained by the bibliography, not internal working filenames. The public workbench links and exact-program descriptions belong to availability and provenance; they do not carry proof obligations that have been omitted from the paper.

Local reuses of N, D, S, and \(V_\ell\) are explicitly introduced in their sections. The normalization bar notation in Example 16.3 is locally defined and does not change the earlier geometric-base-change convention globally. I found no statement-scope inconsistency introduced by the merge.

The parent's already planned changes—moving the contents to page 2, fixing Colliot-Thélène's accent, adding the first Theorem A transfer outline, deriving the quintic geometric genus directly by adjunction, and spelling out the prime-to-characteristic restriction in the abstract—are appropriate. This record identifies the additional small items above; it makes no source changes.
