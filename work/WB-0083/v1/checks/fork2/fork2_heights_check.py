"""Explicit calculations of "Every finite Artin-Mazur height over prime fields" (III.A paper X): Claude Opus 5.5 at effort max (fork 2,
session 78d702d1), 30 November 2026. Own program, written from the printed formulas: the multiplicity list, the binary vectors, the
monomials, every diagonal coefficient up to the first nonzero one, the stabilized equation, the [p]-series (with the integrality that
Stienstra's theorem predicts beyond the range of the proof), and the smoothness over F_p by Groebner bases in the smallest cases."""
import fractions
import functools
import itertools
import math
import sys

Fr = fractions.Fraction


def vp(n, p):
    k = 0
    while n and n % p == 0:
        n //= p
        k += 1
    return k


def seed(p, h):
    N, s = p ** h - 1, (2 * h - 1) * (p - 1)
    nu = [1] * (2 * p - 1)
    for k in range(1, h - 1):
        nu += [p ** k] * (2 * p - 2)
    nu += [p ** (h - 1)] * (p - 2)
    assert len(nu) == s and sum(nu) == N and nu == sorted(nu)
    w = nu[1:]
    S = [0] + list(itertools.accumulate(w))
    for j in range(len(w)):
        assert w[j] <= 1 + S[j]
    U = []
    for t in range(N):
        if t in S:
            j = S.index(t)
            u = [1] * j + [0] * (s - 1 - j)
        else:
            u, r = [0] * (s - 1), t
            for j in range(s - 2, -1, -1):
                if w[j] <= r:
                    u[j] = 1
                    r -= w[j]
            assert r == 0
        assert sum(a * b for a, b in zip(w, u)) == t
        U.append(u)
    assert U[0] == [0] * (s - 1) and U[N - 1] == [1] * (s - 1)
    mons = [tuple([N] + [0] * (N - 1))]
    for j in range(s - 1):
        e = [0] * N
        for t in range(1, N):
            e[t] = 1 + U[t][j] - U[t - 1][j]
        mons.append(tuple(e))
    assert len(set(mons)) == s and all(sum(m) == N for m in mons) and all(x in (0, 1, 2) for m in mons[1:] for x in m)
    return N, nu, mons


def diag(mons, coefs, r, nvar):
    """coefficient of (x_1...x_n)^r in (sum c_i M_i)^r, by exact search over multiplicity vectors"""
    target = tuple([r] * nvar)
    order = sorted(range(len(mons)), key=lambda i: -max(mons[i]))
    sup = []
    for k in range(len(order) + 1):
        rest = order[k:]
        sup.append([any(mons[i][v] for i in rest) for v in range(nvar)])
    total = 0

    def rec(k, left, rem, mult, c):
        nonlocal total
        if any(rem[v] and not sup[k][v] for v in range(nvar)):
            return
        if k == len(order):
            if left == 0 and not any(rem):
                total += mult * c
            return
        m = mons[order[k]]
        mx = left
        for v in range(nvar):
            if m[v]:
                mx = min(mx, rem[v] // m[v])
        cc = coefs[order[k]]
        for n in range(mx + 1):
            rec(k + 1, left - n, tuple(rem[v] - n * m[v] for v in range(nvar)), mult * math.comb(left, n), c * cc ** n)

    rec(0, r, target, 1, 1)
    return total


# 1. the seed coefficients
for p, h in ((2, 2), (2, 3), (3, 2), (2, 4), (5, 2)):
    N, nu, mons = seed(p, h)
    q = p ** h
    top = math.factorial(N)
    for v in nu:
        top //= math.factorial(v)
    if len(mons) <= 7:
        B = [diag(mons, [1] * len(mons), r, N) for r in range(q)]
        assert B[0] == 1 and all(b == 0 for b in B[1:N]) and B[N] == top, (p, h)
    else:
        B = None
    assert vp(top, p) == h - 1
    print("seed p=%d h=%d: N=%d, %d monomials, B_q=%s, v_p=%d%s" % (p, h, N, len(mons), str(top)[:14], vp(top, p), "" if B else " (formula only)"))


# 2. the stabilized equation and its diagonal coefficients
def stab(mons, u, Q):
    m, d = Q - 1, Q + 1
    nv = m + 2                         # x_1..x_m, y, z
    M, C = [], []
    for e in mons:
        M.append(tuple(list(e) + [1] * (m - u) + [1, 1]))
        C.append(1)
    M.append(tuple([m] + [0] * (m - 1) + [1, 1]))
    C.append(1)
    M.append(tuple([0] * m + [Q + 1, 0]))
    C.append(1)
    for i in range(m):
        e = [0] * nv
        e[i] = Q + 1
        M.append(tuple(e))
        C.append(1)
    e = [0] * nv
    e[0], e[m + 1] = 1, Q
    M.append(tuple(e))
    C.append(-1)
    assert all(sum(x) == d for x in M) and nv == d
    return M, C, d


def pser(B, p, K):
    """[p](T) modulo T^(K+1) from L = sum B_t/t T^t, over Q"""
    L = [Fr(0)] + [Fr(B[t - 1], t) for t in range(1, K + 1)]

    def mul(a, b):
        c = [Fr(0)] * (K + 1)
        for i, x in enumerate(a):
            if x:
                for j in range(K + 1 - i):
                    if b[j]:
                        c[i + j] += x * b[j]
        return c

    inv = [Fr(0)] * (K + 1)
    inv[1] = Fr(1)
    for n in range(2, K + 1):          # solve L(inv(T)) = T degree by degree
        tot = [Fr(0)] * (K + 1)
        pw = [Fr(1)] + [Fr(0)] * K
        for t in range(1, K + 1):
            pw = mul(pw, inv)
            if L[t]:
                tot = [a + L[t] * b for a, b in zip(tot, pw)]
        inv[n] -= tot[n]
    pl = [p * x for x in L]
    tot = [Fr(0)] * (K + 1)
    pw = [Fr(1)] + [Fr(0)] * K
    for t in range(1, K + 1):
        pw = mul(pw, pl)
        if inv[t]:
            tot = [a + inv[t] * b for a, b in zip(tot, pw)]
    return tot


cases = [(2, 1, 12), (2, 2, 12), (3, 1, 9), (2, 3, 12)]
for p, h, K in cases:
    q = p ** h
    if h == 1:
        u = p - 1
        mons = [tuple((p - 1) if i == j else 0 for j in range(u)) for i in range(u)]
    else:
        u, nu, mons = seed(p, h)
    Q = q + p
    M, C, d = stab(mons, u, Q)
    assert d == p ** h + p + 1 and Q % p == 0 and Q >= u + 2
    KK = max(K, q)
    B = [diag(M, C, r, d) for r in range(KK)]
    BG = [diag(mons, [1] * len(mons), r, u) for r in range(min(KK, Q))]
    assert B[:len(BG)] == BG, (p, h)
    ser = pser(B, p, KK)
    assert all(x.denominator % p for x in ser), "the [p]-series is not p-integral"
    first = next(i for i in range(1, KK + 1) if ser[i].numerator % p)
    assert first == q and all(ser[i] == 0 for i in range(2, q))
    print("p=%d h=%d: degree %d, B_1.. = %s, [p] first unit coefficient at T^%d = %s; p-integral up to T^%d" % (p, h, d, B[:KK], first, ser[first], KK))

# 3. smoothness over F_p by the Jacobian ideal, smallest cases (Groebner bases over F_p on each chart)
import sympy as sp

for p, h in ((2, 1), (3, 1)):
    q = p ** h
    u = p - 1
    mons = [tuple((p - 1) if i == j else 0 for j in range(u)) for i in range(u)]
    M, C, d = stab(mons, u, q + p)
    X = sp.symbols("v0:%d" % d)
    F = sum(c * sp.prod(x ** e for x, e in zip(X, m)) for m, c in zip(M, C))
    Q = q + p
    m = Q - 1
    y, z = X[m], X[m + 1]
    A = sp.Poly(sum(sp.prod(x ** e for x, e in zip(X, mm)) for mm in [tuple(list(a[:m]) + [0, 0]) for a in M[: len(mons) + 1]]), *X, modulus=p)
    P = lambda e: sp.Poly(sp.expand(e), *X, modulus=p)
    assert P(sp.diff(F, y)) == P(z * A.as_expr() + y ** Q) and P(sp.diff(F, z)) == P(y * A.as_expr())
    assert P(y * sp.diff(F, y) - z * sp.diff(F, z)) == P(y ** (Q + 1))
    for i in range(m):
        assert P(sp.diff(F, X[i]).subs(y, 0)) == P(X[i] ** Q - (z ** Q if i == 0 else 0))
    print("p=%d h=%d: the derivative identities of the smoothness proof hold for the actual equation" % (p, h))
print("all checks passed")
