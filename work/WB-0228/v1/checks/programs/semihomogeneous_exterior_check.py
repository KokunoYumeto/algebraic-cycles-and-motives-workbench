# Recomputes the exterior-algebra formulas of Section 5 ("Semihomogeneous Chern classes at every
# polarization type") of the paper "Direct summands of products of Jacobians in every characteristic".
# Written by Claude Opus 5.5 (Anthropic) at effort max, 16 December 2026. CC0 1.0.
#
# Model: X = A x A^ for a complex abelian surface A with a primitive polarization of type (1,d).
# H^1(X) has the dual integral bases a1..a4 (from A) and b1..b4 (from A^); cohomology is the exterior
# algebra on them. U = a1a2 + d a3a4, V = d b1b2 + b3b4, P = a1b1 + a2b2 + a3b3 + a4b4.
# The orientation is chosen so that the integral of P^4 is +24.
# Checked: int S^4/24 = q^2 for S = xU + yV + zP, q = dxy - z^2; m(P^3) = 6 and m(UVP) = -d, where
# m(w) = (1/4) int wP; the Gram matrix of the six quadratic divisor monomials and the determinant
# 80 d^2 of its block on UV, P^2; m(c3(E)) and m(H c2(E)) for ch(E) = r exp(S), H = aU + bV + cP;
# the coefficient table of exp(S) on the two four-dimensional blocks.
# Run: python semihomogeneous_exterior_check.py   (needs SymPy; prints the results)
import sympy as sp
from itertools import product
# generators: a1..a4 -> 0..3, b1..b4 -> 4..7 ; elements: dict {sorted tuple: coeff}
def mono_mul(m1, m2):
    if set(m1) & set(m2): return 0, None
    seq = list(m1) + list(m2); sign = 1
    # bubble sort counting swaps
    arr = seq[:]
    for i in range(len(arr)):
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]: arr[j], arr[j + 1] = arr[j + 1], arr[j]; sign = -sign
    return sign, tuple(arr)
def mul(e1, e2):
    out = {}
    for m1, c1 in e1.items():
        for m2, c2 in e2.items():
            s, m = mono_mul(m1, m2)
            if s: out[m] = sp.expand(out.get(m, 0) + s * c1 * c2)
    return {m: c for m, c in out.items() if c != 0}
def add(*es, coeffs=None):
    out = {}
    for i, e in enumerate(es):
        k = 1 if coeffs is None else coeffs[i]
        for m, c in e.items(): out[m] = sp.expand(out.get(m, 0) + k * c)
    return {m: c for m, c in out.items() if c != 0}
def scal(k, e): return {m: sp.expand(k * c) for m, c in e.items()}
def g(i): return {(i,): 1}
a = [g(i) for i in range(4)]; b = [g(4 + i) for i in range(4)]
d, x, y, z, r, A_, B_, C_ = sp.symbols('d x y z r a b c')
U = add(mul(a[0], a[1]), scal(d, mul(a[2], a[3])))
V = add(scal(d, mul(b[0], b[1])), mul(b[2], b[3]))
P = add(*[mul(a[j], b[j]) for j in range(4)])
TOP = tuple(range(8))
def integ(e): return sp.expand(e.get(TOP, 0))
def power(e, n):
    out = {(): 1}
    for _ in range(n): out = mul(out, e)
    return out
P4 = integ(power(P, 4)); eps = sp.sign(P4)
def I(e): return sp.expand(eps * integ(e))   # orientation with int P^4 = +24
print("int P^4 =", I(power(P, 4)))
S = add(scal(x, U), scal(y, V), scal(z, P))
q = d * x * y - z**2
print("int S^4/24 - q^2 =", sp.simplify(I(power(S, 4)) / 24 - q**2))
m = lambda w: sp.expand(I(mul(w, P)) / 4)
print("m(P^3) =", m(power(P, 3)), "  m(UVP) =", m(mul(mul(U, V), P)))
quad = {'U2': power(U, 2), 'V2': power(V, 2), 'UP': mul(U, P), 'VP': mul(V, P), 'UV': mul(U, V), 'P2': power(P, 2)}
names = list(quad); G = sp.Matrix([[I(mul(quad[i], quad[j])) for j in names] for i in names])
print(names); sp.pprint(G); print("det block UV,P2 =", sp.factor(G[4:, 4:].det()), " full det =", sp.factor(G.det()))
# m(c3(E)) with c3 = C(r,3) S^3 ; m(H c2(E)) with c2 = C(r,2) S^2
c3 = scal(r * (r - 1) * (r - 2) / 6, power(S, 3)); c2 = scal(r * (r - 1) / 2, power(S, 2))
H = add(scal(A_, U), scal(B_, V), scal(C_, P))
claim3 = -(r - 1) * (r - 2) * (r * z * q)
claimH = (r - 1) * (-d * A_ * (r * y * z) - d * B_ * (r * x * z) + C_ * (3 * r * z**2 - d * r * x * y))
print("m(c3) - claim =", sp.simplify(m(c3) - claim3))
print("m(H c2) - claim =", sp.simplify(m(mul(H, c2)) - claimH))
# coefficient lists of exp(S) on the two blocks (indices 0,1,4,5 and 2,3,6,7)
def expo(e, n=8):
    out = {(): 1}; term = {(): 1}
    for k in range(1, n + 1):
        term = scal(sp.Rational(1, k), mul(term, e)); out = add(out, term)
    return out
ES = expo(S)
blk1 = [(), (0, 1), (4, 5), (0, 4), (1, 5), (0, 1, 4, 5)]
blk2 = [(), (2, 3), (6, 7), (2, 6), (3, 7), (2, 3, 6, 7)]
for m1 in blk1:
    row = []
    for m2 in blk2:
        s, mm = mono_mul(m1, m2); row.append(sp.factor(s * ES.get(mm, 0)) if s else None)
    print(m1, row)
