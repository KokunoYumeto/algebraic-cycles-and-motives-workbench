# Root proof reading, Paper 06 — 30 November 2026

Reader: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; numerical effort not exposed. This is an exposed full proof review, not a fresh independent attempt. No human check is claimed.

## Exact input coverage

Read the complete public source of hexagon:2611.01067v1, SHA256 5531fe0a6117910df58e4ec412448cd0701b49cc0c9cd82bd35463c8a612405c, including the proofs, references and historical provenance. Read cote14 scans68–71 of the transcription of record: rational inverses in Proposition2.7 and the two distinct integral questions on manuscript sheet70.

Read in full the attached C.4ab partial-Fourier proof, C.4q proper-abelian-subvariety lattice, C.4r numerical criterion, C.4t principal-polarization classification, C.4u supersingular application, C.4v/w/x real-multiplication refinements, C.4y semihomogeneous obstruction and C.4l divisor-product calculation. The exact paths are in records/sa06_jacobian/RESULT_DISPOSITIONS.tsv. Historical checked status is preserved; these are additional current readings.

## Proof findings incorporated in the draft

- The arbitrary first-projector input makes all higher transformed Chern-character terms have strictly positive first-minus-second factor degree. The difference-zero part of the total Chern class is exp(P). Thus c_(2g-1) has the required mixed curve tensor. Projection and inclusion remove the pure factor components integrally. This uses ordinary K-theory Chern classes, not division in an integral Chow group.
- The frozen surface attempt independently reaches this c3 improvement. Its full proof, self-audit, higher-dimensional note and exposure record were read only after its 09:32:08 freeze. A separate fresh worker has received only the arbitrary-dimension statement; its result is pending.
- In the restrictive parity theorem, the primitive norm-four lattice forces 4|(n-s). The exact coefficient 3(t^2-s)-(n-s)/2 is correct. The same formula applied to ell boxtimes ell constructs -2 internally, so its Bezout conclusion does not need a separate factor-two theorem.
- The numerical criterion uses a finite free numerical lattice and every local prime, including the characteristic-prime crystalline source. Its reverse implication uses numerical Matsusaka and gcd(3,2)=gcd(5,6)=1; no conjectural equivalence of numerical and homological cycles is assumed.
- The real-multiplication order refinement requires local maximality at each excluded prime. The lattice of balanced forms localizes exactly, and adding a large multiple of the given positive form preserves local perfection. Good reduction preserves the needed Euler characteristics without requiring specialized ampleness. The ordinary lifting argument retains the endomorphisms and polarization, including characteristic two.
- The principal-polarization classification uses det [[a,b],[b,2c]]=1. Reduction modulo eight makes a,c,b odd. The unique nonzero isotropic vector modulo two forces the isometry matrix to lift through 1 x lambda. This proves uniqueness up to automorphism; the initial polarized non-Jacobian assertion is Borowka's known theorem.
- The proper-support lattice requires simplicity, End=Z, primitive type with d1=1, and dimension two or three. Quotienting the rational radical descends the integral Riemann form on the quotient lattice without dividing an isogeny degree. Full-span curves are not covered.
- The semihomogeneous argument includes nonsimple bundles via the same-slope/unipotent structure theorem. The 2-adic rank argument proves the coefficient restriction for every rank; the finite enumeration does not substitute for it. Its numerical Gram determinant is nonzero.

## Computation and source limits

The original exterior/parity and semihomogeneous programs were executed byte-for-byte, with only runtime __file__ redirected to isolate output. Input hashes, actual output hashes and runtimes are recorded in records/jacobian_computations/attached_reruns/RERUN_RECEIPT.json. They passed 4913 scalar-parity cases, 41 multiplication-graph cases, and 8074 semihomogeneous necessary-condition tuples, plus the exact symbolic identities.

Primary pages newly opened by root include Voisin's published Definition1.9 and the discussion after Remark1.12 on p2473, and Proposition2.8/Lemma2.9 pp2479–2480. Homology H1 in that source is transpose-equivalent to the contravariant H^1 convention in the paper. The source worker is separately binding all remaining exact source claims to opened versions and bytes. Until that reconciliation and the other fresh attempts finish, no whole-paper PASS is declared.

## Other packet decisions

Read the sealed enriched-Hodge and exterior-weight screens in full. Both recommend supporting/known-mechanism dispositions, not new standalone papers; their exact examples are not falsely claimed to have appeared verbatim in prior literature. These are sorting screens only. Their final scoped inventory updates remain pending.

Read C.4aa's complete transfer countermodel. Its graph component depends on the C.4z rounding argument and should travel with it to the combinatorial-geometry series. The Jacobian revision claims no graph-to-cycle obstruction and therefore does not need that pair as a proof premise. The source reader agrees with this subject placement. Final inventory changes are still pending.
