# Final root visual review

6 December 2026, 23:30 UTC. Reviewer: GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime).

Final TeX SHA256: 12e31bd7a4db2ddf76c715f2e61efe79235b9d20bd7bd1a59d7267619e388ee4.

Final PDF SHA256: 3b70e58e36336812e05dbab1a649a6118d79a58504e50abbbe8e53fa7e56cde0; 147 pages.

Root actually opened and visually inspected full-page images of pages2,3,4,12,13,14,15 of the preceding ca52d218… PDF. All seven passed: contents and part headings fit; displayed formulas, theorem statements, citation separators and paragraph transitions are legible; no clipping, collisions or misplaced elements were found. After the abstract-only edit, each of these seven page renderings is byte-identical at110dpi, as recorded in p01_final_visual_inheritance.json.

Root then actually opened the final full-page image of page1. It passes: the title, empty author position, date,197-word abstract, PartI/PartII sentence, provenance ending and title footnote are complete, readable and within the page. No content collision or clipping occurs. The deposit abstract matches after normalization of TeX accent syntax and nonbreaking spaces.

The nonediting referee actually inspected all nine changed pages139–147 of ca52d218…; their final renderings are also byte-identical. Its separate report is p01_release_visual_referee_139_147.md. Against the previously fully inspected7c30a144… PDF, the only changed layout-text pages are1,2,3,4,12,13,14,15,139–147. All other130 pages retain their earlier inspection evidence. The final147-page visual coverage therefore consists of130 unchanged previously inspected pages and17 changed pages actually inspected by root or referee. Render equivalence is used to carry actual inspections, not to claim that an unviewed page was viewed.

The exact final build ran pdfLaTeX three times, each exiting zero. It has no undefined citations/references, no rerun warning and no overfull box. The earlier postprocessor's false match on the rerunfilecheck package-description line was corrected; that line was not a LaTeX warning. No failed mathematical or typesetting test is concealed by that parser correction.
