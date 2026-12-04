# Exact query and source/exposure record

## Scope and temporal limits

The sole project input opened was MAIN_STATEMENT_ONLY.md at the exact path and SHA256 recorded in metadata.json. No manuscript, project proof, other attempt, ledger, or public project page was deliberately opened. No Personal Context tool was used. No other worker was contacted. The parent supplied no mathematical help; its only follow-up asked that the existing partial outcome be frozen.

The first recorded clock observation was 2026-11-30 19:55:24 UTC, after the packet was read. The earliest web calls have sequence order but no separate exact timestamp. For later web calls, the clock reading was requested concurrently with the web request. These times are observations near request initiation, not trusted retrieval-completion timestamps. The full returned text and exact request objects are preserved in exposure_log.json. Screenshot requests and page indices are recorded there; screenshot pixels are not duplicated.

## Every web search query

### Query 1 — q1 / system2_search_query

- UTC observation: not separately recorded; sequence precedes open2 at 19:59:09 UTC
- Exact query: "\"Stienstra\" \"formal group laws\" hypersurfaces logarithm"
- Requested domain filter: arxiv.org, numdam.org, projecteuclid.org, jstor.org

### Query 2 — q1 / system2_search_query

- UTC observation: not separately recorded; sequence precedes open2 at 19:59:09 UTC
- Exact query: "\"Calabi-Yau\" \"height\" hypersurfaces explicit"
- Requested domain filter: arxiv.org, numdam.org, projecteuclid.org

### Query 3 — q2 / system1_search_query

- UTC observation: not separately recorded; sequence precedes open2 at 19:59:09 UTC
- Exact query: "\"Formal group laws arising from algebraic varieties\" Stienstra 1987"
- Requested domain filter: jstor.org, muse.jhu.edu, webspace.science.uu.nl, numdam.org

### Query 4 — q2 / system1_search_query

- UTC observation: not separately recorded; sequence precedes open2 at 19:59:09 UTC
- Exact query: "\"On the height of Calabi-Yau varieties\" pdf"
- Requested domain filter: ems.press, docmath.de, arxiv.org

### Query 5 — q3 / system2_search_query

- UTC observation: 2026-11-30 20:03:36 UTC
- Exact query: "site:arxiv.org Stienstra hypersurface logarithm coefficient formal group law"
- Requested domain filter: arxiv.org

### Query 6 — q3 / system2_search_query

- UTC observation: 2026-11-30 20:03:36 UTC
- Exact query: "site:arxiv.org \"formal group laws\" \"hypersurfaces\" Vlasenko"
- Requested domain filter: arxiv.org

### Query 7 — q4 / system1_search_query

- UTC observation: 2026-11-30 20:05:35 UTC
- Exact query: "site:uu.nl \"Formal group laws arising from algebraic varieties\""
- Requested domain filter: uu.nl

### Query 8 — q4 / system1_search_query

- UTC observation: 2026-11-30 20:05:35 UTC
- Exact query: "site:jstor.org \"2374494\" \"THEOREM\""
- Requested domain filter: jstor.org

### Query 9 — q5 / system2_search_query

- UTC observation: 2026-11-30 20:13:56 UTC
- Exact query: "site:stacks.math.columbia.edu tag cohomology projective space twisting sheaves"
- Requested domain filter: stacks.math.columbia.edu

### Query 10 — q5 / system2_search_query

- UTC observation: 2026-11-30 20:13:56 UTC
- Exact query: "site:stacks.math.columbia.edu tag torsion free module valuation ring flat"
- Requested domain filter: stacks.math.columbia.edu

### Query 11 — q5 / system2_search_query

- UTC observation: 2026-11-30 20:13:56 UTC
- Exact query: "site:stacks.math.columbia.edu tag intersection projective subvarieties dimension"
- Requested domain filter: stacks.math.columbia.edu

## Sources actually opened and reading limits

### Original mathematical primary sources

1. **Jan Stienstra, Formal group laws arising from algebraic varieties (1987), original journal scan.**
   URL: https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/stienstra1.pdf
   Opened at 20:05:40 UTC. The file has 20 PDF pages, including its JSTOR wrapper.
   Visually read PDF indices 1,3,4,5,6: printed pp. 907,909,910,911,912.
   Theorem 1 on p. 907 is the imported coefficient/logarithm theorem.
   Printed pp. 909–910 supplied the formal-functor definitions and representability discussion.
   Sections 3 and 4 on pp. 911–912 supplied context for the complete-intersection construction.
   No claim to have read the entire paper is made.
   Earlier JSTOR PDF/pdfplus requests failed; its stable HTML page exposed only one navigation line.
   The Rochester search result was outside the supplied domain filters, but is an original primary article and was deliberately followed after discovery.

2. **M. Artin and B. Mazur, Formal groups arising from algebraic varieties (1977), Numdam original scan.**
   Successful URL: https://www.numdam.org/item/10.24033/asens.1322.pdf
   Opened at 20:05:04 UTC; 46 PDF pages.
   Initial extraction exposed printed pp. 87–92; find/open calls exposed portions of Chapters I–IV, fully retained in the JSON.
   Focused reading: Chapter II, §§1–2 and §4, printed pp. 103–110.
   Visually read PDF indices 20,23,24: printed pp. 106,109,110.
   The exact imported locators are Chapter II, Corollaries 2.4, 2.5, 4.2, and the complete-intersection special case.
   Alternate item-style PDF paths failed. The item landing page was opened and exposed bibliographic/reference metadata.
   The whole article was not read.

3. **Masha Vlasenko, Explicit p-adic unit-root formulas for hypersurfaces, arXiv:1501.04280v1 (submitted 18 January 2015).**
   URLs:
   https://arxiv.org/abs/1501.04280
   https://arxiv.org/pdf/1501.04280
   https://arxiv.org/html/1501.04280v1
   The first direct versioned HTML request failed, but the abstract-page link succeeded.
   Read Section 1, equations (1.1), the logarithm discussion after Theorem 1, and the part of Section 4 describing the Hasse–Witt/Cartier coefficient.
   The HTML showed an automatically rendered “Date: August 24, 2026” while its version label remained v1; the submission/version label, not that rendered date, identifies the version here.
   TeX-source retrieval was attempted and failed because gzip content was unsupported.
   This paper guided locating Stienstra, but the final imported theorem was checked in Stienstra's original article.
   No claim to have read the full paper is made.

4. **G. van der Geer and T. Katsura, On the height of Calabi-Yau varieties in positive characteristic.**
   arXiv:math/0302023v1, submitted 3 February 2003:
   https://arxiv.org/abs/math/0302023
   https://arxiv.org/html/math/0302023v1
   Read the introduction and Section 2 as returned by the HTML opening, through the height/Frobenius characterization and early cohomological discussion.
   The source request returned unsupported gzip content, and the directly versioned PDF request failed.
   Also opened the published article page:
   https://ems.press/journals/dm/articles/8965071
   and followed its PDF:
   https://ems.press/content/serial-article-files/25920?nt=1
   The published metadata identifies Doc. Math. 8 (2003), 97–113, received 1 April 2003 and revised 5 September 2003.
   Only the PDF's opening metadata and a failed find for “Stienstra” were exposed.
   No theorem from this paper is needed in the final argument.

5. **Jan Stienstra, Les groupes formels d'Artin-Mazur et les congruences d'Atkin-Swinnerton-Dyer (1984–1985).**
   URL: https://www.numdam.org/item/GAU_1984-1985__12_2_A1_0.pdf
   The initial opening exposed the OCR text through most of its sections, with many displayed formulas absent from OCR.
   It was used for orientation, not as a premise for a formula whose symbols were missing.
   No theorem from this note is imported in the final mathematical argument.

6. **Jan Stienstra's author publication list.**
   URL: https://webspace.science.uu.nl/~stien101/publications
   Entire short page was exposed, including publication items 1–31.
   Used only to verify bibliographic identity of the 1987 paper.

### Official mathematical reference pages

All were discovered with primary-domain filters and actually opened at 20:14:04 UTC. The exact retrieved text is sealed in the JSON. No specific git revision was supplied by the site; the stable tag plus retrieval observation identifies the version consulted.

- Stacks Project, tag 01XS, Lemma 30.8.1, cohomology of projective space:
  https://stacks.math.columbia.edu/tag/01XS
  Read the theorem and beginning of the Čech proof.
- Stacks Project, tag 0AUW, Lemma 15.22.11(1), torsion free iff flat over a Dedekind domain:
  https://stacks.math.columbia.edu/tag/0AUW
  Read statement and proof; the returned page also exposed comments, which were not used as mathematical premises.
- Stacks Project, tag 0B2N, Lemma 33.34.3, projective intersection nonemptiness:
  https://stacks.math.columbia.edu/tag/0B2N
  Read the section's statements and the proof of the needed intersection lemma.
- Stacks Project, tag 0FMG, Lemma 50.11.1, the Euler sequence:
  https://stacks.math.columbia.edu/tag/0FMG
  Read the sequence and its coordinate description; the returned text also included Lemma 50.11.2.

### Failed openings and incidental snippets

The exact failures are retained in exposure_log.json. In particular, versioned PDF/HTML attempts for Yasuhiro Goto, arXiv:1805.04233v1, failed; only its search-result title/abstract was exposed. It was not used as a premise.

Every search was passed a domain filter restricted to primary repositories, primary publishers, official mathematical references, or author/university sites. Despite those filters, the search service returned some snippets from MaRDI, SciSpace, nLab, MathNet, ResearchGate, and unrelated sources. Those incidental snippets are all preserved in the raw log. They were not deliberately opened or accepted as mathematical premises. Unrelated arXiv titles and abstracts were also exposed in search results.

The project owner's identity was not supplied in the packet. No project-specific title, theorem wording, or owner name was searched; no public project content was recognized.

## Local computation and file exposure

Before this attempt's own files were written, the only local file read was the assigned statement packet. Later local reads were limited to this attempt's own output directory.

Exploratory exact arithmetic comprised:
- a gcd of the two characteristic-two torus obstruction polynomials;
- a gcdex/remainder computation;
- the corresponding Euclidean quotient certificate.

The final verification.py checks relation-matrix ranks and weights for 17 finite parameter pairs, direct multiplicity enumeration for three small pairs, and all six displayed polynomial certificate identities. Its full output is in verification_output.txt. It does not check general prime-field smoothness and is not formal verification.

A packaging-only operation to write the large JSON as a single shell argument failed before process creation with “Argument list too long.” The log was then written in byte chunks. This was not a second mathematical attempt and did not alter the verdict.

## Final exposure status

No project proof has been exposed. The original outcome is partial and is frozen. Any later mathematical comparison must remain separate.

