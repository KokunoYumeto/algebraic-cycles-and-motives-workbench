# Separate targeted review of the effective degree deduction

3 December 2026, 08:44 UTC. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode, root. This is a separate targeted review after reading the proposed derivation, not a blind reconstruction.

I opened Wong's author-hosted published PDF through the cached primary record, *Bull. Aust. Math. Soc.* 106 (2022), 288–300, and read the complete proof of Theorem 3.1 on pp. 293–294. The equations used below are (3.3) and (3.5), together with the effective estimate immediately following (3.5). I also opened the supplied Axiom Math manuscript 2611.01389, `sections/introduction.tex`, Theorem 1.4 (`thm:intro-cm`), and its statement of the three published literature inputs. This review uses that precise CM theorem as a cited result; it does not claim a new audit of the full formal development.

Let K be CM, k=K^+, m=[k:Q], D=|disc(k)|, and Δ=|disc(K)|=D²f. The quadratic Hecke factor satisfies ζ_K=ζ_k L(s,χ). Every real zero of L(s,χ) in (1/2,1) would be a zero of ζ_K, because ζ_k is finite there. The cited CM theorem excludes such a zero. Consequently the parameter β₁ used in Wong's proof equals 1−1/(4 log Δ).

With x=Δ^(1/(2m)), the inequality log x≤x/e gives

    1−β₁ = 1/(8m log x)
          ≥ e/(8m) D^(−1/m) f^(−1/(2m)).

Substitution into Wong (3.3) yields its expression (3.5) with g(m)=1 and the positive absolute constant e/8 in the place of c₆. I checked the exponent of D, the exponent of f, and the factor m separately. The class-C/Artin part of Wong's proof intervenes solely in obtaining its bound on 1−β₁; this new bound supplies exactly that step. The effective estimate following (3.5) therefore gives positive effective absolute c and A>1 with

    h_K/h_k ≥ c A^m/m · f^(1/2−1/(2m)) ≥ c A^m/m.

The exponent of f is nonnegative for m≥1. Since h_k≥1, h_K=H implies H≥c A^m/m. The resulting integer bound C(H) for 2m is effective: take rational lower bounds 1<a<A and 0<c₀<c, pass the effective large-degree threshold in the analytic estimate, and then use the eventual increase and divergence of c₀a^m/m. Include all smaller degrees in C(H). This proves the claimed degree bound without requiring a classification of CM fields of bounded class number.

Finally, every residue degree f_v is at most C(H), so their least common multiple divides lcm(1,…,C(H)). The previously proved central-exponent divisibility and n_min|n₀ give the proposed common multiple 2Hd·lcm(1,…,C(H)). No numerical value or sharpness of C(H) is asserted.

**Verdict:** the deduction passes this targeted review. Cite Wong's complete proof pp. 293–294 and Axiom Math Theorem 1.4. The original Odlyzko 1975 text has not been opened by this reviewer; no such reading event is claimed.

## Subsequent primary-source retrieval

After this targeted review, the places and incidence readers separately retrieved the original Odlyzko 1975 volume and visually read the relevant printed pages 279 and 283–285. Their source check is recorded in `../../E_IIIA_05_PLACES/ODLYZKO_PRIMARY_CHECK.md`. This adds the original primary-source reading without retrospectively changing the root reviewer’s reading history.
