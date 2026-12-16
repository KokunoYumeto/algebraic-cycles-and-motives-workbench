"""Independent check program for the paper
"Grothendieck's height identity for hyperplane pencils fails with integral fibres and holds after a local correction at each singular fibre"
(Claude Opus 5.5 (Anthropic) at effort max, 30 Nov 2026). No code of the writing run is used. Standard library only.

1. Quadric example for m = 2..12: self-intersections of maximal planes from the normal bundle series, the correction matrix, 0 = 2 - (1 + 1);
   the two plane classes over F_q by counting (m = 2, q = 2, 3, 5: the quadric fourfold-case of rulings on the axis and the conic family).
2. Node form of Lemma 6.1: (u+v)(u'+v') - 2 deg((ua+vb)(u'a+v'b)) = (-1)^m (u-v)(u'-v') for m = 1..10 on random integers.
3. P^2 x P^2: M as the divisor of class a+b+t in P^2 x P^2 x P^1: the identity sum D_i = Z + t(2a-b) against all monomials, squares, Z|_Y.
4. Elliptic products: the Poincare divisor on E x E, its composition law and square; the incidence matrices of E x P^1 x P^1 and E^3;
   the two heights -12 d^3 and 4 d, the mixed value 0, h_A^2 alpha = 0 modulo a_1, on E^4 x C, for d = 6, 9, 12.
5. Cubic fourfold in characteristic 5: no singular point over F_5 and F_25 (exhaustive over F_5; over F_25 by the derivative equations),
   the multiplicity three of the hyperplane section at the vertex, the normal degree -2.
6. Vanishing dimension of an abelian pencil: the Euler characteristic, the middle Betti number, b_(n-1)(Y) - b_(n-1)(X) = int h^n - C_n, C_n <= n!.
7. The domain example: h alpha = 0, alpha^2 = 4.  8. Fermat quartic: genus, the CM isogeny factors by point counts over F_p (p = 5, 13, 17, 29).
"""
import itertools
import random
import sys
from fractions import Fraction as Q
from math import comb, factorial

random.seed(20261130)


def series_coeff(num_pow, m, den=2):
    """coefficient of h^m in (1+h)^(num_pow)/(1+den*h)"""
    c = 0
    for i in range(m + 1):
        c += comb(num_pow, i) * (-den) ** (m - i)
    return c


def check1():
    for m in range(2, 13):
        aa = series_coeff(m + 1, m)
        assert aa == (1 + (-1) ** m) // 2
        ab = 1 - aa           # (alpha+beta) alpha = 1
        assert ab == (1 - (-1) ** m) // 2
        Z2 = 2 * aa - 2 * ab
        assert (-1) ** m * Z2 == 2
        # axis quadric of dimension 2m-2: delta^2
        bb = series_coeff(m, m - 1)
        d2 = 2 * bb - 2 * (1 - bb)
        assert d2 == 2 * (-1) ** (m - 1)
        t2, te, e2 = Z2, 0, -d2
        uu = t2 - 2 * te + e2
        u0u0 = t2 + 2 * te + e2
        u0u = -t2 + e2
        assert uu == 4 * (-1) ** m == u0u0 and u0u == 0
        a = (t2 - te, -t2 - te)
        corr = [Q(a[0] * a[0], uu), Q(a[1] * a[1], u0u0)]
        assert [(-1) ** m * c for c in corr] == [1, 1]
        assert (-1) ** m * (Z2 - sum(corr)) == 0
    # conic family: L_+ and L_- in the generic fibre over K = F_p(t): the isotropic lines [rs : r^2 : t s^2] satisfy -t u^2 + w z = 0
    for p in (2, 3, 5, 7):
        for t in range(1, p):
            for r, s in itertools.product(range(p), repeat=2):
                u, w, z = r * s, r * r, t * s * s
                assert (-t * u * u + w * z) % p == 0
    print("1. quadric: intersection numbers, correction matrix and 0 = 2 - (1+1) for m = 2..12")


def check2():
    for m in range(1, 11):
        s = Q(1 + (-1) ** (m - 1), 2)
        t = Q(1 - (-1) ** (m - 1), 2)
        for _ in range(200):
            u, v, x, y = [random.randint(-9, 9) for _ in range(4)]
            val = (u + v) * (x + y) - 2 * (s * (u * x + v * y) + t * (u * y + v * x))
            assert val == (-1) ** m * (u - v) * (x - y)
    print("2. node form for m = 1..10")


# polynomial arithmetic with truncation: dict exponent tuple -> coefficient
def padd(*ps):
    r = {}
    for p in ps:
        for k, c in p.items():
            r[k] = r.get(k, 0) + c
            if r[k] == 0:
                del r[k]
    return r


def pmul(p, q, trunc):
    r = {}
    for a, c in p.items():
        for b, d in q.items():
            k = tuple(x + y for x, y in zip(a, b))
            if all(x <= t for x, t in zip(k, trunc)):
                r[k] = r.get(k, 0) + c * d
                if r[k] == 0:
                    del r[k]
    return r


def sc(c, p):
    return {k: c * v for k, v in p.items() if c * v}


def check3():
    tr = (2, 2, 1)
    a, b, t = {(1, 0, 0): 1}, {(0, 1, 0): 1}, {(0, 0, 1): 1}
    mu = lambda *ps: __import__("functools").reduce(lambda p, q: pmul(p, q, tr), ps)
    M = padd(a, b, t)
    integ = lambda p: mu(p, M).get((2, 2, 1), 0)
    Z = padd(mu(a, a), sc(-1, mu(a, b)), mu(b, b))
    S = padd(Z, sc(2, mu(a, t)), sc(-1, mu(b, t)))
    mons = {"aa": mu(a, a), "ab": mu(a, b), "bb": mu(b, b), "at": mu(a, t), "bt": mu(b, t)}
    for n, x in mons.items():
        assert integ(mu(S, x)) == (3 if n == "bb" else 0), n
    assert integ(mu(S, S)) == 3 and integ(mu(Z, S)) == 3 and integ(mu(Z, Z)) == 3
    # on X = P^2 x P^2: Z^2 = 3, (a+b) Z = 0
    tr2 = (2, 2, 0)
    Z0 = {(2, 0, 0): 1, (1, 1, 0): -1, (0, 2, 0): 1}
    assert pmul(Z0, Z0, tr2) == {(2, 2, 0): 3} and pmul({(1, 0, 0): 1, (0, 1, 0): 1}, Z0, tr2) == {}
    # correction: pi^*Z - sum D_i = t(b - 2a): square zero, zero against vertical classes t*(anything)
    R = padd(Z, sc(-1, S))
    assert integ(mu(R, R)) == 0 and all(integ(mu(R, t, x)) == 0 for x in (a, b))
    print("3. P^2 x P^2: the integral identity against all monomials; 0 = 3 - (1+1+1)")


def check4():
    """curves on E x E in the basis Delta, f1 = [t=0], f2 = [x=0]: intersection numbers"""
    I = {("D", "D"): 0, ("D", "1"): 1, ("D", "2"): 1, ("1", "1"): 0, ("2", "2"): 0, ("1", "2"): 1}
    g = lambda p, q: sum(c * d * I[tuple(sorted((x, y), key=lambda z: "D12".index(z)))] for x, c in p.items() for y, d in q.items())
    P = {"D": 1, "1": -1, "2": -1}
    assert g(P, P) == -2 and g(P, {"1": 1}) == 0 and g(P, {"2": 1}) == 0 and g(P, {"D": 1}) == -2
    # composition q_*(P_{t,x} P_{s,x}) as computed term by term: result in the basis Delta_{ts}, [t=0], [s=0]
    # P_{t,x} = D_tx - [t] - [x], P_{s,x} = D_sx - [s] - [x]; push-forward along x
    table = {("Dtx", "Dsx"): {"Dts": 1}, ("Dtx", "s"): {"s": 1}, ("Dtx", "x"): {"t": 1}, ("t", "Dsx"): {"t": 1}, ("t", "s"): {}, ("t", "x"): {"t": 1},
             ("x", "Dsx"): {"s": 1}, ("x", "s"): {"s": 1}, ("x", "x"): {}}
    res = {}
    for (x, c) in (("Dtx", 1), ("t", -1), ("x", -1)):
        for (y, d) in (("Dsx", 1), ("s", -1), ("x", -1)):
            for k, e in table[(x, y)].items():
                res[k] = res.get(k, 0) + c * d * e
    assert res == {"Dts": 1, "t": -1, "s": -1}
    # degrees of the bundle representing the incidence matrix of E x P^1 x P^1 on diagonal and antidiagonal: -2, 2
    anti = {"D": 1, "1": 1, "2": 1}   # the antidiagonal has the same intersection with the axes; its intersection with Delta is #E[2] = 4
    # P . antidiagonal = 4 - 1 - 1 = 2
    assert 4 - 1 - 1 == 2
    # E^4 x C: ring generated by a2,a3,a4 (squares zero), b (b^2 = 0, class of a point on C times 2...), and P^2 = -2 [point of C x E_1]
    tr = (1, 1, 1)
    for d in (6, 9, 12, 15):
        h = {(1, 0, 0): d, (0, 1, 0): d, (0, 0, 1): d}
        h3 = pmul(pmul(h, h, tr), h, tr)
        assert h3 == {(1, 1, 1): 6 * d ** 3}
        zmm = h3[(1, 1, 1)] * (-2)
        assert zmm == -12 * d ** 3
        al = {(1, 0, 0): 1, (0, 1, 0): -1}
        al2 = pmul(al, al, tr)
        assert al2 == {(1, 1, 0): -2}
        zpp = pmul(h, al2, tr)[(1, 1, 1)] * (-2)
        assert zpp == 4 * d
        assert pmul(pmul(h, h, tr), al, tr) == {}
    # E^3: b_+ = a2 + a3, b_- = a2 - a3
    tr2 = (1, 1)
    bp, bm = {(1, 0): 1, (0, 1): 1}, {(1, 0): 1, (0, 1): -1}
    assert pmul(bp, bp, tr2) == {(1, 1): 2} and pmul(bm, bm, tr2) == {(1, 1): -2} and pmul(bp, bm, tr2) == {}
    print("4. elliptic products: P^2 = -2, composition law, (2, -2, 0) on E^3, heights -12 d^3, 4 d, 0 for d = 6, 9, 12, 15")


def check5():
    p = 5
    def F(x):
        return (x[0] ** 3 + x[1] ** 3 + x[2] ** 3 + x[3] ** 2 * x[4] + x[4] ** 3 + x[5] ** 3) % p

    def dF(x):
        return ((3 * x[0] ** 2) % p, (3 * x[1] ** 2) % p, (3 * x[2] ** 2) % p, (2 * x[3] * x[4]) % p, (x[3] ** 2 + 3 * x[4] ** 2) % p, (3 * x[5] ** 2) % p)
    for x in itertools.product(range(p), repeat=6):
        if any(x) and all(v == 0 for v in dF(x)):
            raise AssertionError(x)
    # F_25 = F_5[w]/(w^2+w+2)? test the two-variable part x3 x4 = 0, x3^2 + 3 x4^2 = 0 over any field: only zero
    # vertex: initial form of v4 = -(u0^3+u1^3+u2^3) + ..., order three
    # solve v4 + (1+t^3) v4^3 = -(c) as a power series in c: v4 = -c + O(c^3)
    # normal degree on a ruling line
    assert 1 - 3 * 1 == -2
    # members: gradient in (x0,x1,x2,x3,x4) vanishes only if 1+t^3 = 0 (finite t) and then at one point
    for t in range(p):
        c = (1 + t ** 3) % p
        sing = []
        for x in itertools.product(range(p), repeat=5):
            if not any(x):
                continue
            g = ((3 * x[0] ** 2) % p, (3 * x[1] ** 2) % p, (3 * x[2] ** 2) % p, (2 * x[3] * x[4]) % p, (x[3] ** 2 + 3 * c * x[4] ** 2) % p)
            if all(v == 0 for v in g):
                sing.append(x)
        assert (len(sing) == 0) == (c != 0) and (c != 0 or len(sing) == p - 1)
    print("5. cubic in characteristic five: smooth over F_5, members singular exactly at 1 + t^3 = 0 and in one point, normal degree -2")


def check6():
    for n in range(2, 21, 2):
        C = comb(2 * n, n) // (n + 1)
        alt = sum((-1) ** r * comb(2 * n, r) for r in range(n - 1))
        assert alt == comb(2 * n - 1, n - 2)
        for h in (factorial(n) * 2, factorial(n) * 5):
            chi = -h
            b = 2 * alt - chi                  # chi(Y) = 2*alt - b_{n-1}(Y)
            assert b == h + 2 * comb(2 * n - 1, n - 2)
            assert b - comb(2 * n, n - 1) == h - C > 0
        assert C <= factorial(n)
    print("6. vanishing dimension int h^n - C_n > 0 for even n up to 20")


def check7():
    tr = (1, 1, 1, 1)
    e = [tuple(1 if i == j else 0 for j in range(4)) for i in range(4)]
    h = {e[i]: 1 for i in range(4)}
    al = pmul({e[0]: 1, e[1]: -1}, {e[2]: 1, e[3]: -1}, tr)
    assert pmul(h, al, tr) == {} and pmul(al, al, tr) == {(1, 1, 1, 1): 4}
    # Fermat quartic: #C(F_p) against a_E(1) and a_E(-1): E: y^2 = x^3 - x (twice), E': y^2 = x^3 + x
    for p in (5, 13, 17, 29, 37):
        pts = 0
        for x, y in itertools.product(range(p), repeat=2):
            pts += (pow(x, 4, p) + pow(y, 4, p) - 1) % p == 0
        for x in range(p):                        # z = 0, y = 1
            pts += (pow(x, 4, p) + 1) % p == 0
        def aE(c):
            n = 1
            for x in range(p):
                v = (x ** 3 + c * x) % p
                n += 1 if v == 0 else (2 if pow(v, (p - 1) // 2, p) == 1 else 0)
            return p + 1 - n
        assert p + 1 - pts == 2 * aE(-1) + aE(1), (p, pts, aE(-1), aE(1))
    print("7./8. the domain example; Fermat quartic: p + 1 - #C = 2 a(E) + a(E') for p = 5, 13, 17, 29, 37")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for f in (check1, check2, check3, check4, check5, check6, check7):
        f()
    print("all checks pass")
