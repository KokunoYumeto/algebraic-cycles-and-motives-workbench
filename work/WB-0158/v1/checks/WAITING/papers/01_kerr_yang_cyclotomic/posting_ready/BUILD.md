# Build instructions and observed result

The complete source is AUDIT_GEOMETRY_PAPERS_20261206_01.tex. It uses standard pdfLaTeX packages, an embedded bibliography, and no external figures or source fragments. Run from this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_GEOMETRY_PAPERS_20261206_01.tex
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_GEOMETRY_PAPERS_20261206_01.tex
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_GEOMETRY_PAPERS_20261206_01.tex
```

The final source was built in three passes on 6 December 2026, completed at 23:50:36 UTC. All three passes exited 0, with zero undefined-reference/citation warning lines and zero overfull boxes. The final PDF has 15 pages. BUILD_CHECK.json and build_pass_1/2/3.txt record the actual output. The earlier clean build's initial cross-reference warnings, and the intervening abstract-credit build, are retained separately in record/build_before_abstract_credit/ and record/build_abstract_credit_pronoun/.

Source SHA-256: `f16ab6823adebcbceb98ce239181213151fba0a34cb13f9a169b2c04ced70b38`.

PDF SHA-256: `037697ecf2e351558f47444f52f728cbf62aae42fcb7b3a590601970c3cbefdc`.

## Local format repair used in this environment

The installed TeX distribution lacked a usable local format/map. No network installation was needed. A private format was created with the command below and a deduplicated map was assembled from the installed Latin Modern and AMS map files, producing774map entries. The same variables were set for every compile:

```sh
export TEXMF='{/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
export TEXMFVAR=/tmp/audit_geometry_tex
export TEXFORMATS=/tmp/audit_geometry_tex:
export TEXFONTMAPS=/tmp/audit_geometry_tex:
pdftex -ini -etex -interaction=nonstopmode -halt-on-error -jobname=pdflatex -progname=pdflatex pdflatex.ini
```

The portable three-pass commands at the top need no format repair on a normal TeX installation. External font files and fetched source PDFs are not included.

Every-page visual inspection is recorded separately in VISUAL_CHECK.md at the parent paper folder; this build log alone does not certify visual inspection.
