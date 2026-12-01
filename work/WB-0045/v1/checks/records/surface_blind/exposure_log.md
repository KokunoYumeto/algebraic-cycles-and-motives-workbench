# Exposure log: surface_blind

## Isolation

The assignment supplied only the theorem statement and administrative instructions. No attached proof, input archive, prior run, root proof, other worker report, or other shared mathematical record was opened. The `base` directory was not inspected. Filesystem reads were restricted to this agent's new output directory and its own external-source directory. Root sent two administrative disk-space messages; neither carried mathematical information.

## Public-source exploration

The following query families were issued in the order indicated. They are recorded to distinguish exploratory exposure from the final proof dependencies.

1. General reduction searches: `Tate conjecture surfaces simply connected surfaces reduction finite field`; `Tate conjecture surfaces vanishing H1 structure sheaf simply connected hypersurfaces`; exact searches for `Tate conjecture` with `simply connected`, `H^1`, `irregularity`, and `simply-connected`.
2. The general searches exposed Qin's published article **On the Brauer groups of fibrations**, DOI 10.1007/s00209-024-03487-8. Its introduction, Remark 1.8, and bibliography were opened at https://link.springer.com/article/10.1007/s00209-024-03487-8. This led to Yuan. Qin is a discovery source; the proof does not rely on quoting its summary of Yuan.
3. Searches for `Yuan Tate conjecture Theorem 1.6 surfaces`, `Tate conjecture geometrically simply connected Yuan`, `Yuan Tate conjecture surfaces Hodge bundle finite fields H1 O zero`, `Positivity of Hodge bundles arxiv`, and related phrases. Yuan's arXiv abstract, HTML, and original TeX were then read. The theorem, geometric-integrality convention, outline, Artin-Tate comparison, and actual reduction proof were checked. The Cambridge publisher landing page was also opened; it redirected to the abstract page.
4. Searches for `Tate conjecture Hilbert scheme simply`, then `étale fundamental group Hilbert scheme points surface abelianization arbitrary characteristic Biswas Hogadi`, `Hilbert scheme fundamental group characteristic Fogarty`, and `Hilbert scheme Picard scheme Fogarty H1`. These exposed the Biswas-Hogadi result and the separate Biswas-Paul-Subramanian fundamental-group-scheme result with a p>3 hypothesis. The latter was not used. Biswas-Hogadi's exact Corollary 1.3 was opened and the original arXiv TeX was obtained.
5. Searches for `Hilbert square characteristic 2 blowup universal family` and `Hilbert scheme two points arbitrary characteristic blowup`. No quoted specialized theorem from these result snippets is needed: the elementary two-point chart in the report was derived directly.
6. Searches for `SGA 2 Exposé XII corollaire 3.5 fundamental group ample divisor` and `Lefschetz fundamental group smooth ample SGA 2`. The editor-hosted SGA 2 PDF was opened, downloaded, text-extracted, and its exact page rendered by the web screenshot tool. Third-party SGA translations appeared in search results but were not relied upon.
7. Searches for Poonen's Bertini arXiv identifier and Fogarty's 1968 PDF. Poonen's arXiv abstract/TeX and author-hosted 2004 PDF were checked. Fogarty's journal scan was read at printed pp. 516-518; the later remarks were also visible during that read.

Broad search results included incidental snippets from Cornell/Columbia seminar notes, Morrow's variational Tate paper, Kahn's papers, articles on K3 or geometric-genus-one surfaces, MathOverflow, bibliographic aggregators, and current general mathematics listings. These are not proof dependencies. No result from an unverified snippet was assigned an exact theorem locator.

## Independent reasoning chronology

- A naive dominant-map reduction from a simply connected surface to an arbitrary surface was rejected as incompatible with fundamental-group behavior.
- A generic higher-dimensional hyperplane restriction was not taken as an automatic descent theorem for Tate.
- Yuan supplied the fixed-field H^1(O)=0 entry point.
- The Hilbert-square/universal-cover construction was then developed independently, with a separate coherent-cohomology proof using a quotient of a blown-up product.
- The characteristic-2 quotient issue was checked through local coordinates and a G_a-torsor injectivity argument.
- An explicit incidence-pairing calculation supplied the descent of degree-two invariant classes.
- Fixing a threefold before increasing the final degree supplied the Chern ratio 1 and all requested growth conditions.

## Freeze

The proof-construction report and this metadata are frozen before any later comparison with another proof. `FROZEN.json` records the immutable checkpoint hashes. A subsequent review or correction, if ever requested, must be separately labeled as post-freeze/post-exposure and must not silently replace this record.
