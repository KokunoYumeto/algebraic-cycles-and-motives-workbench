# Independent check of E_ORDER3_ONECYCLES (sha d19f72987be9), written from the definitions, not from the paper's
# formulas or from order3_check.py. Fork 1 (5c7e951b), Claude Opus 5.5 at effort max, 1 Dec 2026.
# J = C^2/Lambda_J with symplectic basis a1, a2, b1, b2 (E(a_i, b_j) = delta_ij); J x J with coordinates (u, v);
# all classes are alternating forms on V = Lambda (x) Q = Q^8, written in the exterior algebra.
# The quotient A_0 = (J x J)/N, N = {(t, -t) : t in (1/3) span(a1, a2)}, is modelled by the lattice Lambda_0.
from fractions import Fraction as F
from itertools import combinations, product
import sys

sys.stdout.reconfigure(encoding='utf-8')


def mul(p, q):
    out = {}
    for a, ca in p.items():
        for b, cb in q.items():
            if set(a) & set(b):
                continue
            seq = list(a + b)
            sign = 1
            for i in range(len(seq)):          # bubble sort, count transpositions
                for j in range(len(seq) - 1 - i):
                    if seq[j] > seq[j + 1]:
                        seq[j], seq[j + 1] = seq[j + 1], seq[j]
                        sign = -sign
            k = tuple(seq)
            out[k] = out.get(k, 0) + sign * ca * cb
    return {k: c for k, c in out.items() if c != 0}


def add(*ps, coef=None):
    out = {}
    coef = coef or [1] * len(ps)
    for c, p in zip(coef, ps):
        for k, v in p.items():
            out[k] = out.get(k, 0) + c * v
    return {k: c for k, c in out.items() if c != 0}


def sc(c, p):
    return {k: c * v for k, v in p.items() if c * v != 0}


def pw(p, n):
    r = {(): F(1)}
    for _ in range(n):
        r = mul(r, p)
    return r


def one(i):
    return {(i,): F(1)}


def top(p):          # coefficient of e0 e1 ... e7 in the standard coordinates of Lambda = Z^8
    return p.get(tuple(range(8)), F(0))


# coordinates: 0..3 = u (a1, a2, b1, b2), 4..7 = v
du = [one(i) for i in range(4)]
dv = [one(4 + i) for i in range(4)]
x = add(mul(du[0], du[2]), mul(du[1], du[3]))
y = add(mul(dv[0], dv[2]), mul(dv[1], dv[3]))
mth = add(mul(add(du[0], dv[0]), add(du[2], dv[2])), mul(add(du[1], dv[1]), add(du[3], dv[3])))
z = add(mth, x, y, coef=[1, -1, -1])
H = add(x, z, y, coef=[2, -1, 2])
# orientation of J x J: the complex orientation makes the top power of an ample class positive
o = 1 if top(pw(H, 4)) > 0 else -1
I = lambda p: o * top(p)
print('int H^4 =', I(pw(H, 4)), '(paper: 216)')
mono = {'x2y2': mul(pw(x, 2), pw(y, 2)), 'xyz2': mul(mul(x, y), pw(z, 2)), 'z4': pw(z, 4), 'x2z2': mul(pw(x, 2), pw(z, 2)),
        'xz3': mul(x, pw(z, 3)), 'x2yz': mul(mul(pw(x, 2), y), z)}
print({k: I(v) for k, v in mono.items()}, '(paper: 4, -4, 24, others 0)')
# the class of the diagonal of J, computed as the pull-back of a point under (u, v) -> u - v, and of C x C
d = [add(du[i], dv[i], coef=[1, -1]) for i in range(4)]
pt = mul(mul(d[0], d[2]), mul(d[1], d[3]))           # (theta^2/2 on J) = alpha1 beta1 alpha2 beta2 pulled back
pt = sc(-1, pt) if False else pt
theta_J2_half = mul(mul(du[0], du[2]), mul(du[1], du[3]))
sign_pt = 1 if top(mul(theta_J2_half, mul(mul(dv[0], dv[2]), mul(dv[1], dv[3])))) * o > 0 else -1
Delta = mul(add(mul(d[0], d[2]), mul(d[1], d[3])), add(mul(d[0], d[2]), mul(d[1], d[3])))
Delta = sc(F(1, 2), Delta)                             # (d^* theta)^2 / 2
s = add(Delta, mul(x, y))
print('int H^2 s =', I(mul(pw(H, 2), s)), '(paper 36); int s^2 =', I(pw(s, 2)), '(paper 8); int Delta^2 =', I(pw(Delta, 2)),
      '(e(J) = 0)')
w0 = add(s, sc(F(-1, 6), pw(H, 2)))
print('int w0^2 =', I(pw(w0, 2)), '(paper 2); H w0 = 0:', mul(H, w0) == {})
# R(u, v) = (-v, u - v) on V; R^* on 1-forms: eps -> eps o R
Rm = [[0] * 8 for _ in range(8)]
for k in range(4):
    Rm[k][4 + k] = -1          # new u_k = -v_k
    Rm[4 + k][k] = 1           # new v_k = u_k - v_k
    Rm[4 + k][4 + k] = -1


def pull(p, M):                # pull-back of a form by the linear map M (M[i][j]: coordinate i of M w in terms of w_j)
    img = [{(j,): F(M[i][j]) for j in range(8) if M[i][j] != 0} for i in range(8)]
    out = {}
    for k, c in p.items():
        t = {(): F(c)}
        for i in k:
            t = mul(t, img[i])
        out = add(out, t)
    return out


Rw0, R2w0 = pull(w0, Rm), pull(pull(w0, Rm), Rm)
print('R^*H = H:', add(pull(H, Rm), H, coef=[1, -1]) == {}, '; w0 + R^*w0 + R^*^2 w0 = 0:', add(w0, Rw0, R2w0) == {},
      '; int w0 R^*w0 =', I(mul(w0, Rw0)), '(expect -1 = -2/2)')

# The quotient A_0: basis of Lambda_0 (columns), then the forms dual to it
n1 = [F(1, 3), 0, 0, 0, F(-1, 3), 0, 0, 0]
n2 = [0, F(1, 3), 0, 0, 0, F(-1, 3), 0, 0]
E = lambda i: [F(int(j == i)) for j in range(8)]
B = [n1, n2, E(0), E(1), E(2), E(3), E(6), E(7)]           # (a1,0), (a2,0), (b1,0), (b2,0), (0,b1), (0,b2)
# check that Lambda + N is spanned: (0, a1) = (a1, 0) - 3 n1 etc.
import sympy
Bm = sympy.Matrix([[sympy.Rational(c.numerator, c.denominator) for c in col] for col in B]).T     # columns = basis vectors
print('index of Lambda in Lambda_0:', 1 / abs(Bm.det()))
for col in [E(4), E(5)] + [E(i) for i in range(8)]:
    sol = Bm.solve(sympy.Matrix([sympy.Rational(c.numerator, c.denominator) for c in col]))
    assert all(t.is_integer for t in sol), col
for vec in B:     # R preserves Lambda_0
    Rv = [sum(Rm[i][j] * vec[j] for j in range(8)) for i in range(8)]
    sol = Bm.solve(sympy.Matrix([sympy.Rational(F(c).numerator, F(c).denominator) for c in Rv]))
    assert all(t.is_integer for t in sol)
print('Lambda_0 contains Lambda and is R-stable: yes')


def gram2(p):          # Gram matrix of a 2-form on the basis B
    return sympy.Matrix(8, 8, lambda i, j: sympy.Rational(sum(c * (B[i][k[0]] * B[j][k[1]] - B[i][k[1]] * B[j][k[0]]) for k, c in p.items()).numerator,
                                                            sum(c * (B[i][k[0]] * B[j][k[1]] - B[i][k[1]] * B[j][k[0]]) for k, c in p.items()).denominator))


print('det of H on Lambda_0 (principal: 1):', gram2(H).det())
# rewrite classes in the dual basis f_j of Lambda_0: eps_k = sum_j B[j][k] f_j  (B[j] is the j-th basis vector)
sub = [{(j,): B[j][k] for j in range(8) if B[j][k] != 0} for k in range(8)]


def tof(p):
    out = {}
    for k, c in p.items():
        t = {(): F(c)}
        for i in k:
            t = mul(t, sub[i])
        out = add(out, t)
    return out


def integral(p):
    return all(F(c).denominator == 1 for c in tof(p).values())


IA = lambda p: F(I(p), 9)        # integral over A_0 = (1/9) integral of the pull-back over J x J
print('int_A0 theta^4 =', IA(pw(H, 4)), '(principal: 24)')
print('theta^2/2 integral on A_0:', integral(sc(F(1, 2), pw(H, 2))), '; theta^3/6:', integral(sc(F(1, 6), pw(H, 3))),
      '; theta^2/6 not:', not integral(sc(F(1, 6), pw(H, 2))))
w = sc(9, w0)
Z = add(sc(F(3, 2), pw(H, 2)), w)
print('w = 9 w0 integral on A_0:', integral(w), '; [Z] integral:', integral(Z), '; int_A0 w^2 =', IA(pw(w, 2)), '(paper 18)',
      '; int_A0 w R^*w =', IA(mul(w, pull(w, Rm))), '(paper -9)')
# the lattice W = (Q w0 + Q R^*w0) cap H^4(A_0, Z)
fw, fr = tof(w0), tof(Rw0)
keys = set(fw) | set(fr)
vecs = [(F(fw.get(k, 0)), F(fr.get(k, 0))) for k in keys]
den = 1
for a, b in vecs:
    den = den * a.denominator // sympy.gcd(den, a.denominator)
    den = den * b.denominator // sympy.gcd(den, b.denominator)
Mv = sympy.Matrix([[int(a * den), int(b * den)] for a, b in vecs])
# lattice spanned by the rows, over Z, divided by den; W = its dual
from sympy.matrices.normalforms import hermite_normal_form
Hn = hermite_normal_form(Mv.T).T          # rows: basis of the row lattice (2 rows)
Hn = sympy.Matrix([r for r in Hn.tolist() if any(r)])
Sbasis = Hn / den                          # basis (as rows) of the span of the coefficient vectors
Wbasis = (Sbasis.inv()).T                  # dual basis: (a, b) with <(a,b), s_i> = delta
print('basis of W in terms of (w0, R^*w0):', Wbasis.tolist())
g = lambda a, b: add(sc(F(a.p, a.q), w0), sc(F(b.p, b.q), Rw0))
W1 = g(*[sympy.Rational(t) for t in Wbasis.row(0)])
W2 = g(*[sympy.Rational(t) for t in Wbasis.row(1)])
print('W basis integral:', integral(W1), integral(W2))
G = sympy.Matrix([[IA(mul(W1, W1)), IA(mul(W1, W2))], [IA(mul(W2, W1)), IA(mul(W2, W2))]])
print('Gram of W:', G.tolist(), 'det', G.det(), '(paper: (6 3; 3 6), det 27; positive definite:', G[0, 0] > 0 and G.det() > 0, ')')
M9 = sympy.Matrix([[9, 0], [0, 9]]) * Wbasis.inv()       # coordinates of w = 9 w0 and R^*w = 9 R^*w0 in the W basis
print('index of Z w + Z R^*w in W:', abs(M9.det()), '(paper: 3)')
# Theorem 2(c): theta^2/2 together with W: a rational combination is integral iff the coefficients are integers
th = sc(F(1, 2), pw(H, 2))
ft = tof(th)
keys = set(fw) | set(fr) | set(ft)
f1, f2 = tof(W1), tof(W2)
rows = [[F(ft.get(k, 0)), F(f1.get(k, 0)), F(f2.get(k, 0))] for k in keys]
D = 1
for r in rows:
    for c in r:
        D = D * c.denominator // sympy.gcd(D, c.denominator)
M3 = sympy.Matrix([[int(c * D) for c in r] for r in rows])
H3 = hermite_normal_form(M3.T).T
H3 = sympy.Matrix([r for r in H3.tolist() if any(r)])
print('theta^2/2 + W: the coefficient lattice has index', abs((H3 / D).det()), 'over Z^3 (1 means: integral iff integer coefficients)')
# the orbit sum of [Z]: [Z] + R^*[Z] + R^*^2[Z] - 4 theta^2 = theta^2 / 2
orb = add(Z, pull(Z, Rm), pull(pull(Z, Rm), Rm), sc(-4, pw(H, 2)))
print('orbit sum - 4 theta^2 = theta^2/2:', add(orb, th, coef=[1, -1]) == {})
