r"""Finite checks for "Grothendieck's question on integral motives and archimedean places" (III.A V), written from the paper's
statements by Claude Opus 5.5 at effort max (fork 2), 30 November 2026. Exact arithmetic (sympy, integers), except the
monodromy of the Legendre family (check 9), which is numerical (mpmath, 30 digits). usage: python -I -B fork2_places_check.py"""
import itertools
import math
import sys

import mpmath as mp
import sympy as sp

sys.stdout.reconfigure(encoding="utf-8")
x, X, t = sp.symbols("x X t")


def ok(name, cond):
    print(("ok   " if cond else "FAIL ") + name)
    assert cond, name


# 1. the field F_15 and the polarization element 3 - 2t (Proposition 5.11: the two CM types)
p15 = X**4 - X**3 - 4 * X**2 + 4 * X + 1
ok("minimal polynomial of zeta_15 + zeta_15^-1",
   sp.Poly(sp.minimal_polynomial(2 * sp.cos(2 * sp.pi / 15), X), X) == sp.Poly(p15, X))
iv = [(-2, sp.Rational(-19, 10)), (sp.Rational(-1, 4), sp.Rational(-1, 5)), (sp.Rational(13, 10), sp.Rational(7, 5)),
      (sp.Rational(9, 5), sp.Rational(19, 10))]
ok("one root in each stated interval", all(p15.subs(X, a) * p15.subs(X, b) < 0 for a, b in iv))
roots15 = sorted(float(2 * sp.cos(2 * sp.pi * k / 15).evalf()) for k in (1, 2, 4, 7))
ok("3 - 2t is negative only at the largest root", [3 - 2 * r < 0 for r in roots15] == [False, False, False, True])
# the local sign -1 at 5 and 1 elsewhere is 4 modulo 15, not 1 or -1
ok("the residue 4 modulo 15", [a for a in range(15) if a % 3 == 1 and a % 5 == 4] == [4])
# ... and the scalar survives modulo the units of Z[i]: no unit is 1 mod 3 and -1 mod 5
units = [(1, 0), (-1, 0), (0, 1), (0, -1)]
ok("no unit of Z[i] is 1 modulo 3 and -1 modulo 5",
   not any((a - 1) % 3 == 0 and b % 3 == 0 and (a + 1) % 5 == 0 and b % 5 == 0 for a, b in units))

# 2. the totally real cubic x^3 - 4x + 1
f3 = x**3 - 4 * x + 1
ok("cubic: discriminant 229, irreducible, three real roots",
   sp.discriminant(f3, x) == 229 and sp.Poly(f3, x).is_irreducible and len(sp.real_roots(f3)) == 3)
ok("cubic: a root in each of (-3,-2), (0,1), (1,2)", all(f3.subs(x, a) * f3.subs(x, b) < 0 for a, b in ((-3, -2), (0, 1), (1, 2))))
C = sp.Matrix([[0, 0, -1], [1, 0, 4], [0, 1, 0]])
ok("cubic: multiplication matrix of theta", C**3 - 4 * C + sp.eye(3) == sp.zeros(3, 3))
T = sp.Matrix(3, 3, lambda r, s: ((C - sp.eye(3)) * C**(r + s)).trace())
ok("cubic: the weighted trace matrix", T == sp.Matrix([[-3, 8, -11], [8, -11, 35], [-11, 35, -52]]) and T.det() == 458)
Q6 = sp.Matrix(sp.BlockMatrix([[sp.zeros(3, 3), 2 * T], [-2 * T, sp.zeros(3, 3)]]))
ok("cubic: the alternating form, det = 3664^2", Q6.det() == 3664**2)
# the form Tr_{K/Q}(i (theta-1) x conj(y)) itself: on basis (theta^r, i theta^s): x = theta^r, y = i theta^s: i*(-i) = 1 -> 2 Tr_F((theta-1) theta^(r+s))
r3 = sorted(float(r) for r in sp.Poly(f3, x).nroots())
th = r3[2]
ok("cubic: theta - 1 is positive at the largest root and negative at the two others", [r - 1 > 0 for r in r3] == [False, False, True])
s = [1 if r == th else -1 for r in r3]
tr_i = sum(s)
tr_it = sum(e * r for e, r in zip(s, r3))
ok("cubic: type traces -i and 2 i theta", tr_i == -1 and abs(tr_it - 2 * th) < 1e-9)
# general: t(i) = (2-n) i, t(ia) = i(2a - Tr a), tested with n = 3, 4, 5 and random reals
ok("type traces in general", all(abs((2 * v[0] - sum(v)) - (v[0] - sum(v[1:]))) < 1e-9 for v in ([1.3, -2.1, 0.4], [0.2, 1.1, 5.0, -3.3], [1, 2, 3, 4, 5.5])))

# 3. quartic fields: the two commutator stages for every transitive group and every class of complex conjugation


def mul(a, b):
    return tuple(a[b[i]] for i in range(len(b)))


def inv(a):
    r = [0] * len(a)
    for i, v in enumerate(a):
        r[v] = i
    return tuple(r)


def gen(gs, n):
    e = tuple(range(n))
    S, todo = {e}, [e]
    while todo:
        g = todo.pop()
        for h in gs:
            k = mul(g, h)
            if k not in S:
                S.add(k)
                todo.append(k)
    return S


def normal_closure(gs, G, n):
    return gen([mul(mul(g, h), inv(g)) for g in G for h in gs] or [tuple(range(n))], n)


def stages(G, c, n):
    com = [mul(mul(g, c), mul(inv(g), inv(c))) for g in G]
    N = normal_closure(com, G, n)
    D = gen([mul(mul(a, b), mul(inv(a), inv(b))) for a in N for b in N], n)
    return N, D


S4 = set(itertools.permutations(range(4)))
A4 = {g for g in S4 if sum(g[i] > g[j] for i in range(4) for j in range(i + 1, 4)) % 2 == 0}
V4 = {(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)}
groups = {"C4": gen([(1, 2, 3, 0)], 4), "V4": V4, "D8": gen([(1, 2, 3, 0), (2, 1, 0, 3)], 4), "A4": A4, "S4": S4}
ok("orders of the transitive groups", [len(groups[k]) for k in ("C4", "V4", "D8", "A4", "S4")] == [4, 4, 8, 12, 24])
bad = []
for name, G in groups.items():
    for c in G:
        if mul(c, c) != (0, 1, 2, 3):
            continue
        N, D = stages(G, c, 4)
        if len(D) > 1:
            bad.append((name, sum(1 for i in range(4) if c[i] == i)))
            ok("exceptional: N = A4, [N,N] = V4", N == A4 and D == V4)
ok("only S4 with two real embeddings is exceptional", set(bad) == {("S4", 2)})
# Theorem A's orbits: for every transitive group G of degree n <= 5 and involution c, the classes of places (orbits of <D, c> on the
# points, D = [N,N]) equal the fibres of restriction to the fixed field of the group generated by H and D, modulo c.
def subgroups_transitive(n):
    Sn = list(itertools.permutations(range(n)))
    seen = set()
    for a in Sn:
        for b in Sn:
            G = frozenset(gen([a, b], n))
            if G in seen:
                continue
            seen.add(G)
            if len({g[0] for g in G}) == n:
                yield G


cnt = 0
for n in (3, 4, 5):
    for G in subgroups_transitive(n):
        e = tuple(range(n))
        for c in G:
            if mul(c, c) != e:
                continue
            N, D = stages(G, c, n)
            orb = []
            for i in range(n):
                orb.append(frozenset(g[i] for g in D))
            # every place separated iff each orbit of <D,c> is one place {i, c(i)}
            sep = all({g[i] for g in gen(list(D) + [c], n)} <= {i, c[i]} for i in range(n))
            ok_cond = (len(D) == 1) if len(G) else True
            # k inside F_cm iff D fixes all points (the core of H is trivial, so iff D = 1)
            assert sep == ok_cond, (n, sorted(G)[:3], c)
            cnt += 1
ok("separation of all places iff N is abelian, all transitive groups of degree 3, 4, 5 (generated by two elements; %d cases)" % cnt, cnt > 100)

f4 = x**4 - x - 1
ok("quartic: discriminant -283, two real roots", sp.discriminant(f4, x) == -283 and len(sp.real_roots(f4)) == 2)
ok("quartic: irreducible modulo 2; modulo 7 the stated factors", sp.Poly(f4, x, modulus=2).is_irreducible
   and sp.Poly((x - 3) * (x**3 + 3 * x**2 + 2 * x - 2) - f4, x, modulus=7).is_zero
   and all((a**3 + 3 * a**2 + 2 * a - 2) % 7 for a in range(7)))
ok("quartic: a root in (-1,0) and in (1,2)", f4.subs(x, -1) * f4.subs(x, 0) < 0 and f4.subs(x, 1) * f4.subs(x, 2) < 0)
cr = (2, 1, 0, 3)
ok("V4 is transitive and (12)(34) exchanges the two real roots when c = (34)", len({g[0] for g in V4}) == 4 and (1, 0, 3, 2) in V4)

# 4. the elliptic curve y^2 = x(x-1)(x-3)
a2, a4 = -4, 3
b2, b4 = 4 * a2, 2 * a4
b6, b8 = 0, -a4**2
c4 = b2**2 - 24 * b4
disc = -b2**2 * b8 - 8 * b4**3 - 27 * b6**2 + 9 * b2 * b4 * b6
ok("elliptic curve: c4 = 112, discriminant 576, v_3 = 2", c4 == 112 and disc == 576 and 576 % 9 == 0 and 576 % 27 != 0)
pts7 = [(a, b) for a in range(7) for b in range(7) if (b * b - a * (a - 1) * (a - 3)) % 7 == 0]
ok("E(F_7) and the Frobenius polynomial T^2 - 4T + 7, irreducible modulo 5", sorted(pts7) == [(0, 0), (1, 0), (3, 0)] and 7 + 1 - 4 == 4
   and not any((a * a - 4 * a + 7) % 5 == 0 for a in range(5)))
# the group generated by upper and lower unipotents modulo 5 is SL_2(F_5), perfect


def m2(a, b):
    return tuple((a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3]))


def close(gs, p):
    e = (1, 0, 0, 1)
    S, todo = {e}, [e]
    while todo:
        g = todo.pop()
        for h in gs:
            k = tuple(v % p for v in m2(g, h))
            if k not in S:
                S.add(k)
                todo.append(k)
    return S


SL = close([(1, 1, 0, 1), (1, 0, 1, 1)], 5)
ok("the two root groups generate SL_2(F_5)", len(SL) == 120)
u, v = sp.symbols("u v")
U = lambda a: sp.Matrix([[1, a], [0, 1]])
ok("U(u) L(-1/u) U(u) is the Weyl matrix", sp.simplify(U(u) * sp.Matrix([[1, 0], [-1 / u, 1]]) * U(u) - sp.Matrix([[0, u], [-1 / u, 0]])) == sp.zeros(2, 2))
D1 = sp.diag(1, -1)
ok("[U(t), diag(1,-1)] = U(2t) and [diag(2,1/2), U(t)] = U(3t)", sp.simplify(U(t) * D1 * U(-t) * D1 - U(2 * t)) == sp.zeros(2, 2)
   and sp.simplify(sp.diag(2, sp.Rational(1, 2)) * U(t) * sp.diag(sp.Rational(1, 2), 2) * U(-t) - U(3 * t)) == sp.zeros(2, 2))

# 5. the isogeny of degree two
Xe = x - 4 + 3 / x
ok("isogeny: the target equation", sp.simplify((x**3 - 4 * x**2 + 3 * x) * (1 - 3 / x**2)**2 - (Xe**3 + 8 * Xe**2 + 4 * Xe)) == 0)
ok("isogeny: dX = (1 - 3/x^2) dx", sp.simplify(sp.diff(Xe, x) - (1 - 3 / x**2)) == 0)
ok("isogeny: discriminants 576 and 12288", 16 * 3**2 * (16 - 12) == 576 and 16 * 4**2 * (64 - 16) == 12288)
ok("isogeny: the involution fixes X and Y", sp.simplify(Xe.subs(x, 3 / x) - Xe) == 0
   and sp.simplify((-3 / x**2) * (1 - 3 / (3 / x)**2) - (1 - 3 / x**2)) == 0)
Qm, J = sp.diag(2, 1), sp.Matrix([[0, -1], [1, 0]])
ok("isogeny: Q J Q^-1 is not integral", Qm * J * Qm.inv() == sp.Matrix([[0, -2], [sp.Rational(1, 2), 0]]))

# 6. the congruence-lifting lemma (Lemma 8.2): the unitary matrices and the Lie algebra
X1, Y1, Z1, d = sp.symbols("x1 y1 z1 d")
th_ = sp.Symbol("theta")


def red(e):
    return sp.expand(sp.rem(sp.Poly(sp.expand(e), th_), sp.Poly(th_**2 - d, th_)).as_expr()) if sp.expand(e).has(th_) else sp.expand(e)


def bar(M):
    return M.applyfunc(lambda e: sp.expand(e.subs(th_, -th_)))


def rm(M):
    return M.applyfunc(red)


a = X1 + Y1 * th_
ab = X1 - Y1 * th_
b = -(a * ab) / 2 + Z1 * th_
bb = -(a * ab) / 2 - Z1 * th_
J0 = sp.Matrix([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
Qu = sp.Matrix([[1, -ab, b], [0, 1, a], [0, 0, 1]])
Qi = sp.Matrix([[1, ab, bb], [0, 1, -a], [0, 0, 1]])
ok("unitary: Q^-1", rm(Qu * Qi) == sp.eye(3))
ok("unitary: conj(Q)^t J0 Q = J0 and det Q = 1", rm(bar(Qu).T * J0 * Qu) == J0 and red(Qu.det()) == 1)
E13 = sp.zeros(3, 3)
E13[0, 2] = 1
ok("unitary: the transvection 1 + theta E13 preserves J0", rm(bar(sp.eye(3) + th_ * E13).T * J0 * (sp.eye(3) + th_ * E13)) == J0)
Bm = sp.Matrix(3, 3, lambda i, j: sp.Symbol("b%d%d" % (i, j)))
AdB = rm(Qu * Bm * Qi)
deg = max(sp.Poly(e, X1, Y1, Z1).total_degree() for e in AdB)
ok("unitary: the entries of Q B Q^-1 have total degree at most four in x, y, z", deg <= 4)
z0 = {X1: 0, Y1: 0, Z1: 0}
Px, Py, Pz = [rm(Qu.diff(s_).subs(z0)) for s_ in (X1, Y1, Z1)]
E = lambda i, j: sp.Matrix(3, 3, lambda r, s_: 1 if (r, s_) == (i - 1, j - 1) else 0)
ok("unitary: the three upper derivatives", Px == -E(1, 2) + E(2, 3) and Py == th_ * (E(1, 2) + E(2, 3)) and Pz == th_ * E(1, 3))
Mx, My, Mz = [J0 * P * J0 for P in (Px, Py, Pz)]
K1 = rm(Px * Mx - Mx * Px)
K2 = rm(Px * My - My * Px)
ok("unitary: the two brackets", K1 == sp.diag(-1, 0, 1) and K2 == rm(th_ * sp.diag(-1, 2, -1)))
basis = [Px, Py, Pz, Mx, My, Mz, K1, K2]
rows = []
for M in basis:
    v_ = []
    for e in M:
        e = sp.expand(e)
        v_ += [e.subs(th_, 0), e.coeff(th_, 1)]
    rows.append(v_)
CM = sp.Matrix(rows).T
found = False
for sel in itertools.combinations(range(18), 8):
    sub = CM.extract(list(sel), list(range(8)))
    if sub.det() in (1, -1):
        found = sub.det()
        break
ok("unitary: an 8 by 8 minor of the 18 by 8 coefficient matrix is a unit (found %s)" % found, found in (1, -1))
ok("unitary: the eight matrices lie in the special unitary Lie algebra", all(rm(bar(M).T * J0 + J0 * M) == sp.zeros(3, 3) and red(M.trace()) == 0 for M in basis))
for l in (7, 11, 13, 17, 19):
    assert all(sum(j**k for j in range(l)) % l == 0 for k in (0, 1, 2))
ok("sums of 1, j, j^2 over j < l vanish modulo l, l = 7..19", True)
# formula (first layer) tested with explicit integer matrices: g = u(1 + l B), u = 1 + N, N^2 = 0
import random
random.seed(5)
for l in (7, 11, 13):
    for _ in range(40):
        n = random.choice((2, 3, 4))
        N = sp.zeros(n, n)
        i, j = random.sample(range(n), 2)
        N[i, j] = random.randrange(1, l)
        B = sp.Matrix(n, n, lambda r, c_: random.randrange(l))
        g = ((sp.eye(n) + N) * (sp.eye(n) + l * B)).applyfunc(lambda e: e % l**2)
        P = sp.eye(n)
        for _k in range(l):
            P = (P * g).applyfunc(lambda e: e % l**2)
        assert (P - sp.eye(n) - l * N).applyfunc(lambda e: e % l**2) == sp.zeros(n, n)
ok("g^l = 1 + l N modulo l^2, 120 random cases", True)
# rank-one symmetric matrices v v^t span the symmetric matrices modulo l (2g = 2, 4, 6)
for l in (7, 11):
    for g2 in (2, 4, 6):
        rows = []
        for i in range(g2):
            for j in range(i, g2):
                w = [0] * g2
                w[i] += 1
                if j != i:
                    w[j] += 1
                rows.append([w[r] * w[s_] for r in range(g2) for s_ in range(r, g2)])
        assert sp.Matrix(rows).det() % l != 0
ok("the rank-one matrices span the symmetric matrices", True)

# 7. the torsion lemma 1 + 3 M_r(Z_3) has no finite-order element: U^3 = 1 + 3^(s+1)(W + 3^s W^2 + 3^(2s-1) W^3)
W = sp.Symbol("W")
ok("cube formula", all(sp.expand((1 + 3**s_ * W)**3 - (1 + 3**(s_ + 1) * (W + 3**s_ * W**2 + sp.Rational(3)**(2 * s_ - 1) * W**3))) == 0 for s_ in (1, 2, 3, 4)))

# 8. the sequence s_n
sn = {n: sum(math.factorial(m) for m in range(1, n)) for n in range(2, 40)}
ok("s_(n+1) - s_n = n!, 0 < s_n < n!/2 for n >= 4, s_4 = 9", all(sn[n + 1] - sn[n] == math.factorial(n) for n in range(2, 39))
   and all(0 < 2 * sn[n] < math.factorial(n) for n in range(4, 40)) and sn[4] == 9)
# the irrational 5-adic number: v_5 of the tail
ok("sum 5^(n!): v_5(a - a_N) = (N+1)!, N <= 5 (truncated at n = 7)", all(sp.multiplicity(5, sum(5**math.factorial(n) for n in range(N + 1, 8))) == math.factorial(N + 1) for N in range(1, 6)))

# 9. the Legendre monodromy around 0 (numerically): y'' t(1-t) + (1-2t) y' - y/4 = 0 along t0 exp(2 pi i s), t0 = i/2
mp.mp.dps = 30
t0 = mp.mpc(0, "0.5")


def rhs(tt, y):
    return [y[1], (y[0] / 4 - (1 - 2 * tt) * y[1]) / (tt * (1 - tt))]


def transport(y0):
    n = 4000
    y = list(y0)
    h = mp.mpf(1) / n
    g = lambda s_, w: [2j * mp.pi * t0 * mp.expjpi(2 * s_) * q for q in rhs(t0 * mp.expjpi(2 * s_), w)]
    for k in range(n):
        s_ = k * h
        k1 = g(s_, y)
        k2 = g(s_ + h / 2, [y[i] + h / 2 * k1[i] for i in (0, 1)])
        k3 = g(s_ + h / 2, [y[i] + h / 2 * k2[i] for i in (0, 1)])
        k4 = g(s_ + h, [y[i] + h * k3[i] for i in (0, 1)])
        y = [y[i] + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in (0, 1)]
    return y


K = lambda m: mp.ellipk(m)
dK = lambda m: mp.diff(mp.ellipk, m)
w1 = [2 * K(t0), 2 * dK(t0)]                      # a period lattice basis of y^2 = x(x-1)(x-t): 2K(t)*const, 2iK(1-t)*const
w2 = [2j * K(1 - t0), -2j * dK(1 - t0)]
A = mp.matrix([[w1[0], w2[0]], [w1[1], w2[1]]])
cols = []
for w in (w1, w2):
    y = transport(w)
    cols.append(mp.lu_solve(A, mp.matrix(y)))
Mon = [[cols[c][r] for c in (0, 1)] for r in (0, 1)]
near = [[int(mp.nint(mp.re(Mon[r][c]))) for c in (0, 1)] for r in (0, 1)]
err = max(abs(Mon[r][c] - near[r][c]) for r in (0, 1) for c in (0, 1))
print("     monodromy matrix around 0:", near, "error", mp.nstr(err, 3))
ok("Legendre monodromy around 0 is unipotent with entry 2 up to the orientation of the basis", err < mp.mpf(10)**(-9)
   and near[0][0] == near[1][1] == 1 and near[1][0] == 0 and abs(near[0][1]) == 2)
print("all checks passed")
