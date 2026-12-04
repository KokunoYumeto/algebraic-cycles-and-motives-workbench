"""Independent check of the classes behind 'Abelian fourfolds with an automorphism of order three' (fork 2, Claude Opus 5.5 at effort max, 1 Dec 2026).
Exterior algebra over Q on H^1(J x J) = Z^8; J a genus two Jacobian. Everything exact.
 basis: a1 b1 a2 b2 (first factor), c1 d1 c2 d2 (second factor); theta_J = a1 b1 + a2 b2."""
import itertools
from fractions import Fraction as Q

N = 8
A1, B1, A2, B2, C1, D1, C2, D2 = range(8)


def wedge(u, v):
    r = {}
    for k, p in u.items():
        for l, q in v.items():
            if set(k) & set(l):
                continue
            seq = list(k + l)
            s = 1
            for i in range(len(seq)):
                for j in range(i + 1, len(seq)):
                    if seq[i] > seq[j]:
                        s = -s
            t = tuple(sorted(seq))
            r[t] = r.get(t, Q(0)) + s * p * q
    return {k: v for k, v in r.items() if v}


def add(*us):
    r = {}
    for c, u in us:
        for k, v in u.items():
            r[k] = r.get(k, Q(0)) + Q(c) * v
    return {k: v for k, v in r.items() if v}


def e(i):
    return {(i,): Q(1)}


def lin(d):
    return {(i,): Q(c) for i, c in d.items() if c}


x = add((1, wedge(e(A1), e(B1))), (1, wedge(e(A2), e(B2))))
y = add((1, wedge(e(C1), e(D1))), (1, wedge(e(C2), e(D2))))
mt = {}
for a, b, c, d in ((A1, B1, C1, D1), (A2, B2, C2, D2)):
    mt = add((1, mt), (1, wedge(lin({a: 1, c: 1}), lin({b: 1, d: 1}))))
z = add((1, mt), (-1, x), (-1, y))
TOP = tuple(range(8))
# orientation: complex orientation of J x J is a1 b1 a2 b2 c1 d1 c2 d2


def integral(u):
    return u.get(TOP, Q(0))


def pw(u, n):
    r = {(): Q(1)}
    for _ in range(n):
        r = wedge(r, u)
    return r


print("x^2y^2, xyz^2, z^4, x^3y:", integral(wedge(pw(x, 2), pw(y, 2))), integral(wedge(wedge(x, y), pw(z, 2))), integral(pw(z, 4)), integral(wedge(pw(x, 3), y)))
diag = add((Q(1, 2), pw(add((1, x), (1, y), (-1, z)), 2)))
s = add((1, diag), (1, wedge(x, y)))
H = add((2, x), (-1, z), (2, y))
print("H^4, H^2 s, s^2:", integral(pw(H, 4)), integral(wedge(pw(H, 2), s)), integral(wedge(s, s)))
w0 = add((1, s), (Q(-1, 6), pw(H, 2)))
print("w0^2, H w0:", integral(wedge(w0, w0)), wedge(H, w0))


# the endomorphism R = (0 -1; 1 -1) on J x J: (u, v) -> (-v, u - v); pullback on one-forms: first-factor forms a -> -c, second-factor forms c -> a - c
def pull(u, images):
    r = {}
    for k, v in u.items():
        t = {(): Q(1)}
        for i in k:
            t = wedge(t, images[i])
        r = add((1, r), (v, t))
    return r


R = {}
for a, c in ((A1, C1), (B1, D1), (A2, C2), (B2, D2)):
    R[a] = lin({c: -1})
    R[c] = lin({a: 1, c: -1})
print("R^*H = H:", pull(H, R) == H)
w1 = pull(w0, R)
w2 = pull(w1, R)
print("w0 + R w0 + R^2 w0 = 0:", add((1, w0), (1, w1), (1, w2)), " R^3 = 1:", pull(w2, R) == w0)
print("w0 . R w0:", integral(wedge(w0, w1)))

# ---- the principal quotient: homology lattice. H as alternating form on the dual basis; kernel K(H) = {(u, -u): 3u = 0}; a maximal isotropic subgroup of order 9.
# dual basis of homology: E_i; the form H(E_i, E_j) = coefficient of e_i e_j
HM = [[Q(0)] * 8 for _ in range(8)]
for (i, j), v in H.items():
    HM[i][j] += v
    HM[j][i] -= v
# vectors (u, -u)/3 with u in <A1-direction, A2-direction> (isotropic for theta_J): v1 = (E_A1 - E_C1)/3, v2 = (E_A2 - E_C2)/3
v1 = [Q(0)] * 8
v1[A1], v1[C1] = Q(1, 3), Q(-1, 3)
v2 = [Q(0)] * 8
v2[A2], v2[C2] = Q(1, 3), Q(-1, 3)


def form(u, v):
    return sum(u[i] * HM[i][j] * v[j] for i in range(8) for j in range(8))


E = [[Q(int(i == j)) for j in range(8)] for i in range(8)]
print("v1, v2 in the dual lattice:", all(form(v, f).denominator == 1 for v in (v1, v2) for f in E), " H(v1,v2):", form(v1, v2))
# basis of the new lattice: replace E_C1 by v1, E_C2 by v2 (E_C1 = E_A1 - 3 v1)
basis = [E[A1], E[B1], E[A2], E[B2], v1, E[D1], v2, E[D2]]
G = [[form(u, v) for v in basis] for u in basis]


def det(M):
    M = [r[:] for r in M]
    n, d = len(M), Q(1)
    for i in range(n):
        p = next((k for k in range(i, n) if M[k][i]), None)
        if p is None:
            return Q(0)
        if p != i:
            M[i], M[p] = M[p], M[i]
            d = -d
        d *= M[i][i]
        for k in range(i + 1, n):
            f = M[k][i] / M[i][i]
            for l in range(i, n):
                M[k][l] -= f * M[i][l]
    return d


print("integral:", all(g.denominator == 1 for r in G for g in r), " determinant of the Riemann form on the quotient:", det(G))


# R on homology is the transpose; stability of the new lattice
def Rhom(v):
    # <R^* e_i, E_j> = e_i(R E_j): R E_j = sum_i (coefficient of e_j in R^* e_i) E_i
    out = [Q(0)] * 8
    for j in range(8):
        for i in range(8):
            out[i] += v[j] * R[i].get((j,), Q(0))
    return out


def coords(v):
    # coordinates of v in 'basis'
    M = [[basis[k][i] for k in range(8)] + [v[i]] for i in range(8)]
    for i in range(8):
        p = next(k for k in range(i, 8) if M[k][i])
        M[i], M[p] = M[p], M[i]
        f = M[i][i]
        M[i] = [a / f for a in M[i]]
        for k in range(8):
            if k != i and M[k][i]:
                f = M[k][i]
                M[k] = [a - f * b for a, b in zip(M[k], M[i])]
    return [M[i][8] for i in range(8)]


print("lattice stable under R:", all(c.denominator == 1 for b in basis for c in coords(Rhom(b))))


# evaluate a 4-form on basis vectors of the quotient lattice: integrality of forms on the quotient
def evalform(u, idx):
    vs = [basis[i] for i in idx]
    t = Q(0)
    k = len(idx)
    for key, c in u.items():
        t += c * det([[vs[p][key[q]] for q in range(k)] for p in range(k)])
    return t


def components(u, k):
    return {idx: evalform(u, idx) for idx in itertools.combinations(range(8), k)}


w = add((9, w0))                     # q^* of the Weil part of q_*[S]
cw = components(w, 4)
print("w integral on the quotient:", all(c.denominator == 1 for c in cw.values()))
th2 = components(add((Q(1, 2), pw(H, 2))), 4)
print("theta^2/2 integral:", all(c.denominator == 1 for c in th2.values()))
W = [cw, components(add((9, w1)), 4)]
# integral over the quotient A: (1/9) of the integral over A_H
print("w^2 on A:", integral(wedge(w, w)) / 9, " w.Rw:", integral(wedge(w, add((9, w1)))) / 9)
# the saturated rank-two lattice containing w, Rw: find all p, q with (p w + q R w)/3 integral
found = [(p, q) for p in range(3) for q in range(3) if (p or q) and all(((p * W[0][i] + q * W[1][i]) / 3).denominator == 1 for i in cw)]
print("(p w + q Rw)/3 integral for", found)
two = [(p, q) for p in range(2) for q in range(2) if (p or q) and all(((p * W[0][i] + q * W[1][i]) / 2).denominator == 1 for i in cw)]
print("(p w + q Rw)/2 integral for", two)
# theta^2/2 and the Weil lattice: is the rank-three lattice of invariants larger than the direct sum? test (a theta^2/2 + p u + q v)/3
p, q = found[0]
u = {i: (p * W[0][i] + q * W[1][i]) / 3 for i in cw}
v = {i: W[0][i] for i in cw}
n9 = [(a, b, c) for a in range(3) for b in range(3) for c in range(3) if (a or b or c) and all(((a * th2[i] + b * u[i] + c * v[i]) / 3).denominator == 1 for i in cw)]
print("extra classes modulo 3 in the span of theta^2/2, u, w:", n9)
print("extra modulo 2:", [(a, b, c) for a in range(2) for b in range(2) for c in range(2) if (a or b or c) and all(((a * th2[i] + b * u[i] + c * v[i]) / 2).denominator == 1 for i in cw)])
