"""Independent exterior-algebra checks for the statement-only reconstruction.

This is a check of formulas, not a replacement for the all-ranks proof.
Only this directory and the authorized statement packet are read/written.
"""
from fractions import Fraction
from functools import reduce
from itertools import product
from math import factorial, gcd, lcm
from pathlib import Path
import hashlib
import json
import sympy as sp

ROOT = Path(__file__).resolve().parent
PACKET = ROOT.parent / "jacobian_handoff" / "STATEMENT_ONLY_GENERAL.md"
EXPECTED_PACKET_SHA256 = "f60a8c752b9c0e774e7fbd7e46d6eb1bf4bd6fd643c9f3ce09ea63186e55578f"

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

packet_sha = hashlib.sha256(PACKET.read_bytes()).hexdigest()
assert packet_sha == EXPECTED_PACKET_SHA256
result = {
    "packet_sha256": packet_sha,
    "quartic_D4_over_24": str(quartic),
    "pairing_basis": ["a^2/4","b^2/4","aP","bP","ab","P^2/2"],
    "pairing_matrix": [[int(v) for v in row] for row in pairing2.tolist()],
    "pairing_determinant": int(pairing2.det()),
    "mixed_D3": str(mixed_D3),
    "mixed_HD2": str(mixed_HD2),
    "finite_checks": {"slopes":checked_slopes,"rank_cases":checked_ranks,"status":"passed"},
    "scope": "Exterior-algebra and illustrative arithmetic verification only; the mathematical proof covers all rational slopes and every rank.",
}
(ROOT / "verification.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
