# Odlyzko's original class-number estimate: primary-source check

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 3 December 2026.

## Source actually opened

A. M. Odlyzko, *Some analytic estimates of class numbers and discriminants*, Inventiones Mathematicae **29** (1975), 275–286, DOI 10.1007/BF01389854.

The author's publications page links to DigiZeitschriften article ID `GDZPPN002091909`. Its old landing links currently return 404. The complete original volume is available at:

https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0029/PPN356556735_0029.pdf

Downloaded PDF: 24,885,011 bytes; SHA256 `0cdf7206ee385e3bfd17bbbfcf3a98800d9b437bdafe888f98625d75af7cb274`. The temporary file is `/tmp/odlyzko1975_volume29.pdf`; it is excluded from delivered material. This is the complete 299-page volume. The article occupies PDF pages 288–299; printed page p corresponds to PDF page p+13. I visually read printed pages 275–279 and 283–286, including the complete section 4 proof and the statement of Theorem 2. This was an actual original-scan read, not a secondary quotation or an indexed snippet.

## Exact theorem and its scope

Theorem 2, printed p.279, concerns a totally imaginary quadratic extension K/k with k totally real. Put m = [k:Q], so [K:Q] = 2m. It gives effective positive constants c and delta, independent of K, for which

\[
 h(K)>\frac{c}{m g(m)}(1+\delta)^m.
\]

Here g(m)=1 when k is obtainable from Q through a tower of normal extensions, and g(m)=m! otherwise. The theorem permits g(m)=m in the latter case under Artin's conjecture or GRH. The paragraph following the theorem obtains an effective bound on m in terms of h(K) in those applicable cases. The introduction and this paragraph distinguish the low-degree effectivity issue in Stark's older finite-degree theorem from the exponential degree bound itself.

The theorem's printed GRH wording is global. Its proof identifies the particular analytic zero needed, so the strengthened use must be justified from that proof rather than silently reading a more specific hypothesis into its statement.

## Proof input that the new CM theorem supplies

Section 4, printed p.283, fixes n=[k:Q], writes D_K=D_k^2 f with f a positive integer, and defines the nontrivial quadratic Hecke character chi by

\[
 \zeta_K(s)=\zeta_k(s)L(s,\chi).
\]

The parameter beta_1 is the possible real exceptional zero of L(s,chi) in the interval ending at 1, or its left endpoint

\[
 \beta_1=1-\frac1{4\log D_K}
\]

when no such zero exists. Equations (4.1) and (4.2) provide the class-number lower bound in terms of 1-beta_1, D_k, f, and zeta_k(sigma_1). The field-class or Artin/GRH input enters at the end of p.283 through a lower bound for 1-beta_1. The subsequent Lemmas 2 and 3, equations (4.4)–(4.8), and the passage to the exponential estimate (4.9) on pp.284–285 are analytic estimates for the totally real field k. They carry the previously supplied scalar factor unchanged.

The supplied Axiom Math manuscript, `RH_AND_AFTER/generalizations/2611.01389/erh-preprint/sections/introduction.tex`, theorem label `thm:intro-cm`, explicitly gives zero-freeness of zeta_K to the right of one half for every CM K; the statement is also deduced in `sections/scope.tex`, proposition `prop:central-ray`. I freshly read those primary statements and the factorization proof in the scope section. The introductory subsection on inputs explicitly names the averaged Colmez formula and the two published Brumer–Stark theorems used in its Lean deduction. This read verifies its stated scope; it is not a new verification of that entire external proof.

Apply that CM result to K in the displayed factorization. The exceptional interval lies strictly to the right of one half, so there is no exceptional zero of L(s,chi) there. Thus beta_1 has the stated endpoint value. Set x=D_K^(1/(2n)). Since log x <= x/e,

\[
 1-\beta_1=\frac1{4\log D_K}
 =\frac1{8n\log x}
 \geq\frac{e}{8n}D_k^{-1/n}f^{-1/(2n)}.
\]

This is the input at the end of p.283 with g(n)=1 and an effective absolute constant. Inserting it in (4.1)–(4.3), then following the printed analytic estimates (4.4)–(4.9), yields effective c>0 and A>1 with

\[
 h(K)\geq \frac{c}{n}f^{1/2-1/(2n)}A^n
\]

for all sufficiently large n, which is exactly the range used in the exponential degree argument. Dropping the factor f^(1/2-1/(2n)) >= 1 and decreasing c handles the finitely many remaining degrees, using h(K)>=1. Consequently the effective degree bound in terms of h(K) applies to every CM field with this currently supplied CM zeta theorem. The exact zero-freeness input used here is that for the **CM field K**; the cited theorem explicitly covers it.

Wong's primary proof in *Stark's class number conjecture* (Bull. Aust. Math. Soc.106 (2022), 288–300), pp.293–294, equations (3.3)–(3.5), repeats this argument for the relative class number and explicitly cites Odlyzko pp.284–285 at the amplification step. I also opened that primary text through its author-hosted PDF. Its section5 on p.299 states the consequence under absence of exceptional zeros for CM zeta functions. The separate incidence reviewer has the precise relative-class-number version and its present application; this report records the original Odlyzko check rather than substituting a secondary theorem description.

## Delivery boundary

Only this source-check note, citation, locator and digest are delivered. The external scanned volume and its reading images stay outside the output tree.
