# Review of Hexagon 2611.01439, versions 1–2, and revision 3

Reviewer and reviser: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 3 December 2026. The review began from the attached v1 and was updated against the exact currently public v2 before a new source was written. The v2 source was downloaded from `https://hexagonmath.org/src/2611.01439v2`; its SHA-256 is `0dbdf5228af546a0402b61f5037a07ff0609e6f632d5313bd86f8da5bd3e8caf`. The public v2 adds the Marseglia and Silverberg–Zarhin context; its statements and proofs agree with v1. The delivered diff is against v2, not the superseded attachment.

## Verdict

The exact divisor/radical formula and the three explicit examples are correct. Every one of the fifteen original numbered results and its proof has been checked. The new source-correction Remark6.1 has also been separately checked, giving sixteen numbered results in v3. The original paper's reduction from a bounded-degree assertion for CM fields to a descent bound was also correct, but its continued reliance on an unproved class-number premise is outdated in the precise setting supplied with this task. Axiom Math's CM zeta theorem supplies the exceptional-zero exclusion needed in Odlyzko's original proof. The revised Proposition 7.2 proves an effective uniform common multiple

\[
 n_{\min}\mid n_0\mid B(H,d),\qquad
 B(H,d)=2Hd\operatorname{lcm}(1,2,\ldots,C(H)),
\]

where the effectively computable integer C(H) bounds the degrees of CM fields of class number H. The proof gives the exact analytic substitution and deals explicitly with the finitely many degrees below the effective large-degree threshold. It asserts no sharp value and no numerical constant that has not been computed.

The new version also gives an explicit map relating the fixed-variety descent problem in Marseglia to the geometric-isogeny problem here, updates the abstract and the prime-half-degree consequence, and records the actual model checks. The title, empty author line, CC0 dedication, workbench links, historical model credit and current public context are preserved.

## Main deductions, checked in full

### Theorem 1.1: divisor reduction

A transported Frobenius beta at exponent n satisfies an equality of positive powers with the fixed central alpha. This uses a common finite field over which the geometric quasi-isogeny is defined, so it is an equality inside D, not just equality of slopes. Choose Bezout coefficients for gcd(n,n0); beta and alpha commute because alpha is central. The resulting product with potentially negative exponents has a positive power equal to a positive power of alpha. That proves integrality and the Weil absolute values, allowing the compatible-element lemma to realize it at the gcd exponent. Minimality then gives n_min | n0. Reduced norm sends beta to K and raises a central scalar to its d-th power; the same power identity therefore gives a central model at exponent dn. Proposition 4.1 implies n0 | dn, proving n0/n_min | d. The proof does not silently assume that every admissible exponent is a multiple of n_min.

The root reviewer's statement-only reconstruction of this theorem was sealed before access to the posted proof. Its file and digest are recorded separately. I read and checked that reconstruction after my own proof review. This is a genuine separate same-model reproof of this theorem; my own proof read is a targeted check.

### Theorem 1.2: radical test

A subfield of D containing K has degree at most d over K, so any root of unity in it has cyclotomic degree at most M=[K:Q]d. The chosen exponent b kills all such roots. Finiteness of b is justified by phi(m)^2/m >= 1/2, hence m <= 2M^2 when phi(m) <= M. A Frobenius at n0/t gives beta^(tb)=alpha^b. Conversely an irreducible radical factor supplies a field L with a distinguished root; the condition [L:K] ind(D tensor L)=d is exactly the field-embedding criterion, not merely a local necessary condition. Once embedded in D, the compatible-element lemma gives the correct geometric class and dimension. The linear factor at t=1 proves nonemptiness. The scalar-extension index is the least common multiple of the local invariant denominators, by the local restriction formula and global period=index. There are no omitted real-place obstructions because L contains the CM field K. The ratio of any two compatible central Frobenius numbers at n0 is a root of unity in K, so alpha^b is independent of its choice.

The root's sealed statement-only reconstruction also covers this theorem and passes the subsequent targeted comparison. It did not cover the explicit numerical examples; no such check is claimed for it.

### Theorem 1.3: the exponent-nine counterexample

For K=Q(sqrt(-23)), put omega=(1+sqrt(-23))/2 and eta=2-omega. The exact identities N(eta)=8, (eta)=p^3 and gamma=8 eta give (gamma)=p^6 pbar^3, N(gamma)=512 and trace 24. The slopes are 2/3 and 1/3, hence the local division invariants have denominator three. Unequal conjugate valuations keep the field and the division index stable under every positive power, proving geometric simplicity and dimension three.

The Minkowski argument gives class number three, not just a class of order three. The root-of-unity lemma in subfields of D is checked for every possible cyclotomic degree dividing six. The quadratic cyclotomic fields are excluded by compositum degree; Q(zeta_7) and Q(zeta_9) have quadratic subfields Q(sqrt(-7)) and Q(sqrt(-3)), respectively, which exclude the remaining orders. For a model at exponent e, reduced norm first forces 3 | e. Writing e=3k then gives beta^3=±gamma^k. In either Q_2 completion the right side is a cube: its valuation is divisible by three, and cubing is bijective on the 2-adic units. A degree-three division algebra cannot contain the quadratic factor of X^3-c^3, so beta is central. The ideal-class condition now forces 3 | k, hence 9 | e. All multiples of nine occur by extension.

This confirms the precise error in Thakur 2020, Proposition 2.9. Its ideal-principalization construction can produce the ordinary elliptic Weil number eta at exponent three, with polynomial T^2-3T+8. The required geometric threefold has slopes 2/3 and 1/3 and dimension three. The exact Honda–Tate dimension calculation, not an asserted categorical contrast, is the counterexample. Definitions 2.1 and 2.3 and Propositions 2.4 and 2.9 were read in the original current arXiv source.

### Proposition 1.4: maximum lowering

For Q(sqrt(-2)), alpha=3(1+sqrt(-2)) has norm 27, trace 6 and valuations 1 and 2 at the two primes above three. Its cube-root extension is totally ramified of degree three at both completions, which kills the Brauer invariants. The resulting field embeds in the degree-three division algebra and supplies a three-dimensional Honda–Tate class over F_3 with polynomial T^6-6T^3+27. The central denominator obstruction gives n0=3, whereas exponent one is realized. The proof distinguishes the finite-field endomorphism field of the root from the geometric division algebra by the actual centralizer and scalar-extension calculations.

### Proposition 1.5: the sextic example

The substitution z=theta(1-theta) gives the cubic z^3-6z^2+8z-2 with three real roots in the stated intervals. Each quadratic T^2-T+z has negative discriminant, proving the sextic field is CM and irreducible. The order discriminant is -503792=-2^4·23·37^2. A quadratic subfield's discriminant cubed would divide the field discriminant and hence this order discriminant; the resulting bound excludes every quadratic field.

Minkowski gives a class representative of norm less than 23. The two primes above two are principal because theta and 1-theta have norm two and the exact unit relation supplies the complete factorization of (2). The mod-three factors are irreducible cubics, so the primes there have norm 27. The explicit roots modulo 5 and 19 and the elements of norms 5 and 19 principalize the remaining small primes. All other primes below 23 have no linear factor; their higher powers have norm at least 25. Thus h_K=1 without reliance on a class-group black box or classification table. The identities pi pibar=3 and N(pi)=27 give alpha=3 pibar with slopes 1/3 and 2/3 and residue degrees three. Both local Brauer invariants vanish. The absence of proper CM subfields keeps every power's center equal to K. Integrality of the valuations then gives n_min=3. Both arithmetic programs were rerun, including the characteristic polynomial, discriminant, unit relation, modular factorizations and norm identities.

### Proposition 1.6: prime half-degrees

For a primitive CM field of degree 2 ell, the normal-closure permutation group is faithful and transitive, with central fixed-point-free complex conjugation. An order-ell element has two ell-cycles: conjugation must move the first cycle to a distinct one because ell is odd. Chebotarev gives two unramified primes of residue degree ell. Principalizing p^t and taking the explicit quotient by its conjugate constructs an integral Weil number with valuations 2t(ell-1) and 2t. A positive power generates the full CM field because no proper imaginary quadratic subfield is present. The residue degree cancels the slope denominator in both Brauer invariants, giving geometric division index one. Any model has integral valuations n/ell and n(ell-1)/ell, so ell | n_min | 2 ell h_K. The revised consequence applies the now proved B(H,1), giving ell <= B(H,1). The construction and the Chebotarev step are unchanged.

## Additional source correction: Thakur Proposition 1.2

The root referee noticed a second, distinct error while reading the exact original §1.1. I opened the source independently at the asserted equivalence and checked the theorem-counter definitions: it is Proposition 1.2, followed by the unnumbered absolute-simplicity sentence. Both assert that simplicity is equivalent to preservation of the Frobenius field. The correct base-change multiplicity is

\[e_N=[\mathbf Q(\pi):\mathbf Q(\pi^N)]\operatorname{ind}(D_\pi)/\operatorname{ind}(D_{\pi^N}).\]

Raising each Frobenius conjugate to its N-th power makes every conjugate of pi^N occur [Q(pi):Q(pi^N)] times, multiplied by the original division index. Dividing by the multiplicity in the simple Honda–Tate characteristic polynomial proves the isogeny to the e_N-th power of the pi^N variety. Simplicity is exactly e_N=1, and geometric simplicity requires this for all N. For the existing beta example, the degree/index pair changes from (6,1) to (2,3) at N=3, so e_3=1 although the field drops. Its cube variety is already proved geometrically simple. This is a counterexample to both source assertions.

The derivation was written by root and separately targeted checked by this reviewer before insertion. It is not labeled a blind reproof. The final Remark6.1 contains the full calculation and cites DKRV §3.4's first proposition and Thakur Proposition1.2 at their actual locators. The former Lemmas6.1–6.3 become6.2–6.4 by numbering only. See checks/BASE_EXTENSION_CRITERION_SOURCE_ISSUE.md and the root's full referee.

## Auxiliary results

Lemma 3.1 was checked with all local places and the dimension formula. K is contained in Q(x) by the power identity; the centralizer over that field has the correct restricted Brauer class and index d/[L:K]. Equal dimensions prevent an unintended power of a geometric factor after extension.

Proposition 4.1 gives successive obstructions: integral valuations, the order t of the resulting ideal class, and the order s of the totally positive unit in the quotient by unit norms. That quotient has exponent at most two because norms of real units are their squares. The central exponent is ats and all its positive multiples occur. The converse construction uses Kronecker's theorem to pass from equal ideals and archimedean absolute values to an exact power identity. The denominator calculation gives a | d lcm f_v and hence n0 | 2 h_K d lcm f_v. Corollary 4.2 correctly specializes to a split imaginary quadratic center; the positive rational unit obstruction vanishes.

Lemma 5.1's simple-module dimension is rdc over K, where r=[L:K] and c=ind(D tensor L). Rank-one over D forces rc=d, and conversely that dimension gives the required embedding. The appearance of the opposite algebra in a choice of left/right module is harmless here because the embedded field is commutative; the proof explicitly supplies the centralizer Brauer class.

Lemmas 6.1–6.3 supply exactly the class group, cyclotomic and local cube inputs used above. Proposition 7.1 correctly uses the common decomposition subgroup only for an abelian center. Its elements fix all primes above p; the quotient sigma(alpha)/alpha is an algebraic unit of absolute value one, and some power is therefore fixed. Stability of the generated center forces the subgroup to be trivial. Thus p splits completely, a=d and n_min | n0 | 2h_Kd.

## The new Proposition 7.2 and its primary sources

Write k=K^+, m=[k:Q], D=|disc(k)| and Delta=|disc(K)|=D^2 f. The exact factorization is zeta_K=zeta_k L(s,chi), for the quadratic Hecke character of K/k. The supplied Axiom Math paper, Theorem 1.4 (CM case), excludes zeros of zeta_K with real part greater than one half. On the exceptional real interval, zeta_k is finite; consequently L(s,chi) has no exceptional zero. This uses the theorem for the CM field K itself and does not infer a theorem about arbitrary Hecke or Artin L-functions.

Odlyzko's parameter is therefore beta_1=1-1/(4 log Delta). With x=Delta^(1/(2m)), log x <= x/e gives

\[
 1-\beta_1\ge {e\over8m}D^{-1/m}f^{-1/(2m)}.
\]

This is the input at the bottom of printed p.283 with Odlyzko's factor g(m)=1. His equations (4.1)–(4.3) lead into the analytic estimates (4.4)–(4.9), which give effective c>0, a>1 and m0 with h_K >= c a^m/m for m >= m0. The remaining f-factor is at least one. A rational lower bound on c and on a, followed by the eventual monotonicity of a^m/m, makes an effective terminating degree bound. All degrees below m0 are explicitly included; no effective classification of fixed-degree CM fields is assumed. The central-exponent divisibility then proves the stated common multiple.

The original Odlyzko scan was actually obtained and visually read at printed pp.279, 283–285, PDF pp.292, 296–298 of the complete original volume. The sibling review also read pp.275–279 and 283–286 and supplied its independent source-check note. Wong's primary proof of Theorem 3.1, pp.293–294, equations (3.3)–(3.5) and the following paragraph, was opened through the cached author-hosted PDF and checked independently by root. The root's targeted analytic review was recorded before insertion of the new proposition. Axiom Math's primary statement, literature-input paragraph and public version were read; its full Lean development was not rerun. These sources are cited in the paper with those exact scopes.

## Literature, credit and exposure

SOURCES.tsv records all fifteen original references and the two new primary references, with precise locators, URLs, actual local copies and digests where obtainable. The Wong cached source has no invented local-PDF digest: an unsuccessful Cambridge download was HTML and is explicitly not counted as a PDF. The original Odlyzko volume stays outside the output tree.

The current public Hexagon version and current Thakur arXiv version were checked. Marseglia's exact fixed-variety criterion was read in the source section “Field of definition”; its map to the present problem sends a subfield model to its geometric isogeny class. In the geometrically simple ordinary specialization the Brauer invariants vanish, so d=1 and Proposition 4.1 gives n_min=n0. Silverberg–Zarhin's level-structure and polarization hypotheses were checked, and no unrestricted descent theorem is attributed to them. DKRV's enumeration/base-change sections, Brooks–Jetchev–Wesolowski's positive-unit quotient, Milne's precise arithmetic theorems, the Stacks centralizer statements, and Tate's original sign and dimension formulas were opened. The Grothendieck attribution was compared with the supplied authoritative transcription of cote 15, scan 100, and its reading notes, including the unresolved superscript in a nearby handwritten formula; the paper does not base an arithmetic identity on that uncertain glyph. Its present weight-one problem is linked to the stated Frobenius realization question without claiming to settle the wider question.

The original proof review, computation replay, the root's blind reconstruction of Theorems 1.1–1.2, the separate targeted check of the new analytic argument, and the root's subsequent exposed full referee read are different events. CHECK_EVENTS.tsv keeps them separate. The original historical Claude and same-model checks are preserved as historical credit, not relabeled as checks carried out today. The theorem statements of the examples were not independently reconstructed blind in this review; their complete proofs and computations were targeted checked. No human review or new formal verification is asserted.

## Build and presentation

The standalone source has an inline bibliography. The normal pdflatex command initially failed because this environment lacked a cached format. The supplied build helper then created a local format and made three passes successfully. The final build record gives the precise source and PDF hashes, engine, page count and warnings. Every page of the final PDF is rendered and visually inspected; the reading checks the prose and the mathematical layout, not merely the existence of image files. No third-party PDF, source text or scan is included in this review folder. The complete revised source, PDF, change note, actual diff against public v2 and build instructions are in next_version/.

A next version is in next_version/: version 3 proves the effective uniform common multiple using the precise CM zeta theorem and Odlyzko estimate, corrects Thakur Proposition1.2 by the exact base-extension multiplicity and an explicit threefold, and updates consequences, context and check provenance.
