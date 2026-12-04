# Additional statement-only reconstruction: Jacobian (iii) implies (ii)

3 December 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode, review-surfaces instance. This is a new supplement to the unchanged sealed partial attempt `JACOBIANS_INDEPENDENT_ATTEMPT.md`. Input remains only the statement supplied by the root agent. I have not opened any Jacobian review, source, proof, or search result for this implication. The construction below resolves the integral cofactor/sign calculation left open in that earlier attempt. It does not claim to resolve implication (i) implies (ii) or (iii).

## Conventions and the Poincare cofactor

Let A have complex dimension g>0 and put n=2g. Write Lambda=H_1(A,Z). The normalized Poincare bundle P on A times its dual identifies H_1(Ahat,Z) with Lambda^*: a class h corresponds to the functional v -> <c_1(P),v cross h>. Choose an oriented integral basis e_1,...,e_n of Lambda and its evaluation-dual basis e^1,...,e^n in H_1(Ahat,Z). Let x_i and y_i be the respective cohomology-dual bases. Then

    c_1(P) = sum_i x_i wedge y_i.

Both products x_1...x_n and y_1...y_n integrate to one. Here the complex orientation on the dual agrees with the dual orientation: the complex structure on Lambda^* is minus the transpose of the one on Lambda, since the Poincare class has type (1,1). On a real complex basis (v_1,Jv_1,...,v_g,Jv_g), minus transpose sends each first dual vector to the second dual vector, so it has the stated positive orientation. This proves the orientation assertion rather than selecting it arbitrarily.

The power c_1(P)^(n-1)/(n-1)! is integral and has only bidegree (n-1,n-1). Its expansion is

    (-1)^((n-1)(n-2)/2) sum_j
      (x_1 wedge ... omit x_j ... wedge x_n)
      wedge (y_1 wedge ... omit y_j ... wedge y_n).

Wedge with x_k wedge y_l and integrate. The result is zero for k different from l. For k=l it is (-1)^(n(n-1)/2)=(-1)^g: moving x_k past the n-1 y terms contributes (-1)^(n-1), and the two omitted-position signs multiply to one. Hence the Poincare dual homology class, viewed in

    H_1(A,Z) tensor H_1(Ahat,Z) = Lambda tensor Lambda^* = End(Lambda),

is exactly (-1)^g times the identity. Its other degree-two Kunneth components vanish by the bidegree calculation.

## Actual morphisms from the curve cycle

Assume the class in (iii) is represented by the ordinary integral curve cycle Z=sum_i m_i[Z_i] on A times Ahat. Normalize each irreducible curve to obtain a smooth projective curve C_i with maps f_i:C_i->A and h_i:C_i->Ahat. Normalization has generic degree one, so its pushforward represents the specified component with the same integer coefficient. Choose a point on each C_i and translate each map by its value there. Translation does not change the homology calculation. Denote the resulting maps by the same symbols.

There is an actual homomorphism

    v_i:J(C_i)->A

extending f_i along the based Abel map. There is also the actual homomorphism

    u_i:A -> Pic^0(Ahat) -> Pic^0(C_i)=J(C_i),

where the first map sends a to the Poincare bundle restricted to {a} times Ahat and the second is h_i^*. Thus u_i is defined by a family of degree-zero line bundles, and neither construction requires a rational isogeny inverse.

I compute their composition with signs. Fix a symplectic homology basis a_r,b_r of C_i, with the complex orientation and the dual cohomology pairing integral(a_r^* wedge b_s^*)=delta_rs. Write q_i:C_i->J(C_i) for its based Abel map. The normalized universal bundle P_C on J(C_i) times C_i pulls back under q_i times identity to the line bundle of the diagonal minus the two axes. Its mixed first Chern class is therefore

    sum_r (-a_r^* tensor b_r^* + b_r^* tensor a_r^*).

This sign is checked by wedging with a_r^* from the first curve and b_r^* from the second: the integral is one, as on the diagonal. Consequently its pairing sends q_{i*}(a_r) to -b_r^* and q_{i*}(b_r) to a_r^*.

For v in Lambda, the line-bundle construction of u_i gives

    u_{i*}(v) = sum_r [
        -h_{i*}(b_r)(v) q_{i*}(a_r)
        +h_{i*}(a_r)(v) q_{i*}(b_r) ].

In this formula h_{i*}(w) is regarded as a functional on Lambda through the Poincare identification fixed above. This equation follows by pairing the pulled-back universal bundle with v and each basis cycle of C_i.

The mixed Kunneth homology class K_i of (f_i,h_i)_*[C_i], viewed as an endomorphism of Lambda, is

    K_i(v) = sum_r [
        f_{i*}(a_r) h_{i*}(b_r)(v)
        -f_{i*}(b_r) h_{i*}(a_r)(v) ].

Indeed its pairing with alpha tensor beta is the integral on C_i of f_i^*(alpha) wedge h_i^*(beta), which is precisely this expression. The two displayed calculations prove the exact equality

    v_{i*} u_{i*} = -K_i.

## The integral splitting

The class identity in (iii) and the cofactor computation give

    sum_i m_i K_i = (-1)^g id_Lambda.

Let B=product_i J(C_i). Define u:A->B by its components u_i, and define the actual homomorphism v:B->A by adding the maps (-1)^(g+1) m_i v_i. Negative coefficients use the inverse map in the abelian variety; all coefficients are integers. Then

    (v u)_* = (-1)^(g+1) sum_i m_i (-K_i) = id_Lambda.

A homomorphism of complex abelian varieties is determined by its map on integral first homology: its complex-linear map on the universal covers vanishes when its restriction to the lattice vanishes, and the lattice spans the underlying real vector space. Applying this to vu-id_A proves vu=id_A as an algebraic homomorphism. These u and v are the precise morphisms required in (ii).

This completes a statement-only reconstruction of (iii) implies (ii), including the cofactor integrality and the global sign. Together with the earlier separately recorded proof of (ii) implies (i), it gives this direction of the chain without a source exposure. The remaining direction from an integral first projector to a curve cycle or Jacobian splitting is still not claimed here.

Seal: written before exposure to any Jacobian manuscript or review proof. The file hash is transmitted with the completion message.
