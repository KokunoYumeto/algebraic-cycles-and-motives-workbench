# Paper 01: root review of the complete fresh elliptic-cylinder reconstruction

Status: MATHEMATICAL PASS; persistence, saved-file freeze, manuscript comparison, and final release remain pending.

Reviewer: GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime).
Review completed from the five complete payloads delivered by the separate instance /root/p01_elliptic_fresh. The first four payloads were read before 23:10 UTC and the fifth by 23:10:40 UTC on 2026-12-06. This is a review of a fresh reconstruction, not another statement-only reconstruction by root. Root had previously read the manuscript.

## 1. Provenance and exact object reviewed

The separate instance began with the statement-only input at /workspace/scratch/26bba572f9b0/tmp/p01_elliptic_classification_statement_only.tex, whose recorded SHA256 is e690971758ea9ed79cd45567eabce135ce4e459d7d063b6f26bcd90674139a28. It reports no access to the manuscript proof or other reconstructions before its complete logical freeze. Parent assistance consisted of public source leads and questions about the instance's own developing arguments, including a finite-projective-module refinement in the globalization lemma. These interactions must remain disclosed; the claim is not unaided invention. The separately commissioned partial auxiliary derivation was withheld from the instance and is not counted as a complete reconstruction.

The complete text was logically frozen at 2026-12-06 23:02:00 UTC. Its reported exact UTF-8 length is 48,653 bytes and its pure-JavaScript SHA256 is 9803e7b5f9bbb118ba68f82ad2848b8b887e4a3169d56e8f5bd1a4a1e51af72d. The digest implementation was checked against standard known vectors. These identify retained text, not an observed on-disk file: workspace execution has been unavailable since approximately 22:35 UTC. The older partial file must not be relabelled complete or treated as containing this proof. Actual saving, independent byte/hash verification, a receipt, and read-only marking remain explicit gates.

All five payloads of the complete record have been read. Root finds the mathematical reconstruction sufficient for the full statement, subject to faithful persistence and subsequent comparison. No final-paper release is asserted in this record.

## 2. Scope checked

Let U be a smooth integral affine scheme of finite type over a finite field of characteristic p, let E/U be an elliptic scheme, and write K for the function field of U. For every integer r >= 1, the normalized torsor group is the kernel of evaluation at the zero section from H^1(U x A^r,E) to H^1(U,E). The proof handles the full group, not only its p-torsion or a subgroup produced by explicit torsors.

The reviewed classification says that the normalized group is countable and p-primary. For constant j it is a countably infinite direct sum of Prüfer p-groups. For nonconstant j, put s = max{a : j belongs to K^(p^a)}. If every fibre is ordinary, the finite cyclic factors have orders p^h for every h >= max(1,s), each with countably infinite multiplicity. If there is a supersingular fibre, every order p^h, h >= 1, occurs with countably infinite multiplicity. In the nonconstant case the group has no nonzero elements of infinite p-height. Consequently its reduced part is unbounded; the bounded reduced case occurs precisely for constant j, when that part vanishes.

The affine base dimension is arbitrary. In particular, a curve-only extension theorem, a perfectness assumption on K, an assumption p > 3, or an assumption of ordinary fibres everywhere would not suffice. The proof explicitly supplies the needed replacements.

## 3. Preliminary reductions

The equality E(U[t]) = E(U) is justified at the generic point using the absence of nonconstant maps from the affine line to an elliptic curve: properness extends a generic map to P^1, and the genus argument also excludes inseparable nonconstant maps. Equality of sections then descends from the generic point by separatedness. Iteration handles multiple affine coordinates. This is the step needed to identify normalized Kummer cohomology with the n-torsion of the normalized torsor group, without a residual quotient by sections.

Two generic-injectivity statements are distinguished. A torsor under a finite flat group over a normal integral scheme that is generically trivial has an extending section by integrality. For an abelian-scheme torsor over a regular noetherian integral base, the proof uses the arbitrary-dimensional extension result recorded in Stacks, Tag 0H8E. It does not silently replace it with a DVR argument. Torsion of the field-valued torsor group follows by obtaining a point over a finite separable extension and applying restriction-corestriction; countability follows from finite presentation over a countable base.

For primes different from p, the generic normalized finite-étale cohomology vanishes after passing to a separable closure. Over an algebraic closure, a cyclic prime-to-p cover of A^1 would give a tame cover of P^1 ramified only at infinity, which is excluded by Riemann-Hurwitz. The passage through a purely inseparable extension preserves the étale site. Hochschild-Serre and evaluation at zero recover the desired generic normalized statement, and generic injectivity finishes the global argument. Thus this reduction does not depend on an unspecified homotopy-invariance citation.

The r-variable assertion is obtained from the split decompositions arising from successive evaluation maps. The relevant j-height and existence of supersingular fibres remain unchanged on adding affine coordinates. A finite sum of groups with the displayed countably infinite multiplicities has the same displayed isomorphism type.

## 4. Frobenius, Verschiebung, and constant j

The rank-p group scheme ker(V) is treated by its Tate-Oort additive resolution, with a line bundle and a section defining F-a. The Cartier-dual Frobenius condition selects the additive case. On an affine scheme the relevant higher cohomology of the vector groups vanishes. The normalized first cohomology is therefore a polynomial cokernel, and the monomials with p-prime exponents provide the required infinite-dimensional lower bounds. The source includes characteristic two; no division by two or three has entered this step.

On the generically ordinary locus, Frobenius acts injectively on normalized torsors. The argument first splits the multiplicative generic kernel, uses vanishing of normalized mu_(p^n) cohomology, descends the unique generic trivialization, and then uses finite-flat generic injectivity over the normal base. It remains applicable when other fibres are supersingular. Verschiebung acts surjectively because the additive resolution gives vanishing of the relevant obstruction group.

The equivalence between a p-th power j-invariant, a Frobenius antecedent, and splitting of the ordinary p-torsion extension is used with the precise field hypotheses in Liedtke and Schröer's Propositions 3.3 and Theorem 3.4. Globalization uses the finite representable absolute Frobenius of the Deligne-Mumford moduli stack of elliptic curves. On an étale atlas its Frobenius square is cartesian, and the atlas Frobenius is finite; pulling back gives a finite space over U. The generic section extends because U is normal. This avoids a claim that arbitrary stack morphisms extend over normal schemes.

For nonconstant j, a nonzero divisorial valuation on a normal projective model bounds its possible p-power divisibility, so s is finite. A constant ordinary j has Frobenius antecedents at every depth. Its connected-étale torsion sequence splits compatibly; the multiplicative part contributes no normalized torsors, while the étale part has the required p-divisibility and countably infinite p-rank. For constant supersingular j, the relevant rank-p groups are forms of alpha_p, again with vanishing affine H^2, so both F and V are surjective and the full group is p-divisible. Infinite p-rank is established separately. The classification of divisible abelian p-groups then gives exactly the asserted Prüfer multiplicity in both constant cases.

## 5. Reduction of nonconstant j to height zero

Writing a chain of Frobenius twists A_i = A_0^(p^i), the proof establishes F_i injective, V_i surjective, and pM_(i+1) = F_i M_i. It identifies the p-socle of M_(i+1) with ker(V_i). These equations justify the shift of positive-index Ulm invariants and the transport of the infinite-height subgroup; they are stronger than a comparison of p-ranks.

For later Frobenius steps, the zero-index invariant is computed by the line-bundle polynomial cokernel modulo the Hasse section. In the everywhere ordinary case the section is a unit and this contribution vanishes. If there is a supersingular fibre, the coherent quotient is nonzero; a nonzero global section and polynomial exponents prime to p give countably infinite independent classes. The first Frobenius step is handled separately by the nontrivial ordinary extension class, not by applying a later-step formula outside its hypotheses.

The resulting indexing agrees with the theorem: height s removes the first s-1 finite cyclic orders in the everywhere ordinary case, whereas the supersingular contribution repopulates every order. The proof still needs the height-zero result below; the recursion alone would leave both infinite height and cyclic multiplicities unsettled.

## 6. Height-zero case: excluding infinite height

This is the decisive argument for the nonconstant case. It is not replaced by the weaker observation that the maximal divisible subgroup vanishes. Countable reduced p-groups can have nonzero elements of infinite height, as the explicit false control in the reconstruction illustrates.

After passage to k = K^sep, the connected and étale pieces of the ordinary p^n-torsion are mu_(p^n) and Z/p^n, and their extension is represented by q_n in k^*/k^(p^n), compatibly reducing to a non-p-th-power q_1. The proof checks the extension-class description with the standard two-term resolution and the fact that mu_(p^n)(k) is trivial. The connecting homomorphism on a cyclic étale character is the Artin-Schreier-Witt symbol, hence a norm obstruction. The normalized torsor group injects into the corresponding étale-character group because the normalized multiplicative cohomology vanishes.

The passage from K to K^sep does not accidentally kill a normalized class. The Hochschild-Serre kernel is detected by evaluation at zero since the section groups over the affine line and over its base field coincide. A nonzero normalized Artin-Schreier polynomial class remains nonzero at infinity in k((z)); the argument uses its nonzero Laurent principal part, rather than assuming this injectivity for every class in the function field.

Suppose a fixed nonzero order-p class admits division by p^(n-1). The corresponding cyclic character over k((z)) has full order p^n. Vanishing of the symbol forces q_n to be a norm from that extension. The norm valuation is zero, so the chosen preimage is a unit. The residue field k is separably closed, so every finite residue extension is purely inseparable and the Galois group acts trivially on residues. Reducing the norm therefore expresses q_n as a p^n-th power in the residue extension. Since q_n is not a p-th power in k, the residue degree is at least p^n and hence exactly p^n; the ramification index is one. The residue extension is simple and purely inseparable. A lift of its generator gives a monogenic extension of valuation rings by Nakayama's lemma. The proof also checks the finite p-degree hypothesis for k: K is finitely generated over a perfect field and passage to a separable algebraic extension preserves its p-rank.

Spriano's quotient formula applies to this monogenic extension. In the case at hand its ramification-index denominator is one. Every lift of a generator of the order-p quotient is a generator of the full cyclic p-group, and all such primitive powers have the same ramification index. The latter equality is checked by telescoping in one direction and using an inverse exponent in the other. The positive integer attached to the fixed order-p quotient is consequently a multiple of p^(n-1). This bounds n. The argument works for each nonzero socle class, which rules out the entire infinite-height subgroup.

Root checked the needed quotient formula and its hypotheses in Spriano's monograph chapter, §18.1.1, Theorem 1(ii), printed p. 153. The later check of the published Canadian Journal of Mathematics article confirms the monogenic setting through Theorem 2.2 and the case-II statements. This is a source-scope verification, not a claim that the entire 41-page journal article was read.

## 7. Height-zero case: every finite Ulm invariant

Producing infinitely many p-torsion classes is not enough. For each n >= 1 the proof constructs infinitely many independent socle classes in (p^(n-1)M)[p] whose nonzero linear combinations do not belong to p^n M.

First split the connected and étale pieces over a finite Galois extension L/K. The full torsion extension is not assumed to split; it retains a parameter q which is not a p-th power. For positive m prime to p, the Witt vector with Teichmüller representative q(c t^m)^(p^n) has vanishing symbol with q. This follows from Beli's identity [[b],b)_(p^n) = 0 and invariance of the second symbol argument modulo p^n-th powers. The resulting étale character therefore lifts to the finite flat elliptic torsion. The lift exists over L[t], not only over L(t): Pic(L[t]) is zero, and the obstruction in the cohomological Brauer group vanishes because its image in the function field is zero and the regular-ring restriction is injective. Subtracting the constant fibre normalizes the lift.

The descent uses corestriction, not averaging by the degree of L/K. This matters because that degree may be divisible by p. After restriction back to L, the first Witt coordinate of the corestricted class has a coefficient
A(c) = sum_sigma rho_bar(sigma) sigma(q) sigma(c)^(p^n),
with the appropriate nonzero character weights. Differentiating kills the p^n-th-power factors. Linear independence of distinct field embeddings shows that some c makes dA(c) nonzero. Thus the descended character retains a coefficient which is not a p-th power. This establishes a nonzero class without illicit division by the extension degree.

The proof then globalizes over the original affine U, including its supersingular fibres. The finite-flat-group dilation lemma is essential here. If G/R is finite flat and a G_K-torsor over K[t] is trivialized at zero, identify its free K[t]-module with P_K[t], where P is the finite projective R-module underlying the Hopf algebra of G. Choose the identification to agree with the given zero-fibre trivialization. The multiplication, unit, coaction, canonical torsor map, and inverse of that map have polynomial coefficients in finite projective Hom modules. All constant coefficients are already integral. A substitution t -> a t with a nonzero element a of R clears the finitely many denominators in all higher coefficients simultaneously. The algebra and torsor identities descend because the relevant modules are torsion-free; the resulting algebra is finite projective of positive rank and hence faithfully flat. Keeping the inverse canonical map among the data prevents an unjustified assertion that a coaction alone yields a torsor.

The same dilation preserves the non-p-th-power leading coefficient of the socle character, since its additional scalar factor is a p-th power. For any nonzero finite linear combination, the largest selected m has a unique largest degree D = p^n m and a non-p-th-power leading coefficient. The associated degree-p local extension at infinity is monogenic, has ramification index one and residue degree p, and has the explicit ramification value D/p = p^(n-1)m. If that socle class lay in p^n M, the preceding quotient formula for a cyclic extension of degree p^(n+1) would force this integer to be divisible by p^n. Since p does not divide m, this is impossible.

Thus the classes are independent in the required Ulm quotient, not merely independent in M[p]. Countability supplies the matching upper bound. This proves that every finite Ulm invariant at height zero is countably infinite. The Frobenius recursion in §5 then gives exactly the shifted or unshifted list of invariants in the statement.

## 8. Group classification and computational controls

The passage from these invariants to a direct sum of finite cyclic groups uses both countability and the proved vanishing of the infinite-height subgroup. Root read Kulikov's primary 1941 text at printed pp. 168–169, including Theorems 2–3 and their use of Prüfer's criterion. The separate divisible-group classification at p. 166 is used only for the constant-j case. The 1923 Prüfer paper is credited historically; reading its original proof is not asserted.

The delivered finite-control program and its retained clean-run log check the algebraic indexing for p = 2, 3, 5 and explicitly reject groups with identical order and p-rank but different Ulm data. The agent reports an isolated execution with only the delivered script in a new directory, Python isolated mode, zero exit status, and no standard error. Root has read that reported receipt. A new root execution during the outage has not occurred and must not be recorded as if it had.

These computations validate the bookkeeping and the negative controls. They do not prove the geometric theorem, countable multiplicities, or absence of infinite height. Those conclusions rest on the arguments reviewed above.

## 9. Source checks and exact boundaries

Primary sources checked by root for the crucial scope questions include:

- Tate and Oort (1970), Theorem 2 and the adjoining remarks, printed pp. 12–15: rank-p groups, the additive case, and the small-characteristic scope.
- Liedtke and Schröer, Propositions 3.3 and Theorem 3.4, printed pp. 13–14: ordinary splitting and Frobenius antecedents over the stated fields.
- Stacks Project, Tags 0H8E and 0AFA: arbitrary-dimensional regular-base torsor extension and field-valued torsion; Tags 072T and 0EBS: the elliptic moduli atlas and the relative Frobenius square.
- Beli, arXiv:1711.00980v3, Proposition 1.1 and Lemma 2.2(i): symbol/norm conventions and the Teichmüller symbol identity.
- Grothendieck (1966), Le groupe de Brauer II, Corollary 1.8, printed p. 293, with Propositions 1.4 and 1.7 and Lemma 1.9: cohomological Brauer restriction for the regular ring L[t].
- Spriano (2000), §18.1.1, Theorem 1(ii), printed p. 153; the Canadian Journal of Mathematics article, Theorem 2.2, Proposition 4.1B, Theorem 5.1 and Lemma 5.2 in the indicated ranges: the monogenic ramification setting and quotient formula.
- Kulikov (1941), printed pp. 166–169: the divisible and countable finite-height group-classification steps.

The access receipts retain URLs, locators, and what was actually read. No local download or file hash is asserted for sources accessed only through web retrieval during the outage. Exploratory sources not used by the proof are not promoted to proof dependencies. Bibliography metadata, public search leads, and a historical source attribution are not labelled as full proof readings.

## 10. Decision and remaining release gates

Mathematical decision: PASS for the complete reconstructed theorem J. No missing case, unsupported Ulm inference, dimension restriction, small-characteristic restriction, or unresolved globalization step was found in the complete record.

The following operations remain distinct and mandatory:

1. Save the exact frozen reconstruction and verify its UTF-8 bytes and SHA256 against the logical receipt. Preserve the earlier partial state as an explicitly superseded historical record if needed; do not silently relabel it.
2. Save this root review and the separate verification-reader report, with truthful exposure and persistence statuses.
3. After the saved-file freeze is verified, authorize the fresh instance to read and compare the manuscript. Resolve any difference and record the precise comparison version.
4. Update the manuscript's audit-method/provenance note and the audit metadata to reflect the actual completed fresh reconstruction and the assistance boundary.
5. Build the final manuscript three times, inspect all changed pages against the previously fully inspected PDF, complete the whole-paper referee's release review, and only then assemble posting_ready.

The current outage does not supply evidence that any file has been deleted, and it does not justify re-extracting the original archive. It also does not justify calling the paper posting-ready. The complete mathematical result and the unresolved operational gates are recorded separately so that neither is obscured.
