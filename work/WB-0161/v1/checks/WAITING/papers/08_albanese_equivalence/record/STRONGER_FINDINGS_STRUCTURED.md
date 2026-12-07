# Stronger-range findings: exact statements, evidence and scope

Recorded 2026-12-07T02:24:56+00:00; /root/cyclotomic_citations; GPT-6 Astra Pro; inherited effort setting, exact value not exposed.

The seventeen records below are additional source/proof findings. None is classified as a defect in the supplied manuscript. The rejected first Totaro repair is explicitly an audit-created preintegration error. Unsupported source-proof endpoints and the Scavia injection inference are not converted into claims that the corresponding theorem is false.

## T08-TOTARO-ISOGENY

**Location and kind:** Totaro2016; Lemma3.2,p372/PDF10; mathematics.

**Printed or proposed statement:** The printed push–pull discussion interchanges the source/target Chow groups and repeats the wrong composite for kernel translations.

**Corrected statement:** For f:A→B of degree d, f_*f^*=d id on CH*(B), and f^*f_* is the multiplicity-weighted sum of kernel translations on CH*(A). Modulo ell^c both equal d; d inverse times f_* is inverse to f^*.

**Evidence:** Definition of pushforward/pullback and the fibre product A×_B A; local proof and actual publisher p372 image. Multiplicities are needed in the stated arbitrary-characteristic scope. Proof record: TOTARO_SOURCE_PROOF_REPAIR_v3.md.

**Scope:** External local formula error. Lemma3.2 and Theorem3.1 remain supported after this exact repair.

## T08-TOTARO-COSETS

**Location and kind:** Totaro2016; p372/PDF10; mathematics.

**Printed or proposed statement:** Sp(6,Q)\Sp(6,Z).

**Corrected statement:** Sp(6,Q)/Sp(6,Z).

**Evidence:** Lemma3.3 identifies equality g1D=g2D with g2 inverse g1 in Sp(6,Z); the continuation on p373 uses the corrected right-coset set. Actual p372–373 images inspected. Proof record: TOTARO_SOURCE_PROOF_REPAIR_v3.md.

**Scope:** External mathematical set-expression error; no change to the orbit argument after correction.

## T08-TOTARO-WEIGHT

**Location and kind:** Totaro2016; p369/PDF7; mathematics.

**Printed or proposed statement:** A pure weight m Frobenius eigenvalue is said to have absolute value q^m.

**Corrected statement:** The absolute value is q^(m/2); for H³(2), m=−1 and the value is q^(−1/2).

**Evidence:** Weight convention together with the cohomological degree3 and Tate twist2; actual p369 image. Proof record: TOTARO_SOURCE_PROOF_REPAIR_v3.md.

**Scope:** External factor-of-two error in the explanatory formula. The nonzero-weight vanishing of invariants still holds.

## T08-TOTARO-FIELDS

**Location and kind:** Totaro2016; p371/PDF9; mathematics with presentation subcase.

**Printed or proposed statement:** After defining w over Eprime, the text uses undefined Lprime and asserts P_*(z−sigma z)=0 for the entire Galois group over L.

**Corrected statement:** Replace Lprime by Eprime. More substantially, first choose a finite E0 defining the actual pointed Ceresa representative z, then take a finite Galois extension F/E0 defining w and every rational-equivalence witness; literal invariance is used only over E0.

**Evidence:** Section1 has the nontrivial Ceresa sign character for the quadratic curve field; the full field-explicit contradiction is in accepted repairv3 §§1–2. Actual p371 image inspected. Proof record: TOTARO_SOURCE_PROOF_REPAIR_v3.md.

**Scope:** External descent-scope error, plus a separate presentation name mismatch. Theorem3.1 is not declared false; the repaired proof retains the cited deep inputs.

## T08-TOTARO-CONIVEAU-BRIDGE

**Location and kind:** Totaro2016; pp367–369; compressed proof completed.

**Printed or proposed statement:** Proper finite-level coniveau is passed directly to a proper rational inverse-limit subspace, and the compressed finite-index step is used for a uniform torsion exponent without spelling out coefficient compatibility.

**Corrected statement:** With C=N¹H³(Qell/Zell(2)), identify finite-level coniveau with C[ell^r]. C is divisible of finite corank plus finite. Proper C[ell] forces a proper rational Tate subspace; theta and primitive irreducibility identify it, and P kills the divisible part, leaving a finite uniformly killed image. Only the degree-one continuous inverse-limit comparison is required.

**Evidence:** Merkurjev–Suslin §18.4 primary coefficient text, torsion-free integral cohomology of the abelian variety, and complete group/descent argument in accepted repairv3 §3. Referee70bcac84 independently accepted the corrected bridge. Proof record: TOTARO_SOURCE_PROOF_REPAIR_v3.md.

**Scope:** Completion of a compressed nearest-source proof, not a claim that the theorem is false. No blanket all-degree inverse-limit comparison is certified.

## T08-OWN-TOTARO-V1-LATTICE

**Location and kind:** TOTARO_SOURCE_PROOF_REPAIR.md SHA41d00882...; §2; error in this worker initial repair, not published source.

**Printed or proposed statement:** The first audit-created repair inferred an H¹(F,M) equality from Chow equality although M=P_*N can be nonsaturated and H¹(F,M)→H¹(F,N) need not be injective.

**Corrected statement:** Retain the full free lattice N throughout: alpha=AJ_N(P_*z), beta=ell^a AJ_N(P_*w_F). Chow equalities then give literal H¹(F,N) equalities; full-N weight/inflation-restriction descent supplies the contradiction.

**Evidence:** Original repairv1 SHA41d00882ad2a7c73c4a5f931ee6a7fcc3026a782cb62e846b1bfcf193a6de7fc remains preserved. Referee identified the gap before integration. Corrected v3 SHA845a5925d70b396a74da3f8911ef58bfeb83f214178d548244eefee5f5893e34 has targeted PASS in report70bcac849745210dc8addc1a900c0464f46ed6b73183959131a58ac7e1018363. Proof record: TOTARO_SOURCE_PROOF_REPAIR_v3.md; independent targeted acceptance70bcac84....

**Scope:** AUDIT-CREATED PREINTEGRATION CORRECTION. This is neither a defect in the supplied manuscript nor an error attributable to Totaro. Superseded v1 is preserved, not silently rewritten.

## T08-STACKS-02TX-DIMENSION

**Location and kind:** Stacks02TX; Lemma42.36.2 localization paragraph; mathematics.

**Printed or proposed statement:** The localization paragraph calls the displayed total projective-bundle class a k-cycle.

**Corrected statement:** It is a (k+r−1)-cycle.

**Evidence:** Each summand c1(O(1))^i cap pi^*(alpha_i) has dimension (k+i)+(r−1)−i=k+r−1. The complete downloaded live primary proof was read. Proof record: STRONGER_RANGE_CITATION_ADDENDUM.md §3.

**Scope:** External local dimension error. The projective-bundle formula and its induction survive unchanged.

## T08-SCAVIA-CH-DEGREE

**Location and kind:** Scavia arXivv2 only; p2; mathematics.

**Printed or proposed statement:** The p2 introductory infinitude question uses CH³(E³_Qbar)/ell.

**Corrected statement:** The group is CH²(E³_Qbar)/ell.

**Evidence:** The actual p2 image and Theorem1.2; in codimension3 the degree-zero zero-cycles over an algebraically closed field are divisible, so their mod-ell quotient leaves only the finite degree quotient. Proof record: SCAVIA_SOURCE_CHECK.md.

**Scope:** Definite external mathematical-degree error in arXivv2 only; journal persistence was not checked.

## T08-SCAVIA-GALOIS-ACTION

**Location and kind:** Scavia arXivv2 only; p5 §4.1; mathematics.

**Printed or proposed statement:** For every finite intermediate kprime/k, the individual group H¹(kprime,N) is called naturally a continuous G_k-module.

**Corrected statement:** G_k acts on the full directed family and its direct limit by conjugating fields. A fixed term has the normalizer action; it is preserved by G_k when kprime/k is Galois.

**Evidence:** Conjugation sends G_kprime to G_(gkprime); actual p5 image and complete §4.1 read. Proof record: SCAVIA_SOURCE_CHECK.md.

**Scope:** External action-scope error in arXivv2. The direct-limit intermediate Jacobian remains well defined.

## T08-SCAVIA-DIAGRAM-ARROW

**Location and kind:** Scavia arXivv2 only; p5 after(4.1); mathematics.

**Printed or proposed statement:** The paragraph after diagram(4.1) identifies the left vertical arrow as injective with image J_ell²(W)^(G_kprime).

**Corrected statement:** This is the right vertical cohomology restriction arrow H¹(kprime,H³(Wbar,Zell(2))/tors)→J_ell²(W).

**Evidence:** The actual p5 diagram identifies the domains and codomains; the left vertical map has Chow codomain. The weight/descent lemma applies to the right map. Proof record: SCAVIA_SOURCE_CHECK.md.

**Scope:** External mathematical identification error in arXivv2; the final argument uses the corrected cohomology map.

## T08-SCAVIA-ELL5-SCOPE

**Location and kind:** Scavia arXivv2 only; Lemma5.2/Prop5.4 pp8–9; local proof endpoint unsupported, not refuted theorem.

**Printed or proposed statement:** Lemma5.2 and Proposition5.4 allow ell≥5 while the cited Theorem2.1 proof requires p>i+2 with i=3.

**Corrected statement:** That supplied argument establishes ell>5. Either restrict those local uses to ell>5 or provide an additional endpoint argument for5. The main Theorem1.2 already has ell>5.

**Evidence:** The exact hypothesis of Theorem2.1 and the local proof on pp8–9 were read. Proof record: SCAVIA_SOURCE_CHECK.md.

**Scope:** UNSUPPORTED PROOF ENDPOINT, not a refutation of the ell5 statement. No effect on the manuscript choice7 or main stated strict range.

## T08-SCAVIA-RESTRICTION-TARGET

**Location and kind:** Scavia arXivv2 only; Def6.1(v)p11; mathematics.

**Printed or proposed statement:** Definition6.1(v) repeats F_j as the target field of the restriction map for j<i.

**Corrected statement:** The target is H¹(F_i,H¹(P¹_Fbar,M0)); the source is H¹(F_j,H¹(P¹_Fbar,M0)).

**Evidence:** The tower F_j⊂F_i and the square in Proposition6.2 force that restriction target; actual p11 image inspected. Proof record: SCAVIA_SOURCE_CHECK.md.

**Scope:** External mathematical-map formula error in arXivv2. The zero transition condition is restored.

## T08-SCAVIA-FIELD-DEGREE

**Location and kind:** Scavia arXivv2 only; p13; mathematics; nearby purely notational indices separately identified.

**Printed or proposed statement:** The restriction multiplier is printed [F_j:F_i]; the earlier counting degree uses the wrong base, and the iteration lower index is printed i≥i.

**Corrected statement:** Use [F_i:F_j], m=[E:F_1] in the cover/counting paragraph, and i≥1 in the list.

**Evidence:** Restriction of a finite-field Frobenius homomorphism multiplies by the extension degree [F_i:F_j]; the cover and q are defined over F1. Actual p13 image inspected. Proof record: SCAVIA_SOURCE_CHECK.md.

**Scope:** The reversed extension degree is a mathematical formula error. The adjacent repeated iteration index is presentation. All findings are scoped to arXivv2.

## T08-SCAVIA-PRIMITIVE-POINT-CHOICE

**Location and kind:** Scavia arXivv2 only; p13; proof choice refinement.

**Printed or proposed statement:** The inductive choice is written u_i in N_f(F_i), which alone does not impose the full residue-field condition.

**Corrected statement:** Choose u_i in Nprime_f(F_i), the smaller set proved nonempty immediately before this choice.

**Evidence:** Definition6.1(vi), the definitions of N_f and Nprime_f, and the actual p13 counting/selection paragraph. Proof record: SCAVIA_SOURCE_CHECK.md.

**Scope:** Local proof-choice refinement in arXivv2; no additional existence theorem is needed.

## T08-SCAVIA-MOD-ELL-INJECTION

**Location and kind:** Scavia arXivv2 only; Cor1.4 proofp16; unverified stronger inference; not asserted false for Fermat.

**Printed or proposed statement:** The proof of Cor1.4 describes an injection from G/ell into the product ell-torsion as an immediate consequence of Schoen0.2.

**Corrected statement:** Schoen0.2 directly injects the tensor product G tensor Qell/Zell. The natural G/ell→that tensor can have primary-torsion kernel. Finite fixed-order Chow torsion bounds the kernel and yields the sufficient infinite-corank/infinitude conclusion, as already proved by Schoen2000 Prop3.1/Lemma3.2.

**Evidence:** G=Z/ell is an adverse abstract-group example to the formal inference. Complete Schoen p185 proof and source image were read. The focused follow-up did not establish an additional Fermat-specific divisibility theorem. Proof record: SCAVIA_SOURCE_CHECK.md §5.

**Scope:** INFERENCE GAP IN THE STATED JUSTIFICATION, not a proof that the particular Fermat injection is false. The manuscript uses its explicit finite-kernel argument and requires only a nonzero tensor, so the gap is not imported.

## T08-CTS-FINITE-INDEX

**Location and kind:** CTS2026 author/arXivv1; TheoremA.1 proofp31; mathematics.

**Printed or proposed statement:** TheoremA.1 proof says Griff²(X) is a finite-index subgroup of A²(X)=CH²(X)/algebraic equivalence.

**Corrected statement:** Its cokernel is the finitely generated free cycle-class image in torsion-free H⁴(X,Z), and here it is nonzero. Delete the unused finite-index assertion or replace it with this free-cokernel statement.

**Evidence:** The theta-square class has nonzero cohomology, proving that quotient has positive rank and the index is infinite. The actual p31 image and complete AppendixA proof were read by this worker, root and referee. Proof record: STRONGER_RANGE_CITATION_ADDENDUM.md §2.4; LATE_LITERATURE_REFEREE_ADDENDUM.md.

**Scope:** Definite external intermediate assertion error in the inspected2026 author/preprint version. The torsion equality used by the proof and TheoremA.1 survive the correction.

## T08-SCAVIA-SUZUKI-VARIETY

**Location and kind:** Scavia–Suzuki2023; Lemma5.1 proofp14 coefficient/base-change paragraph; local mathematical-variable formula.

**Printed or proposed statement:** In the intermediate coefficient/base-change paragraph of Lemma5.1, two Chow groups, the cohomology group and alpha-prime are written with X before X is defined.

**Corrected statement:** Use Y throughout that intermediate paragraph; only afterwards set X=Y×E for the exterior-product construction.

**Evidence:** The immediately preceding object is Y and the subsequent line defines X=Y×E; the complete Lemma5.1 proof pp13–14 was inspected in the published primary. Proof record: STRONGER_RANGE_CITATION_ADDENDUM.md §4.

**Scope:** External local variable/formula error in a scope-comparison source. It changes no theorem statement and is not a manuscript dependency.
