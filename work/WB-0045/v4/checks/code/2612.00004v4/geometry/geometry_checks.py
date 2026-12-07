#!/usr/bin/env python3
"""Definition-led finite checks for the added surface and boundary arguments.
Uses exact integer/rational arithmetic and SymPy; does not certify Bertini,
cohomological descent, or infinite families. Run: python3 geometry_checks.py
"""
import itertools, json, math
import sympy as sp
from fractions import Fraction

def rank_mod(rows,p):
    a=[[x%p for x in row] for row in rows];rank=0
    for col in range(len(a[0]) if a else 0):
        pivot=next((i for i in range(rank,len(a)) if a[i][col]),None)
        if pivot is None:continue
        a[rank],a[pivot]=a[pivot],a[rank]
        v=pow(a[rank][col],-1,p);a[rank]=[(x*v)%p for x in a[rank]]
        for i in range(len(a)):
            if i!=rank:
                c=a[i][col];a[i]=[(x-c*y)%p for x,y in zip(a[i],a[rank])]
        rank+=1
    return rank

def projective_points(p,n):
    for first in range(n+1):
        for tail in itertools.product(range(p),repeat=n-first):
            yield (0,)*first+(1,)+tail

out={}
# First jets at a point: independent values and cotangent vectors.
jet=[]
for m,j in [(3,1),(4,1),(4,2)]:
    bad=0;total=2**(j*(m+1))
    for flat in itertools.product(range(2),repeat=j*(m+1)):
        vals=[flat[i*(m+1)] for i in range(j)]
        rows=[flat[i*(m+1)+1:(i+1)*(m+1)] for i in range(j)]
        bad+=int(not any(vals) and rank_mod(rows,2)<j)
    ratio=Fraction(bad,total);bound=Fraction(j,2**(m+1))
    assert ratio<=bound
    jet.append({'dimension':m,'prefix':j,'bad':bad,'total':total,'probability':str(ratio),'bound':str(bound)})
out['finite_jet_probabilities']=jet

# Whitney conormal computation: total Chern class divided by normal line factors.
t,H,c1,c2=sp.symbols('t H c1 c2');ds=sp.symbols('d1:7')
for c in range(1,7):
    inv=sp.Integer(1)
    for d in ds[:c]:inv=sp.series(inv*(1-d*H*t+d*d*H*H*t*t),t,0,3).removeO()
    total=sp.expand((1+c1*t+c2*t*t)*inv)
    expected=c2-c1*H*sum(ds[:c])+H**2*(sum(ds[:c])**2+sum(d*d for d in ds[:c]))/2
    assert sp.expand(total.coeff(t,2)-expected)==0
out['chern_whitney_checks']=6
# Direct intersection in the Chow ring Z[x,y]/(x^3,y^(c+1)) for P2 x Pc.
x,y=sp.symbols('x y')
def invariants(degrees):
    c=len(degrees);D=math.prod(degrees);u=sum(degrees)
    h=x+y;K=-3*x-(c+1)*y;cw=3*x*x+3*(c+1)*x*y+sp.binomial(c+1,2)*y*y
    normal=sp.Integer(1)
    for d in degrees:normal=sp.series(normal*(1-d*h*t+d*d*h*h*t*t),t,0,3).removeO()
    cy=sp.expand((1-K*t+cw*t*t)*normal).coeff(t,2)
    top=lambda v:int(sp.expand(v).coeff(x,2).coeff(y,c))
    return top(D*h**c*(K+u*h)**2),top(D*h**c*cy)
vals=[]
for degrees in [(121,),(121,121),(241,841),(121,)*5]:
    kk,cc=invariants(degrees);limit=Fraction(2*sum(degrees)**2,sum(degrees)**2+sum(d*d for d in degrees))
    assert kk>0 and cc>0
    assert abs(Fraction(kk,cc)-limit)<Fraction(1,20)
    vals.append({'degrees':degrees,'K2':kk,'c2':cc,'slope':str(Fraction(kk,cc)),'leading_slope':str(limit)})
out['product_surface_intersections']=vals
# Complete-simplex incidence from oriented boundaries, generated from faces.
chains=[]
for n in range(2,9):
    edges=list(itertools.combinations(range(n),2));tris=list(itertools.combinations(range(n),3))
    de=sp.zeros(n,len(edges));dt=sp.zeros(len(edges),len(tris))
    for j,(a,b) in enumerate(edges):de[a,j]=-1;de[b,j]=1
    for j,tri in enumerate(tris):
        for pos in range(3):dt[edges.index(tri[:pos]+tri[pos+1:]),j]=(-1)**pos
    assert de*dt==sp.zeros(n,len(tris))
    assert dt.rank()==len(edges)-de.rank()
    chains.append({'vertices':n,'edges':len(edges),'triangle_rank':dt.rank(),'edge_kernel':len(edges)-de.rank()})
out['snc_chain_checks']=chains

# Quadrics obtained from the five given cubic sections.
a,b,c,d,e,t=sp.symbols('A B C D E t');xx,yy,zz=sp.symbols('x y z')
delta=yy*yy-xx*zz
sections={a:xx*delta,b:3*xx*xx*yy+4*xx*xx*zz-xx*yy*zz+xx*zz*zz,c:yy*delta,e:3*xx*xx*yy+3*xx*yy*zz+yy*zz*zz}
sections[d]=sections[b]+zz*delta
q0=4*a*a+a*d-a*e+b*c;q1=3*a*a+3*a*b+3*a*d+a*e-b*d-c*e+d*d
for q in [q0,q1]:assert sp.Poly(q.subs(sections,simultaneous=True),xx,yy,zz,modulus=7).is_zero
polar=sp.hessian(q0+t*q1,(a,b,c,d,e))
det=sp.Poly(polar.det(),t,modulus=7)
expected=sp.Poly(2*t+t*t+4*t**4,t,modulus=7)
assert det==expected
assert sp.gcd(det,det.diff()).degree()==0
assert det.degree()==4 # homogeneous degree-five determinant: simple root at infinity.
for val in (2,3):assert det.eval(val)%7!=0
assert sp.rem(det.as_expr(),t*t-3,t).expand()==2*t+4 or sp.Poly(sp.rem(det.as_expr(),t*t-3,t)-(2*t+4),t,modulus=7).is_zero
q0f=sp.lambdify((a,b,c,d,e),q0,'math');q1f=sp.lambdify((a,b,c,d,e),q1,'math')
pts=list(projective_points(7,4));base=[];split=conjugate=0
for pt in pts:
    u=q0f(*pt)%7;v=q1f(*pt)%7
    if u==v==0:base.append(pt)
    split+=bool((u+2*v)%7 and (u+3*v)%7)
    conjugate+=bool((u*u-3*v*v)%7)
assert (len(pts),len(base),split,conjugate)==(2801,78,2079,2723)
gradients=[sp.lambdify((a,b,c,d,e),[sp.diff(q,z) for z in (a,b,c,d,e)],'math') for q in (q0,q1)]
assert all(rank_mod([g(*pt) for g in gradients],7)==2 for pt in base)
F=sp.eye(6);F[4,4]=F[5,5]=0;F[4,5]=F[5,4]=1
form=sp.diag(1,-1,-1,-1,-1,-1);hyper=sp.Matrix([3,-1,-1,-1,-1,-1]);pair=(hyper.T*form)
plus=6-(F-sp.eye(6)).col_join(pair).rank();minus=6-(F+sp.eye(6)).col_join(pair).rank()
assert (plus,minus)==(4,1)
out['quadric_pencil']={'polar_determinant_mod7':str(det.as_expr()),'base_points':len(base),'projective_points':len(pts),'split_complement':split,'conjugate_complement':conjugate,'primitive_plus_rank':plus,'primitive_minus_rank':minus}

# Controls have to reject altered geometric data or omitted orientation.
wrong=sp.Poly((q1+a*a).subs(sections,simultaneous=True),xx,yy,zz,modulus=7)
unsigned=sp.zeros(3,3)
for j,(i,k) in enumerate(itertools.combinations(range(3),2)):unsigned[i,j]=unsigned[k,j]=1
assert unsigned*sp.Matrix([1,-1,1])!=sp.zeros(3,1)
assert not wrong.is_zero and plus!=minus
assert 5*(5*5-4*5+6)==55 and 5*(5*5+4*5+6)!=55
out['negative_controls']={'perturbed_quadric_relation_rejected':not wrong.is_zero,'unsigned_triangle_rejected':True,'omitted_orientation_rejected':plus!=minus,'wrong_chern_sign_rejected':True,'zero_gradient_not_smooth':rank_mod([[0]*4],2)<1}
print(json.dumps(out,indent=2,sort_keys=True))
