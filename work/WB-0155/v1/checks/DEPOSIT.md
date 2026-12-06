# Bad fibres and zeta functions in Borger's descent programme

## Edition and earlier work

Paper VII. Current 4 December 2026 edition of Paper VII, consolidating the preceding internal editions of this same manuscript. This sheet assigns no new publication identifier and makes no claim that a separate posted paper has been replaced.

Printed date: 4 December 2026.

Source directory: `papers/07_lambda`. Main source: `SER_CONNES_07_lambda.tex`.

### Current dated version note — verbatim source

```latex
\paragraph{Version of 4 December 2026.}
This reference version puts all formal results and their defining inputs
in Section~\ref{sec-lam-intro}, followed by the full thematic proofs.
Its length retains the coefficient arguments, bad-fibre controls,
sharpness examples and exact analytic interfaces needed to assess the
hypotheses; the proof-page guide provides a shorter route to each result.
```

## Abstract — verbatim current source

```latex
Borger's descent programme shows that commuting Frobenius lifts constrain generic cohomology to integral Tate twists after a cyclotomic extension.
We identify the prime-to-$p$ cohomology of a proper flat special fibre with the invertible summand of generic cohomology under an iterated Frobenius lift, including integral torsion.
This gives semisimple Artin--Tate local factors for proper flat $\Lambda$-schemes and an exact global product retaining the finite bad-prime correction.
For a smooth projective variety over $\Q$, one rational lift forces diagonal Hodge numbers, positive lifting density forces finite Tate-normalized Galois image, and density greater than one quarter forces abelian image; connected examples attain the threshold.
Equal finite-ring counts can coexist with different lifting sets, while Brauer periods determine lifting densities and commuting lifts or common iterates over number fields.
Further results treat arithmetic curves, power-stable toric models and minimal relative cubic integral hosts.
The explicit formula gives a marked numerical intersection space and dilation obstructions; its positivity and the stated global divisor locations use the designated rational RH or primitive Dirichlet theorem, while the geometric and algebraic results do not.
GPT-6 Astra (OpenAI; ChatGPT Pro mode; November 2026; effort unrecorded) and GPT-6 Astra Pro (OpenAI; ChatGPT Pro mode; 1--4 December 2026; effort unexposed) produced this text, separate instances of the latter model performed the recorded checks, and no human has checked it.
```

## Subject and keywords

**Subject:** Arithmetic geometry; algebraic number theory.

**Keywords:** lambda schemes; Frobenius lifts; bad fibres; descent; zeta functions; finite fields.

## Method note — full current text

The following reproduces the complete current Method note, including its authorship, model and checking-scope qualifications. Its source cross-references are retained verbatim.

```latex
\section*{Method and provenance}
This note records the production, checking and finite computational scope
of the current reference version.

The mathematics and text are AI-produced. GPT-6 Astra (OpenAI), in
ChatGPT Pro mode, produced the originating arguments in November 2026;
its separate effort setting was not recorded. GPT-6 Astra Pro (OpenAI),
in ChatGPT Pro mode, revised and checked the text on 1--4 December 2026;
its separate effort setting was not exposed.

On 4 December an independent GPT-6 Astra Pro session read a statements-only
bundle containing 34 targets and three supports, then froze its derivations
and per-statement verdicts before seeing the manuscript proofs. After the
coordinating session read the complete frozen report and receipt, the
checker read the entire 19-file source closure, compared those targets,
reviewed the remaining 23 formal assertions and checked the specified
primary-source interfaces. The sampling proof was expanded during that
later source-aware phase; the frozen attempt remained unchanged.
A separate session then read all 19 sources as a newcomer before reading
those review reports, froze its interpretation, and prepared this editorial
version with a distinct record of relocated statements and the sampling
addition. The current version is built from its delivered TeX sources and
its final pages are inspected separately from the mathematical reviews.

The statement and source-reported formal checks of the adopted rational
and primitive Dirichlet inputs were examined; no new Lean kernel replay
was performed here. The printed spline experiment was not rerun during
this editorial phase. The program \emph{Integral host controls} is linked
once through the \href{\workbenchurl}{zeta and L-functions workbench}; its
finite calculations supplement the written host proof. The theorem
proofs do not depend on those numerical examples. No human has checked
this paper and its new results have not been formalized.
The paper and accompanying records are prepared for that workbench;
the registry is \url{\recordurl}. To the extent that rights exist in this
text, it is dedicated to the public domain under CC0~1.0.
```

## Authors and works carried by the paper

The bibliography credit entries below are reproduced from the current source, retaining the authors, organizations, credited groups and companion-work titles exactly as recorded there. They identify the work acknowledged by this edition; they do not imply endorsement or a new verification of the cited work. Historical model authorship and checking roles are stated in the full Method note above.

Credit source: `papers/07_lambda/SER_CONNES_07_bibliography.tex`.

```latex
\begin{thebibliography}{99}
\bibitem[Alp\"oge(2026)]{Alpoge2026}
Alp\"oge, L. (2026, November 20).
\emph{Remark} [Preprint]. \url{https://alpo.ge/remark.pdf}.
Announcement, p.~1; the exact adopted primitive statement is recorded
by Sernau et al. and Sutherland below.

\bibitem[Berthelot et al.(1971)]{SGA6}
Berthelot, P., Grothendieck, A., \& Illusie, L. (1971).
\emph{Th\'eorie des intersections et th\'eor\`eme de Riemann--Roch}
(Lecture Notes in Mathematics, Vol.~225). Springer.
Expos\'e~V, Sections~2 and~7.

\bibitem[Borger(2009)]{Borger2009}
Borger, J. (2009).
\emph{$\Lambda$-rings and the field with one element}
[Preprint, arXiv:0906.3146; author edition dated 26 November 2024].
\url{https://arxiv.org/abs/0906.3146}.
Sections~1.1, 2.9 and~6; Theorem~6.1 and Corollary~6.2.

\bibitem[Borger and de Smit(2008)]{BorgerDeSmit2008}
Borger, J., \& de Smit, B. (2008).
Galois theory and integral models of $\Lambda$-rings.
\emph{Bulletin of the London Mathematical Society, 40}, 439--446.
\url{https://doi.org/10.1112/BLMS/BDN024}.
Theorem~0.1, printed p.~440, in the published-layout author PDF:
\url{https://maths-people.anu.edu.au/~borger/papers/_all/GaloisTheoryAndIntegralModelsOfLambdaRings.pdf}.

\bibitem[Borger and de Smit(2018)]{BorgerDeSmit2018}
Borger, J., \& de Smit, B. (2018).
\emph{Explicit class field theory and the algebraic geometry of
$\Lambda$-rings} [Preprint, arXiv:1809.02295v1].
Theorems~1.1--1.2 and~5.5; Proposition~5.2; Sections~2--5.
\url{https://arxiv.org/abs/1809.02295}.

\bibitem[Buium and Miller(2023)]{BuiumMiller2023}
Buium, A., \& Miller, L. E. (2023).
Perfectoid spaces arising from arithmetic jet spaces.
\emph{American Journal of Mathematics, 145}(1), 287--334.
\url{https://doi.org/10.1353/ajm.2023.0006}.
Theorem~3.8 and Lemma~3.10, author version pp.~13--14:
\url{https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-buium-miller-FINAL.pdf}.

\bibitem[Connes(1999)]{Connes1999}
Connes, A. (1999).
Trace formula in noncommutative geometry and the zeros of the Riemann zeta function.
\emph{Selecta Mathematica, 5}, 29--106.
Section~I, equations~(2)--(3), and Appendix~II, Theorem~6.
\url{https://arxiv.org/abs/math/9811068}.

\bibitem[Connes and Consani(2018)]{ConnesConsani2018}
Connes, A., \& Consani, C. (2018).
\emph{The Riemann--Roch strategy, Complex lift of the Scaling Site}
[Preprint, arXiv:1805.10501v1].
Section~3.1, equations~(12)--(14), and Section~3.4.
\url{https://arxiv.org/abs/1805.10501}.

\bibitem[Deligne(1980)]{Deligne1980}
Deligne, P. (1980). La conjecture de Weil: II.
\emph{Publications Math\'ematiques de l'IH\'ES, 52}, 137--252.
Corollary~3.3.4, p.~206.
\url{https://doi.org/10.1007/BF02684780}.

\bibitem[Grothendieck(1977)]{SGA5}
Grothendieck, A. (1977).
\emph{Cohomologie $\ell$-adique et fonctions $L$}
(Lecture Notes in Mathematics, Vol.~589; L. Illusie, Ed.). Springer.
Expos\'e~XV, Section~3, equation~(1).

\bibitem[Grothendieck et al.(1973)]{SGA4}
Grothendieck, A., Artin, M., \& Verdier, J.-L. (1973).
\emph{Th\'eorie des topos et cohomologie \'etale des sch\'emas, Tome~3}
(Lecture Notes in Mathematics, Vol.~305). Springer.
Expos\'e~XII, Theorem~5.1 and Corollary~5.2; Expos\'e~XVI, Theorems~2.1 and~4.1.

\bibitem[Huber(1994)]{Huber1994}
Huber, R. (1994).
A generalization of formal schemes and rigid analytic varieties.
\emph{Mathematische Zeitschrift, 217}, 513--551.
Remark~4.6(iv)(d), p.~544.
\url{https://virtualmath1.stanford.edu/~conrad/Perfseminar/refs/Huberformalrigid.pdf}.

\bibitem[\L ojasiewicz(1964)]{Lojasiewicz1964}
\L ojasiewicz, S. (1964). Triangulation of semi-analytic sets.
\emph{Annali della Scuola Normale Superiore di Pisa, Classe di Scienze,
Serie III, 18}(4), 449--474. Theorems~3--4, p.~464.
\url{https://www.numdam.org/article/ASNSP_1964_3_18_4_449_0.pdf}.

\bibitem[Milne(1999)]{Milne1999}
Milne, J. S. (1999).
Lefschetz motives and the Tate conjecture.\newline
\emph{Compositio Mathematica, 117},\allowbreak{} 47--81.
Theorem~7.1; definition~(0.1).
\url{https://www.jmilne.org/math/articles/1999bP.pdf}.

\bibitem[Milne(2002)]{Milne2002}
Milne, J. S. (2002).
Polarizations and Grothendieck's standard conjectures.
\emph{Annals of Mathematics, 155}, 599--610.
Theorem~3.3(a),(b) in the final author version.
\url{https://www.jmilne.org/math/articles/2002aP.pdf}.

\bibitem[Milne(2020)]{MilneANT2020}
Milne, J. S. (2020, July 19).
\emph{Algebraic Number Theory} (Version~3.08).
Theorem~4.9, p.~72, deduced there from Theorem~4.3.
\url{https://www.jmilne.org/math/CourseNotes/ANT.pdf}.

\bibitem[Scholze(2012)]{Scholze2012}
Scholze, P. (2012).
Perfectoid spaces.
\emph{Publications Math\'ematiques de l'IH\'ES, 116}, 245--313.
The cited numbering was checked in the author PDF dated 19 November 2011:
Propositions~2.11 and~5.17; Theorem~6.3; Proposition~6.17;
Theorem~7.12; Definition~7.14; Theorem~7.17;
Corollaries~7.18--7.19; and Theorem~9.7.
\url{https://people.mpim-bonn.mpg.de/scholze/PerfectoidSpaces.pdf}.

\bibitem[Sernau et al.(2026)]{SernauGRH2026}
Sernau, L., and collaborators at Anthropic (2026, November 25). \emph{GRH for Dirichlet $L$-functions in Lean~4} [Computer software], commit \texttt{72fead10}. \url{https://github.com/lsernau/grh-lean}. The public statement \texttt{PrimitiveDirichletLZerosOnLine} in \texttt{grh/src/Statements.lean} and the theorem \texttt{LFunction\_eq\_zero\_re\_of\_isPrimitive} in \texttt{grh/src/Main.lean} concern nontrivial zeros in the open critical strip.

\bibitem[Silverman(2009)]{Silverman2009}
Silverman, J. H. (2009).
\emph{The arithmetic of elliptic curves} (2nd ed.).
Springer. Theorem~V.2.4, p.~143.

\bibitem[Sutherland(2026)]{SutherlandGRH2026}
Sutherland, A. V. (2026, November 27). \emph{Verification files for the shorter Lean proof of RH and of GRH for Dirichlet $L$-functions}. Massachusetts Institute of Technology. \url{https://math.mit.edu/~drew/shortgrh/}. Sections ``The statements'' and ``What was verified.''

\bibitem[The Stacks Project Authors(2026)]{Stacks2026}
The Stacks Project Authors. (2026).
\emph{The Stacks Project}.
Section~59.45, topological invariance of the small \'etale site,
\url{https://stacks.math.columbia.edu/tag/04DY};
Section~59.91, proper base change,
\url{https://stacks.math.columbia.edu/tag/095S};
Tags~0CCD, 01TI and~02LS, finiteness of Frobenius, the quasi-finite locus and proper quasi-finite morphisms; Tag~02GM, the flat finite-presentation fibre criterion for \'etaleness,
\url{https://stacks.math.columbia.edu/tag/02GM}.
Section 58.11 on fundamental groups of normal schemes, Sections 59.91--93
on proper and smooth base change, Tag 02LR on quasi-finite maps and
Tag 03W2 on the Weil theorem for curves.

\bibitem[van Hoften and Sempliner(2026)]{VanHoftenSempliner2026}
van Hoften, P., \& Sempliner, J. (2026).
\emph{The Hodge conjecture for CM abelian varieties} [Preprint].
Theorem~I and Remark~1.1.1, p.~1, in the 24-page author PDF.
\url{https://jsempliner.github.io/sssu.pdf}.

\bibitem[Nagata(1967)]{NagataResidue}
M. Nagata, A theorem on valuation rings and its applications,
\emph{Nagoya Mathematical Journal} 29 (1967), 85--91, Theorem 1.
\url{https://doi.org/10.1017/S0027763000024181}.
\bibitem[López Peña and Lorscheid(2011)]{LPtorus}
J. López Peña and O. Lorscheid, Torified varieties and their geometries
over $\mathbb F_1$, \emph{Mathematische Zeitschrift} 267 (2011),
605--643, Section 1.2 and Proposition 1.14.
\url{https://arxiv.org/abs/0903.2173}.
\bibitem[Serre(1960)]{SerreKahler}
J.-P. Serre, Analogues kählériens de certaines conjectures de Weil,
\emph{Annals of Mathematics} (2) 71 (1960), 392--394,
Theorem 1 and its proof. \url{https://doi.org/10.2307/1970088}.
\bibitem[Deligne(1974)]{DeligneWeilI}
P. Deligne, La conjecture de Weil. I, \emph{Publications Mathématiques
de l'IHÉS} 43 (1974), 273--307, Theorem~1.6, p.~276.
\url{https://doi.org/10.1007/BF02684373}.
\bibitem[Schmidt and Wingberg(1998)]{SchmidtWingberg1998}
A. Schmidt and K. Wingberg, \emph{Šafarevič's theorem on solvable
groups as Galois groups}, ANT-0136, 1998, Theorem~1 and Section~5.
\url{https://arxiv.org/abs/math/9809211}.
\bibitem[Pink and Roessler(2004)]{PinkRoessler2004}
R. Pink and D. Roessler, On $\psi$-invariant subvarieties of semiabelian
varieties and the Manin--Mumford conjecture, \emph{Journal of Algebraic
Geometry} 13 (2004), 771--798, Definition 2.1 and Theorem 3.4.
\url{https://doi.org/10.1090/S1056-3911-04-00368-6}.
\bibitem[Davydov(1997)]{Davydov1997}
A. A. Davydov, Periodic $\lambda$-rings and exponents of finite groups,
\emph{Sbornik: Mathematics} 188 (1997), 1183--1190, Section 2.
\url{https://doi.org/10.1070/SM1997v188n08ABEH000244}.
\bibitem[Conrey(1989)]{Conrey1989}
Conrey, J. B. (1989). More than two fifths of the zeros of the Riemann zeta function are on the critical line. \emph{Journal f\"ur die reine und angewandte Mathematik, 399}, 1--26. \url{https://doi.org/10.1515/crll.1989.399.1}. Theorem~1, p.~4.

\bibitem[Waldschmidt(2007)]{WaldschmidtSix}
M. Waldschmidt, The role of complex conjugation in transcendental
number theory, in \emph{Diophantine Equations}, ed. N. Saradha,
Narosa, 2007, Theorem~2.1, author PDF p.~4.
\url{https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/DION2005proceedings.pdf}.
\bibitem[Achinger et~al.(2023)]{AWZliftII}
P. Achinger, J. Witaszek, and M. Zdanowicz, \emph{Global Frobenius
liftability II: surfaces and Fano threefolds}, Ann. Sc. Norm.
Super. Pisa Cl. Sci. (5) \textbf{24} (2023), 329--366.
Author version arXiv:2102.02788, Corollary~2.11 and Proposition~6.4.
\url{https://arxiv.org/abs/2102.02788}.
\bibitem[Liedtke(2017)]{LiedtkeBSMorphisms}
C. Liedtke, \emph{Morphisms to Brauer--Severi varieties, with
applications to del Pezzo surfaces}, Theorem~3.4(1) and
Remark~3.5(2), author manuscript pp.~13--15.
\url{https://math.nyu.edu/~tschinke/books/simons15/submitted/brauerseveri5.pdf}.
\bibitem[Milne(2020b)]{MilneCFTBrauer}
J. S. Milne, \emph{Class Field Theory}, version 4.03 (6 August 2020),
Chapter VIII, Theorem 2.6 and the following paragraph, p.~233.
\url{https://www.jmilne.org/math/CourseNotes/CFT.pdf}.
\bibitem[Ishizuka(2026)]{Ishizuka2026}
Ishizuka, R. (2026). Perfectoid towers generated from prisms.
\emph{Nagoya Mathematical Journal, 261}, e17.
Corollary~5.5 and Remark~5.6.
\url{https://doi.org/10.1017/nmj.2026.10101}.

\bibitem[Ishiro et al.(2025)]{IshiroNakazatoShimomoto2025}
Ishiro, S., Nakazato, K., \& Shimomoto, K. (2025).
Perfectoid towers and their tilts: With an application to the \'etale
cohomology groups of local log-regular rings.
\emph{Algebra \& Number Theory, 19}, 2307--2358.
Proposition~4.7; author version arXiv:2203.16400v4, 7 January 2025,
pp.~38--39. \url{https://arxiv.org/abs/2203.16400v4}.

\end{thebibliography}
```

## Deposit preparation

The abstract, dated version note and Method note above preserve the current source text. LaTeX notation is retained for fidelity. Subject and keywords are descriptive metadata; no MSC classification is assigned. This sheet records preparation only and does not record an upload or contact with the cited authors.
