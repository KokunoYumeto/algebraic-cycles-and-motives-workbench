"""Exact rational checks for the independent and expert period-triangle audit.
Run: python records/periods_blind/check_arithmetic.py
Requires sympy. Prints exact invariants and zero residuals; writes no source files.
"""
from fractions import Fraction
import sympy as s

A, B = Fraction(-1), Fraction(1)
print('E discriminant:', -16 * (4 * A**3 + 27 * B**2))
print('E j:', 1728 * 4 * A**3 / (4 * A**3 + 27 * B**2))

i = s.I
a, b = s.Integer(2), s.Rational(1, 2) + i
c4 = (4 * a)**2 - 24 * (2 * b)
Delta = s.expand(16 * b**2 * (a**2 - 4 * b))
j = s.simplify(c4**3 / Delta)
norm = s.simplify(j * s.conjugate(j))
print('E7 discriminant:', Delta)
print('E7 j:', s.expand_complex(j))
print('E7 norm:', norm)
assert s.expand_complex(j) == -s.Rational(56512, 25) + s.Rational(38144, 25) * i
assert norm == s.Rational(929714176, 125)

x, y = s.symbols('x y')
xp, yp = x + a + b/x, y*(1-b/x**2)
residual = s.factor((yp**2 - (xp**3 - 2*a*xp**2 + (a**2-4*b)*xp)).subs(y**2, x*(x*x+a*x+b)))
xT, yT = b/x, -b*y/x**2
residual_xT = s.factor(xT+a+b/xT-xp)
residual_yT = s.factor(yT*(1-b/xT**2)-yp)
assert residual == residual_xT == residual_yT == 0
print('Isogeny equation residual:', residual)
print('Translation-invariance residuals:', residual_xT, residual_yT)

aa, bb, c, d = s.symbols('a b c d')
Amat = s.Matrix([[aa, bb], [c, d]])
F = s.diag(1, -1)
h = -(aa*d+bb*c)/(2*c*d)
S = s.Matrix([[1, h], [0, 1]])
opposite = s.simplify(S*Amat*F*Amat.inv()*s.Matrix([1, 0]))
SA = s.simplify(S*Amat)
relation = s.factor(SA[0,0]*SA[1,1]+SA[0,1]*SA[1,0])
assert opposite[0] == 0 and relation == 0
print('Splitter applied to opposite line:', opposite)
print('Normalized composite:', SA)
print('Composite equation residual:', relation)
print('PASS')
