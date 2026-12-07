# Three final literal Scavia corrections: targeted independent check

**Result:** All three proposed local corrections are accepted. These are findings in the previously inspected arXiv version, not additional manuscript inputs or findings against paper08. No previously frozen audit, event, manuscript, literature or provenance file was changed.

**Checker:** /root/cyclotomic_citations, GPT-6 Astra Pro; inherited effort setting, exact value not exposed. The source text and actual images were personally rechecked on 7 December 2026, completed by 02:27:10 UTC. Root supplied the proposed corrections; this is a targeted check, not a discovery claim or an independent statement-only reproof. No web search was performed.

## Source and actual inspection

Scavia, F. (2024). *Varieties over Qbar with infinite Chow groups modulo almost all primes*. The mathematical version checked is arXiv:2307.05729v2, 28 January 2024, https://arxiv.org/pdf/2307.05729v2 . Published metadata: *Journal of the London Mathematical Society*, 110(4), e12994, https://doi.org/10.1112/jlms.12994 . The journal PDF remains inaccessible; no assertion is made that these defects persist in that version.

Local primary PDF: `/tmp/audit_geometry_inputs/sources/Scavia_Chow_mod_primes_2024.pdf`, 300559 bytes, SHA-256 `d0853e4e4592c733b23f59378a4fe7776b27c8f76b0152a9e8225fdfa537b1e6`. The hash was checked again in this targeted run.

Physical/printed page 9 was personally viewed in the image `/tmp/audit_geometry_inputs/sources/Scavia_Chow_mod_primes_2024_page009.png`, SHA-256 `a4bb94ea3528f995f843d00768e994b861c9778d06db551d8221c914462ff999`. The complete surrounding text on pages 7–9 and the notation on page 3 were also re-read. A local search of the PDF's extracted text found the uppercase symbol `K′` only in Proposition 5.6; this check is supporting evidence, while the actual page image and the displayed diagram determine the correction.

Physical/printed page 12 was personally viewed using root's existing image `/tmp/paper08_root_source_details/scavia12.png`; its exact hash and byte count are recorded in the accompanying JSON. The text of the whole page, including conditions (1)–(12), was re-read. The image provenance distinguishes root's rendering from this worker's actual subsequent visual inspection.

## T08-SCAVIA-FIXED-FIELD

**Location:** Page 12, the paragraph constructing the cover immediately after the representation \(\kappa\) and its image \(\Gamma\) are defined.

**Kind:** Mathematical type/formula error in the external source.

**Printed expression:** \(E(C)=\operatorname{Ker}(\kappa)\). Its left side is a field; its right side is a subgroup of the absolute Galois group.

**Correct expression:** Put \(F_0=E(\mathbf P^1)\). Then
\[
 E(C)=(F_0^{\mathrm{sep}})^{\operatorname{Ker}(\kappa)},
 \qquad
 \operatorname{Gal}(E(C)/F_0)
   \simeq G_{F_0}/\operatorname{Ker}(\kappa)
   \simeq\operatorname{im}(\kappa)=\Gamma.
\]

**Verification:** The representation is continuous with finite target, so its kernel is open and normal. Galois correspondence therefore gives exactly this finite Galois extension. Normalize \(\mathbf P^1_E\) in that field. The resulting integral projective curve is finite over \(\mathbf P^1_E\), normal and hence regular; since the finite field \(E\) is perfect, it is smooth over \(E\). The separately listed condition (1), that \(E\) be algebraically closed in \(E(C)\), supplies geometric integrality when that is required. No claim is made that the constant-field condition follows merely from the definition of the kernel.

**Scope:** This repairs the local construction of the cover. It neither alters the later imported Schoen hypotheses nor refutes Scavia's theorem. The actual page 12 image confirms the printed equality.

## T08-SCAVIA-FROBENIUS-POINT

**Location:** Page 12, condition (6), final clause.

**Kind:** Presentation: an undefined point label in the external source.

**Printed label:** The final Frobenius conjugacy class is indexed by \(x\), although this clause has just chosen the unramified \(E\)-rational point \(u\).

**Correct clause:**
\[
 \sigma\in\operatorname{Frob}_{u}
 \subset\operatorname{Gal}(E(\check C)/E(\mathbf P^1)),
\]
where \(\operatorname{Frob}_u\) denotes the Frobenius conjugacy class at that same point \(u\), with the source's Frobenius convention unchanged.

**Verification:** The chosen point is named \(u\) throughout the existence and unramifiedness clauses. The attached residue-field Frobenius class is therefore the class of \(u\). No point \(x\) is introduced in this condition. Replacing the label does not change the mathematical existence assertion imported from Schoen. The actual page 12 image confirms the terminal \(x\).

**Scope:** A notation repair only. This check does not claim a new proof of the imported finite-field existence statement.

## T08-SCAVIA-DECOMPOSITION-FIELD

**Location:** Page 9, Proposition 5.6, second bullet.

**Kind:** Presentation: an undefined base-field label in the external source.

**Printed expression:** \(D\subset G_{K'}\), although the proposition defines \(k=K\), a place \(\mathfrak p\) of \(K\), and an extension \(\overline{\mathfrak p}\) to \(\overline K\); it defines no \(K'\).

**Correct expression:**
\[
 D=D_{\overline{\mathfrak p}}
   =\{\sigma\in G_K:\sigma(\overline{\mathfrak p})
                              =\overline{\mathfrak p}\}
   \subset G_K.
\]

**Verification:** This is the decomposition subgroup for the specified place of \(\overline K\) above \(\mathfrak p\). Its residue quotient is \(G_{\mathbb F}\), and the diagram's bottom-right arrow is precisely restriction from \(H^1(K,-)=H^1(G_K,-)\) to \(H^1(D,-)\). The bottom-left arrow likewise includes \(G_K\)-invariants into \(D\)-invariants. Thus both the stated place and both lower arrows force \(D\subset G_K\). The preceding Proposition 5.4 uses \(K_1\), not a standing \(K'\), and supplies no competing interpretation. The page 9 image confirms that the prime is printed in the subscript.

**Scope:** This removes an extraneous field label; it does not change the specialization assertion or import a new hypothesis. The complete proof of the underlying Schoen specialization theorem is not newly claimed to have been opened.

## Preservation and integration

The three exact findings and three corresponding events are separate from the already frozen seventeen-findings and thirty-nine-events records. They are provided in `ROOT_SCAVIA_LITERAL_CORRECTIONS_CHECK.json` and `../CHECK_EVENTS_scavia_literal.tsv`. The global literature count remains 97. All three corrections concern the same already registered arXivv2 source, so no bibliography entry or literature row is added.
