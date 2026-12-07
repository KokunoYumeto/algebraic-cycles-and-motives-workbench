# Paper 01 — Targeted arithmetic range-extension check

**Checker:** GPT-6 Astra Pro; inherited effort not exposed. **Date:** 2026-12-06 (UTC).
**Check type:** primary-source premise matching and independent logical specialization. This is neither a fresh proof of the imported Selmer theorem nor a Lean/kernel recheck. No manuscript edit or new computation was performed. Prepared while the filesystem environment was offline.

## Verdict

The published mathematical input in Mok–Zheng §2 supplies the premise of Pintar Theorem 1 in its required range. Their combination therefore gives K_{4k}(Z)=0 for 1≤k≤50. Through the integral comparison already checked in the paper-01 audit, this extends c_m=1 to every odd 3≤m≤101.

The correct attribution is **Mok–Zheng §2 together with Pintar Theorem 1**. Mok–Zheng Theorem 1 alone stops at degree 120; Pintar Theorem 1 alone is conditional. The conclusion is a deduction from these published results, not an independently rebuilt arithmetic certificate.

## Primary sources and decisive locators

1. Mok, C. P., & Zheng, H. (2026). *Vanishing of K_{4m}(Z) through degree 120*. Hexagon 2611.00998v1. https://hexagonmath.org/pdf/2611.00998v1
   Source read directly: https://hexagonmath.org/api/v1/works/2611.00998v1/source?path=selmer.tex
   §2, source lines 3–6: unrestricted even e≥2, primes ℓ>2^31, and 2e<ℓ−1.
   Lines 39–56: specialization and construction of OneCharU_s, including supplied HypothesesH' and integral Selmer-length identification.
   Lines 57–66 and 78–82: target trace, admitted branches, coefficient embedding, and all-Galois-element quantifier.

2. Pintar, L. (2026). *Two-field Hecke tests for vanishing of K_{4k}(Z) through degree 200*. Hexagon 2611.01064v1. https://hexagonmath.org/2611.01064v1
   Source read directly: https://hexagonmath.org/api/v1/works/2611.01064v1/source?path=main.tex
   Theorem 1, source lines 57–66: conditional input and degree-200 conclusion.
   §1.1, lines 93–127: coefficient module, strict conditions, normalization, and pointwise quantifier.
   Proposition 2, lines 128–208: the separate argument obtaining a single representation.
   Bibliography, lines 590–596: fixed Lean interface and Mok–Zheng version.

## What supplies the premise

Mok–Zheng identifies the required statement as OneCharU_s for the trivial character modulo 2, coefficient ring Z_ℓ, and E=Q(√−3),Q(√−7). Its construction is the oneCharU_of_katoTwoW_rig_admI_automorphy term passed to corGK_of. The paragraph then supplies HypothesesH' by published_hypotheses_from_patching_alt(litN, SR.descWeak). It does not leave that package as an additional assumption. The section's e is arbitrary subject to its displayed inequalities; the later determinant range does not restrict this earlier input.

This is use of the pointwise input to the height theorem, not an attempted converse from its final height estimate. In particular it imposes no extra ineffective lower bound of the form log ℓ>C(e+1)^A.

## Independent matching and attempted obstructions

For Pintar's even 2≤e≤100 and prime ℓ≥2^31:

- Since 2^31 is composite, ℓ>2^31 automatically.
- Since 2e≤200 and ℓ−1≥2^31, one has 0<2e<ℓ−1. Thus the divisibility exclusion ℓ−1∤2e is automatic.
- The level 2 is even and prime to ℓ. The character is exactly trivial at that modulus; its conductor being 1 creates no change of input.
- The parity identity is 1=(-1)^e. The character order is 1, hence prime to ℓ.
- The discriminants −3 and −7 are odd and prime to both 2 and ℓ. Minkowski's ideal bound is (2/π)√d<2 for d=3,7, giving class number one. Ramification at d proves that neither quadratic field is contained in the ℓ-cyclotomic field, which is unramified at d.
- Z_ℓ has ramification index 1. There is no coefficient extension or rationalization in passing between the two statements.

Both presentations use the torsion module (Q_ℓ/Z_ℓ)(−e) and the rational strict Selmer group: unramified at finite places and locally zero at 2 and ℓ. The target is 1+χ_ℓ^e+χ_ℓ^(−e), with a fixed comparison embedding. The two branches are the same Adm3U_s/Adm2A alternatives, at their respective level parameters 2 and 2d. Thus no Tate twist, tensor normalization, character, or base-field substitution is being made.

The input quantifies over every Galois element, allowing the witnessing representation to vary. Pintar derives the stronger fixed-representation conclusion later. The combination does not silently reverse the quantifiers. Nor does it require the Gaussian-field modification: both fields used here have odd discriminant.

## Translation to the paper's motivic index

For odd m≥3, put k=(m−1)/2 and e=m−1. Then
K_{2m−2}(Z)=K_{2e}(Z)=K_{4k}(Z).

The range k≤50 is precisely m≤101. The already checked integral coefficient/localization argument injects each odd-primary obstruction from H²(Spec Z,Z(m)) into K_{2m−2}(Z)/ℓ. Its vanishing eliminates every odd-primary part; the group's established oddness eliminates the 2-primary part. Hence its order c_m equals 1. This is an integral implication; tensoring only with Q would not suffice.

## Exact scope and limitations

I directly read the two named primary source files and compared the hypotheses, coefficient/twist conventions, quantifiers, and numerical range. Retrieval of the pinned raw Lean files failed at GitHub, its raw/API endpoints, and the attempted CDN. I therefore do not certify identity of the two source archives at the byte level, compilation, absence of additional formal axioms, or a fresh construction of every field of HypothesesH'. These are not claimed as performed checks.

The affirmative conclusion is at the published-mathematical-input level expressly requested: Mok–Zheng's supplied arithmetic input, composed with Pintar's conditional theorem. The latter's archived determinant computations were not replayed in this follow-up.

