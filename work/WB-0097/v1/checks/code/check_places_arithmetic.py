#!/usr/bin/env python3
"""Reproduce the finite arithmetic identities printed in the places paper.

This independently authored small certificate uses exact integers, rationals,
polynomials and permutations. It proves none of the infinite Galois-image,
approximation, cohomology-transport or inverse-limit assertions.
"""
import argparse
import datetime
import hashlib
import itertools
import json
from pathlib import Path

import sympy as S


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path('places_exact_arithmetic.json'))
    args = parser.parse_args()
    checks = []

    def verify(name, value):
        if not bool(value):
            raise AssertionError(name)
        checks.append(name)

    x, z = S.symbols('x z')
    f = S.Poly(x**4-x-1, x)
    verify('quartic discriminant', f.discriminant() == -283)
    verify('quartic irreducible modulo two', S.Poly(f.as_expr(), x, modulus=2).is_irreducible)
    mod7 = S.factor_list(f.as_expr(), x, modulus=7)[1]
    verify('quartic mod-seven factor degrees one and three',
           sorted(S.degree(g, x) for g, m in mod7 for _ in range(m)) == [1, 3])
    verify('quartic two real roots', f.count_roots(-S.oo, S.oo) == 2)

    # Here labels 0,1 are real and 2,3 are conjugate, as in the paper.
    identity = tuple(range(4))
    permutations = set(itertools.permutations(range(4)))
    compose = lambda a, b: tuple(a[b[j]] for j in range(4))
    inverse = lambda a: tuple(a.index(j) for j in range(4))
    comm = lambda a, b: compose(compose(a, b), compose(inverse(a), inverse(b)))

    def generated(gens):
        answer = {identity}
        while True:
            enlarged = answer | {compose(a, g) for a in answer for g in gens}
            if enlarged == answer:
                return answer
            answer = enlarged

    even = {a for a in permutations
            if sum(a[i] > a[j] for i in range(4) for j in range(i+1, 4)) % 2 == 0}
    klein = {identity, (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)}
    conjugation = (0, 1, 3, 2)
    verify('commutators with actual complex conjugation generate A4',
           generated({comm(a, conjugation) for a in permutations}) == even)
    verify('derived A4 is V4', generated({comm(a, b) for a in even for b in even}) == klein)
    verify('specified double transposition exchanges the two real labels',
           (1, 0, 3, 2) in klein and (1, 0, 3, 2)[0:2] == (1, 0))

    cubic = S.Poly(x**3-4*x+1, x)
    verify('real cubic irreducible', cubic.is_irreducible)
    verify('real cubic discriminant', cubic.discriminant() == 229)
    verify('real cubic three real roots', cubic.count_roots(-S.oo, S.oo) == 3)
    companion = S.Matrix([[0, 0, -1], [1, 0, 4], [0, 1, 0]])
    weighted_trace = S.Matrix(3, 3, lambda i, j:
                              S.trace((companion-S.eye(3))*companion**(i+j)))
    verify('cubic weighted trace matrix', weighted_trace == S.Matrix(
        [[-3, 8, -11], [8, -11, 35], [-11, 35, -52]]))
    alternating = (S.zeros(3).row_join(2*weighted_trace)).col_join(
        (-2*weighted_trace).row_join(S.zeros(3)))
    verify('weighted trace determinant', weighted_trace.det() == 458)
    verify('polarization determinant', alternating.det() == 3664**2)

    elliptic = x*(x-1)*(x-3)
    points = [(a, b) for a in range(7) for b in range(7)
              if (b*b-a*(a-1)*(a-3)) % 7 == 0]
    verify('elliptic affine points over F7', points == [(0, 0), (1, 0), (3, 0)])
    trace = 8-(len(points)+1)
    verify('F7 trace and nonsquare mod-five characteristic discriminant',
           trace == 4 and (trace*trace-28) % 5 == 3
           and 3 not in {a*a % 5 for a in range(5)})
    delta, c4 = 16*3**2*(16-12), 16*(16-9)
    verify('multiplicative reduction finite invariants',
           delta == 576 and c4 == 112 and S.factorint(delta)[3] == 2 and c4 % 3 != 0)
    qx, qy = x-4+3/x, 1-3/x**2
    verify('degree-two quotient equation', S.cancel(elliptic*qy*qy-(qx**3+8*qx*qx+4*qx)) == 0)
    verify('quotient differential pullback', S.diff(qx, x) == qy)
    verify('quotient discriminant', 16*4**2*(64-16) == 12288)
    verify('elliptic j invariant', S.Rational(c4**3, delta) == S.Rational(21952, 9))
    qmatrix, rotation = S.diag(2, 1), S.Matrix([[0, -1], [1, 0]])
    verify('quotient lattice half-integral matrix',
           qmatrix*rotation*qmatrix.inv() == S.Matrix([[0, -2], [S.Rational(1, 2), 0]]))
    t = S.symbols('t')
    upper = lambda a: S.Matrix([[1, a], [0, 1]])
    c = S.diag(1, -1)
    verify('unipotent conjugation commutator', upper(t)*c*upper(-t)*c == upper(2*t))

    gaussian_units = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    verify('Gaussian ray residue', 4 % 3 == 1 and 4 % 5 == 4
           and all((a % 15, b % 15) != (4, 0) for a, b in gaussian_units))
    verify('real cyclotomic action not a sign', 4 not in (1, 14) and 4*4 % 15 == 1)
    real_polynomial = x**4-x**3-4*x*x+4*x+1
    resultant = S.resultant(S.cyclotomic_poly(15, z), z*z-x*z+1, z)
    verify('real cyclotomic quartic resultant', S.expand(resultant-real_polynomial**2) == 0)
    verify('real cyclotomic quartic irreducible', S.Poly(real_polynomial, x).is_irreducible)
    intervals = [(-2, S.Rational(-19, 10)), (S.Rational(-1, 4), S.Rational(-1, 5)),
                 (S.Rational(13, 10), S.Rational(7, 5)), (S.Rational(9, 5), S.Rational(19, 10))]
    verify('four exact real root isolating intervals',
           all(S.Poly(real_polynomial, x).count_roots(a, b) == 1 for a, b in intervals))
    verify('flipped-type polarization signs', all(b < S.Rational(3, 2) for a, b in intervals[:3])
           and intervals[3][0] > S.Rational(3, 2))

    residues = {n: sum(S.factorial(m) for m in range(1, n)) for n in range(2, 15)}
    verify('factorial residues compatible through level fourteen',
           all((residues[n+1]-residues[n]) % S.factorial(n) == 0 for n in range(2, 14)))
    verify('finite factorial bounds at levels four through fourteen',
           all(0 < residues[n] < S.factorial(n)/2 for n in range(4, 15)))

    result = {
        'status': 'PASS', 'assertions': len(checks), 'checks': checks,
        'date_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'Exact finite arithmetic identities and specified finite ranges only; no infinite Galois-image, strong-approximation, cohomology-transport or inverse-limit proof is computationally certified.',
        'permutation_convention': 'Zero-based labels0,1real;2,3nonreal. The attached original certificate uses the conjugate relabelling0,1nonreal;2,3real. Both give A4 thenV4.'
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
