# Review of the two surface-paper letters

3 December 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode. This report addresses posted hexagon:2612.00004v2 against its supplied original and the earlier v1 letter. The one next version starts from v2.

## Decision

The main fixed-field equivalence and both of its constructions survive the proof review. Version3 corrects a missing hypothesis in the Kahn comparison, replaces the broad genus-one summary by exact statements, and makes Corollary B an explicit equivalence with its finite-field norm descent. It also supplies the short linear-algebra explanation of the corrected SGA7 print reading used in the isogeny step. These changes do not assert divisor Tate on the test class.

Every hunk in the full original-to-posted diff has an individual verdict in `VERDICTS.tsv`; the short CHANGES pointer row is mapped to those verdicts. The seventeen numbered statements, including the characteristic-two remark, have detailed proof checks in `PROOF_AUDIT.md` and event records in `CHECK_EVENTS.tsv`. The v1 letter has eleven hunks, the v2 letter fourteen. No substantive hunk is silently dropped.

## Full argument for the revised Corollary B

Let the first universal assertion quantify over every finite field of characteristic p and every test surface with fixed N>=1 and epsilon>0. Theorem A gives divisor Tate over each such field for every smooth projective geometrically integral surface. For a connected surface, its finite field of constants makes it geometrically integral. Applying the universal assertion over that field supplies the smooth connected surfaces in Ambrosi’s Corollary1.2.3. That exact theorem gives the second assertion, namely the geometric divisor-class surjection for every smooth proper variety over every finitely generated field of characteristic p. Morrow’s Theorem4.3 provides the de Jong surface reduction incorporated in Ambrosi’s statement.

For the reverse direction, take a test surface Y/k and a class alpha fixed by Gal(kbar/k). The second assertion writes alpha as a finite sum sum_i a_i c_1(L_i), where a_i belongs to Q_ell and L_i is a geometric line bundle. All these finitely many line bundles descend to a common finite extension k'/k. This is a finite Galois extension because the fields are finite. For f:Y_k'->Y and d=[k':k], the norm line bundle satisfies, after base change to kbar,

c_1(N_f L_i) = sum_{sigma in Gal(k'/k)} sigma c_1(L_i).

This follows from the determinant definition N_f L=det(f_*L) tensor det(f_*O)^{-1}: after the étale base change splitting f, the norm is the tensor product of its conjugate line bundles. Extend this identity Q_ell-linearly and use the invariance of alpha to obtain c_1(sum_i a_i N_f L_i)=d alpha. Multiplication by d^{-1} is available in Q_ell even when ell divides d. Thus alpha is the class of an element of Pic(Y) tensor Q_ell over the original k. This proves the reverse implication and completes the equivalence. It explicitly relates the full-k invariant space to the union of open-subgroup invariant spaces.

## Full argument for the corrected SGA7 reading

At each closed point of P^1_k, choose an auxiliary prime different from p and let U be the rational Tate module. The polarization is nondegenerate and inertia invariant: the prime-to-p roots of unity over the local field are unramified. Write V=U^I. For an inertia operator T, the adjoint is T^{-1}, and finite-dimensional nondegeneracy gives (ker(T−1))^perp=im(T^{-1}−1). Since T^{-1}−1=−T^{-1}(T−1), and T commutes with T−1, this image equals im(T−1). Taking annihilators of intersections gives V^perp=sum_T im(T−1).

A two-step inertia-stable filtration with trivial subquotients has (T−1)U contained in its lower step and all T−1 vanish on that step. Therefore (T−1)(S−1)=0 for all S,T. Each im(S−1) lies in V, giving V^perp subset V. Also (T−1)U subset V, so I acts trivially on U/V. For good reduction V=U and V^perp=0; a nonzero good-reduction module directly tests the intended inclusion. These calculations are the complete short verification of the corrected orthogonality and quotient readings. For the actual application, a rational Tate-module isomorphism induced by an isogeny carries criterion(iv)’s filtration, proving invariance of semiabelian reduction. The original source’s criterion(iv) remains the exact cited theorem.

The supplied SGA7 edition-reading record had already identified these print errors. This review gives the proof beside the use and credits the existing record. The original-to-posted diffs did not create these errors.

## Source scope and credit

Kahn’s Theorem1.1 is stated for a smooth projective surface with trivial Galois action on geometric NS and for every affine open U with Pic(U)=0. Restoring those hypotheses is necessary for an accurate citation; Remark1.2(a) is the explicit finite-extension relation. The proof of this known theorem is cited at its exact primary locator, and no new proof is substituted.

HYZ Theorem C has p>=5, a minimal smooth projective geometrically connected surface, p_g=K^2=1, q=0 and ample canonical class. Guo–Yang Theorem1.2 has p>=5, minimal smooth projective, p_g=K^2=1 and h^(1,0)=h^(0,1)=0 and permits a non-ample canonical class. For N>=2 our test surfaces have p_g>=2. These explicit numerical conditions give the comparison, without a broad claim about everything proved in either work. The bibliography gives the published HYZ citation and the precise arXiv versions and theorem numbers.

All original credit to Yuan, Poonen, Fogarty, Biswas–Hogadi, SGA and the remaining references is retained. The title still names Yuan. Bibliographic “Verified” labels are removed as in the posted text; this run’s actual verification is recorded separately with input hashes. The arXiv-source Q_p coefficient typo in Yuan’s displayed ell-adic divisor map is logged in `SOURCE_READINGS.md`; our displayed map already has the correct Q_ell coefficient extension.

## Checks and boundaries of the records

The first reading sought mathematical failures in every proof. The second reading followed the theorem, field conventions, construction maps, characteristic-two multiplicities, numerical limits and provenance through the PDF. The supplied arithmetic program was executed directly from its attached location; its 71 assertions pass. Fifteen additional exact polynomial/Chern identities also pass. These computations certify the stated finite arithmetic and formal expansions. The quotient geometry, fundamental-group claims, cohomology vanishings and existence theorems are supported by the printed proofs and opened primary statements.

Separate instances of the same model independently reconstructed the norm and inertia linear algebra. A separate reviewer attempted Theorem A from statements only, obtained the numerical cut calculation and averaging step, and then performed a targeted check of both complete constructions. The independent attempt is recorded with its unproved parts; it is not counted as a complete independent reconstruction. Its separate referee report is alongside this review. Historical Claude checks in the manuscript are preserved as supplied provenance, not recertified as observations by this run.

## Version lineage and preserved publication elements

The canonical complete source/PDF is in this letter’s `next_version/`. The v1 letter contains hardlinks to these same complete files and supplies a direct v1-to-v3 diff and change inheritance. No competing next version exists. A later paper of the series that incorporates this paper must begin from this corrected v3 and identify itself as the following version.

The title footnote, CC0 dedication, series identification, empty author line and both public workbench/record links are preserved. Model names carry the requested mode or effort setting. The abstract is 166 words and begins with the main theorem. The build/page-inspection report gives the final PDF page count and warning totals.

## Source-assisted fixed-field reconstruction completed

A complete source-assisted proof was sealed at09:39:37UTC in `E_IIIA_04_SURFACES_V2/blind_fixed_field_reduction/source_assisted_yuan_hilbert_square_proof.md`. Root read all ten sections and checked its exact characteristic-two norm line, arithmetic cover over the original finite field and divisor correspondence. The final coefficient is eab(m²L²−2t²)>0. Root also freshly read Yuan's fixed-field reduction and the Biswas–Hogadi fundamental-group proof in their primary sources. The detailed root check is beside the proof.

The earlier statement-only attempt left the arbitrary-surface reduction unresolved. Its subsequent source query exposed the target abstract's strategy. The later proof is therefore recorded as source-assisted and does not close that independent gate. It establishes precisely the near-one fixed-field theorem, without certifying the stronger later combined-manuscript refinements.

A next version in `next_version/`, changing Corollary B’s presentation and norm descent, the exact scope and locators of recent literature, the corrected SGA7 reading, and publication metadata while preserving Theorem A and both constructions.
