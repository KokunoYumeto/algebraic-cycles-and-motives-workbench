# Build and verification record — 2612.00004v4

## Posting files

Title: The divisor Tate conjecture reduces to simply connected surfaces, after Yuan.

The source is `AUDIT_WAITING_PAPERS_20261206_2612.00004v4.tex`; the matching PDF is `AUDIT_WAITING_PAPERS_20261206_2612.00004v4.pdf`. The author line is empty. The abstract has197 visible words and matches DEPOSIT.md. All13 main statements are in Section1; PartII contains complete proofs and further results. The paper has147 pages,113 formal numbered statements and105 proof environments. Every statement and proof has its own check evidence.

## Build

The exact final source was built with pdfLaTeX in three passes. All three exited zero. The final log has zero undefined references, zero undefined citations, zero rerun warnings and zero overfull boxes. No bibliography or image source file is required: the bibliography is included in the TeX.

From a directory containing the source, with a standard TeX Live installation and its required packages:

```bash
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_WAITING_PAPERS_20261206_2612.00004v4.tex
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_WAITING_PAPERS_20261206_2612.00004v4.tex
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_WAITING_PAPERS_20261206_2612.00004v4.tex
```

Observed engine: This is pdfTeX, Version 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian) (preloaded format=pdflatex)

The audit runtime's exact command, environment overrides and pass outcomes are in `records/p01_release_build.json`; complete pass logs are `records/p01_release_build_pass1.log`, `p01_release_build_pass2.log` and `p01_release_build_pass3.log`. Those environment overrides locate the audit installation's fonts and formats; they are not mathematical inputs.

## Exact hashes

- TeX SHA256: `12e31bd7a4db2ddf76c715f2e61efe79235b9d20bd7bd1a59d7267619e388ee4`
- PDF SHA256: `3b70e58e36336812e05dbab1a649a6118d79a58504e50abbbe8e53fa7e56cde0`

These hashes identify the reviewed source and PDF. A later recompilation can change PDF creation metadata; the mathematical source hash is the portable identity.

## Verification scope

Every PDF page has actual visual-inspection evidence. The final17 changed pages were inspected by root or the nonediting referee; the remaining130 retain the earlier actual inspections. Sixteen pages inspected immediately before the final abstract-only edit were verified PNG-byte-identical afterward, and the final first page was newly inspected. The exact visual evidence and rendering hashes are in `records/p01_release_visual_root.md`, `records/p01_release_visual_referee_139_147.md` and `records/p01_final_visual_inheritance.json`.

There are103 used and defined manuscript bibliography keys and222 individual citation occurrences in220 citation commands. The exact source-locator ledger is `records/p01_citation_audit.tsv`. The global literature ledger additionally contains audit-only source records; its totals are separate from these manuscript counts.

The delivered mathematical programs and expected outputs are under `code/2612.00004v4/`. All have isolated fresh-directory rerun receipts, including the runner and the Elliptic Group Controls. The code index gives commands and external runtime versions. Finite tests are not represented as proofs of infinite geometric assertions or as formal verification.

The same-model statement-led reconstructions, full fresh C–E/H–I/J proofs, post-freeze comparisons, targeted proof checks and nonediting referee reports retain their precise dependencies and exposure boundaries. Earlier partial attempts remain partial. No human check or local Lean verification is claimed.

The final nonediting release disposition is recorded separately in `records/REFEREE_2612.00004v4_FINAL_RELEASE.md`. The exact files above were promoted to posting_ready after the saved final disposition approved both hashes.
