"""Exact finite algebra checks for A38; no geometric conclusion is asserted."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import json

# Exterior characters in Z[z]/(z^3-1), with twelve independent H^1 vectors.
degrees = [{0: 1}] + [{} for _ in range(12)]
for weight in [1] * 6 + [2] * 6:
    for degree in range(12, 0, -1):
        out = defaultdict(int, degrees[degree])
        for exponent, coefficient in degrees[degree - 1].items():
            out[(exponent + weight) % 3] += coefficient
        degrees[degree] = dict(out)
rows = [[degrees[j].get(k, 0) for k in range(3)] for j in range(5)]
traces = [row[0] - row[1] for row in rows]
assert all(row[1] == row[2] for row in rows)
assert traces == [1, -6, 21, -50, 90]
trace_variable = 729 - traces[4] - 2 * sum((-1) ** j * traces[j] for j in range(4))
assert trace_variable == 483
constant_v0 = Fraction(-165 + 2 * trace_variable, 3)
constant_vchi = Fraction(-165 - trace_variable, 3)
assert (constant_v0, constant_vchi) == (267, -216)
assert (int(constant_v0 - 1) % 2, int(constant_vchi - 1) % 2) == (0, 1)

# h^2 alpha, in the squarefree ring; the a factors cancel exactly.
q0 = frozenset([1, 4])
r0 = frozenset(range(1, 7)) - q0
alpha = {}
for pair in combinations(range(1, 7), 2):
    support = frozenset(pair)
    alpha[support] = Fraction(3 if support == q0 else (-1 if len(support & q0) == 1 else 1), 12)
product = defaultdict(Fraction)
for pair in combinations(range(1, 7), 2):
    support = frozenset(pair)
    for other, coefficient in alpha.items():
        if not support & other:
            product[support | other] += 2 * coefficient
assert all(coefficient == (1 if support == r0 else 0) for support, coefficient in product.items())
assert alpha[q0] == Fraction(1, 4)

print(json.dumps({
    "scope": "Finite exact exterior-character and intersection-algebra checks only.",
    "exterior_multiplicities_degrees_0_to_4": rows,
    "g_traces_degrees_0_to_4": traces,
    "variable_g_trace": trace_variable,
    "rank_constant_terms_V0_Vchi": [str(constant_v0), str(constant_vchi)],
    "residual_rank_parities_W0_Wchi": [0, 1],
    "lefschetz_inverse_identity": True,
    "ambient_gram_correction_times_a_squared": str(alpha[q0]),
    "all_checks": "PASS"
}, indent=2))
