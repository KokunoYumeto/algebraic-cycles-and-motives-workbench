"""Exact arithmetic checks for W13; not a geometric proof checker."""
from pathlib import Path
import json
import sympy as S

q, s, d, delta, eps, x, y = S.symbols('q s d delta eps x y')
H = 4*q*q-s*s
G = d*S.Matrix([[1,s/2],[s/2,q*q]])
v = S.Matrix([x,y])
b = delta*G*v
N = delta*eps*H*d/4
u = eps*S.Matrix([q*q*b[0]-s*b[1]/2,b[1]-s*b[0]/2])
assert (u-N*v).applyfunc(S.simplify) == S.zeros(2,1)
norm = (v.T*G*v)[0]
gap1 = delta**2*eps**2*q*q*H*norm*d/4-u[0]**2
gap2 = delta**2*eps**2*H*norm*d/4-u[1]**2
assert S.simplify(gap1-delta**2*eps**2*H*d*d*(s*x+2*q*q*y)**2/16) == 0
assert S.simplify(gap2-delta**2*eps**2*H*d*d*(2*x+s*y)**2/16) == 0

parity_cases = 0
for qq in range(1,13):
    for ss in range(-2*qq+1,2*qq):
        for dd in range(1,9):
            if ss*dd % 2:
                continue
            hh = 4*qq*qq-ss*ss
            ee = 1 if ss % 2 == 0 else 2
            nn = S.Rational(15*ee*hh*dd,4)
            gg = dd*S.Matrix([[1,S.Rational(ss,2)],[S.Rational(ss,2),qq*qq]])
            vv = S.Matrix([S.Rational(1,3),S.Rational(-2,5)])
            bb = 15*gg*vv
            uu = ee*S.Matrix([qq*qq*bb[0]-S.Rational(ss,2)*bb[1],
                               bb[1]-S.Rational(ss,2)*bb[0]])
            assert nn.is_Integer and nn > 0
            assert all(t.is_Integer for t in bb)
            assert all(t.is_Integer for t in uu)
            assert uu == nn*vv
            assert gg.det().is_Integer and gg.det() > 0
            parity_cases += 1

t=S.symbols('t')
example_rows=[]
for n,a,field in [(1,2+S.I,'Q(i)'),(2,2+S.I,'Q(i)'),
                   (3,2+S.I,'Q(i)'),(1,(5+S.sqrt(-3))/2,'Q(sqrt(-3))')]:
    abar=S.conjugate(a)
    nu=int(S.simplify(a*abar))
    qq=nu**n
    ff=S.Poly(S.expand((t-a**(2*n))*(t-abar**(2*n))),t)
    gg=S.Poly(S.simplify(S.expand(S.prod(t-a**j*abar**(2*n-j)
                                        for j in range(1,2*n)))),t)
    RR=abs(int(S.resultant(ff,gg,t)))
    pp=S.Poly(S.invert(gg,ff)*RR,t)*gg
    assert all(cc.q==1 for cc in pp.all_coeffs())
    assert S.simplify(pp.eval(qq)) == 0
    pos=sum(int(cc)*qq**power[0] for power,cc in pp.terms() if cc>0)
    neg=sum(-int(cc)*qq**power[0] for power,cc in pp.terms() if cc<0)
    assert pos==neg
    ss=int(S.simplify(a**(2*n)+abar**(2*n)))
    example_rows.append({'n':n,'field':field,'a':str(a),'q':qq,'s':ss,
                         'epsilon':1 if ss%2==0 else 2,'R':RR,
                         'kappa':pos+neg,'positive_degree_factor':pos,
                         'negative_degree_factor':neg,
                         'B_sharp_squared_times_V':str(S.Rational(RR*(pos+neg),
                                                                2*S.factorial(n)**2))})

out={'status':'all_exact_checks_passed',
     'symbolic_checks':['refined integer-clearing identity',
                        'first coefficient norm gap is a square',
                        'second coefficient norm gap is a square'],
     'parity_cases':parity_cases,'projector_examples':example_rows,
     'scope':'Arithmetic identities and parity only; the geometric proof and conditional positivity require mathematical reading.'}
Path(__file__).with_name('refined_verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
