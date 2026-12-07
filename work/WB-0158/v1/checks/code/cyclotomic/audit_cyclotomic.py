"""Exact checks reconstructed from definitions after workspace loss.

This is new code, not byte recovery of the lost run. The 182 supplied numeric
cases are compared with fresh projective evaluations. It does not compute c_m,
prove admissibility, or validate external K-group/Vandiver computations.
Run: python -I -B audit_cyclotomic.py
"""
from fractions import Fraction
from math import factorial, gcd, prod
from pathlib import Path
import hashlib, json, platform
import sympy as sp

COUNTS = {'geometry_cases':0,'face_tests':0,'omission_recoveries':0,
          'homogeneity_comparisons':0,'small_characteristic_nonempty':0,
          'denominator_cases':0,'primitive_root_sums':0}

def rat(a,b,p):
    a%=p;b%=p
    if not b:
        if not a: raise ValueError('indeterminate projective expression')
        return None
    return a*pow(b,-1,p)%p

def q(x,p):
    return 1 if x is None else rat(x,x-1,p)

def S_point(t,u,N,p):
    a=[pow(x,N,p) for x in t]
    return [q(x,p) for x in t]+[rat(prod((u-x)%p for x in a),pow(u-1,len(t),p),p)]+[rat(x,u,p) for x in a]+[u]

def in_chart(v):
    return all(x not in (0,1,None) for x in v)

def on_Z(v,n,N,xi,p):
    r=n-2
    h=[q(x,p) for x in v[:r+1]]
    if None in h:return False
    ans=[q(x,p) for x in h]+[(1-xi*prod(h))%p]+[pow(x,N,p) for x in h]
    return ans==v

def on_W1(v,n,N,xi,p):
    r=n-2;t=[q(x,p) for x in v[:r]]
    if None in t:return False
    T=prod(t)%p
    if rat(1,1-xi*T,p)!=v[r]:return False
    # B != 1 on this candidate makes every parameter a unit.
    if not T:return False
    a=[pow(x,N,p) for x in t];P=pow(T,N,p)
    E=v[-1];u=None if E is None else E*P%p
    if u is None:
        C=1;D=[0]*r
    else:
        D=[rat(x,u,p) for x in a]
        if D!=v[r+2:r+2+r]:return False
        numerator=prod((u-x)%p for x in a)%p
        denominator=(u-P)*pow(u-1,r-1,p)%p
        if numerator==denominator==0:
            # Every such locus has D_j=1 or E=1 and is outside the cube.
            assert 1 in D or E==1
            return False
        C=rat(numerator,denominator,p)
    return [q(x,p) for x in t]+[rat(1,1-xi*T,p),C]+D+[E]==v

def w2_base(t,u,v,N,xi,p,special):
    s=len(t);a=[pow(x,N,p) for x in t];P=prod(a)%p
    B=rat(1,1-xi*prod(t),p)
    num=prod((u-x*v)%p for x in a)%p
    if special:
        num=num*(u-pow(P,-1,p)*v)%p
        den=pow(u-v,s+1,p)
        tail=[rat(v*x,u,p) for x in a]+[rat(v,u*P,p),rat(u,v,p)]
    else:
        den=(u-P*v)*pow(u-v,s-1,p)%p
        tail=[rat(v*x,u,p) for x in a]+[rat(v,u,p),rat(u,v*P,p)]
    C=1 if s==1 and not special else rat(num,den,p)
    return [q(x,p) for x in t]+[B,C]+tail

def check_geometry(c,expect_supplied=False):
    n,N,p,xi=c['n'],c['N'],c['p'],c['xi'];t=c['t'];u=c['u'];r=n-2
    assert pow(xi,N,p)==1 and xi*prod(t)%p==1
    S=S_point(t,u,N,p);assert in_chart(S)
    if expect_supplied:assert S==c['S']
    lifts=[]
    for tag,fn in [('Z',on_Z),('W1',on_W1)]:
        for j in range(2*n-1):
            for epsilon in (0,None):
                point=S[:j]+[epsilon]+S[j:]
                if fn(point,n,N,xi,p):lifts.append([tag,j+1,'zero' if epsilon==0 else 'infinity'])
                COUNTS['face_tests']+=1
    expected=['W1',r+1,'infinity']
    assert expected in lifts,(c,lifts)
    if expect_supplied:assert lifts==[expected],(c,lifts)
    coefficient=Fraction((-1)**(n-1),n-3)*(-(-1)**r)
    assert coefficient==Fraction(1,n-3) and coefficient!=0
    for missing in range(len(S)):
        visible={j:x for j,x in enumerate(S) if j!=missing}
        known_t=[None]*r
        for j in range(r):
            if j in visible:known_t[j]=q(visible[j],p)
        if missing<r:
            known_t[missing]=pow(xi*prod(x for x in known_t if x is not None)%p,-1,p)
        recovered_u=visible.get(len(S)-1)
        if recovered_u is None:
            recovered_u=rat(pow(known_t[0],N,p),visible[r+1],p)
        assert S_point(known_t,recovered_u,N,p)==S
        COUNTS['omission_recoveries']+=1
    for special in (False,True):
        base=w2_base(t[:-1],u,1,N,xi,p,special)
        for v in (3,5,7):
            assert w2_base(t[:-1],u*v%p,v,N,xi,p,special)==base
            COUNTS['homogeneity_comparisons']+=1
    COUNTS['geometry_cases']+=1
    return {'n':n,'N':N,'p':p,'xi':xi,'t':t,'u':u,'S':S,'lifts':lifts,
            'unique_lift_at_this_point':lifts==[expected],
            'coefficient_of_the_generic_B_face':str(coefficient)}

inputs=Path(__file__).with_name('geometry_cases.json')
data=json.loads(inputs.read_text());geometry=[]
for c in data['cases']:geometry.append(check_geometry(c,True))
# First admissible parameter chart point is selected independently of the face result.
configs=[(103,1,1),(103,2,1),(103,2,102),(103,103,1),(103,206,102),(103,4,102)]
for n in range(4,11):
    for p,N,xi in configs:
        r=n-2;found=None
        for shift in range(p-2):
            first=[2+(shift+j)%(p-2) for j in range(r-1)]
            last=pow(xi*prod(first)%p,-1,p);t=first+[last]
            if last==1:continue
            for u in range(2,p):
                try:S=S_point(t,u,N,p)
                except ValueError:continue
                if in_chart(S):
                    found={'n':n,'N':N,'p':p,'xi':xi,'t':t,'u':u};break
            if found:break
        assert found is not None
        geometry.append(check_geometry(found))

# Geometric nonemptiness over algebraic closures even when rational points are few.
t,u=sp.symbols('t u')
for p in (2,3,5):
    for N in range(1,7):
        for r in range(2,7):
            cleared=(u-t**N)*(u*t**N-1)*(u-1)**(r-2)-t**N*(u-1)**r
            poly=sp.Poly(sp.expand(cleared),t,u,modulus=p)
            assert not poly.is_zero
            assert sp.Poly(sp.expand(cleared+u*(t**N-1)**2*(u-1)**(r-2)),t,u,modulus=p).is_zero
            COUNTS['small_characteristic_nonempty']+=1

def v2(x):return (x&-x).bit_length()-1
for m in range(3,42,2):
    for c in range(1,256,2):
        X=Fraction((2**(m-1)-1)*c,factorial(m-1));Y=-X/2**(m-1)
        dx=factorial(m-1)//gcd(factorial(m-1),(2**(m-1)-1)*c)
        assert X.denominator==dx and Y.denominator==2**(m-1)*dx
        assert v2(dx)==v2(factorial(m-1))
        if m>=5:assert ((m-3)*2**(m-1)*Y).denominator>1
        COUNTS['denominator_cases']+=1
for m in range(3,20,2):
    for N in range(2,129):
        trace=sum((Fraction(int(sp.mobius(N//d)),int(d)**(m-1)) for d in sp.divisors(N)),Fraction())
        P=prod(1-int(p)**(m-1) for p in sp.factorint(N));A=N**(m-1)*factorial(m-1)
        assert trace==Fraction(P,N**(m-1))
        D0=A//gcd(A,abs(P))
        for c in (1,3,5,9,15,31):
            coordinate=trace*c/factorial(m-1)
            assert coordinate.denominator==A//gcd(A,c*abs(P))
            assert coordinate.denominator==D0//gcd(D0,c)
            if N&(N-1)==0:
                assert v2(coordinate.denominator)==v2(N)*(m-1)+v2(factorial(m-1))
            COUNTS['denominator_cases']+=1

# Newton sums of the cyclotomic polynomial calculate the sum of primitive roots
# to the kth power directly. Exact finite series and rigorous integral tails
# check the trace coefficient without assuming the Ramanujan-sum formula.
z=sp.symbols('z');series_checks=[];J=1024
for N in range(2,13):
    coefficients=[int(a) for a in sp.Poly(sp.cyclotomic_poly(N,z),z).all_coeffs()]
    degree=len(coefficients)-1;power=[degree]
    for k in range(1,N+1):
        if k<=degree:
            pk=-sum(coefficients[i]*power[k-i] for i in range(1,k))-k*coefficients[k]
        else:pk=-sum(coefficients[i]*power[k-i] for i in range(1,degree+1))
        power.append(pk)
    assert power[N]==degree
    for m in (3,5,7):
        left=sum((Fraction(power[k%N],k**m) for k in range(1,J+1)),Fraction())
        zeta_part=sum((Fraction(1,k**m) for k in range(1,J+1)),Fraction())
        coefficient=Fraction(prod(1-int(p)**(m-1) for p in sp.factorint(N)),N**(m-1))
        tail=Fraction(degree+abs(coefficient),(m-1)*J**(m-1))
        assert abs(left-coefficient*zeta_part)<=tail
        if N==4 and m==5:assert abs(left-coefficient*zeta_part/2)>tail
        COUNTS['primitive_root_sums']+=1
        series_checks.append({'N':N,'m':m,'terms':J,'coefficient':str(coefficient),'rigorous_error_bound':str(tail),'passed':True})

# Controls capable of rejecting the claims at issue.
y5=Fraction(-15,16*factorial(4));assert y5.denominator==128
assert (32*y5).denominator>1
assert Fraction(-15,16).denominator!=y5.denominator
assert Fraction(-15,256*factorial(4)).denominator==2048
assert Fraction(-7*5,5120).denominator==1024 and Fraction(-7,5120).denominator==5120
units8=[a for a in range(8) if gcd(a,8)==1]
assert len(units8)==4 and all(pow(a,2,8)==1 for a in units8)
assert COUNTS=={'geometry_cases':224,'face_tests':11648,'omission_recoveries':2688,
 'homogeneity_comparisons':1344,'small_characteristic_nonempty':90,
 'denominator_cases':9418,'primitive_root_sums':33}
print(json.dumps({'status':'PASS','python':platform.python_version(),'sympy':sp.__version__,
 'reconstructed_after_workspace_loss':True,'input_sha256':hashlib.sha256(inputs.read_bytes()).hexdigest(),
 'counts':COUNTS,'controls':{'false_closedness':'rejected by nonzero signed face coefficient',
 'multiplier_32':'rejected','missing_factorial':'rejected','half_trace':'rejected by exact series bound',
 'all_chart_points_have_unique_face_lift':'not assumed; accidental finite-field face intersections are reported',
 'all_unit_groups_cyclic':'rejected at modulus8','oddness_implies_all_denominators_explicit':'rejected with hypotheticalc=5,m=7'},
 'scope':'Exact checks do not prove global admissibility, compute c_m, or replay external formal/K-group/Vandiver evidence.',
 'geometry':geometry,'primitive_root_series':series_checks},indent=2))
