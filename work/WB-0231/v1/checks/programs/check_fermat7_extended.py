#!/usr/bin/env python3
"""Exact finite certificates for F11-F14: characters, Jacobi sums and the Tate dimensions.

This checks arithmetic only. It is not an independent proof of the
geometric join, numerical positivity, or cycle-class assertions.
"""
import json
from itertools import product, combinations_with_replacement
from math import factorial
from pathlib import Path
import check_fermat7_char2 as base


def ring_product(a, b):
    c = [0] * 7
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[(i + j) % 7] += x * y
    return c


def square8(x):
    return base.mul(x, x)


def trace8(x):
    return x ^ square8(x) ^ square8(square8(x))


def gauss(a):
    v = [0] * 7
    for x in base.powers:
        v[(a * base.logs[x]) % 7] += 1 if trace8(x) == 0 else -1
    return v


def gauss_eigenvalue(a):
    v = [1, 0, 0, 0, 0, 0, 0]
    for ai in a:
        v = ring_product(v, gauss(ai))
    v = base.reduce_cyclotomic(v)
    assert all(c % 8 == 0 for c in v)
    return [c // 8 for c in v]


alpha = base.alpha
beta = base.beta
q = [base.hodge(alpha, t)["hodge_type"][1] for t in range(1, 7)]
square_q = [[q[t - 1] + q[(r * t) % 7 - 1]
             for t in range(1, 7)] for r in range(1, 7)]
assert all(any(x != 4 for x in row) for row in square_q[:5])
assert square_q[5] == [4] * 6
assert gauss_eigenvalue(alpha) == base.jacobi(alpha)[0] == [64, 0, 0, 0, 0, 0]
assert gauss_eigenvalue(beta) == base.jacobi(beta)[0] == [16, -40, -40, 0, -40, 0]

characters = []
for a in product(range(1, 7), repeat=5):
    last = -sum(a) % 7
    if last:
        characters.append(a + (last,))
orbit_keys = {min(tuple(t * x % 7 for x in a) for t in range(1, 7))
              for a in characters}
assert len(characters) == 6666 and len(orbit_keys) == 1111
hodge_counts = [0] * 5
for a in characters:
    hodge_counts[sum(a) // 7 - 1] += 1
assert hodge_counts == [6, 1161, 4332, 1161, 6]

H = {1, 2, 4}
balanced = [a for a in combinations_with_replacement(range(1, 7), 6)
            if sum(a) % 7 == 0 and sum(x in H for x in a) == 3]


def paired(a):
    return all(a.count(x) == a.count(7 - x) for x in (1, 2, 3))


def multiplicity(a):
    denominator = 1
    for x in range(1, 7):
        denominator *= factorial(a.count(x))
    return factorial(6) // denominator


paired_patterns = [a for a in balanced if paired(a)]
exception_patterns = [a for a in balanced if not paired(a)]
scaled_alpha = {tuple(sorted(t * x % 7 for x in alpha)) for t in range(1, 7)}
assert len(balanced) == 16 and len(paired_patterns) == 10
assert set(exception_patterns) == scaled_alpha and len(exception_patterns) == 6
paired_count = sum(map(multiplicity, paired_patterns))
exception_count = sum(map(multiplicity, exception_patterns))
assert (paired_count, exception_count) == (1860, 360)
assert sum(sum(x in H for x in a) == 3 for a in characters) == 2220

graph_checks = []
for t in range(1, 7):
    u = [t * x % 7 for x in [1, 1, 5]]
    v = [t * x % 7 for x in [1, 3, 3]]
    fstar = [2 * x % 7 for x in [v[1], v[2], v[0]]]
    minus_u = [7 - x for x in u]
    assert fstar == minus_u
    graph_checks.append({"t": t, "u": u, "v": v,
                         "fstar": fstar, "minus_u": minus_u})


def polynomial_product(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] = (c[i + j] + x * y) % 13
    return c


factors = [[1, 6, 1], [1, 5, 1], [1, 3, 1]]
phi = [1]
for factor in factors:
    phi = polynomial_product(phi, factor)
squares = sorted({x * x % 13 for x in range(1, 13)})
assert phi == [1] * 7
assert all(d not in squares for d in [6, 8, 5])
cyclic_signs = [v for v in product([0, 1], repeat=3)
               if v[0] == v[1] == v[2]]
negative_indices = [2 * sum(v) for v in cyclic_signs]
assert negative_indices == [0, 6]
assert [n for n in negative_indices if n % 4 == 0] == [0]

report = {
    "scope": "Exact finite arithmetic only; the geometric proofs are those of F11-F14.",
    "additive_character": [1 if trace8(x) == 0 else -1 for x in base.powers],
    "alpha_hodge_q": q,
    "square_hodge_q": square_q,
    "alpha_jacobi": base.jacobi(alpha)[0],
    "beta_jacobi": base.jacobi(beta)[0],
    "independent_gauss_eigenvalues": [gauss_eigenvalue(alpha), gauss_eigenvalue(beta)],
    "primitive_character_count": len(characters),
    "rational_orbit_count": len(orbit_keys),
    "hodge_counts": hodge_counts,
    "balanced_sorted_count": len(balanced),
    "paired_patterns": paired_patterns,
    "exception_patterns": exception_patterns,
    "paired_ordered_count": paired_count,
    "exception_ordered_count": exception_count,
    "primitive_tate_dimension": paired_count + exception_count,
    "tate_dimension_with_ambient": 1 + paired_count + exception_count,
    "generic_hodge_dimension_with_ambient": 1 + paired_count,
    "graph_character_checks": graph_checks,
    "phi7_mod13_factors": factors,
    "phi7_mod13_product": phi,
    "nonzero_squares_mod13": squares,
    "discriminants": [6, 8, 5],
    "cyclic_negative_indices": negative_indices,
    "AM_allowed_negative_indices": [n for n in negative_indices if n % 4 == 0],
}
output = Path(__file__).with_name("fermat7_extended_certificate.json")
output.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"status": "PASS", "primitive_characters": 6666,
                  "primitive_tate_dimension": 2220,
                  "exceptional_dimension": 360, "certificate": output.name}))
