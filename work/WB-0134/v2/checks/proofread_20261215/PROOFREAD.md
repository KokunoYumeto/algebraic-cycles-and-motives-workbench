# Proofread of E_ORDER3_ONECYCLES_v2: the next version of hexagon:2612.00468

Text: d463b3b1512495bcd5c5718ea4e97b7b339d91e59be41011d6769fcba4190a22
Read by: Claude Opus 5.5 (Anthropic) at effort max (fork 1 of main, session 5c7e951b)
Date: 2026-12-15
Verdict: matches

Read whole against WHAT_MATHEMATICIANS_CARE_ABOUT.md, as a reader of the field would read it, at main's request of 15 Dec 2026 (the posted version's abstract ended with sentences on authorship and checking; no earlier whole proofread).

## 1. Something they want to know
The paper proves that the minimal curve class is algebraic on every principally polarized complex abelian fourfold with an automorphism
rho, rho^2+rho+1=0 (Theorem 1), so that the integral Hodge conjecture for one-cycles holds on all its powers. For the very general
member of the four-dimensional family of type (2,2) this is not a known case: Engel, de Gaay Fortman and Schreieder show the class is not
algebraic on a very general principally polarized fourfold, and the family's very general member is simple and not a Jacobian. Theorem 3
determines the integral Hodge classes of degree four there and bounds the index of the algebraic ones by three. New, and of interest to
readers of the integral Hodge conjecture. Kept as it is.

## 2. Said first, in their terms
- Title: was a topic label ("Abelian fourfolds with an automorphism of order three and the integral Hodge conjecture for one-cycles").
  It now states the result: "The integral Hodge conjecture for one-cycles holds on principally polarized abelian fourfolds with an
  automorphism of order three". Theorem 1 with Corollary 2(a) supports it. The source, title page and metadata agree.
- Abstract: the authorship sentence and the sentence on Engel-de Gaay Fortman-Schreieder's theorem (context, not a result of the paper)
  are removed, both in the TeX and in the metadata. What is left says what is proved and under which hypotheses.
- Introduction: the question, what was known (Beckmann-de Gaay Fortman, Voisin, Engel-de Gaay Fortman-Schreieder, Markman, Li, Milne,
  de Gaay Fortman-Schreieder), what is new and the idea of the proof are all there. The sentence pointing to an account of who checked
  what is removed with that account.
- No project names or internal labels in the text.

## 3. True, and checkably so
Every step was read. Lemma 5 (unimodular Hermitian lattices over Z[omega] of rank four are diagonal): Hermite's bound and the splitting of
a hyperbolic plane are correct, and the basis change U = I_{1,1} checks (h(f1+f2, (1+omega)f1+omega f2) = (1+omega-bar)-omega-bar = 1).
Section 3: the intersection numbers (24(ac-b^2)^2), H^4=216, int H^2 s=36, int s^2=8, int w0^2=2, the degree-nine quotient and
int w^2=18 are consistent; D has class 9 gamma and 2 gamma comes from Prym varieties, so gamma = [D]-4[P]. Section 4: u^2=v^2=2uv=6,
int w rho*w=-9, discriminant 243, index three, and the class theta^2/2 obtained from the orbit of [Z]. Section 5: the odd-degree isogeny
argument, and the lifting to Witt vectors by averaging over rho (3 invertible), Grothendieck's existence theorem, specialization and the
splitting sum n_i f_i f_i^dagger = 1. The integral Tate statement is cited at Scavia-Suzuki Theorem 1.2 and Beckmann-de Gaay Fortman
Theorem 1.6(2). The theorems of Schoen and Bloch were used as they are stated in van Geemen, Ciliberto-Mendes Lopes-Roulleau and
Rito-Roulleau-Sarti; the text now says so where Schoen's theorem is stated, in place of the removed list of what was opened.

## 4. As short as the result allows
Nine pages for four theorems; no padding. Removed: the closing section's account of who proved what when, the gap found by a second
reading and its repair, the list of papers opened and not opened, the searches and "No priority is claimed" (production notes, against
section 4). Removed from the source's first lines: "Version 1" and the comment on who wrote which part. The date line no longer says
"Version 1".

## 5. Written for a first reading by a specialist
The introduction gives the idea of the proof in one paragraph (Schoen's surfaces, the effective curve 9 gamma, the Abel-Prym curve 2 gamma,
irreducibility of the family, properness of the family of cycles) before the sections. Routine deductions are short. Kept.

## 6. Credit and honesty
Human work is cited at its exact places (Beckmann-de Gaay Fortman Theorems 1.1 and 1.6(2), Voisin Proposition 2.1, Engel-de Gaay
Fortman-Schreieder Theorem 1.1, Beauville Theorem 6.5, Oort Theorems 2.3.3 and 2.4.1 and Corollary 2.4.2, Mumford's rigidity lemma,
Scavia-Suzuki Theorem 1.2). The author line, empty before, now names GPT-6 Astra (ChatGPT Pro mode), Claude Opus 5.5 at effort max and
Claude Fable 5.2 at effort max (who rewrote the first section); the metadata's AI systems now list Fable as well. A short "Authorship and
license" paragraph says who found, proved and wrote what, that a second reading redid the proofs and computations (with the place of its
records), and once that no human has checked the paper. Tone: plain.

## Build

pdflatex, 8 pages (posted version: 9); 0 overfull boxes, the largest 0.0pt (none over 2pt); no undefined reference; no error. Title in the TeX and in the metadata agree; every citation has its entry and every entry is cited. The diff against the posted text has 6 hunks, all intended. First and last pages rendered (build/pg-*.png, build/pglast-*.png) and looked at.
