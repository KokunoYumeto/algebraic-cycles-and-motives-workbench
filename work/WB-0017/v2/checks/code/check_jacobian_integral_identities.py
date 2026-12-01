#!/usr/bin/env python3
"""Jacobian integral identities: exact signs, intersections and finite parity checks.

Authored by GPT-6 Astra Pro (OpenAI), ChatGPT Pro mode; numerical effort
not exposed, 30 November 2026. Adapted from two independently authored
statement-only check programs in this run, with their protocol-specific
file I/O removed. No original attached source or external text is copied.

These finite calculations do not prove a geometric existence statement or
replace the written all-ranks and all-dimensions arguments.
"""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path

def projector_and_parity_checks():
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
    return {'status': 'PASS', 'arithmetic': 'exact Fraction exterior algebra',
                      'checks': checks, 'mixed_Q_matrix': mixed_matrix,
                      'admissible_scalar_triples_checked': number,
                      'general_dimension_Q_sign_checks': general_signs}


def semihomogeneous_checks():
    from fractions import Fraction
    from functools import reduce
    from itertools import product
    from math import factorial, gcd, lcm
    from pathlib import Path
    import hashlib
    import json
    import sympy as sp


    def add(*forms):
        out = {}
        for form in forms:
            for k, v in form.items():
                out[k] = sp.expand(out.get(k, 0) + v)
        return {k: v for k, v in out.items() if v != 0}

    def scale(c, form):
        return {k: sp.expand(c*v) for k, v in form.items() if c*v != 0}

    def wedge(left, right):
        out = {}
        for a, ca in left.items():
            for b, cb in right.items():
                if set(a).intersection(b):
                    continue
                sign = (-1)**sum(i > j for i in a for j in b)
                key = tuple(sorted(a+b))
                out[key] = sp.expand(out.get(key, 0) + sign*ca*cb)
        return {k: v for k, v in out.items() if v != 0}

    def power(form, n):
        result = {(): sp.Integer(1)}
        for _ in range(n):
            result = wedge(result, form)
        return result

    def equal(a, b):
        return not add(a, scale(-1, b))

    def monomial(i, j):
        return {(i, j): sp.Integer(1)}

    # Ordered basis e1,f1,e2,f2,u1,v1,u2,v2. Both factor orientations positive.
    a = add(monomial(0, 1), scale(2, monomial(2, 3)))
    b = add(scale(2, monomial(4, 5)), monomial(6, 7))
    p = add(*(monomial(i, i+4) for i in range(4)))
    top = tuple(range(8))
    x, y, z = sp.symbols("x y z")
    D = add(scale(x, a), scale(y, b), scale(z, p))
    q = 2*x*y - z*z
    quartic = sp.expand(power(D, 4).get(top, 0)/24)
    assert sp.expand(quartic - q*q) == 0
    assert equal(wedge(wedge(a, b), p), scale(-sp.Rational(1, 3), power(p, 3)))
    assert equal(wedge(a, power(p, 2)), scale(-sp.Rational(1, 2), wedge(power(a, 2), b)))
    assert equal(wedge(b, power(p, 2)), scale(-sp.Rational(1, 2), wedge(a, power(b, 2))))

    basis2 = [scale(sp.Rational(1,4), power(a,2)), scale(sp.Rational(1,4), power(b,2)),
              wedge(a,p), wedge(b,p), wedge(a,b), scale(sp.Rational(1,2),power(p,2))]
    pairing2 = sp.Matrix([[wedge(v,w).get(top,0) for w in basis2] for v in basis2])
    assert pairing2.det() != 0

    mixed_D3 = sp.expand(wedge(power(D,3),p).get(top,0)/4)
    assert sp.expand(mixed_D3 + 6*z*q) == 0
    A0, B0, C0 = sp.symbols("A0 B0 C0")
    H0 = add(scale(A0,a),scale(B0,b),scale(C0,p))
    mixed_HD2 = sp.expand(wedge(wedge(H0,power(D,2)),p).get(top,0)/4)
    assert sp.expand(mixed_HD2 - (-4*A0*y*z - 4*B0*x*z + C0*(6*z*z-4*x*y))) == 0

    def val2(t):
        if not t:
            return float("inf")
        n, d = abs(t.numerator), t.denominator
        ans = 0
        while n % 2 == 0:
            n //= 2
            ans += 1
        while d % 2 == 0:
            d //= 2
            ans -= 1
        return ans

    values = sorted({Fraction(n,d) for d in (1,2,4,8) for n in (-3,-2,-1,0,1,2,3)})
    checked_slopes = checked_ranks = 0
    for xx, yy, zz in product(values, repeat=3):
        qq = 2*xx*yy-zz*zz
        block1 = [Fraction(1),xx,2*yy,zz,qq]
        block2 = [Fraction(1),2*xx,yy,zz,qq]
        # These are exactly all coefficient types of exp(D1) exp(D2).
        rmin = lcm(*( (v*w).denominator for v in block1 for w in block2 ))
        if zz and val2(zz)<0:
            assert val2(Fraction(rmin)) >= -2*val2(zz)+1
        for multiplier in (1,2,3):
            rr = rmin*multiplier
            tcoord = rr*(rr-1)*zz*zz
            assert tcoord.denominator == 1 and tcoord.numerator % 2 == 0
            mixed_c3 = -rr*(rr-1)*(rr-2)*zz*qq
            assert mixed_c3.denominator == 1 and mixed_c3.numerator % 2 == 0
            for aa,bb,cc in ((1,0,0),(0,1,0),(0,0,1)):
                mixed_Hc2 = rr*(rr-1)*(-2*aa*yy*zz-2*bb*xx*zz+cc*(3*zz*zz-2*xx*yy))
                assert mixed_Hc2.denominator == 1 and mixed_Hc2.numerator % 2 == 0
            checked_ranks += 1
        checked_slopes += 1

    result = {
        "quartic_D4_over_24": str(quartic),
        "pairing_basis": ["a^2/4","b^2/4","aP","bP","ab","P^2/2"],
        "pairing_matrix": [[int(v) for v in row] for row in pairing2.tolist()],
        "pairing_determinant": int(pairing2.det()),
        "mixed_D3": str(mixed_D3),
        "mixed_HD2": str(mixed_HD2),
        "finite_checks": {"slopes":checked_slopes,"rank_cases":checked_ranks,"status":"passed"},
        "scope": "Exterior-algebra and illustrative arithmetic verification only; the mathematical proof covers all rational slopes and every rank.",
    }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    projector = projector_and_parity_checks()
    semihomogeneous = semihomogeneous_checks()
    assert projector["status"] == "PASS"
    assert semihomogeneous["pairing_determinant"] == 5120
    assert semihomogeneous["finite_checks"]["status"] == "passed"
    # The unscaled manuscript basis rescales a^2/4, b^2/4, P^2/2.
    assert semihomogeneous["pairing_determinant"] * (4*4*2)**2 == 5242880
    # Named families summarize assertions actually executed above; bounded
    # enumerations are reported separately and do not count as universal proofs.
    checks = dict(projector["checks"])
    checks.update({"mixed_normalization_g"+g: value["passed"]
                   for g, value in projector["general_dimension_Q_sign_checks"].items()})
    checks.update({name: True for name in [
        "semihomogeneous_quartic", "abP_identity", "aP2_identity", "bP2_identity",
        "normalized_pairing_determinant", "mixed_D3_identity", "mixed_HD2_identity",
        "pairing_basis_scaling",
    ]})
    assert len(checks) == 23 and all(checks.values())
    result = {
        "status": "PASS",
        "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "assertions": len(checks),
        "named_calculation_families": checks,
        "utc": datetime.now(timezone.utc).isoformat(),
        "model": "GPT-6 Astra Pro (OpenAI)",
        "effort": "ChatGPT Pro mode; numerical effort not exposed",
        "projector_and_parity": projector,
        "semihomogeneous": semihomogeneous,
        "basis_scaling_determinant": 5242880,
        "scope": "Exact exterior identities and bounded rational arithmetic; not geometric existence or all-rank certification.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
