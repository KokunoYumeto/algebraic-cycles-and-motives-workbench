"""Integer exterior-product checks for the mixed-scalar and divided-power calculations."""
from fractions import Fraction
from itertools import combinations, product
from math import factorial, gcd
from collections import defaultdict


def multiply(left, right):
    out = defaultdict(Fraction)
    for a, ca in left.items():
        for b, cb in right.items():
            if a & b:
                continue
            inversions = sum((b & ((1 << j) - 1)).bit_count() for j in range(a.bit_length()) if a & (1 << j))
            out[a | b] += ca * cb * (-1) ** inversions
    return {a: c for a, c in out.items() if c}


def linear(terms):
    out = defaultdict(Fraction)
    for scalar, form in terms:
        for index, coefficient in form.items():
            out[index] += scalar * coefficient
    return dict(out)


def pair(i, j):
    return 2 ** i + 2 ** j


def prod(*forms):
    value = {0: Fraction(1)}
    for form in forms:
        value = multiply(value, form)
    return value


def mixed(w):
    return prod(w, P).get(255, 0) / 4


P = {pair(i, i + 4): 1 for i in range(4)}
for d in range(1, 25):
    U = {pair(0, 1): 1, pair(2, 3): d}
    V = {pair(4, 5): d, pair(6, 7): 1}
    assert mixed(prod(P, P, P)) == 6 and mixed(prod(U, V, P)) == -d
    for x, y, z in [(2, -3, 1), (Fraction(2, 5), Fraction(3, 2), Fraction(-2, 3))]:
        S = linear([(x, U), (y, V), (z, P)])
        q = d*x*y-z*z
        assert prod(S, S, S, S).get(255, 0) == 24*q*q
        assert mixed(prod(S, S, S)) == -6*z*q
        for a, b, c in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (-2, 1, 3)]:
            H = linear([(a, U), (b, V), (c, P)])
            assert mixed(prod(S, S, H)) == 2*(-d*a*y*z-d*b*x*z+c*(3*z*z-d*x*y))

tests = 0
# Only test formal slopes whose full exterior Chern character is integral.
for d, r, nx, ny, nz in product(range(1, 9), range(1, 16), range(-2, 3), range(-2, 3), range(-3, 4)):
    x, y, z = [Fraction(t, r) for t in (nx, ny, nz)]
    q = d*x*y-z*z
    coeff = [r*a*b for a in [1, x, d*y, z, q] for b in [1, d*x, y, z, q]]
    if any(Fraction(u).denominator != 1 for u in coeff):
        continue
    values = [-(r-1)*(r-2)*r*z*q, -(r-1)*d*r*y*z, -(r-1)*d*r*x*z, (r-1)*(3*r*z*z-d*r*x*y)]
    for m in values:
        assert (m/gcd(6, d)).denominator == 1
    if d % 2 == 0:
        assert (r*(r-1)*z*z/2).denominator == 1
    tests += 1
print("24 polarization types: exterior Euler quartic, triply mixed scalar, and derivative formulas passed")
print(tests, "integral-character sample slopes: divisibility by gcd(6,d) and type-even degree-two parity passed")

# Compute divided powers in the integral exterior Hopf homology ring by multiplication.
for D in range(2, 13, 2):
    plane = {pair(2*i, 2*i+1): 1 for i in range(D)}
    w = {0: Fraction(1)}
    for j in range(1, D+1):
        w = multiply(w, plane)
        expected = {sum(pair(2*i, 2*i+1) for i in idx): factorial(j) for idx in combinations(range(D), j)}
        assert w == expected
print("Divided complementary exterior formula passed in all degrees through ambient dimension 12")


def rank_mod_two(form):
    rows = [0] * 8
    for mask, value in form.items():
        if int(value) % 2:
            i, j = [k for k in range(8) if mask & (1 << k)]
            rows[i] ^= 1 << j
            rows[j] ^= 1 << i
    rank = 0
    for j in range(8):
        pivot = next((k for k in range(rank, 8) if rows[k] & (1 << j)), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for k in range(rank + 1, 8):
            if rows[k] & (1 << j):
                rows[k] ^= rows[rank]
        rank += 1
    return rank


for d in range(1, 50, 2):
    U = {pair(0, 1): 1, pair(2, 3): d}
    V = {pair(4, 5): d, pair(6, 7): 1}
    assert [rank_mod_two(h) for h in (U, V, linear([(1, U), (1, V), (1, P)]))] == [4, 4, 4]
print("Odd-type degree-two construction: all three skew forms have rank four for 25 tested types")
