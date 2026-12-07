# Exact stronger scope for the product-deformation repair

Checker: `/root/cyclotomic_citations`, GPT-6 Astra Pro; inherited effort not exposed. Date: 7 December2026 UTC. This is a separate targeted check of the root's proposed strengthening, after `SOURCE_CLOSING_LOCATORS_AND_REPAIRS.md` was accepted. No new literature search and no manuscript edit.

**PASS.** Smoothness is unnecessary in the corrected Proposition4.2 of Achinger–Zdanowicz arXiv:1606.04027v1. A precise sufficient statement is:

> Let X,Y be proper finite-type schemes over a field k, with `H⁰(X,O_X)=H⁰(Y,O_Y)=k` and `H¹(X,O_X)=H¹(Y,O_Y)=0`. Then the product map `Def_X×Def_Y→Def_(X×_k Y)` is smooth.

The conclusion refers to the same usual deformation functors and small Artinian extensions as in the source. It includes singular schemes. The exact H⁰ hypotheses replace any need to impose geometric connectedness and geometric reducedness separately.

Proof. Since the base is a field, the derived product is the ordinary product, and
`L_(X×Y)/k = Lp_X^*L_X/k ⊕ Lp_Y^*L_Y/k`.
Flat base change and the projection formula give
`Rp_X*O_(X×Y) ≅ O_X ⊗_k^L RΓ(Y,O_Y)` and the corresponding formula for p_Y. Proper finite type ensures bounded coherent cohomology in these formulas. Let C_X be the cone of `O_X→Rp_X*O_(X×Y)`, and similarly C_Y. The stated H⁰ and H¹ conditions put C_X,C_Y in `D^{≥2}`. The cotangent complexes L_X/k,L_Y/k lie in `D^{≤0}`, even when X,Y are singular. Consequently
`Ext¹(L_X/k,C_X)=Hom(L_X/k,C_X[1])=0`,
and the same vanishing holds for Y, because C_X[1] lies in `D^{≥1}`. The distinguished-triangle long exact sequences therefore make the induced map on Ext¹ tangent spaces surjective and the map on Ext² obstruction spaces injective. Additivity of the product's Kodaira–Spencer classes, as in the source's Lemma4.1, identifies these with the actual obstruction maps for each small extension. If a target lift exists, its vanishing obstruction and injectivity show that both factor lifts exist; tangent-space surjectivity then adjusts their product to the prescribed target lift. This is the infinitesimal lifting criterion for smoothness of the product map.

The prior smooth proper geometrically connected formulation remains valid as a special case. The explicit two-component counterexample to the original unqualified H¹-only assertion is unchanged. The homogeneous-space application satisfies the stronger theorem's exact cohomological hypotheses.
