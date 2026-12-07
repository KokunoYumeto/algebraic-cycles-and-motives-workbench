# Paper 01 — deposit metadata check

Date: 6 December 2026. Inspector: GPT-6 Astra, ChatGPT Pro mode; reasoning-effort setting not exposed.

Read `audit_work/WAITING/papers/01_2612.00004v4/DEPOSIT.md` and compared it with the current source, the frozen 146-page PDF's metadata and bibliography, and the source records for the Brauer component. No edit was made.

## Results

- The title agrees with the inspected PDF metadata: *The divisor Tate conjecture reduces to simply connected surfaces, after Yuan*.
- The deposit instruction leaves Authors empty, and the PDF Author field is empty. The stated CC0 1.0 licence agrees with the method note. The workbench and permanent-record URL values are preserved.
- The subject and cross-list are stated as `math.AG` and `math.NT`; the MSC and keyword fields describe the actual combined topics. This is a consistency check, not an external classification assignment.
- The abstract and version note describe the strengthened exact units condition, finite-period comparison, variable elliptic classification and other incorporated results without claiming a proof of the remaining universal surface Tate conjecture.
- The record correctly preserves the historical GPT-6 Astra / ChatGPT Pro and Claude Opus 5.5 / effort-max attributions. It explicitly does not invent an unavailable GPT-6 Astra effort setting.
- The current source contains 105 `proof` environments, agreeing with the provenance sentence about the complete referee reading. That count is not by itself evidence that each proof was checked; the separate referee records supply the check dispositions.
- The attribution list is consistent with the named source entries in the bibliography and audit records. In particular, the two Gillibert names are **Jean Gillibert and Pierre Gillibert**, not an inferred expansion of a single initial. Both names appear on the title and first article pages of the primary published PDF, reread in this check.

## Exact Gillibert evidence

Jean Gillibert and Pierre Gillibert, *On the splitting of the Kummer exact sequence*, Publications mathématiques de Besançon. Algèbre et théorie des nombres, 2019/2, 19–27, DOI `10.5802/pmb.34`.

Primary published PDF: `https://pmb.centre-mersenne.org/article/PMB_2019___2_19_0.pdf`.

Temporary primary-source copy: `reference_cache/p01_brauer/Gillibert2019.pdf`, SHA256 `6c77439eee57b271f46df9442b4a3b80b9b7491b8fb35d768e36050578f7146d`. The title and first article pages name both authors explicitly. The corresponding previously opened source row is `brauer_GillibertGillibert2019` in `p01_brauer_sources.tsv`; the verified BibTeX metadata agree. New web opens of the DOI and publisher URL returned internal access errors in this pass; the locally available primary PDF, whose hash matches the verified source record, was used instead.

## Pending final-state update

At the time of this check, the deposit provenance says that a fresh instance is currently addressing the arbitrary-singular-base independence gap. That is a work-in-progress sentence, not a completed release disposition. The parent must replace it with the actual outcome before final release and keep the manuscript method note and checking records consistent. This is the only pending metadata issue found in this check; it is not a request for user approval and does not concern the mathematical theorem statements.
