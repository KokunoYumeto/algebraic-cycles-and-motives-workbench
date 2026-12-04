# Sealed independent reconstruction attempt: surface testing theorem

Reader: GPT-6 Astra (OpenAI), ChatGPT Pro mode. Date: 3 December 2026. Input exposure: only `E_IIIA_04_SURFACES_V2/STATEMENT_ONLY.md`; no surface manuscript proof or revision diff has been read. This record was sealed before that exposure.

## Status

The complete reduction was not independently reconstructed. The implication from all smooth projective surfaces over the fixed finite field to the specified testing subclass is immediate by inclusion, and is verified. The reverse implication requires a geometric construction or a cohomological reduction that this independent attempt did not supply. Corollary B's passage from finite fields to all finitely generated fields likewise needs an external reduction that was not reconstructed here. These are explicit limits of the blind attempt, not objections to the supplied statements.

## Calculations completed independently

The numerical target has a natural exact Chern calculation. For a smooth divisor with class $mH$ in a smooth projective threefold $V$, write $K=c_1(\omega_V)$, $C=c_2(T_V)$ and $h=\deg H^3$. The tangent/normal exact sequence and adjunction give

$$K_Y^2=mK^2H+2m^2KH^2+m^3h,$$

$$c_2(Y)=mCH+m^2KH^2+m^3h,$$

hence

$$K_Y^2-c_2(Y)=m(K^2-C)H+m^2KH^2.$$

For ample $H$, $h>0$, so the ratio of these two exact degree-three polynomials tends to one and both leading coefficients are $h$. This explicitly verifies the asymptotic numerical mechanism that a reduction through high-degree divisors in a threefold would use. It does not construct the required threefold or establish the Tate reduction to it. Serre vanishing and the exact sequence of such a divisor also give a concrete route to the stated irregularity bound once the ambient $H^1(V,\mathcal O_V)$ vanishes; that ambient input was not constructed in this attempt.

A direct generically finite morphism from a geometrically simply connected surface to an arbitrary input surface cannot serve as a universal construction. Here is a proved obstruction for an abelian surface $A$ over an algebraically closed field of characteristic $p$. Suppose $f:Y\to A$ is a dominant generically finite morphism and $\pi_1^{\rm et}(Y)=1$. For every integer $n$ prime to $p$, pull back the connected finite étale covering $[n]:A\to A$ along $f$. Every connected component of the pullback is a copy of $Y$, since $Y$ has no nontrivial connected finite étale cover. A choice of component therefore supplies a morphism $g_n:Y\to A$ satisfying $f=[n]\circ g_n$. Dominance of $f$ forces dominance and generic finiteness of $g_n$. Degrees then give

$$\deg(f)=n^4\deg(g_n),$$

which fails for prime-to-$p$ integers $n$ with $n^4>\deg(f)$. Thus this attempted direct-morphism route does not establish the theorem. A proof must use another geometric or cohomological relation for such inputs.

For finite-field descent of divisor classes, the following averaging operation is checked. A divisor defined over a finite extension $k_m/k$ has a sum of its Frobenius conjugates defined over $k$; its cycle class is the corresponding orbit sum. For a Frobenius-invariant class represented over $k_m$, division of that sum by $m$ in rational coefficients recovers the original class. This verifies the descent operation needed to match the theorem's use of divisors over the original $k$ once representation over a finite extension is established. It does not provide representation of the class.

## Questions carried into the exposed referee read

- Identify the exact morphism, correspondence, or spectral-sequence relation that transfers a missing divisor class on an arbitrary surface to a test surface.
- Check that construction over the original finite field, including every rational-point or Bertini choice.
- Check the geometric simple-connectedness and $H^1(\mathcal O)$ inputs separately from the numerical Chern calculation.
- Check every finite-extension descent and every passage to geometric classes in Corollary B.

No surface source, proof or diff was used in producing this sealed attempt.
