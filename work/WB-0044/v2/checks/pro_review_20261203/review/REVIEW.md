# Review of E_IIIA_03_INCIDENCE

**Text reviewed:** hexagon:2612.00003v1, *Integral autoduality for Murre's incidence correspondence: a characteristic-five obstruction*. **Reviewer:** GPT-6 Astra (OpenAI), ChatGPT Pro mode, worker `/root/review_incidence`, 3 December 2026. **Inputs:** the complete posted source, the original source, `ITEM.md`, `CHANGES.tsv`, all fourteen hunks of `changes.diff`, and the cited primary sources at the locators recorded in `SOURCES.tsv`.

## Decision

The main theorem and every numbered proof survive the renewed review. The fourteen supplied diff hunks do not change a mathematical statement, hypothesis or proof. They add the title disclosure, shorten the abstract's provenance, revise the closing provenance and remove verification claims from bibliography prose. Thirteen hunks are accepted. Hunk 03 needs a specific attribution correction: “the same model in the same mode” follows a sentence naming Claude, although the original and the public record identify GPT-6 Astra as the model responsible for the 30 November primary-source and renewed proof checks. The revision names that model explicitly and retains the distinct Claude check.

Two contextual claims also required a more precise explanation under the user's instructions. The revised text now writes the actual surjection from the universal regular representative to Saito's incidence quotient. It also proves the failure of universally trivial rational zero-cycles by the Albanese image of the generic point. These additions were targeted-checked by the separate root worker before insertion; their complete proofs and check record are in `checks/CONTEXT_AND_ATTRIBUTION_CHECK.md`.

The revised source is a complete standalone next version. Its theorem and all six numbered assertions have the same scope as the posted paper. It has been built and all ten PDF pages have been inspected. This review does not itself certify a newly completed statement-only independent reproof of the whole theorem: the parent worker's initial reconstruction was explicitly an outline. That distinction is preserved in the check records, rather than importing a completed-check label from earlier runs.

## The theorem and the exact obstruction

Let \(F=\mathbf F_5(a_0,\ldots,a_6)\), \(K=F^{\mathrm{perf}}\), \(k=\overline K\), and let \(A/K\) be the Jacobian of the smooth projective model of
\[
y^2=x^7+a_6x^6+\cdots+a_0.
\]
The second algebraic representative \(B=\operatorname{Ab}^2(A/K)\) exists and base changes as used in the paper. The assertion is that no isomorphism \(\rho:B_k\to B_k^\vee\) induces the exact integral incidence homomorphism \(I_Z=u_Z^\vee\rho u_Z\) for every normalized integral family of codimension-two cycles with an abelian parameter variety. The obstruction keeps the actual incidence divisor. It does not impose that \(\rho\) descend to \(K\), and the proof does not need such descent.

The proof uses the \(K\)-defined translation family of the Abel curve to obtain \(u:A\to B\) and \(I_Z=-2\lambda_A\). Under the purported compatibility, the composition \(u_k^\vee\rho u_k\) is therefore an isogeny. It follows at this point that \(u\) has finite kernel. Proposition 2.3 gives \(\dim B\le3\), so \(u\) is an isogeny. The degree equation gives \((\deg u)^2=2^6\), hence \(\deg u=8\). The same composition puts \(\ker u\) inside \(A[2]\). Since \(u\) is defined over \(K\) and 2 is invertible there, this kernel is a Galois-stable three-dimensional subspace of the six-dimensional \(\mathbf F_2\)-module \(A[2](k)\). That module is irreducible, yielding the contradiction.

It matters that finite kernel is inferred from the assumed factorization through \(\rho\); the calculation of \(I_Z\) alone is not being used as an unproved assertion about the rank of \(u\). It also matters that the kernel descends because \(u\) does: the proof permits a geometric \(\rho\).

## Proof-by-proof review

### Lemma 2.1: monodromy of the coefficient family

Achter–Pries, Theorem 3.4 and Corollary 3.5, provide full symplectic monodromy for the hyperelliptic moduli problem at odd primes distinct from the characteristic. The version used was opened in the arXiv source, including its proof and hypotheses. The coefficient-family passage in the paper was checked separately: marking one Weierstrass point is finite étale, and the monic-septic parameter scheme maps to the marked stack as the quotient by
\[
G=\{(b,a,c):a,c\ne0,\ c^2=a^7\}.
\]
The parameterization \((a,c)=(s^2,s^7)\), with inverse \(s=c/a^3\), proves that its multiplicative part is connected. Together with the translation parameter this gives a connected affine group. The resulting smooth atlas has geometrically connected fibres, so the passage to the coefficient family retains the connected geometric monodromy group. A finite extension changes the Galois group by a finite-index subgroup and does not change the connected Zariski closure. Perfection is a universal homeomorphism, and Stacks Tag 04DZ gives the requisite étale invariance. No assertion about an arbitrary specialization preserving this full monodromy is made.

### Lemma 2.2: the primitive symplectic summand

The contraction map and wedge-with-symplectic-form map satisfy \(cL=2\operatorname{id}_V\). The rewritten exact-arithmetic checker independently verifies this identity on the six standard basis vectors, the rank six of \(L\), and the dimension fourteen of \(P=\ker c\). Over \(\mathbf Q_\ell\), the factor 2 is invertible even before the chosen odd-prime convention is imposed.

The displayed weights account for all fourteen dimensions: eight weights \(\pm\varepsilon_1\pm\varepsilon_2\pm\varepsilon_3\) and six weights \(\pm\varepsilon_i\). All weight spaces have dimension one. The symplectic Weyl group is transitive on each of the two sets, and the explicit root operator in the proof connects them nontrivially; its opposite connects back. An invariant subspace contains a torus weight vector and hence all weight spaces. This proves irreducibility. The standard six-dimensional summand is irreducible, and different dimensions distinguish the two representations. Contraction and wedge show preservation by symplectic similitudes with the displayed Tate twists. The argument establishes the exact form used by the paper rather than merely citing the dimensions.

### Proposition 2.3: the unconditional dimension bound

The delicate source input is ACMV, *A functorial approach to regular homomorphisms*, Lemma 4.7 and Proposition 5.1 for a miniversal cycle, and §8.1/Proposition 8.2 for the chosen-prime realization. Both the published PDF and arXiv source were opened at these places. One chooses an odd \(\ell\ne5\) not dividing the nonzero integer induced by the miniversal family. The paper needs the resulting rational injection \(V_\ell B\hookrightarrow H^3(A_k,\mathbf Q_\ell(2))\). It does not need an isomorphism on every prime-to-five torsion group. Poincaré duality gives the stated quotient \(H^3(A_k,\mathbf Q_\ell(1))\twoheadrightarrow H^1(B_k,\mathbf Q_\ell)\).

The geometry and cycle descend to a finite stage of the perfect closure and spread over a nonempty open subset of a finite Frobenius pullback of the coefficient space. Smooth proper base change and the compatibility of the Bloch map with correspondences, ACMV Proposition A.23, make the cycle action a morphism of lisse sheaves. The Lefschetz and primitive pieces spread as well. If the primitive representation occurs in the generic quotient, its restriction maps injectively there by irreducibility. The rank of a morphism of lisse sheaves is locally constant, so it remains injective at the chosen ordinary closed fibre. This is the required link between generic monodromy and the special Frobenius calculation; a mere dimension comparison would not suffice.

For \(C_0:y^2=x^7-x\) over \(\mathbf F_5\), the polynomial is squarefree and the Hasse–Witt matrix has rows \((0,0,1),(0,3,0),(1,0,0)\), with determinant 2. The supplied checker and the fresh checker both reproduce it. Achter–Howe §§2.5 and 3.1 were read to fix the coefficient and semilinearity conventions. Since this computation is over the prime field and only invertibility is used, transposition or Frobenius convention does not change the conclusion. Thus the ordinary locus is nonempty and open and meets the spreading open subset.

At an ordinary finite-field fibre, \(H^1(A)\) has slopes \(0,0,0,1,1,1\). Consequently \(H^3(A)(1)\) has slopes \(-1,0,1,2\), with multiplicities \(1,9,9,1\). The Lefschetz piece has only slopes 0 and 1, each with multiplicity three. The primitive piece therefore contains the slope \(-1\), explicitly the eigenvalue \(\alpha_1\alpha_2\alpha_3/q\) for the three unit roots. Milne's Frobenius integrality theorem excludes that eigenvalue from the cohomology of an abelian variety. Thus the fourteen-dimensional representation cannot occur in the quotient and \(2\dim B\le6\).

The alternative dimension paragraph under the incidence assumption was also checked. The miniversal family induces \([r]\), so its incidence form is \(r^2\rho\). The projection-formula pairing is the one in ACMV, *Decomposition of the diagonal…*, §12.3.1, diagram (12.3), p. 65. That diagram precedes the stronger hypotheses introduced later in §12.3.2 and can be used here. Nondegeneracy makes the cylinder map injective, and the same ordinary-fibre exclusion applies. This alternative is not needed to make the unconditional Proposition 2.3 valid.

### Lemma 3.1: the integral translation calculation

The Abel embedding uses the rational point at infinity. Hyperelliptic involution proves \(-D=D\). The addition map \(C\times C\to W_2=\Theta\) has generic degree two: the symmetric square maps birationally to \(W_2\), and ordering a generic pair gives degree two. Milne, *Jacobian Varieties*, Theorem 5.1 and Corollary 5.5, justify these facts. Therefore \([D]*[-D]=2[\Theta]\) as an integral cycle.

The intersection calculation was checked without assuming unspecified generic transversality. The automorphism \((t,s,x)\mapsto(x-t,x-s,x)\) carries the two incidence conditions to \(D\times A\times A\) and \(A\times D\times A\). Their intersection is the smooth expected-dimensional \(D\times D\times A\), with multiplicity one. Pushing forward produces \(2d^*[\Theta]\), where \(d(t,s)=s-t\). Normalizing the family removes the two axis restrictions, so its divisor correspondence is
\[
2(d^*[\Theta]-p_1^*[\Theta]-p_2^*[\Theta]).
\]
Restriction in the convention stated in §1.1 yields \(-2\lambda_A\). The fresh exterior-algebra computation independently recovers all six mixed coefficients, each of absolute value 2. This tests the cohomological sign and factor while the proof supplies integral cycle multiplicity.

### Lemma 4.1 and Theorem A: the finite obstruction

The seven algebraically independent roots have invariant field generated by their elementary symmetric functions, giving Galois group \(S_7\). Perfection leaves this finite separable Galois group unchanged. The branch-point divisor classes yield
\[
A[2](k)\simeq\mathbf F_2^7/\langle(1,\ldots,1)\rangle
\simeq\{x:\textstyle\sum x_i=0\}.
\]
The proof checks that the full sum is the only relation: a square in the quadratic function field that lies in \(k(x)\) is either a square in \(k(x)\) or \(y^2\) times a square there. Valuation parity at the seven finite branch points leaves only the empty and full subsets. Because seven is odd, every quotient class has a unique even-weight representative.

Every nonzero even-weight vector has both a zero and a one coordinate. Subtracting its image under the transposition of those positions produces a vector of weight two. Permutations of such a vector span the full even-weight space. The fresh checker tests this generation for all 63 nonzero vectors; the argument proves irreducibility uniformly. In the main theorem the finite subgroup forced by degree eight would have dimension three over \(\mathbf F_2\), contradicting that irreducibility. The degree identities and étaleness conditions were checked against Milne, *Abelian Varieties*, Proposition 8.1 and Theorems 8.2 and 11.1.

## Literature, credit and scope

All ten cited primary sources were opened at the listed locators. The proof uses Beauville's incidence formalism, Saito's incidence Picard construction, ACMV's algebraic-representative and realization theorems, Achter–Pries monodromy, Achter–Howe's matrix conventions, Milne's standard abelian/Jacobian results and étale invariance from the Stacks Project. These are credited as inputs, not claimed as new results.

Fresh searches on 3 December covered incidence autoduality, algebraic representatives, Murre's incidence, positive-characteristic intermediate Jacobians and higher Picard duality, including the newest 2026 sources returned. Peters' *Incidence equivalence, a survey*, arXiv:2607.22233v1, §5/Theorem 5.8, was opened in source form. It discusses higher Picard duality and reinforces the importance of specifying the comparison morphism. Its theorem was not used to replace the specific integral compatibility question here. Kahn's *Divided powers on abelian varieties*, arXiv:2602.11135v2, was found and its abstract read; that abstract concerns étale Chow constructions. Its full text was not audited as a source for this incidence theorem and no theorem from it is imported. The search did not establish a prior occurrence of this exact characteristic-five, degree-eight obstruction. This is a bounded literature finding, not an exhaustive priority claim.

The exact nonexistence theorem is useful to researchers studying integral incidence polarizations and algebraic representatives: it gives a fully specified test case showing why a cohomological summand and duality up to isogeny do not by themselves establish the displayed integral compatibility. The explicit morphism \(q\) and the generic-point zero-cycle test make the scope of the comparison assessable. A classification of all incidence forms or a specialization theorem for every closed fibre is not asserted.

The dependencies were also screened for the supplied RH-and-after changes. This argument uses algebraic integrality of finite-field Frobenius eigenvalues and an ordinary-fibre matrix calculation. No analytic Riemann-hypothesis or Dirichlet-GRH hypothesis appears among its steps. Accordingly there is no conditional conclusion here to upgrade using those additional supplied theorems.

## Verification and remaining check label

The supplied finite checker passed all thirteen assertions. The new checker independently passed the Hasse–Witt, symplectic decomposition, permutation module, slope, incidence-factor and degree calculations. Their commands and output are in `next_version/BUILD.md` and `checks/`. The source builds in three passes to ten pages, with no overfull box exceeding 2pt, no unresolved references and no missing glyphs. All ten rendered pages were viewed individually; the finished source was read for mathematical correctness and again for exposition.

Every supplied diff hunk has a row in `VERDICTS.tsv`; the summary credit row in `CHANGES.tsv` has its own row. New mathematical context additions have separate rows and written proofs. `CHECK_EVENTS.tsv` records actual work by date, model, worker, type and outcome. Earlier check claims are retained as provenance but not counted as current checks. The independent whole-theorem reproof and final outside-writer referee gate can be recorded only when the parent completes those separate tasks; this review does not state that they have already occurred.

## Completed fresh independent and full referee gates

The gate described above was subsequently completed. A separate instance of GPT-6 Astra (OpenAI), ChatGPT Pro mode sealed a full statement-only proof at09:04:57UTC, SHA2565492ce641a7fe62fea9dd175c30f8cafcde1c1cd9d9cc484b214b644154dc191, without searches or access to the target proof. Its first target-proof exposure was at09:07:06UTC. It then read every proof and page, checked the classical inputs and current literature, attempted ten explicit refutations and reran the exact computations. The sealed full report is `blind_no_search/REFEREE_INCIDENCE_POSTSEAL.md`, SHA256b1234d430f83912e11a4f8a9bf120f6f5e589d89c3512f20b08e7904ac069f84.

Root answered the report in `next_version/POST_REFEREE_CHANGES.md`, reopened Beauville p347 and Achter–Casalaina-Martin–Vial Propositions A.23/A.26, rebuilt the paper and inspected all ten resulting pages. No mathematical gap remains in this posted characteristic-five theorem under these checks. This closes only the stated posted theorem's gates; it does not certify every generalization in the separate consolidated incidence manuscript.

a next version in `next_version/`: it clarifies attribution, gives the explicit incidence-quotient morphism and Albanese obstruction, and preserves the main theorem and all numbered proofs.
