# Targeted derivation of the uniform descent bound

3 December 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode, review worker. This is a new derivation to be checked before insertion. It is not a blind reconstruction.

## Exact primary inputs opened

Axiom Math, *The Extended Riemann Hypothesis for Dedekind zeta functions of totally real fields*, hexagon:2611.01389v1 (29 November 2026), Theorem 1.4: Dedekind RH for every CM field. The supplied LaTeX `sections/introduction.tex`, label `thm:intro-cm`, was opened along with Corollary 1.2 and the paragraph spelling out the three published literature inputs. The current public record was checked. This is used as the established theorem directed by RH_AND_AFTER/00_READ_FIRST.md; this review does not certify its Lean development anew.

Wong, *On Stark’s class number conjecture and the generalised Brauer–Siegel conjecture*, Bull. Aust. Math. Soc.106 (2022), 288–300, proof of Theorem3.1, pp293–294, equations(3.3)–(3.5) and the immediately following Odlyzko estimate. Entire proof opened through the author’s primary PDF; the final analytic estimate is explicitly effective and uses the totally real base. Original Odlyzko1975 retrieval is still being attempted; no claim to have opened its mathematical text has been made.

## Derivation

Let K be CM, k=K^+, m=[k:Q], D=|disc(k)| and Δ=|disc(K)|=D²f, f≥1. Let χ be the quadratic Hecke character of K/k, so ζK=ζk L(s,χ). A zero of L(s,χ) in (1/2,1) would be a zero of ζK there (ζk is finite away from1), contradicting Axiom Math Theorem1.4. Thus Wong’s β1 is exactly 1−1/(4logΔ).

For x=Δ^(1/(2m)), the elementary maximum log(x)/x≤1/e implies

1−β1 =1/(4logΔ) ≥ e/(8m) D^(−1/m) f^(−1/(2m)).

Wong(3.3), which precedes the use of the class-C/Artin hypotheses, states with an effective absolute c5>0 that

hK/hk ≥ c5 (1−β1) D^(1/2−(σ−1)/2) f^(1/2) (2π)^(−m) ζk(σ)^(−1)

for 1+1/(4logΔ)≤σ≤2. Substitution gives precisely Wong(3.5) with g(m)=1 and c6=e/8. The next paragraph on p294 applies Odlyzko’s analytic estimate to this expression, supplying effective absolute c>0 and A>1 (at least for all effectively sufficiently large m) such that

hK/hk ≥ (c/m) A^m f^(1/2−1/(2m)) ≥ (c/m) A^m.

The class-C/Artin hypothesis in Wong’s proof is used solely to obtain its replacement for the β1 bound; it has been replaced above by proved CM RH. No Artin holomorphy or RH for arbitrary non-CM fields is needed.

As hK=H and hk≥1, H≥c A^m/m. The exponential exceeds H for every sufficiently large m, with an effective threshold: choose a rational a with 1<a<A and positive rational c0<c, then scan integers beyond the point where a^(m+1)/(m+1)>a^m/m until c0 a^m/m>H. Include the effective lower threshold for the analytic estimate. Hence an effectively computable integer C(H) bounds [K:Q]=2m. No field enumeration and no fixed-degree finiteness assertion is needed.

Each residue degree fv≤[K:Q]≤C(H), so lcm fv divides L(C(H))=lcm(1,...,C(H)). The proved central formula and divisor theorem give

nmin | n0 | 2 H d L(C(H)).

This is the desired uniform common multiple, with no remaining conjectural premise. Its numerical sharpness is not claimed. In the prime-half-degree construction, the existing ℓ|nmin now gives ℓ≤2H L(C(H)) for hK=H.

## Status

Author targeted derivation complete. Independent targeted referee confirmation pending. No source/PDF insertion yet.


## Completion of the proposed check

The root targeted referee approved this derivation before insertion; see UNIFORM_BOUND_ROOT_REFEREE.md. The original Odlyzko scan was then personally opened at printed pp.279,283–285, matching the exact substitution. The derivation is now Proposition7.2 of v3. This addendum supersedes any earlier pending status in this preparation record.
