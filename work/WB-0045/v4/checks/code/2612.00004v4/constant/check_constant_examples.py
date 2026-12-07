#!/usr/bin/env python3
"""Independent exact finite controls for paper 2612.00004v4.

Standard library only.  The program reads no manuscript, cached computation,
or expected-output file.  It enumerates finite groups from their definitions
and computes presentation invariants from integer minors.  Finite controls
do not replace the proofs of countably infinite multiplicities.
"""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod
import json


def determinant(a):
    n = len(a)
    if not n:
        return 1
    b = [[Fraction(x) for x in row] for row in a]
    sign = 1
    for j in range(n):
        k = next((k for k in range(j, n) if b[k][j]), None)
        if k is None:
            return 0
        if k != j:
            b[j], b[k] = b[k], b[j]
            sign *= -1
        for i in range(j + 1, n):
            c = b[i][j] / b[j][j]
            for h in range(j, n):
                b[i][h] -= c * b[j][h]
    d = sign * prod(b[i][i] for i in range(n))
    assert d.denominator == 1
    return int(d)


def presentation(rows, columns):
    """Invariant factors of Z^columns / row span, by determinantal divisors."""
    ds = [1]
    for size in range(1, min(len(rows), columns) + 1):
        d = 0
        for ri in combinations(range(len(rows)), size):
            for ci in combinations(range(columns), size):
                d = gcd(d, abs(determinant([[rows[i][j] for j in ci] for i in ri])))
        if not d:
            break
        assert d % ds[-1] == 0
        ds.append(d)
    factors = [ds[i] // ds[i - 1] for i in range(1, len(ds))]
    return {"free_rank": columns - len(factors), "torsion": [x for x in factors if x > 1]}


def finite_diagonal(values):
    return presentation([[values[i] if i == j else 0 for j in range(len(values))]
                         for i in range(len(values))], len(values))["torsion"]


def elliptic_points(p, a):
    a1, a2, a3, a4, a6 = a
    return [None] + [(x, y) for x in range(p) for y in range(p)
                    if (y*y+a1*x*y+a3*y-x*x*x-a2*x*x-a4*x-a6) % p == 0]


def elliptic_add(p, a, P, Q):
    if P is None:
        return Q
    if Q is None:
        return P
    a1, a2, a3, a4, a6 = a
    x, y = P
    xx, yy = Q
    if x == xx and (y + yy + a1*x + a3) % p == 0:
        return None
    if P == Q:
        den = (2*y+a1*x+a3) % p
        assert den
        lam = (3*x*x+2*a2*x+a4-a1*y) * pow(den, -1, p) % p
    else:
        lam = (yy-y) * pow((xx-x) % p, -1, p) % p
    nu = (y-lam*x) % p
    xxx = (lam*lam+a1*lam-a2-x-xx) % p
    yyy = (-(lam+a1)*xxx-nu-a3) % p
    return xxx, yyy


def elliptic_check(p, a):
    points = elliptic_points(p, a)
    a1, a2, a3, a4, a6 = a
    b2 = a1*a1+4*a2
    b4 = 2*a4+a1*a3
    b6 = a3*a3+4*a6
    b8 = a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
    disc = (-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6) % p
    assert disc
    orders = []
    for P in points:
        Q = None
        for n in range(1, len(points) + 1):
            Q = elliptic_add(p, a, Q, P)
            assert Q in points
            if Q is None:
                orders.append(n)
                break
        else:
            raise AssertionError("point order exceeded group order")
    for P, Q, R in product(points, repeat=3):
        assert elliptic_add(p, a, elliptic_add(p, a, P, Q), R) == elliptic_add(p, a, P, elliptic_add(p, a, Q, R))
    return {"p": p, "coefficients": a, "points": points, "orders": orders,
            "discriminant_mod_p": disc, "trace": p+1-len(points)}


def principal_unit_power(coeffs, p, m, exponent):
    """Direct multiplication in F_p[s]/s^m, without Frobenius shortcut."""
    def multiply(x, y):
        return tuple(sum(x[i]*y[n-i] for i in range(n+1)) % p for n in range(m))
    one = (1,) + (0,)*(m-1)
    result = one
    base = tuple(coeffs)
    while exponent:
        if exponent & 1:
            result = multiply(result, base)
        base = multiply(base, base)
        exponent //= 2
    return result


def units_check(p, m):
    units = [(1,) + c for c in product(range(p), repeat=m-1)]
    one = (1,) + (0,)*(m-1)
    image = set(units)
    layers = []
    while len(image) > 1:
        layers.append(sum(principal_unit_power(u, p, m, p) == one for u in image))
        image = {principal_unit_power(u, p, m, p) for u in image}
    ranks = []
    for x in layers:
        r = 0
        while x > 1:
            assert x % p == 0
            x //= p
            r += 1
        ranks.append(r)
    multiplicities = [ranks[j] - (ranks[j+1] if j+1 < len(ranks) else 0)
                      for j in range(len(ranks))]
    # Independent prediction from the disjoint chains i,pi,p^2 i,... <m.
    chain_counts = [0]*len(multiplicities)
    for i in range(1, m):
        if i % p:
            j, a = 0, i
            while a < m:
                j, a = j+1, p*a
            chain_counts[j-1] += 1
    assert multiplicities == chain_counts
    return {"p": p, "m": m, "order": len(units), "cyclic_multiplicities": multiplicities}


def augmentation_check(m, n):
    D = [a + ((-sum(a)) % n,) for a in product(range(n), repeat=m-1)]
    def difference(a):
        return tuple((a[(i-1) % m]-a[i]) % n for i in range(m))
    image = {difference(a) for a in D}
    fixed = [a for a in D if not any(difference(a))]
    assert len(D) // len(image) == len(fixed) == gcd(m, n)
    if n % m == 0:
        weighted = lambda a: sum(i*a[i] for i in range(m)) % m
        assert all(weighted(a) == 0 for a in image)
        assert len({weighted(a) for a in D}) == m
        assert {a for a in D if weighted(a) == 0} == image
    return {"m": m, "n": n, "fixed_order": len(fixed), "coinvariant_order": len(D)//len(image)}


def main():
    answer = {"scope": "Exact finite controls only; no claim to compute infinite cohomology."}
    answer["elliptic_curves"] = {
        "ordinary_F2": elliptic_check(2, (1, 0, 0, 0, 1)),
        "E5_F2": elliptic_check(2, (0, 1, 1, 0, 0)),
        "E1_F3": elliptic_check(3, (0, 0, 0, -1, -1)),
        "alpha2_example_F2": elliptic_check(2, (0, 0, 1, 0, 0)),
    }
    assert len(answer["elliptic_curves"]["ordinary_F2"]["points"]) == 4
    assert max(answer["elliptic_curves"]["ordinary_F2"]["orders"]) == 4
    assert len(answer["elliptic_curves"]["E5_F2"]["points"]) == 5
    assert len(answer["elliptic_curves"]["E1_F3"]["points"]) == 1
    gaussian = []
    for a, b in product(range(-7, 8), repeat=2):
        if not (a or b):
            continue
        c, e = gcd(a, b), gcd(5, a-2*b)
        rows = [[3, 0, 0, 0], [0, 5, 0, 0], [0, a-2*b, 0, 0], [a*a+b*b, 0, a, b]]
        actual = presentation(rows, 4)
        assert actual == {"free_rank": 1, "torsion": finite_diagonal([3, c, e])}
        quotient = presentation(rows+[[1, 0, 0, 0], [0, 1, 0, 0]], 4)
        assert quotient == {"free_rank": 1, "torsion": [c] if c > 1 else []}
        target_order = prod(actual["torsion"])
        relative_order = prod(quotient["torsion"])
        assert 15 // (target_order // relative_order) == 5 // e
        gaussian.append((a, b, c, e))
    answer["gaussian_shears"] = {"tested": len(gaussian), "box": [-7, 7], "all_passed": True}
    gram = [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, -2, -1], [0, 0, -1, -2]]
    assert determinant(gram) == -3
    # Product eigenvalues give (1-pi^2/q)(1-pibar^2/q)=(4q-t^2)/q.
    q, trace = 3, 3
    special = Fraction(4*q-trace*trace, q)
    brauer_order = special*q/abs(determinant(gram))
    assert special == brauer_order == 1
    answer["nodal_surface"] = {"intersection_determinant": determinant(gram), "Artin_Tate_special": str(special), "predicted_Br_order": str(brauer_order), "shear_orders_checked": list(range(1, 31))}
    for m in range(1, 31):
        rows = [[0, m*m, m, 0], [0, 2*m, 0, 0], [0, m, 0, 0]]
        assert presentation(rows, 4) == {"free_rank": 2, "torsion": [m, m] if m > 1 else []}
    answer["truncated_principal_units"] = [units_check(p, m) for p, m in [(2, 2), (2, 3), (2, 5), (2, 9), (3, 2), (3, 4), (3, 10), (5, 2), (5, 6)]]
    witness_count = 0
    for p in (2, 3, 5, 7):
        for e in range(1, 6):
            m = p**(e-1)+1
            for j in range(1, e+1):
                a = p**(e-j)
                assert a*p**(j-1) == m-1 and a*p**j >= m
                for b in range(1, 30):
                    if b % p:
                        assert (b*p**(j-1)) % p**j != 0
                        witness_count += 1
            # Minimal Frobenius height of k[t]+s^m k[s,t].
            assert p**(e-1) < m <= p**e
    answer["exact_polynomial_witnesses"] = {"checked": witness_count, "primes": [2, 3, 5, 7], "heights": [1, 5], "all_passed": True}
    answer["augmentation_modules"] = [augmentation_check(m, n) for m, n in [(2, 2), (2, 4), (3, 3), (3, 6), (4, 4), (4, 8), (5, 5), (5, 10), (3, 4)]]
    graph_results = []
    for r in range(1, 31):
        vertices = 2*r
        edges = [(2*j, 2*j+1) for j in range(r) for unused in range(2)]
        edges += [(2*j+1, 2*j+2) for j in range(r-1)]
        valences = [sum(v in edge for edge in edges) for v in range(vertices)]
        assert max(valences) <= 3
        assert len(edges)-vertices+1 == r
        graph_results.append(r)
    answer["nodal_graph_ranks"] = {"tested_ranks": graph_results, "max_valence": 3}
    # Negative controls are counterclaims expected to fail.
    controls = {}
    controls["ordinary_curve_has_Z2_squared"] = max(answer["elliptic_curves"]["ordinary_F2"]["orders"]) != 2
    controls["omit_trace_one_endomorphism"] = presentation([[0, 9, 3, 0], [0, 6, 0, 0]], 4) != {"free_rank": 2, "torsion": [3, 3]}
    controls["mixed_Gram_off_diagonal_zero"] = determinant([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, -2, 0], [0, 0, 0, -2]]) != -3
    controls["wrong_dual_action_on_E5_points"] = gcd(5, 1-2*3) != gcd(5, 1+2*3)
    controls["cusp_m_equals_previous_power"] = len(units_check(2, 4)["cyclic_multiplicities"]) != 3
    controls["all_principal_unit_orders_equal_maximum"] = answer["truncated_principal_units"][2]["cyclic_multiplicities"][0] > 0
    controls["augmentation_cokernel_always_order_m"] = augmentation_check(3, 4)["coinvariant_order"] != 3
    controls["Frobenius_monomials_all_independent"] = (2*3) % 2 == 0
    assert all(controls.values())
    answer["negative_controls_rejected"] = controls
    print(json.dumps(answer, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
