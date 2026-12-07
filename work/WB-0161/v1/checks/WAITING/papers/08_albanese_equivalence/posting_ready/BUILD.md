# Paper 08 — final three-pass pdfLaTeX build

## Exact accepted artifacts

- Source: `AUDIT_GEOMETRY_PAPERS_20261206_08.tex`, 94,194 bytes, SHA-256 `0d3d085e79dbfa3e2288bd9ab6ce1fbb91f473c804f3a5b8cff1f83d0c16f748`.
- PDF: `AUDIT_GEOMETRY_PAPERS_20261206_08.pdf`, 509,328 bytes, SHA-256 `37038700f5a43ffbb1c725fbeb4226031326f8f144f6b03152861074e8bddc71`.
- Pages: 23.
- Engine: pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian).
- Operator: GPT-6 Astra Pro, `/root`; inherited effort setting, exact value not exposed.
- Build date: 7 December 2026 UTC. Source accepted by the separate literal reader at 02:22:43.213011 UTC and installed unchanged at 02:23:17.923380 UTC.

## Exact commands

The build ran in a fresh directory, `/tmp/paper08_final_candidate4_build`, containing only the accepted TeX source before the first pass. The bibliography is contained in the TeX file; no separate BibTeX run or private mathematical source file is required. The installed TeX distribution supplied the declared packages and fonts.

This session used the previously prepared private pdfLaTeX format and font-map directory because the system default format lookup was incomplete. The exact environment and command for each pass were:

```bash
export TEXMF='{/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
export TEXMFVAR=/tmp/audit_geometry_tex
export TEXFORMATS=/tmp/audit_geometry_tex:
export TEXFONTMAPS=/tmp/audit_geometry_tex:
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_GEOMETRY_PAPERS_20261206_08.tex
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_GEOMETRY_PAPERS_20261206_08.tex
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_GEOMETRY_PAPERS_20261206_08.tex
```

On an ordinary complete TeX installation the three `pdflatex` commands suffice; the session-specific environment exports locate its existing runtime assets. The TeX source itself is unchanged between the three passes.

## Recorded results

| Pass | Started UTC | Finished UTC | Exit | Overfull boxes | Undefined/reference warnings |
|---|---|---|---|---|---|
| 1 | 02:22:34.975230 | 02:22:39.465817 | 0 | 0 | Expected first-pass citation/reference and rerun warnings |
| 2 | 02:22:39.465830 | 02:22:43.158561 | 0 | 0 | 0 |
| 3 | 02:22:43.158576 | 02:22:46.867423 | 0 | 0 | 0 |

The final log contains no undefined citations, undefined references, rerun requests, or overfull boxes. Thus the number of overfull boxes greater than 2 pt is zero. All three raw logs, stdout/stderr streams, the `pdfinfo` output and detailed timestamps are in `../record/build_final_0d3d085e/`. The source and PDF were copied into `posting_ready/` without changing their bytes; `../record/FINAL_INTEGRATION.json` records that operation.

## Separate visual gate

All 23 final pages were rendered at 150 DPI with:

```bash
pdftoppm -png -r 150 AUDIT_GEOMETRY_PAPERS_20261206_08.pdf /tmp/audit_geometry_render08_0d3d085e/page
```

Actual page viewing is separately recorded in `../VISUAL_CHECK.md`. A successful build or an image-rendering count is not treated as visual inspection. `BUILD_CHECK.json` records the current visual-gate status and is finalized only after every page has been viewed.
