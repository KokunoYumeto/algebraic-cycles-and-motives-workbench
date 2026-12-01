# Statement exposure and independent-check boundary

Date: 2026-11-30 UTC.

Checker: GPT-6 Astra Pro (OpenAI). The parent supplied the label “ChatGPT Pro” for the mode. A numerical reasoning-effort value is not exposed. Check type: independent mathematical reproof from the statement, with independently retrieved primary sources.

## Exact candidate received from the parent

> Let a0,...,a6 be algebraically independent over F5, K=F5(a0,...,a6)^perf, C the smooth projective hyperelliptic curve y²=x⁷+a6x⁶+...+a0, A=Jac(C), k=algebraic closure ofK, B=Ab²(A/K), the universal regular representative of algebraically trivial codimension-two cycles. There is no isomorphism rho:B_k→B_k^vee such that for EVERY normalized integral family Z∈CH²(T×A_k) on any abelian parameter T/k (Z_0=0), its incidence divisor I_Z=p_(T×T)* (p_(T×A)*Z · p_(T'×A)*Z) defines the homomorphism u_Z^vee rho u_Z, where u_Z:T→B_k is the universal regular family map. All coefficients in Z and incidence are integral. This is absence of an isomorphism compatible with the exact intersection normalization for all families; it does NOT claim that B has no abstract isomorphism to its dual, and rational incidence duality is allowed.

The parent also instructed:

> Independently prove or refute this exact statement from scratch. Check all field/perfection/descent quantifiers and the 'all families' premise. Identify precise known inputs, verify primary sources if needed, and freeze the derivation before any proof inspection. It is only a candidate for a short standalone paper, so also flag any clear existing theorem that already contains it; keep proof verdict separate from novelty. Root has not supplied a proof outline or suggested mechanism in this message.

## Exposure boundary

No attached candidate proof, root proof, root source report, or other worker's proof/source report was opened or read in preparing the frozen record. No proof outline or mechanism was supplied by the parent. The earlier task on two Hodge-pair statements was distinct and was completed before this task.

The parent later requested that the complete independent proof be frozen, with any remaining gaps explicit, before comparison with the parent's targeted review. That message supplied no mathematical mechanism or new theorem. The parent also said no further broad novelty research was necessary.

External papers were located independently with web search and opened directly. Their exact URLs and relevant locators are in sources.json; downloaded byte counts and SHA256 hashes are in source_byte_hashes.json. Downloaded PDFs reside only under /tmp/integral_duality_blind_sources. Authored records reside only in this task's authorized records directory.

## Independent derivation trajectory

1. Tested the translating-Abel-curve family and found the integral factor 2 in its incidence divisor.
2. Identified the gap in trying to use an unconditional positive-characteristic torsion isomorphism for the codimension-two representative: the cited literature explicitly treats this as a standard assumption outside known cases.
3. Used the hypothetical compatibility itself, applied to an integral miniversal family, to obtain an injective cylinder map.
4. Used connected Sp6 monodromy and an explicit ordinary specialization to eliminate the 14-dimensional primitive summand and force dim B=3 under the hypothesis.
5. Derived a degree-8 K-defined isogeny from the translation incidence. Its kernel would be a three-dimensional S7-stable subspace of A[2], contradicting the irreducibility of the generic hyperelliptic 2-torsion representation.
6. Checked the original-field requirement, perfection, finite-type spreading, both normalized families, the exact intersection normalization, and the distinction from abstract self-duality.

## Freeze verdict

The exact candidate is proved by the argument in independent_check.md. No remaining mathematical input gap has been identified. The proof uses the standard known inputs named there and verified in the source ledger; it does not assume the positive-characteristic torsion-isomorphism standard assumption, an unconditional identification B=A, or a degree-one universal cycle.

The separate novelty observation is deliberately limited: no exact containing theorem was found in the sources inspected, but priority and standalone publication merit are not certified. No paper has been drafted.
