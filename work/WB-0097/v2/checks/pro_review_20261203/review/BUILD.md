# Build and visual verification

Source: `next_version/VOL_III_A_MOTIVES_papers_2612_00013_v2.tex`  
PDF: `next_version/VOL_III_A_MOTIVES_papers_2612_00013_v2.pdf`  
Build date: 3 December 2026.  
Engine: Tectonic 0.16.0.

From `next_version/`, run:

```sh
tectonic -X compile --keep-logs VOL_III_A_MOTIVES_papers_2612_00013_v2.tex
```

The final build succeeded with exit code 0. It produces 53 A4 pages, 366,615 bytes. The final log has no `Warning`, `undefined`, `Overfull`, `Underfull` or `Error` entries. The source includes its bibliography and needs no external figure or bibliography file. The TeX engine's ordinary package cache is required.

All 53 pages were rendered using:

```sh
pdftoppm -scale-to 1100 -png next_version/VOL_III_A_MOTIVES_papers_2612_00013_v2.pdf checks/rendered/page
```

I visually inspected pages 1–53 in 14 labelled contact sheets, four pages per sheet except the last. The inspection covered title and provenance footnote, contents, theorem statements, long formulae, table alignment, correspondence diagrams, page transitions and references. No clipping, overlap, missing glyph, overfull display or stray blank page was observed. The final references page contains nine entries and has normal remaining white space.

The rendered pages and contact sheets are review images of the new paper itself. They contain no separately redistributed external literature. `checks/BUILD_RECEIPT.json` records final artifact hashes and the exact inspected sheet names. Failed preliminary system-pdflatex attempts were superseded by the successful Tectonic build; they are not reported as successful builds.
