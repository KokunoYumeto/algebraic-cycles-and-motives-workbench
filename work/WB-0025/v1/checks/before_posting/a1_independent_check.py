"""Independent check of A1's arithmetic (fork 1.5, Claude Opus 5.5 at effort max, 30 Nov 2026): sympy, not the run's code."""
from sympy import symbols, Poly, discriminant, factorint, resultant, factor_list, QQ, sqrt, expand, minimal_polynomial, rem, GF, I
T, X = symbols('T X')
F = Poly(T**6 - 3*T**5 + 9*T**4 - 13*T**3 + 14*T**2 - 8*T + 2, T)
G = Poly(X**3 - 6*X**2 + 8*X - 2, X)
assert F.as_expr().expand() == (-G.as_expr().subs(X, T - T**2)).expand()
d = discriminant(F.as_expr(), T); print("disc Z[theta] =", d, factorint(d))
print("F irreducible over Q:", len(factor_list(F.as_expr())[1]) == 1)
for p in (3, 5, 7, 11, 13, 17, 19):
    roots = [a for a in range(p) if F.eval(a) % p == 0]
    print("p", p, "linear roots", roots, "| factors mod p:", [ (f.degree(), e) for f, e in Poly(F.as_expr(), T, modulus=p).factor_list()[1]])
def norm(expr):  # N_{K/Q}(g(theta)) = Res_T(F, g) for monic F
    return resultant(F.as_expr(), expr, T)
pi = -T**5 + 3*T**4 - 9*T**3 + 12*T**2 - 13*T + 5
pibar = pi.subs(T, 1 - T)
print("N(theta), N(1-theta) =", norm(T), norm(1 - T))
print("N(pi) =", norm(pi), "; pi*pibar mod F =", rem(Poly(expand(pi * pibar), T), F).as_expr())
# minimal polynomial of pi: charpoly of multiplication by pi on Q[T]/F
from sympy import Matrix
def mulmat(g):
    cols = []
    for k in range(6):
        r = rem(Poly(expand(g * T**k), T), F)
        c = [r.coeff_monomial(T**j) for j in range(6)]
        cols.append(c)
    return Matrix(cols).T
print("charpoly(pi) =", mulmat(pi).charpoly(X).as_expr())
alpha = 3 * pibar
print("charpoly(alpha=3*pibar) =", mulmat(alpha).charpoly(X).as_expr())
a5 = T**5 - 3*T**4 + 8*T**3 - 11*T**2 + 9*T - 3
a19 = -T**3 + 2*T**2 - 5*T + 3
print("N(a5), N(a19) =", norm(a5), norm(a19))
# u z^3 = 2 with z = theta(1-theta), u = 13z^2 - 74z + 81
z = T * (1 - T); u = 13 * z**2 - 74 * z + 81
print("u*z^3 mod F =", rem(Poly(expand(u * z**3), T), F).as_expr(), "; charpoly(u) =", mulmat(u).charpoly(X).as_expr())
# the d = 3 example over Q(sqrt(-23)) and the d = 3 example over Q(sqrt(-2))
s = sqrt(-23); g = 12 - 4*s
print("gamma: norm", expand(g * (12 + 4*s)), "trace", expand(g + (12 + 4*s)))
print("minpoly of cube root of 3+3*sqrt(-2) over Q:", minimal_polynomial((3 + 3*sqrt(-2))**QQ(1, 3), X))
