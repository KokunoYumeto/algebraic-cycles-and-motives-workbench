# Self-audit before comparison

This is a same-model self-audit by GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; numerical effort not exposed. It is not an independent human referee report, a different-model review, or formal verification.

## Verdicts

| Item | Frozen verdict | Exact scope |
|---|---|---|
| G: (2) ⇔ (3) | Proved | Every complex abelian variety, every g≥1, ordinary integer cycles and actual homomorphisms |
| G: (2) ⇒ (1) | Proved | Explicit Poincaré divisors pushed from A×C; no polarization restriction on A |
| G: (3) ⇒ (1) | Proved | Composition of the preceding two results |
| G: (1) ⇒ (2)/(3) | Unproved here | Exact ordinary-integral gap isolated in §5 of the proof; no counterexample claimed |
| H: P²/2 ∉ R_sh² | Proved | Integral numerical Chern ring exactly as stated |
| H: mixed(R_sh³) ⊆ 2ℤ | Proved | All semihomogeneous bundles, all positive ranks, no simplicity assumption |
| Arbitrary algebraic cycles or bundles | No obstruction claimed | The argument applies only to bundles with exponential Betti Chern character |

## Hypothesis and integrality audit

1. **G really is arbitrary-dimensional.** The mixed homology argument uses n=2g and the ordinary integral Künneth decomposition. No step sets g=2. The g=1 endpoint is included.
2. **The retraction is integral.** In the curve-to-Jacobian construction, signed curve coefficients are inserted into the outgoing homomorphism. The composite is id, not a nonzero multiple of id.
3. **No hidden normalization degree.** An irreducible curve is replaced by its normalization, whose cycle pushforward has degree one. Constant maps have zero one-cycle pushforward.
4. **A full R_A representative is constructed.** Subtracting the two axis curves removes both pure Künneth components integrally. The mixed component is not mistaken for the whole class.
5. **Signs do not conceal an integer.** The exterior calculation of R_A produces a sign times the identity tensor. Only a sign, never 2g or a factorial, is adjusted. H uses exactly the specified normalization m(P³/6)=1.
6. **The projector is only cohomological.** The proof produces an ordinary cycle with Betti class δ₁; it does not assert an idempotent in the integral Chow ring.
7. **Correspondence directions are compatible.** The first-projector proof uses the packet's contravariant action. The pushed divisor acts by the dual of v_i u_i and has bidegree (1,2g−1). Transposing reconciles a homological convention.
8. **The missing implication is not silently supplied.** A codimension-g cycle with the class δ₁ is not assumed to factor through a curve. Rational h¹ factorization and rational Fourier transforms do not prove the ordinary-integral conclusion.
9. **The literature statement is dated accurately.** The 2024 paper explicitly leaves the converse open. This is not elevated into a universal claim that no future proof exists; the reconstruction simply did not establish one.
10. **H uses the full End(A)=ℤ assumption where needed.** It gives NS(A)=ℤL, the integral mixed NS summand, and scalarity of mixed curve homomorphisms. No Mumford–Tate assumption is inserted.
11. **The polarization type is used concretely.** The coefficients (1,2) on A and (2,1) on Â create the two different blocks responsible for the extra 2-adic factor.
12. **Nonsimple bundles are covered.** Mukai's decomposition includes unipotent factors and common slope. No direct sum is assumed semisimple, and no finite rank list replaces the theorem.
13. **The zero bundle is harmless.** It contributes no positive-degree Chern generators. Ranks one and two satisfy the displayed c₃ formula with value zero.
14. **Integral Chern character is restricted to torus topology.** The proof supplies the K-theory exterior basis and Bott normalization ch(u)=η. It does not claim this integrality for arbitrary spaces.
15. **Betti integrality is not integral algebraicity.** Integral coefficients of ch(E) are used only as lattice divisibility conditions. No ch_j(E) is asserted to be an ordinary integral Chow class.
16. **The arithmetic proof is uniform.** The block coefficient minima prove v₂(r)≥2k+1 for every rational slope with v₂(z)=−k. The q=0 case is included by v₂(0)=+∞.
17. **Odd denominators are not ignored.** The coefficient identities give rxy, rxz, ryz, rz², rzq∈ℤ before the 2-adic parity analysis. Parity is applied only to expressions already proved integral.
18. **The numerical coordinate is legitimate.** The six-by-six intersection matrix has determinant 5120. The P²/2 coordinate cannot be changed by a numerical relation in the relevant span.
19. **Numerical equals homological is not assumed.** Homological equalities imply numerical equalities. The explicit nondegenerate pairing supplies the converse information needed only on the divisor span.
20. **The curve coefficient factors through numerical equivalence.** The formula m(γ)=∫γP/4 follows from the mixed tensor and m(P³/6)=1. Pure curve components contribute zero.
21. **The graded-ring argument is exhaustive.** Degree two is generated by c₂ and products of c₁; degree three by c₃, c₂c₁ and triple c₁ products. All three degree-three types are proved even.
22. **The restriction is preserved.** Nothing here proves nonalgebraicity of R_A or nonsplitness of the type-(1,2) surface. H is a construction obstruction for the specified Chern ring.

## Verification actually performed

`verification.py` implements exterior multiplication in an eight-generator rational exterior algebra, independently of the parity proof. It verifies:

- D⁴/24 = (2xy−z²)²;
- abP = −P³/3, aP² = −a²b/2, and bP² = −ab²/2;
- the six-by-six pairing matrix and determinant 5120;
- m(D³) = 6z³−12xyz;
- m(HD²) = −4A₀yz−4B₀xz+C₀(6z²−4xy).

It also checks 6,859 rational slopes and 20,577 rank cases obtained from the exact coefficient denominator of exp(D), including degenerate q=0 cases. These finite checks are illustrative consistency checks; the proof in §8 is the argument for every rank. The authorized packet's SHA256 was computed and matched the supplied value.

## Source-access and independence qualifications

The original Mukai full text was not successfully retrieved. The precise structure theorem and isogeny pushforward theorem were verified in the published 2026 article by Gross–Kaur–Ulirsch–Werner, which explicitly identifies the original Mukai locators. The proof does not rely on an unverified minimal-rank formula for semihomogeneous bundles.

An initial broad search returned snippets from apparent project-authored public pages. They were not opened. Some snippets contained general mathematical proof fragments and one contained the standard semihomogeneous exponential Chern-character formula; thus a claim of literally zero public project-text exposure would be false. No target parity argument or purported proof of G's missing implication was seen. The detailed log records these exposures. Subsequent research used identified published sources and more targeted queries.

A subsidiary audit agent was requested with a self-contained torus-integrality question; creation failed because the thread limit was reached. No subsidiary report or mathematical content was received. The present record therefore remains a single same-model reconstruction and self-audit.

## Freeze boundary

This audit, the proof, source/exposure log, executable check and check output are included in the accompanying SHA256 manifest. No source comparison is authorized by the act of freezing itself. A later comparison, if explicitly authorized by the parent task, must be recorded separately and must not overwrite the frozen proof or its pre-comparison verdict.
