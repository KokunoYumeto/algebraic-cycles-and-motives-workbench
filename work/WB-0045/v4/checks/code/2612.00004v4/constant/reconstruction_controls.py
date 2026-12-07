"""Finite controls for the separately frozen statement-only reconstructions."""
import hashlib
import itertools
import json
import math


def rank_mod(matrix, p):
    a = [[x % p for x in row] for row in matrix]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][c], -1, p)
        a[r] = [(x * inv) % p for x in a[r]]
        for i in range(r + 1, len(a)):
            if a[i][c]:
                z = a[i][c]
                a[i] = [(x - z * y) % p for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def wedge_matrix(g, diagonal_only=False):
    basis = [(i, j) for i in range(g) for j in range(i, g)
             if not diagonal_only or i == j]
    indices = {pair: n for n, pair in enumerate(basis)}
    w = len(basis)
    wedge = list(itertools.combinations(range(w), 2))
    rows = {(i, pair): [0] * (g * w) for i in range(g) for pair in wedge}
    for i in range(g):
        for j in range(g):
            key = tuple(sorted((i, j)))
            if key not in indices:
                continue
            b = indices[key]
            for a in range(w):
                if a == b:
                    continue
                pair = tuple(sorted((a, b)))
                rows[(i, pair)][j * w + a] += 1 if a < b else -1
    return list(rows.values()), g * w


linear = []
for g in range(1, 7):
    matrix, columns = wedge_matrix(g)
    for p in (2, 3, 5, 7):
        rank = rank_mod(matrix, p)
        kernel = columns - rank
        assert kernel == (1 if g == 1 else 0)
        linear.append(dict(g=g, p=p, columns=columns, rank=rank,
                           kernel_dimension=kernel))

matrix, columns = wedge_matrix(2, diagonal_only=True)
assert columns - rank_mod(matrix, 2) == 2

local_probabilities = []
for q in (2, 3, 5):
    for k in (2, 3):
        for z in (1, 2):
            cardinality = len(list(itertools.product(range(q), repeat=k * z)))
            assert cardinality == q ** (k * z)
            printed_ratio = cardinality // (q ** z)
            assert printed_ratio > 1
            local_probabilities.append(dict(q=q, rank=k, length=z,
                                            fibre_cardinality=cardinality,
                                            corrected_full_fibre_probability=1,
                                            false_printed_factor=printed_ratio))

incidence = []
for e in range(2, 7):
    degree = 2 * e - 2
    self_coefficient = math.factorial(degree) // (2 ** (e - 1))
    cross_coefficient = math.factorial(degree) // (2 ** (e - 2))
    assert cross_coefficient == 2 * self_coefficient
    incidence.append(dict(factors=e, self_coefficient=self_coefficient,
                          cross_coefficient=cross_coefficient,
                          primitive_cross_term=0))

# These are abstract diagrams, not assertions that every diagram is geometric.
period_diagrams = []
for n in range(1, 21):
    g = range(n * n)
    obstruction = {(a * n) % (n * n) for a in range(n)}
    assert len(obstruction) == n
    canonical_kernel = {x for x in g if x % n == 0}
    assert canonical_kernel == obstruction
    # Q=B=Z/n; Phi=0 has edge n*[x]=0, kernel exponent n^2.
    period_diagrams.append(dict(period=n, exact_canonical_kernel_order=n,
                                allowed_phi_kernel_exponent=n * n))

result = dict(symmetric_wedge_systems=linear,
              dependent_matrix_negative_control_kernel_dimension=2,
              source_probability_controls=local_probabilities,
              product_incidence_coefficients=incidence,
              abstract_period_diagrams=period_diagrams,
              limits='Finite linear algebra and counting only; geometric and infinite-group claims are proved or marked incomplete in the frozen record.')
print(json.dumps(result, sort_keys=True, indent=2))
