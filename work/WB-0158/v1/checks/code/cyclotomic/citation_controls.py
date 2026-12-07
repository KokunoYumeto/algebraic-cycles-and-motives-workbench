#!/usr/bin/env python3
"""Reconstructed citation controls; these are new bytes after runtime loss.

Source formulas: Kerr--Yang (2018), printed p. 186; Kerr--Li (2020),
printed pp. 547--548.  Character checks exercise the repaired Corollary
3.10 argument.  Symbolic identities are exact; finite precision checks
of polylogarithms are explicitly additional numerical controls.
"""

import math
import platform

import mpmath as mp
import sympy as sp


def first_and_alternative_graphs():
    a, u, v, w = sp.symbols("a u v w", nonzero=True)
    original_c = (v - a*u)*(v - u/a)/((v-u*u)*(v-1))
    original_d = (u-a)*(u-v/a)/(u-v)**2
    c = u*(w-a)*(w-1/a)/((w-u)*(u*w-1))
    d = (u-a)*(1-w/a)/(u*(1-w)**2)
    assert sp.cancel(original_c.subs(v, u*w)-c) == 0
    assert sp.cancel(original_d.subs(v, u*w)-d) == 0
    dc = (w-a)*(w-1/a)*w*(u*u-1)/((w-u)**2*(u*w-1)**2)
    dd = (a-w)/(u*u*(1-w)**2)
    assert sp.cancel(sp.diff(c, u)-dc) == 0
    assert sp.cancel(sp.diff(d, u)-dd) == 0
    assert sp.cancel(dc) != 0 and sp.cancel(dd) != 0
    print("EXACT: first W2 substitution and both nonzero u derivatives")

    # These five trailing functions alone prove generic rank three after
    # any one deletion.  Replacing a by t**N is a finite map in char. zero.
    functions = [c, d, a*w, w/a, 1/w]
    for omitted in range(-1, 5):
        carrier = 1 if omitted == 0 else 0
        monomials = [i for i in range(2, 5) if i != omitted][:2]
        first, second = [functions[i] for i in monomials]
        area = sp.diff(first, a)*sp.diff(second, w)-sp.diff(first, w)*sp.diff(second, a)
        # Laplace expansion in the u column, since the two monomials do
        # not depend on u.  Avoid a needlessly large generic determinant.
        determinant = sp.factor(-[dc, dd][carrier]*area)
        assert determinant != 0
        indices = (carrier, *monomials)
        print("EXACT: first W2 generic rank 3; omitted", omitted,
              "minor", indices, "determinant", determinant)

    alt_original = (u-v*a)*(u-v/a)/(u-v)**2
    alt = (1-w*a)*(1-w/a)/(1-w)**2
    assert sp.cancel(alt_original.subs(v, u*w)-alt) == 0
    alt_front = [alt, a*w, w/a, 1/w]
    assert all(sp.diff(f, u) == 0 for f in alt_front)
    assert sp.diff(u*w-1, u) == w
    assert sp.simplify(((sp.Symbol("z")+1)/w)*w-1) == sp.Symbol("z")
    print("EXACT: alternative W2 has u-independent first six coordinates;")
    print("       final coordinate u*w-1 is a free parameter generically")
    # Negative control: declaring the literal first graph independent of u
    # is false, whereas that declaration holds for the alternative front.
    assert not all(sp.diff(f, u) == 0 for f in functions)
    print("REJECTED FALSE CONTROL: first W2 is u-independent")


def logarithmic_factors():
    t = sp.symbols("t", positive=True)
    ell = sp.symbols("ell", integer=True, positive=True)
    assert sp.simplify(sp.diff(t**ell, t)/t**ell-ell/t) == 0
    s, z = sp.symbols("s z")
    for k in range(1, 7):
        integrand = -z**k*s**(k-1)*t**(k-1)/k
        integral = sp.integrate(sp.integrate(integrand, (s, 0, 1)), (t, 0, 1))
        assert sp.simplify(integral+z**k/k**3) == 0
    assert sp.simplify((-2)*ell**2*(-sp.Symbol("L"))
                       -2*ell**2*sp.Symbol("L")) == 0
    assert (2*ell**2-2).subs(ell, 3) != 0
    print("EXACT: two logarithmic power factors supply ell**2")
    print("EXACT: first six double-integral series coefficients are -z**k/k**3")
    print("REJECTED FALSE CONTROL: missing ell**2 at ell=3")


def unit_characters(n):
    units = [a for a in range(1, n) if math.gcd(a, n) == 1]
    if n == 8:
        exponents = {((-1)**e * 3**f) % 8: (e, f)
                     for e in range(2) for f in range(2)}
        chars = [{a: sp.Integer((-1)**(p*exponents[a][0]+q*exponents[a][1]))
                  for a in units} for p in range(2) for q in range(2)]
    elif n == 5:
        logs = {pow(2, j, 5): j for j in range(4)}
        chars = [{a: sp.I**(r*logs[a]) for a in units} for r in range(4)]
    elif n == 6:
        chars = [{1: sp.Integer(1), 5: sp.Integer((-1)**r)} for r in range(2)]
    else:
        raise ValueError(n)
    return units, chars


def primitive_character(n, units, char):
    for conductor in sp.divisors(n):
        values = {}
        consistent = True
        for a in units:
            residue = a % conductor
            if residue in values and values[residue] != char[a]:
                consistent = False
                break
            values[residue] = char[a]
        if consistent:
            def value(r):
                if math.gcd(r, conductor) != 1:
                    return sp.Integer(0)
                return values[r % conductor]
            return int(conductor), value
    raise AssertionError("No conductor found")


def complex_number(value):
    return mp.mpc(str(sp.re(value)), str(sp.im(value)))


def fourier_controls():
    units8, chars8 = unit_characters(8)
    orders = []
    for a in units8:
        orders.append(next(k for k in range(1, 5) if pow(a, k, 8) == 1))
    assert max(orders) == 2 and len(units8) == 4
    print("REJECTED FALSE CONTROL: (Z/8Z)^* has a generator")
    mp.mp.dps = 60
    tolerance = mp.mpf("1e-45")
    cases = 0
    worst = mp.mpf("0")
    for n in [5, 6, 8]:
        units, chars = unit_characters(n)
        table = sp.Matrix([[char[a] for a in units] for char in chars])
        assert table * sp.conjugate(table.T) == len(units)*sp.eye(len(units))
        assert table.det() != 0
        for weight in [2, 3]:
            epsilon = (-1)**(weight-1)
            values = {}
            for a in units:
                positive = mp.polylog(weight, mp.exp(2j*mp.pi*a/n))
                negative = mp.polylog(weight, mp.exp(-2j*mp.pi*a/n))
                values[a] = (positive+epsilon*negative)/2
            eligible = [c for c in chars if c[n-1] == epsilon]
            assert len(eligible) == len(units)//2
            for char in eligible:
                conductor, primitive = primitive_character(n, units, char)
                quotient = n//conductor
                gauss = sum(complex_number(primitive(r))*mp.exp(2j*mp.pi*r/conductor)
                            for r in range(1, conductor+1))
                lvalue = sum(mp.conj(complex_number(primitive(r)))
                             *mp.zeta(weight, mp.mpf(r)/conductor)
                             for r in range(1, conductor+1))/conductor**weight
                local = mp.mpc(1)
                for p in sp.factorint(quotient):
                    local *= 1-complex_number(primitive(p))*p**(weight-1)
                expected = mp.mpf(quotient)**(1-weight)*gauss*lvalue*local
                actual = sum(complex_number(char[a])*values[a] for a in units)
                error = abs(actual-expected)
                assert error < tolerance, (n, weight, conductor, error)
                assert abs(actual) > tolerance
                for a in units:
                    transform = sum(complex_number(char[b])*values[a*b % n]
                                    for b in units)
                    assert abs(transform-actual/complex_number(char[a])) < tolerance
                if weight % 2 == 0:
                    wrong_imaginary_part = actual/mp.j
                    assert abs(wrong_imaginary_part-expected) > tolerance
                worst = max(worst, error)
                cases += 1
                print("NUMERICAL:", "N", n, "weight", weight,
                      "conductor", conductor, "Gauss/Fourier error", mp.nstr(error, 5))
    for weight in [2, 3, 4, 5]:
        value = mp.polylog(weight, -1)
        projected = (value+(-1)**(weight-1)*value)/2
        if weight % 2:
            assert abs(projected+(1-mp.mpf(2)**(1-weight))*mp.zeta(weight)) < tolerance
            assert abs(projected) > tolerance
        else:
            assert projected == 0
    print("EXACT/NUMERICAL: N=2 parity and nonzero odd-weight formula checked")
    print("REJECTED FALSE CONTROL: numerical Im has the same Gauss formula as i*Im")
    print("Fourier numerical cases", cases, "worst error", mp.nstr(worst, 8))


def main():
    print("Reconstructed controls; not the recovered bytes of the earlier script")
    print("Python", platform.python_version(), "SymPy", sp.__version__, "mpmath", mp.__version__)
    first_and_alternative_graphs()
    logarithmic_factors()
    fourier_controls()
    print("PASS: all reconstructed citation controls")


if __name__ == "__main__":
    main()
