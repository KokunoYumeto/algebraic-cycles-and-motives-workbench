"""Exterior-algebra formulas of "Voisin's splitting question for abelian varieties and Grothendieck's integral inverses" (III.A paper VI):
Claude Opus 5.5 at effort max (fork 2, session 78d702d1), 30 November 2026. Own program in exact arithmetic, written from the printed
formulas, none of the run's code. Forms are dictionaries {bit mask: coefficient} in the exterior algebra on numbered generators."""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial
import random


def sgn(a, b):                      # sign of putting the product of two increasing monomials in order
    s, a1 = 0, a >> 1
    while a1:
        s += bin(a1 & b).count("1")
        a1 >>= 1
    return -1 if s & 1 else 1


def mul(x, y):
    out = {}
    for a, u in x.items():
        for b, v in y.items():
            if not a & b:
                out[a | b] = out.get(a | b, 0) + sgn(a, b) * u * v
    return {k: v for k, v in out.items() if v}


def add(x, y, c=1):
    out = dict(x)
    for k, v in y.items():
        out[k] = out.get(k, 0) + c * v
    return {k: v for k, v in out.items() if v}


def power(x, n):
    r = {0: Q(1)}
    for _ in range(n):
        r = mul(r, x)
    return r


def scal(x, c):
    return {k: v * c for k, v in x.items() if v * c}


def exp(x, top):
    r, t = {0: Q(1)}, {0: Q(1)}
    for j in range(1, top + 1):
        t = scal(mul(t, x), Q(1, j))
        r = add(r, t)
    return r


gen = lambda i: {1 << i: Q(1)}


def integrate(x, idx):              # integrate out the generators of idx (top monomial dx_1...dx_n), standing on the right
    m = sum(1 << i for i in idx)
    out = {}
    for k, v in x.items():
        if k & m == m:
            rest = k & ~m
            out[rest] = out.get(rest, 0) + v * sgn(rest, m)
    return {k: v for k, v in out.items() if v}


# 1. the normalisation F(diagonal) = exp(sum a_i y_i), the (1,1) part is P and the (1, 2g-1) part of the diagonal gives it
for g in (1, 2, 3):
    n = 2 * g
    A, X, Y = list(range(n)), list(range(n, 2 * n)), list(range(2 * n, 3 * n))
    diag = {0: Q(1)}
    for i in range(n):
        diag = mul(diag, add(gen(X[i]), gen(A[i]), -1))
    ker = {}
    for i in range(n):
        ker = add(ker, mul(gen(X[i]), gen(Y[i])))
    K = exp(ker, n)
    full = integrate(mul(diag, K), X)
    P = {}
    for i in range(n):
        P = add(P, mul(gen(A[i]), gen(Y[i])))
    want = exp(P, n)
    s = 1 if full == want else -1
    assert full == scal(want, s), g
    ma = sum(1 << i for i in A)
    part = {k: v for k, v in diag.items() if bin(k & ma).count("1") == 1}        # the projector of bidegree (1, 2g-1)
    assert integrate(mul(part, K), X) == scal(P, s)
    # bidegrees: (a, b) goes to (a, 2g - b)
    for k, v in random.Random(g).sample(sorted({(1 << i) | (1 << j) for i in A for j in X} | {0}), 3 if g > 1 else 2) and [(k, 1) for k in [(1 << A[0]) | (1 << X[0])]]:
        a, b = bin(k & ma).count("1"), bin(k & ~ma).count("1")
        im = integrate(mul({k: Q(1)}, K), X)
        assert all(bin(q & ma).count("1") == a and bin(q & ~ma).count("1") == n - b for q in im)
print("1 Fourier normalisation: g = 1, 2, 3")

# 2. P^(2g-1)/(2g-1)! pairs with the omitted pair as the identity (one sign for every index)
for g in (1, 2, 3):
    n = 2 * g
    a, b = [gen(i) for i in range(n)], [gen(n + i) for i in range(n)]
    P = {}
    for i in range(n):
        P = add(P, mul(a[i], b[i]))
    R = scal(power(P, n - 1), Q(1, factorial(n - 1)))
    top = scal(power(P, n), Q(1, factorial(n)))
    (tk, tv), = top.items()
    M = [[mul(mul(R, a[i]), b[j]).get(tk, 0) / tv for j in range(n)] for i in range(n)]
    assert M == [[1 if i == j else 0 for j in range(n)] for i in range(n)]
print("2 the divided power is the identity map: g = 1, 2, 3")

# 3. type (1, d) surface: products of divisors, P^3, Euler characteristic, the 6 x 6 intersection matrix for d = 2
a, b = [gen(i) for i in range(4)], [gen(4 + i) for i in range(4)]
P = {}
for i in range(4):
    P = add(P, mul(a[i], b[i]))
pt = scal(power(P, 4), Q(1, 24))
(tk, tv), = pt.items()
deg = lambda x: x.get(tk, 0) / tv
for d in (1, 2, 3, 4, 5, 6):
    D = add(mul(a[0], a[1]), mul(a[2], a[3]), d)
    Dh = add(scal(mul(b[0], b[1]), d), mul(b[2], b[3]))
    assert mul(mul(D, Dh), P) == scal(power(P, 3), Q(-d, 6))
    rnd = random.Random(d)
    for _ in range(25):
        x, y, z = [rnd.randrange(-6, 7) for _ in range(3)]
        F = add(add(scal(D, x), P, y), Dh, z)
        assert deg(power(F, 4)) == 24 * (d * x * z - y * y) ** 2
d = 2
l1 = add(mul(a[0], a[1]), mul(a[2], a[3]), d)
l2 = add(scal(mul(b[0], b[1]), d), mul(b[2], b[3]))
mons = [mul(l1, l1), mul(l1, P), mul(l1, l2), mul(P, P), mul(P, l2), mul(l2, l2)]
M = [[int(deg(mul(x, y))) for y in mons] for x in mons]
assert M == [[0, 0, 0, 0, 0, 16], [0, 0, 0, 0, -8, 0], [0, 0, 16, -8, 0, 0], [0, 0, -8, 24, 0, 0], [0, -8, 0, 0, 0, 0], [16, 0, 0, 0, 0, 0]], M


def det(m):
    m = [[Q(v) for v in r] for r in m]
    s = Q(1)
    n = len(m)
    for c in range(n):
        p = next(r for r in range(c, n) if m[r][c])
        if p != c:
            m[c], m[p] = m[p], m[c]
            s = -s
        s *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            m[r] = [u - f * v for u, v in zip(m[r], m[c])]
    return s


assert det(M) == 5242880
print("3 divisor products, chi = (dxz - y^2)^2, intersection matrix of determinant 5242880")

# 4. the surface criterion: F(Delta_13) = P, F(Delta_22) = P^2/2, F(l) = - l^ ; the scalar 3(t^2 - s) - (n - s)/2
n = 4
A, X, Y = list(range(4)), list(range(4, 8)), list(range(8, 12))
diag = {0: Q(1)}
for i in range(4):
    diag = mul(diag, add(gen(X[i]), gen(A[i]), -1))
ker = {}
for i in range(4):
    ker = add(ker, mul(gen(X[i]), gen(Y[i])))
K = exp(ker, 4)
ma = 15
bi = lambda f, p: {k: v for k, v in f.items() if bin(k & ma).count("1") == p}
Pay = {}
for i in range(4):
    Pay = add(Pay, mul(gen(A[i]), gen(Y[i])))
s0 = 1 if integrate(mul(diag, K), X) == exp(Pay, 4) else -1
F = lambda u: scal(integrate(mul(u, K), X), s0)
assert F(bi(diag, 1)) == Pay and F(bi(diag, 2)) == scal(mul(Pay, Pay), Q(1, 2))
lA = add(mul(gen(A[0]), gen(A[1])), mul(gen(A[2]), gen(A[3])), 2)
lX = add(mul(gen(X[0]), gen(X[1])), mul(gen(X[2]), gen(X[3])), 2)
lY = add(scal(mul(gen(Y[0]), gen(Y[1])), 2), mul(gen(Y[2]), gen(Y[3])))
assert F(lX) == scal(lY, -1)
assert mul(lA, lA) == scal(mul(mul(gen(A[0]), gen(A[1])), mul(gen(A[2]), gen(A[3]))), 4)            # l^2 = 4
rnd = random.Random(11)
for _ in range(60):
    t, s, k, e = [rnd.randrange(-9, 10) for _ in range(4)]
    nn = s + 4 * k
    ch1 = add(scal(lA, e), Pay, t)                                                                  # c_1 = e l_1 + t P
    ch2 = add(scal(mul(Pay, Pay), Q(s, 2)), mul(lA, lY), -Q(nn - s, 4))
    c2 = scal(add(mul(ch1, ch1), ch2, -2), Q(1, 2))
    c2 = {q: v for q, v in c2.items() if bin(q & ma).count("1") == 2 and bin(q >> 8).count("1") == 2}
    z = mul(c2, Pay)
    P3 = scal(power(Pay, 3), Q(1, 6))
    z33 = {q: v for q, v in z.items() if bin(q & ma).count("1") == 3}
    assert z33 == scal(P3, 3 * (t * t - s) - Q(nn - s, 2)), (t, s, nn, e)
    assert (3 * (t * t - s) - (nn - s) // 2 - (t - s)) % 2 == 0
print("4 surface criterion: 60 random (t, s, n, e)")

# 5. the semihomogeneous formulas: mixed scalar of D^3, of c_3 and of H c_2
for _ in range(60):
    aa, bb, cc = [rnd.randrange(-7, 8) for _ in range(3)]
    r = rnd.randrange(1, 9)
    D = add(add(scal(l1, aa), P, bb), l2, cc)
    m33 = {q: v for q, v in power(D, 3).items() if bin(q & 15).count("1") == 3}
    assert m33 == scal(power(P, 3), -bb * (2 * aa * cc - bb * bb))
    mixed = lambda z: deg(mul(z, P)) / 4
    assert mixed(scal(power(D, 3), Q((r - 1) * (r - 2), 6 * r * r))) == -Q((r - 1) * (r - 2) * bb * (2 * aa * cc - bb * bb), r * r)
    x, y, zz = Q(aa, r), Q(cc, r), Q(bb, r)
    HA, HB, HC = [rnd.randrange(-5, 6) for _ in range(3)]
    H = add(add(scal(l1, HA), l2, HB), P, HC)
    c2 = scal(mul(D, D), Q(r - 1, 2 * r))
    assert mixed(mul(H, c2)) == (r - 1) * (-2 * HA * (r * y * zz) - 2 * HB * (r * x * zz) + HC * (3 * r * zz * zz - 2 * r * x * y))
print("5 semihomogeneous mixed scalars: 60 random classes")

# 6. kappa(e), the polarization identities, and Bezout
for e in range(1, 400):
    u, v, f = 1, 1, e
    k = 1
    p = 2
    while p * p <= f:
        c = 0
        while f % p == 0:
            f //= p
            c += 1
        k *= p ** (-(-c // 2))
        u *= p ** (c % 2)
        v *= p ** (c // 2)
        p += 1
    if f > 1:
        k *= f
        u *= f
    assert u * v * v == e and k == u * v and e * u == k * k
assert all((2 * x * z - 1) % 2 and ((x * z) % 4 == 1) for x in range(1, 40, 2) for z in range(1, 40, 2) for y in range(1, 80, 2) if 2 * x * z - y * y == 1)
print("6 kappa(e) for e < 400; det one forces ac = 1 mod 4")
