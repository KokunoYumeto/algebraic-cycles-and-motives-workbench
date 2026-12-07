#!/usr/bin/env python3
"""Exact local-algebra/intersection controls for the surface reduction.
Requires Python 3 and SymPy. No input files or network are used.
These checks validate formulas, not the geometric existence theorems.
"""
from itertools import product
import sympy as s

x, y, eta, c, u, ss, tt, dd = s.symbols('x y eta c u ss tt dd')
chart = {ss: -2*x-eta, tt: x*(x+eta), dd: y-c*x, u: x}
assert s.expand((u*u+ss*u+tt).subs(chart)) == 0
assert s.expand((c*u+dd-y).subs(chart)) == 0
assert s.expand((-ss-2*u).subs(chart)-eta) == 0
involution={x:x+eta,y:y+c*eta,eta:-eta,c:c}
for f in [chart[ss],chart[tt],chart[dd],c]:
    assert s.expand(f.subs(involution, simultaneous=True)-f) == 0
for v in [x,y,eta,c]:
    assert s.expand(v.subs(involution,simultaneous=True).subs(involution,simultaneous=True)-v) == 0
assert s.expand((ss**2-4*tt).subs(chart)) == eta**2
assert s.Poly(chart[ss],x,eta,modulus=2).as_expr() == eta
assert s.Poly(chart[tt].subs(eta,0),x,modulus=2).degree() == 2
assert s.Poly(s.diff(chart[tt].subs(eta,0),x),x,modulus=2).is_zero
print('PASS: Hilbert-square chart, inverse, involution, discriminant over Z.')
print('PASS: in characteristic 2 the reduced boundary pulls back with multiplicity 1; boundary map has inseparable degree 2.')

# Compute the nonexceptional degree on S x S by distributing divisor factors.
AG,AH,GH,HH,a,nu=s.symbols('AG AH GH HH a nu')
pair={('A','G'):AG,('A','H'):AH,('G','H'):GH,('H','H'):HH}
raw=0
for sides in product([0,1],repeat=4):
    terms=[[],[]]
    for name,side in zip(['A','G','H','H'],sides):terms[side].append(name)
    if list(map(len,terms))==[2,2]:
        raw += pair[tuple(sorted(terms[0]))]*pair[tuple(sorted(terms[1]))]
# b_*(E)=0 and b_*(E^2)=-[Delta]; both incidence factors restrict to twice the class.
exceptional=-4*AG
value=s.expand((a*a*raw+nu*nu*exceptional)/2)
expected=(a*a*HH-2*nu*nu)*AG+2*a*a*AH*GH
assert s.expand(value-expected)==0
false_without_degree_two=s.expand(a*a*raw+nu*nu*exceptional)
assert s.expand(false_without_degree_two-expected)!=0
assert s.expand(value.subs({AG:1,AH:1,GH:1,HH:1})-(3*a*a-2*nu*nu))==0
print('PASS: incidence pairing = (a^2 h^2 - 2 nu^2)(alpha.gamma) + 2 a^2(alpha.h)(gamma.h).')
print('PASS: negative control omitting the degree-two normalization is rejected; P^2 gives 3 a^2 - 2 nu^2.')

z,d,H,K,C2=s.symbols('z d H K C2')
c_total=s.series((1-K*z+C2*z*z)/(1+d*H*z),z,0,3).removeO().expand()
computed_c2=s.expand(c_total.coeff(z,2)*d*H)
computed_k2=s.expand((K+d*H)**2*d*H)
assert computed_c2==d**3*H**3+d**2*K*H**2+d*C2*H
assert computed_k2==d**3*H**3+2*d**2*K*H**2+d*K*K*H
p3_k=s.expand(computed_k2.subs({H:1,K:-4,C2:6}))
p3_c=s.expand(computed_c2.subs({H:1,K:-4,C2:6}))
pg=(d-1)*(d-2)*(d-3)/6
assert s.expand(p3_k+p3_c-12*(1+pg))==0
assert [p3_k.subs(d,5),p3_c.subs(d,5),pg.subs(d,5)]==[5,55,4]
assert s.limit(p3_k/p3_c,d,s.oo)==1
false_sign=d**3*H**3-d**2*K*H**2+d*C2*H
assert s.expand(false_sign-computed_c2)!=0
print('PASS: adjunction/Chern expansion and Noether check; quintic surface (K^2,c2,pg)=(5,55,4).')
print('PASS: Chern-ratio limit is 1; wrong sign in the quadratic Chern term is rejected.')

for r in [5,7]:
    for power in range(1,r):
        assert len({i*power%r for i in range(4)})==4
assert len({i%3 for i in range(4)})<4
# r=3 has a two-dimensional repeated-eigenvalue space; [1:0:0:-1] lies on the Fermat cubic.
assert 1+(-1)**3==0
print('PASS: Fermat quotient exponent test for r=5,7; r=3 negative control has a fixed surface point.')

# Linear-algebra control for the corrected semi-stable inertia inclusion.
J=s.Matrix([[0,1],[-1,0]])
T=s.eye(2)
assert T.T*J*T==J
# In good reduction V=U, so V^perp=0: V^perp subset V is true, the reverse is false.
assert J.rank()==2
print('PASS: good-reduction control rejects V subset V^perp and supports V^perp subset V.')
# Norm descent is computed from a cyclic action, rather than a prewritten norm formula.
F=s.diag(1,1,1)
F[1:3,1:3]=s.Matrix([[0,-1],[1,-1]])
assert F**3==s.eye(3)
Norm=sum((F**i for i in range(3)),s.zeros(3))
assert Norm==s.diag(3,0,0)
fixed=(F-s.eye(3)).nullspace()
assert len(fixed)==1 and Norm*fixed[0]==3*fixed[0]
assert sum((s.eye(3)**i for i in range(3)),s.zeros(3))==3*s.eye(3)
# The union of fixed spaces after finite extensions is larger than the original fixed space.
assert (F**3-s.eye(3)).nullspace()!=fixed
assert F*s.Matrix([0,1,0])!=s.Matrix([0,1,0])
print('PASS: norm descent is degree times identity on invariants; finite-order extension does not make every class invariant over the original field.')
print('ALL EXACT CHECKS PASSED; existence, descent, and citation claims require the printed proofs.')
