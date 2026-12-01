# Separate consequential extension: arbitrary dimension

This file belongs to the same frozen, statement-only attempt as the surface proof. It was not obtained by comparison with another agent or the project proof. Author: GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode, 30 November 2026. Numerical effort setting is not exposed.

## Precise assertion reached by this argument

Let A be a complex abelian variety of dimension g. If its integral cohomological first Künneth projector has an ordinary integral cycle representative, then A is an actual direct summand of a finite product of Jacobians. Together with the classical reverse implication, this would identify the two properties in every dimension.

The published 2024 Voisin source, printed p. 2473, leaves the general reverse implication open. The present record makes no novelty claim. The dimension-independent conclusion is a serious audit target, not a reason to omit the already explicit surface calculation.

## Proof mechanism and exact hinges

1. Write the codimension-g representative as a sum of subvarieties and lift it to the sum kappa of their structure-sheaf classes in integral algebraic K-theory. Then `ch_j(kappa)=0` for `j<g` and `ch_g(kappa)=delta_1`.
2. Apply the partial Poincaré transform in integral K-theory to obtain E on `A x Ahat`. Relative Grothendieck–Riemann–Roch has Todd factor 1.
3. An input bidegree `(a,2j-a)` transforms to `(a,a+2g-2j)`. Hence all output degree differences are nonnegative; equality occurs only for j=g.
4. The partial transform of the diagonal structure sheaf is the Poincaré line bundle. Separating factor degrees gives `F(delta_1)=P`. Therefore the difference-zero part of `ch(E)` consists of P and no other positive-degree term.
5. Projection onto degree difference zero is a ring homomorphism on the subring with nonnegative differences. Apply it to

   `c(E)=exp(sum_{r>=1} (-1)^(r-1)(r-1)! ch_r(E))`.

   It follows that the difference-zero part of `c(E)` is `exp(P)`.
6. The integral curve class `c_{2g-1}(E)` consequently has mixed component `P^(2g-1)/(2g-1)!`. Its only other possible component has bidegree `(2g,2g-2)`, removed by subtracting `[0_A] x p_Ahat* c_{2g-1}(E)`.
7. The resulting curve class has mixed Matsusaka homomorphism `(-1)^g id_A` in the compatible basis convention. An integral sum of curve components factors that map through their Jacobians. Absorbing the sign gives the identity.

There is no step here requiring an integral Chow Fourier transform, algebraicity of individual Künneth projectors other than the initial delta_1, or an actual bundle of positive rank. All Chern classes are Chern classes of an integral virtual bundle on a smooth variety.

## Specific challenge questions for the next checker

- Is the leading-term lift valid for an arbitrary integral Chow representative without smooth supports? The invoked standard answer is yes, using structure sheaves on the smooth ambient product.
- Does the partial transform preserve the claimed first-minus-second factor degree inequality? The formula above is an explicit consequence of integration in the second factor.
- Can positive degree-difference terms combine to produce difference zero in a Chern polynomial? They cannot, because all differences are nonnegative and additive under cup product.
- Can an integral virtual bundle have the required high Chern class even when its virtual rank is zero? Yes: virtual Chern classes are defined by the quotient of total Chern classes and need not vanish above the virtual rank.
- Does knowing only the mixed component give an actual endomorphism? Yes: the curve normalization construction is integral, and the induced endomorphism depends only on the mixed homology tensor. The extra pure component can also be removed algebraically.

No obstruction was found in this reconstruction. The supplied exact script checks the normalized mixed coefficient for dimensions 1 through 4 and the complete surface Fourier calculation. These finite checks do not replace the abstract proof.
