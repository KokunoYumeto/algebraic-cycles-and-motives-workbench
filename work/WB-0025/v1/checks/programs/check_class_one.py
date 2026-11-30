#!/usr/bin/env python3
"""Exact arithmetic in Z[theta]; no PARI, database, or unproved class-group test.

The manuscript supplies the CM, Minkowski and Honda--Tate arguments.
This program verifies their finite polynomial/norm input using Python integers
and rational Gaussian elimination only.
"""
from fractions import Fraction
from math import factorial

# Coefficients are in ascending order.
F = [2, -8, 14, -13, 9, -3, 1]
n = 6

def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a

def add(a, b):
    return trim([(a[i] if i < len(a) else 0) +
                 (b[i] if i < len(b) else 0)
                 for i in range(max(len(a), len(b)))])

def scale(a, c):
    return trim([c*x for x in a])

def reduce(a):
    a = trim(a)
    while len(a) > n:
        q = a[-1]
        shift = len(a) - len(F)
        for j, c in enumerate(F):
            a[shift+j] -= q*c
        a = trim(a)
    return a

def mul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            r[i+j] += ai*bj
    return reduce(r)

def power(a, e):
    r = [1]
    while e:
        if e & 1:
            r = mul(r, a)
        a = mul(a, a)
        e //= 2
    return r

def evaluate(coefficients, a):
    r = [0]
    for c in reversed(coefficients):
        r = add(mul(r, a), [c])
    return reduce(r)

def conjugate(a):
    return evaluate(a, [1, -1])

def determinant(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    det = Fraction(1)
    for j in range(n):
        k = next((k for k in range(j, n) if a[k][j]), None)
        if k is None:
            return 0
        if k != j:
            a[j], a[k] = a[k], a[j]
            det = -det
        pivot = a[j][j]
        det *= pivot
        for k in range(j+1, n):
            q = a[k][j]/pivot
            for m in range(j, n):
                a[k][m] -= q*a[j][m]
    assert det.denominator == 1
    return det.numerator

def norm(a):
    columns = [mul(a, [0]*j+[1]) for j in range(n)]
    matrix = [[col[i] if i < len(col) else 0 for col in columns]
              for i in range(n)]
    return determinant(matrix)

def value_mod(coefficients, a, p):
    r = 0
    for c in reversed(coefficients):
        r = (r*a+c) % p
    return r

theta = [0, 1]
z = [0, 1, -1]
assert evaluate([-2, 8, -6, 1], z) == [0]
assert evaluate(F, [1, -1]) == [0]
disc = -norm([i*F[i] for i in range(1, len(F))])
assert disc == -503792 == -(2**4)*23*(37**2)
print('Order discriminant: -503792 = -2^4*23*37^2; involution theta -> 1-theta.')

u = evaluate([81, -74, 13], z)
assert mul(u, power(z, 3)) == [2]
assert evaluate([-1, 39, -59, 1], u) == [0]
assert norm(theta) == norm(conjugate(theta)) == 2
print('At 2: norm(theta)=norm(1-theta)=2; 2=u*(theta*(1-theta))^3 with u an integral unit.')

cubic1 = [2, 1, 1, 1]
cubic2 = [1, 0, 2, 1]
# Do ordinary multiplication here, before reduction modulo F.
product = [0]*7
for i, a in enumerate(cubic1):
    for j, b in enumerate(cubic2):
        product[i+j] += a*b
assert all((a-b) % 3 == 0 for a, b in zip(product, F))
assert all(value_mod(cubic1, a, 3) for a in range(3))
assert all(value_mod(cubic2, a, 3) for a in range(3))
assert cubic1 != cubic2
print('At 3: two distinct irreducible cubic factors; ramification index1 and residue degree3.')

roots = {p: [a for a in range(p) if value_mod(F, a, p) == 0]
         for p in [5, 7, 11, 13, 17, 19]}
assert roots == {5: [2, 4], 7: [], 11: [], 13: [], 17: [], 19: [6, 14]}
assert all(disc % p for p in [3, 5, 7, 11, 13, 17, 19])
print('Linear roots modulo primes5..19: '+str(roots)+'.')

a5 = [-3, 9, -11, 8, -3, 1]
a19 = [3, -5, 2, -1]
assert norm(a5) == norm(conjugate(a5)) == 5
assert norm(a19) == norm(conjugate(a19)) == 19
assert value_mod(a5, 4, 5) == 0 and value_mod(a5, 2, 5) == 4
assert value_mod(a19, 6, 19) == 0 and value_mod(a19, 14, 19) == 13
assert Fraction(4, 1)**3 / Fraction(157, 50)**3 * Fraction(factorial(6), 6**6) * 710 < 23
assert 503792 < 710**2
print('Minkowski bound<23; the two primes each over2,5,19 have explicit norm2,5,19 generators.')

pi = [5, -13, 12, -9, 3, -1]
assert mul(pi, conjugate(pi)) == [3]
assert norm(pi) == 27
qpi = [27, -18, 15, -8, 5, -2, 1]
assert evaluate(qpi, pi) == [0]
alpha = scale(conjugate(pi), 3)
qalpha = [19683, -4374, 1215, -216, 45, -6, 1]
assert evaluate(qalpha, alpha) == [0]
assert mul(alpha, conjugate(alpha)) == [27]
print('pi*conjugate(pi)=3; norm(pi)=27; pi and alpha=3*conjugate(pi) satisfy the stated sextics.')
print('PASS: all exact identities. Class number, stable CM center and minimum3 follow by the manuscript proofs.')
