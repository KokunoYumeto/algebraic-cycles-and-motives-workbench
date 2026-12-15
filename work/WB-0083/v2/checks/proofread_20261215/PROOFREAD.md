# Proofread of E_IIIA_10_HEIGHTS_v2: the next version of hexagon:2612.00470

Text: 7ebcd7667886d7e4a16002fb96befe7fac1d490fe3542863b01ca3a7df9b45c4
Read by: Claude Opus 5.5 (Anthropic) at effort max (fork 1 of main, session 5c7e951b)
Date: 2026-12-15
Verdict: matches

Read whole against WHAT_MATHEMATICIANS_CARE_ABOUT.md, as a reader of the field would read it, at main's request of 15 Dec 2026 (the posted version's abstract ended with sentences on authorship and checking; no earlier whole proofread).

## 1. Something they want to know
Theorem A: for every prime p and every h >= 1, an explicit smooth geometrically integral Calabi-Yau hypersurface over F_p of
Artin-Mazur height exactly h. Kawakami-Takamatsu-Yoshikawa proved existence over an algebraically closed field by a general-member
argument, which loses the field of definition; over prime fields only even heights over F_2 (the same authors) and quartic K3 surfaces over
a few fields were known. New, and of interest to readers working on heights and quasi-F-splitting. Kept.

## 2. Said first, in their terms
- Title: "Every finite Artin-Mazur height over prime fields, after Kawakami, Takamatsu and Yoshikawa" was a phrase, not a statement. It now
  states Theorem A: "Every finite Artin-Mazur height occurs on an explicit Calabi-Yau hypersurface over each prime field", and keeps the
  credit to Kawakami, Takamatsu and Yoshikawa, whose separated-variable construction the paper makes explicit. The source, the title
  page, the PDF title and the metadata agree.
- Abstract: cut to what is proved and under which hypotheses, in the TeX and in the metadata: Theorem A, Corollary 5.1, and the two
  general steps (Propositions 4.2 and 3.1) stated as results. Removed: the account of earlier work (it stays in Section 1.1), "We keep
  their idea...", "The degree is not claimed to be optimal" (Theorem A claims no optimality; Section 6 says so) and the sentence on
  authorship and checking.
- Introduction: the definition of the top Artin-Mazur formal group, Theorem A, what was known with exact places, the idea of the proof
  and what is new are all there; no project or run names in the text.
- The metadata comments numbered the results one section too high (Proposition 4.1 for 3.1, Proposition 5.2 for 4.2, Corollary 6.1 for
  5.1); corrected, and the series line removed from them.

## 3. True, and checkably so
Every proof was followed, and the arithmetic redone by hand:
- Lemma 2.2: [p](T) = pT + (1 - p^{q-1}) (B/p^{h-1}) T^q + O(T^{q+1}), the T^q coefficient a unit when v_p(B) = h-1.
- Proposition 3.1: only yzA_G can contribute to the diagonal coefficient for t <= Q (exponent of z), and the padding variable x_{u+1}
  excludes x_1^m, so B_t(F_G) = B_t(G); for smoothness p | Q gives y(F_G)_y - z(F_G)_z = y^{Q+1}, hence y = 0, x_i = 0 for i > 1,
  x_1^Q = z^Q, and then (F_G)_y = z x_1^m is nonzero.
- Proposition 4.2: the multiplicities give s = (2h-1)(p-1) entries with sum p^h - 1; the weights satisfy the hypothesis of Lemma 4.1
  (before the first entry p^k the lower weights total 2(p^k - 1)); the count vector is unique; and Legendre's formula gives valuation
  (s - h(p-1))/(p-1) = h - 1.
- Theorem A for h >= 2 (Q = p^h + p) and h = 1 (Fermat form, Q = 2p, B_p = (p-1)!), and Corollary 5.1 (Q = d - 1).
- Example 5.2: G = x_1^3 + x_2^2 x_3 + x_2 x_3^2, B_4 = 6, L = T + (3/2)T^4, [2](T) = 2T - 21T^4.
- After Proposition 3.1: d <= u + p + 2 and the m + 3 new monomials.
- The case h = 3, p = 2: B_8 = 7!/(2!2!) = 1260, of valuation two.
Stienstra's theorem is cited at its pages (Theorem 1, pp. 907-908, and Section 3.9), with its hypotheses checked in the text for the
hypersurface case. The remark that the recurrence in Kawakami-Takamatsu-Yoshikawa's Example 6.7 should read N_{i-1} - N_i = 2^{h-i}
is a finding about a source, printed with its reason (the polynomial is not homogeneous for h = 3 as printed, and their stated values
agree with 2^{h-i}); kept. The equations and finite checks are in the workbench, now named in the authorship paragraph.

## 4. As short as the result allows
Eleven pages for the theorem, two propositions and an example. Removed:
- the title footnote on production;
- the closing "Method and availability" section's account of who wrote what when, of a separate partial attempt from the statement only,
  and of the dates and scope of the checks.
The complexity remarks after Propositions 3.1 and 4.2 are short and support the word "explicit"; kept.

## 5. Written for a first reading by a specialist
Section 1.2 gives the idea of the proof (Stienstra's logarithm, the truncated-logarithm lemma, the two steps) before the sections; the
example after the proof works the smallest case. Kept.

## 6. Credit and honesty
Artin-Mazur, Stienstra, Kawakami-Takamatsu-Yoshikawa (both papers, at their exact places), Batubara-Garzella-Pan,
Batubara-Garzella-Huang-Mellberg and the Stacks Project (by tag) are cited where used; the paper says that it is not the first
construction of unbounded heights over F_2 and does not give minimal dimensions. The author line, empty before, names GPT-6 Astra
(ChatGPT Pro mode), Claude Opus 5.5 at effort max and Claude Fable 5.2 at effort max (who rewrote the first section); the metadata's AI
systems now list Fable as well. A short "Authorship and license" paragraph says who found, wrote and checked what, where the programs are,
and once that no human has checked the paper.

## Build

pdflatex, 10 pages (posted version: 11); 0 overfull boxes, the largest 0.0pt (none over 2pt); no undefined reference; no error. Title in the TeX and in the metadata agree; every citation has its entry and every entry is cited. The diff against the posted text has 3 hunks, all intended. First and last pages rendered (build/pg-*.png, build/pglast-*.png) and looked at.
