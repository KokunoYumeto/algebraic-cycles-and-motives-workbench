# Paper 01: height-zero J mechanism verification

## Preservation and status

This is the exact pending-save text frozen from the structured verification notes retained in tool state. The note strings below are preserved verbatim. This is not a byte-for-byte reconstruction of the earlier failed filesystem write.

The workspace is offline. No successful filesystem save or on-disk hash is claimed. Any SHA-256 recorded for this text is a logical-text hash of its UTF-8 bytes, without a BOM, using LF line endings and one final newline.

Intended save path: /workspace/scratch/26bba572f9b0/audit_work/records/p01_height_zero_J_verification.md

Verification mode:

Manuscript-exposed verification of a proposed statement-only reconstruction, not fresh reconstruction.

Recorded status:

PASS for complete height-zero mechanism, including global regular-base injection verified at primary Stacks0H8E. No substantive defect identified. Workspace offline; no file/hash created.

## Verified bridges and qualifications

### Check 1

Finite Galois L trivializes multiplicative/etale factors and characters, not the nontrivial full E[p^r] extension. Parent confirms reader already used precise wording.

### Check 2

j not in K^p remains non-pth over Ksep. Split E[p] would give etale orderp quotient E→E/H with dual radicial degreep, implying E≅(E/H)^(p), hence j pth. Thus q_r modp nonzero.

### Check 3

Normalized Kummer isomorphism: E(k[t])=E(k); H1(mu_pr) normalized kernelzero because unitsconstant/Pic0. Hence normalized finiteflat H1 injects into Witt characters, obstruction cup q.

### Check 4

Normalized H1(K[t],E) injects after Ksep by HS: restriction kernel constant H1(Gamma,E(k)), detected at evaluation0.

### Check 5

A nonzero polynomial orderp AS class remains nonzero in k((1/t)) by principal-part argument; divisions have full degreepr and fixed degreep subextension.

### Check 6

Norm q=N(b) forces v(b)=0. Residue field k separablyclosed makes all Galois residue actions trivial, q=bar(b)^pr. q nonpth forces simple residue degreepr, e1, no defect assumption. k has finite p-degree inherited from K.

### Check 7

Spriano caseII applies. Herbrand quotient formula to fixed degreep subextension has p^(r-1) positive integer terms, so fixed i1 bounds r. Thus no nonzero orderp infiniteheight, hence p^omegaM=0.

### Check 8

Beli over L(t): b=q_r(c t^m)^pr, [[b],q_r)=[[b],b)=0. Pic(L[t])0 and Br(L[t])→Br(L(t)) injection upgrades to actual H2(mu_pr) obstruction vanishing on L[t]. Lift and subtract constant fibre to normalize.

### Check 9

Finite-etale constant-extension corestriction of E[pr] torsors preserves normalization. First Witt coordinate is A(c)t^(prm), A=Σrho_barσ σq σc^pr. dA=Σrho_barσ σc^pr dσq. Apply nonzero coordinate functional on differential space and Artin independence to σ restricted to L^pr to choose c with dA!=0, even when p divides degree.

### Check 10

Finiteflat torsor algebra Q over K[t] is free as module. Identify with P_K[t] where P=O(E[pr]) finiteprojectiveR, adjusted by constant GL to respect chosen trivial fibre. Multiplication/unit/coaction/canonicaltorsormap/inverse are polynomial coefficient maps between finiteprojective modules with integral constant data. One nonzeroa clears nonconstantdenominators under t→at. Identities hold by torsionfree descent; positive constant rank and inverse canonical map give actual torsor onwholeR[t], including supersingularfibres.

### Check 11

Socle AS equation u^p-u=A t^(prm). Letn=p^(r-1)m, theta=u z^n. Integral polynomial reduction theta^p=A irreducible; O_F[theta] isDVR/valuationring and i(tau)=n exactly, no+1. Dilation multipliesA by pthpower so dA remainsnonzero.

### Check 12

A further p^r division yields cyclicorderp^(r+1) extension e1. All lifts of nonzero degreep quotient are primitive generators; i(σ^u)=iσ forp∤u by cyclic filtration/telescoping. Herbrand givesi1=p^r iσ, contradictingv_p(i1)=r−1.

### Check 13

NonzeroFpcombination ofsocles with distinctp-free m keepslargestdegree andnonpthleadingcoefficient, sosame valuation obstructsadditionaldivision: independent classesinUlmquotientu_(r−1). Countability givesexactaleph0multiplicity. Retain regular-base generic-injectivity lemma separately to transfer no-infiniteheight fromfield toglobalU.

### Check 14

Independently opened all of Stacks0H8E. It removes the dimension2 restriction: torsor sections extend and H1(W,G)→H1(K(W),G) is injective for any noetherian regular integral W and abelian schemeG. Etale-local trivialization reduces to G=Pic0 of dual; extend generic line bundle on regular dual, rigidify atzero; phi_L vanishes on densegeneric fibre hence globally, placing L inPic0. Uniqueness descends the sections. For W=U[t], composition through K[t] gives the required global-to-field normalized injection; this closes the final generic-injectivity gate.

## Primary sources inspected

### Source 1

Luca Spriano. (2000). On ramification theory of monogenic extensions.

https://www.maths.tcd.ie/EMIS/journals/UW/gt/ftp/main/m3/m3-I-18.pdf

18.0 p152: finite p-degree residue field; definition i_G. 18.1.1 p153: case II, well ramified, Theorem1(ii) Herbrand sum.

Retrieval record identifiers: turn784689242view1, turn769364291search3.

### Source 2

Constantin-Nicolae Beli. A representation theorem for the p^n torsion of the Brauer group in characteristic p. arXiv:1711.00980v3, 12 October2018.

https://arxiv.org/pdf/1711.00980v3

Proposition1.1 pp5: cup/symbol and norm criterion; Lemma2.2(i) pp6–7: [[b],b)_(p^n)=0 including p2.

Retrieval record identifiers: turn784689242view0, turn107236458view0, turn107236458view1.

### Source 3

The Stacks Project Authors. Remark110.74.2. Tag 0H8E.

https://stacks.math.columbia.edu/tag/0H8E

Entire remark, statements(1)–(2) and Picard-trick proof sketch; noetherian regular integral base in every dimension

Retrieval record identifiers: turn737862995view0.
