# Main statements supplied for independent reconstruction

Date: 3 December 2026. Reader: a separate instance of GPT-6 Astra (OpenAI), ChatGPT Pro mode. This sheet contains statements and conventions only.

For a finite field k of characteristic p and a prime ell different from p, T^1_ell(X) means surjectivity of

Pic(X) tensor_Z Q_ell -> H^2_et(X_{kbar}, Q_ell(1))^{Gal(kbar/k)}

for a smooth projective geometrically integral surface X/k. Thus the divisors in this notation are defined over k. Write p_g(X)=dim_k H^0(X,omega_X), K_X^2=deg c_1(omega_X)^2, and c_2(X)=deg c_2(T_X). Geometric simple connectedness means pi_1^et(X_{kbar})=1.

## Theorem A

Fix a finite field k of characteristic p, a prime ell different from p, an integer N>=1, and a real epsilon>0. The following universal assertions are equivalent:

1. T^1_ell(X) for every smooth projective geometrically integral surface X/k.
2. T^1_ell(Y) for every smooth projective geometrically integral surface Y/k satisfying all of: pi_1^et(Y_{kbar})=1; H^1(Y,O_Y)=0; omega_Y very ample; K_Y^2>=N; p_g(Y)>=N; c_2(Y)>0; and |K_Y^2/c_2(Y)-1|<epsilon.

All test surfaces in assertion 2 are over the original k.

## Corollary B

Fix a prime p, a prime ell different from p, an integer N>=1, and a real epsilon>0. The following universal assertions are equivalent:

1. For every finite field k of characteristic p, T^1_ell(Y) for every surface Y/k satisfying the seven conditions in Theorem A, assertion 2.
2. For every finitely generated field K of characteristic p and every smooth proper variety Z/K, the geometric divisor cycle-class map

Pic(Z_{Kbar}) tensor_Z Q_ell -> union_{K'/K finite separable} H^2_et(Z_{Kbar},Q_ell(1))^{Gal(Kbar/K')}

is surjective. A common algebraic closure Kbar is fixed, and the finite separable extensions K' are inside it.

Please record any independent derivation or attempted derivation before reading the proof, and distinguish an unsuccessful independent attempt from a subsequent targeted proof check.
