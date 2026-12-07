# Scavia's Fermat-cubic input: exact scope and source corrections

**Checker:** /root/cyclotomic_citations, GPT-6 Astra Pro; inherited effort setting, exact value not exposed. Checks completed by 7 December 2026, 02:10:43 UTC. This is a source audit, not a manuscript edit.

## 1. Version and inspected text

Scavia, F. (2024). *Varieties over Qbar with infinite Chow groups modulo almost all primes*. Journal of the London Mathematical Society, 110(4), e12994. https://doi.org/10.1112/jlms.12994 . The publisher records online publication on 20 September 2024 and the October 2024 issue.

The actual mathematical copy inspected is **arXiv2307.05729v2, 28 January 2024**, https://arxiv.org/pdf/2307.05729v2 . The arXiv history was opened; v1 is 11 July 2023 and v2 is the latest listed version. Local file /tmp/audit_geometry_inputs/sources/Scavia_Chow_mod_primes_2024.pdf, 300559 bytes, SHA256 d0853e4e4592c733b23f59378a4fe7776b27c8f76b0152a9e8225fdfa537b1e6. Its derived text has the same stem and .txt suffix.

All mathematical text in §§1–7, physical PDF pages1–16, and the references on page17 were read. Images of pages2,5,11,13 were additionally inspected to exclude OCR artefacts in the source findings below. The root independently inspected the first six pages and confirmed the first three defects below. The journal PDF request returned403; consequently **none of the v2 defects below is asserted to persist in the published journal version**.

## 2. Exact input and credit

Theorem1.2, PDF page2, states that for the Fermat cubic
\[
E:\quad x_0^3+x_1^3+x_2^3=0\subset\mathbf P^2_{\mathbf Q},
\]
the group \(\mathrm{CH}^2(E_F^3)/\ell\) is infinite for every prime \(\ell>5\) and every algebraically closed characteristic-zero field \(F\). Thus \(F=\overline{\mathbf Q}\) and \(\ell=7\) satisfy every hypothesis.

Theorem1.1 on page1 explicitly credits to **Schoen** the same result for primes \(\ell\equiv1\pmod3\). The complete proof of Theorem1.2 on page16 begins by using that theorem for this congruence class. Therefore a proof that chooses \(\ell=7\) must credit Schoen's earlier result; Scavia is an actually inspected primary restatement and supplies the broader range \(\ell>5\).

The earlier work is Schoen, C. (2002), *Complex varieties for which the Chow group mod n is not finite*, Journal of Algebraic Geometry, 11(1),41–100, DOI https://doi.org/10.1090/S1056-3911-01-00291-0 . The original Theorem0.2(i) is identified through Scavia's references. The Duke institutional bibliographic record and the author's dated publication list were opened. The original mathematical PDF could not be retrieved: the AMS URL returned403 locally and an internal error through the web service. **This report does not claim that Schoen2002's original theorem page or proof was personally read.** Totaro2016's opening paragraph independently gives the same attribution and Fermat-cubic scope.

Corollary1.4, page2, already gives the ordinary-Chow torsion exterior-product extension over an algebraic closure of \(\mathbf Q(t)\), including fourfolds in codimension3. Its construction on page16 combines the Fermat-cubic triple product with a varying elliptic curve and Schoen2000, Theorem0.2. The manuscript's added issue is survival modulo every generated Albanese relation; neither Theorem1.2 nor Corollary1.4 asserts that survival.

## 3. Proof dependencies and what was checked

For \(\ell\equiv2\pmod3\), the proof uses the smooth resolution \(W\) of the self-fibre product of the level3 elliptic surface. Section3 gives the construction. Proposition5.1 gives good unramified reduction away from2 and3. Theorem2.1, quoted from Farb–Kisin–Wolfson, makes the coniveau-one subspace proper for \(i=3\) and \(p=\ell>5\). The order3 automorphism on the two-dimensional \(H^3(W,\mathbf Z/\ell(2))\), together with \(\ell\equiv2\pmod3\), then makes that coniveau subspace zero.

The nearest nondivisibility input is Proposition5.4 and Remark5.5, pages8–9, which import Schoen2002's argument and Merkurjev–Suslin to exclude \(\ell\)-torsion in the relevant Chow group. Propositions6.2–6.3 construct and separate CM cycles through their Abel–Jacobi images. Proposition7.1 proves linear independence modulo \(\ell\).

Finally, page16 uses a rational dominant map \(E^3\dashrightarrow W\) of3-power degree. Resolving it gives a smooth threefold \(T\), a sequence of blow-ups \(T\to E^3\), and a morphism \(T\to W\). Pullback from \(W\) is injective modulo \(\ell\), since the degree is prime to \(\ell\). The exceptional terms in codimension2 for blow-ups at smooth points and curves have finite quotient modulo \(\ell\); hence infinitude passes back to \(E^3\). Lecomte–Suslin rigidity transfers the statement from \(\overline{\mathbf Q}\) to any algebraically closed characteristic-zero field.

These are actual readings of Scavia's argument. The deep theorems of Farb–Kisin–Wolfson, the full Schoen2002 and1999 proofs, and rigidity are imported dependencies, **not recursively re-proved in this source check**. For the proposed fixed prime7, the new prismatic-cohomology part is not needed: the argument uses the earlier Schoen congruence-class theorem.

## 4. Definite v2 source defects and exact repairs

### SCAVIA-CH-DEGREE — mathematical formulation, page2

The introductory question writes \(\mathrm{CH}^3(E_{\overline{\mathbf Q}}^3)/\ell\). It must read
\[
\mathrm{CH}^2(E_{\overline{\mathbf Q}}^3)/\ell.
\]
Theorem1.2 and the rest of the paper concern codimension2. In codimension3 these are zero-cycles on a connected smooth projective threefold over an algebraically closed field; modulo \(\ell\) the degree-zero part is divisible, leaving only the finite degree quotient. The claimed infinitude is impossible in that codimension. This is present in the actual page2 image, not just extraction.

### SCAVIA-GALOIS-ACTION — mathematical scope, page5

For an arbitrary finite intermediate field \(k'/k\), \(H^1(k',N)\) is not canonically a \(G_k\)-module by conjugation unless \(G_{k'}\) is preserved. Conjugation by \(g\in G_k\) maps the term for \(k'\) to the term for \(gk'\). The full \(G_k\)-action is consequently well defined **on the direct limit over all finite fields**, which is what the construction needs. On an individual term one has the normalizer action; when \(k'/k\) is Galois, conjugation preserves the term. The square should be viewed with the corresponding restricted action, not asserted to be a square of \(G_k\)-modules for every nonnormal \(k'\).

This correction leaves the direct-limit intermediate Jacobian and its invariant subgroups well defined. It is not a claim that the Abel–Jacobi map or main theorem fails.

### SCAVIA-DIAGRAM-ARROW — mathematical identification, page5 after(4.1)

The assertion “left vertical” must refer to the **right vertical** restriction map
\[
H^1\!\left(k',H^3(W_{\bar k},\mathbf Z_\ell(2))/\mathrm{tors}\right)
\longrightarrow J_\ell^2(W).
\]
Its image is the \(G_{k'}\)-invariant subgroup under the cited weight/descent lemma. The literal left vertical map has a Chow group as its codomain and cannot have a subgroup of \(J_\ell^2(W)\) as its image. The final proof on pages15–16 uses the corrected right-hand assertion. The actual page5 image confirms the error.

### SCAVIA-ELL5-SCOPE — unsupported endpoint in a local proof, pages8–9

Lemma5.2 and Proposition5.4 print \(\ell\ge5\), with \(\ell\equiv2\pmod3\). Their displayed proof invokes Theorem2.1 for \(i=3,p=\ell\), whose hypothesis is **\(p>i+2=5\)**. Thus the proof supplied there establishes these local statements for \(\ell>5\), not at the endpoint5.

The precise repair needed for the paper's main argument is to restrict those local uses to \(\ell>5\). Theorem1.2 already has that strict bound. This audit **does not claim the endpoint statement is false**; it records that the cited proof does not establish it.

### SCAVIA-RESTRICTION-TARGET — mathematical formula, Definition6.1(v), page11

For \(j<i\), the required zero map is
\[
H^1(F_j,H^1(\mathbf P^1_{\bar F},M_0))
\longrightarrow
H^1(F_i,H^1(\mathbf P^1_{\bar F},M_0)).
\]
The source instead repeats \(F_j\) on the right. Restriction from a group to itself is the identity and does not give the needed zero transition. The corrected target is forced both by the tower \(F_j\subset F_i\) and by the square used in Proposition6.2.

### SCAVIA-FIELD-DEGREE — mathematical formula, page13

In the paragraph computing restriction on \(\operatorname{Hom}(G_{F_j},N)\), replace \([F_j:F_i]\) by
\[
[F_i:F_j].
\]
If \(N\) has trivial Galois action and is killed by \(\ell\), restriction sends the value at a Frobenius generator to its multiple by the extension degree \([F_i:F_j]\). It is therefore zero when that degree is divisible by \(\ell\). This verifies both the corrected formula and its exact use.

The earlier definition of \(m\) in the counting paragraph must be \(m=[E:F_1]\), because the Galois cover and \(q=|F_1|\) are defined over \(F_1\). The index “\(i\ge i\)” in the subsequent selection list is the purely notational “\(i\ge1\)”.

### SCAVIA-PRIMITIVE-POINT-CHOICE — local proof refinement, page13

To retain Definition6.1(vi), choose
\[
u_i\in N'_f(F_i),
\]
not merely \(u_i\in N_f(F_i)\). The preceding paragraph explicitly proves that every required \(N'_f(F_i)\) is nonempty, and its definition is exactly the full residue-field condition. Choosing from the smaller set completes the stated induction without a new existence theorem.

## 5. Separate unresolved strength of the Corollary1.4 proof sentence

On page16 the proof describes an injection from \(G/\ell\) into the product's \(\ell\)-torsion as an immediate consequence of Schoen2000, Theorem0.2. That theorem directly injects the tensor product \(G\otimes\mathbf Q_\ell/\mathbf Z_\ell\) into the appropriate exterior-product Chow group. The natural map
\[
G/\ell\longrightarrow G\otimes\mathbf Q_\ell/\mathbf Z_\ell,\qquad
\bar g\longmapsto g\otimes(1/\ell+\mathbf Z_\ell)
\]
can have a torsion kernel. For \(G=\mathbf Z/\ell\), for example, the source is nonzero and the target is zero. Accordingly the asserted natural injection does not follow from Schoen's theorem alone for an arbitrary group \(G\).

The focused follow-up did not establish an additional Fermat-specific torsion-divisibility theorem. The needed infinitude inference is already rigorously supplied by Schoen2000, Proposition3.1 and Lemma3.2, printedp185/PDF9, personally read with its complete proof and actual page image. **No false-theorem finding is asserted here.** The proposed paper08 proof already uses finite \(\mathrm{CH}^2[\ell]\) and its explicit elementary tensor argument to select a nonzero torsion tensor; it does not depend on the stronger unqualified injection. The ordinary infinitude conclusion, rather than that particular formulation of its proof, is the relevant prior construction.

## 6. Consequence for the manuscript

The Fermat-cubic example is a valid explicit alternative at the published-input/restatement level: choose \(A=E_{\overline{\mathbf Q}}^3\), \(\ell=7\), use the Schoen theorem as explicitly restated in the personally inspected Scavia Theorem1.1, and retain the manuscript's separately checked finite-torsion tensor and quotient-survival arguments. The source-access limit for the original Schoen2002 proof must remain disclosed. The main generic-abelian-threefold route via Totaro is independently available with the checked local source repair.


**Follow-up completion:** 2026-12-07T02:17:38+00:00. The separate referee record LATE_LITERATURE_REFEREE_ADDENDUM.md records the same finite-kernel conclusion. No further search is required for the manuscript input, which does not use the stronger natural injection.
