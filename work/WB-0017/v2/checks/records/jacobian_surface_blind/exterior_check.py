#!/usr/bin/env python3
"""Authored exact exterior-algebra audit; no external data or project imports."""
from fractions import Fraction
from math import factorial
import json


def clean(a):
    return {m: c for m, c in a.items() if c}


def add(*args):
    z = {}
    for a in args:
        for m, c in a.items():
            z[m] = z.get(m, Fraction(0)) + c
    return clean(z)


def scale(a, c):
    return clean({m: c * v for m, v in a.items()})


def wedge(a, b):
    z = {}
    for x, cx in a.items():
        for y, cy in b.items():
            if set(x).intersection(y):
                continue
            inv = sum(u > v for u in x for v in y)
            m = tuple(sorted(x + y))
            z[m] = z.get(m, Fraction(0)) + (-1) ** inv * cx * cy
    return clean(z)


def power(a, n):
    z = {(): Fraction(1)}
    for _ in range(n):
        z = wedge(z, a)
    return z


def atom(i):
    return {(i,): Fraction(1)}


def pair(i, j):
    return wedge(atom(i), atom(j))


def project(a, ranges, degrees):
    return {m: c for m, c in a.items()
            if all(sum(i in r for i in m) == d for r, d in zip(ranges, degrees))}


def integrate_block(a, block):
    block = tuple(block)
    out = {}
    for m, c in a.items():
        if not all(i in m for i in block):
            continue
        base = tuple(i for i in m if i not in block)
        ordered = base + block
        inv = sum(ordered[i] > ordered[j] for i in range(len(ordered))
                  for j in range(i + 1, len(ordered)))
        out[base] = out.get(base, Fraction(0)) + (-1) ** inv * c
    return clean(out)


a, b, y = range(4), range(4, 8), range(8, 12)
P = add(*(pair(i, i + 8) for i in a))
Pb = add(*(pair(i + 4, i + 8) for i in a))
Delta = {(): Fraction(1)}
for i in a:
    Delta = wedge(Delta, add(atom(i + 4), scale(atom(i), -1)))
kernel = add(*(scale(power(Pb, k), Fraction(1, factorial(k))) for k in range(5)))

def F(x):
    return integrate_block(wedge(x, kernel), b)

checks = {}
for k in range(5):
    d = project(Delta, [a, b], [k, 4 - k])
    checks['partial_F_delta_' + str(k)] = F(d) == scale(power(P, k), Fraction(1, factorial(k)))
Q = scale(power(P, 3), Fraction(1, 6))
la = add(pair(0, 1), scale(pair(2, 3), 2))
lb = add(pair(4, 5), scale(pair(6, 7), 2))
Flb = F(lb)
checks['F_ell_sign_type_1_2'] = Flb == add(scale(pair(8, 9), -2), scale(pair(10, 11), -1))
checks['P_ell_Fell_equals_2_Q'] = wedge(P, wedge(la, Flb)) == scale(Q, 2)
c1 = P
ch2 = {}
ch3 = {}
c2 = add(scale(power(c1, 2), Fraction(1, 2)), scale(ch2, -1))
c3 = add(scale(ch3, 2), scale(power(c1, 3), Fraction(-1, 3)), wedge(c1, c2))
checks['delta1_P_c2_equals_3_Q'] = wedge(P, c2) == scale(Q, 3)
checks['delta1_c3_equals_Q'] = c3 == Q
orientation = tuple(a) + tuple(y)
mixed_matrix = [[int(wedge(Q, pair(i, j + 8)).get(orientation, 0)) for j in a] for i in a]
checks['surface_mixed_Q_is_positive_identity'] = mixed_matrix == [[int(i == j) for j in a] for i in a]

# An explicit independent check of the P formula for all small admissible scalars.
number = 0
for t in range(-3, 4):
    for s in range(-3, 4):
        for r in range(-3, 4):
            n = s + 4 * r
            transformed_Z22 = add(scale(power(P, 2), Fraction(s, 2)), scale(wedge(la, Flb), r))
            C2 = add(scale(power(P, 2), Fraction(t * t, 2)), scale(transformed_Z22, -1))
            m = 3 * (t * t - s) - (n - s) // 2
            assert wedge(P, C2) == scale(Q, m)
            assert (m - (t - s)) % 2 == 0
            number += 1
checks['P_formula_small_admissible_scalars'] = number == 343

# Confirm the general-dimension normalization sign without geometric assumptions.
general_signs = {}
for g in range(1, 5):
    N = 2 * g
    pg = add(*(pair(i, N + i) for i in range(N)))
    qg = scale(power(pg, N - 1), Fraction(1, factorial(N - 1)))
    orient = tuple(range(2 * N))
    matrix = [[wedge(qg, pair(i, N + j)).get(orient, 0)
               for j in range(N)] for i in range(N)]
    ok = matrix == [[Fraction((-1) ** g * int(i == j)) for j in range(N)] for i in range(N)]
    general_signs[str(g)] = {'expected_scalar': (-1) ** g, 'passed': ok}
    assert ok

assert all(checks.values()), checks
print(json.dumps({'status': 'PASS', 'arithmetic': 'exact Fraction exterior algebra',
                  'checks': checks, 'mixed_Q_matrix': mixed_matrix,
                  'admissible_scalar_triples_checked': number,
                  'general_dimension_Q_sign_checks': general_signs}, indent=2))
