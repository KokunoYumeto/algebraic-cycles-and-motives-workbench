#!/usr/bin/env python3
"""Exact arithmetic checks accompanying the period comparison paper.

Run with Python 3 and SymPy. Expected output: all seven assertions PASS.
This verifies polynomial/rational identities, not the motivic hypotheses.
"""
import json
from pathlib import Path
from fractions import Fraction
import sympy as s

a,b,c,d=s.symbols('a b c d')
A=s.Matrix([[a,b],[c,d]])
F=s.diag(1,-1)
h=-(a*d+b*c)/(2*c*d)
S=s.Matrix([[1,h],[0,1]])
Z=s.simplify(S*A)
tests={}
tests['rank_two_splitter']=all(s.simplify(x)==0 for x in
    Z-s.Matrix([[(a*d-b*c)/(2*d),-(a*d-b*c)/(2*c)],[c,d]]))
tests['gamma_image_relation']=s.simplify(Z[0,0]*Z[1,1]+Z[0,1]*Z[1,0])==0
opposite=A*F*A.inv()*s.Matrix([1,0])
tests['opposite_line_sent_to_second_axis']=s.simplify((S*opposite)[0])==0
tests['rational_curve_invariants']=(
    -16*(4*(-1)**3+27)==-368 and Fraction(1728*4*(-1)**3,4*(-1)**3+27)==Fraction(-6912,23))
x=s.symbols('x'); aa=2; bb=s.Rational(1,2)+s.I
xp=x+aa+bb/x
tests['nonreal_two_isogeny']=s.simplify(
    xp**3-2*aa*xp**2+(aa**2-4*bb)*xp
    -(x**3+aa*x**2+bb*x)*(1-bb/x**2)**2)==0
j=s.simplify(256*(aa**2-3*bb)**3/(bb**2*(aa**2-4*bb)))
tests['nonreal_j']=s.simplify(j-(-56512+38144*s.I)/25)==0
tests['nonreal_j_norm']=s.simplify(j*s.conjugate(j)-s.Rational(929714176,125))==0
result={'checks':tests,'passed':all(tests.values()),'scope':'exact symbolic identities only'}
print(json.dumps(result,indent=2))
raise SystemExit(not result['passed'])
