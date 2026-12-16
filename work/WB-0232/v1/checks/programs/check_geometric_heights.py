#!/usr/bin/env python3
"""Exact checks for the explicit height examples (Python 3 + SymPy).

Expected: all assertions true. These polynomial identities are not a formal
certificate of the geometric-height, cycle-algebraicity or monodromy claims.
"""
import json
import sympy as s
a,b,t,h,u,v,up,vp,r,q,T,sign=s.symbols('a b t h u v up vp r q T sign')
checks={}
Z=a*a-a*b+b*b
checks['primitive_product_class']=s.expand((a+b)*Z)==a**3+b**3
checks['product_square_coefficient']=s.Poly(s.expand(Z**2),a,b).coeff_monomial(a*a*b*b)==3
chern=s.expand(b*b-(a+t)*b+(a+t)**2)
checks['three_surfaces_chern_identity']=s.expand(chern-(Z+t*(2*a-b)))==t*t
checks['normal_bundle_second_chern']=s.series(1/(1+b),b,0,3).removeO().coeff(b,2)==1
checks['node_form_both_parities']=all(s.expand(
 (u+v)*(up+vp)-2*((1+eps)/2*(u*up+v*vp)+(1-eps)/2*(u*vp+v*up))
 -(-eps)*(u-v)*(up-vp))==0 for eps in [s.Integer(1),s.Integer(-1)])
checks['quadric_plane_norm_first_twelve']=all(
 s.expand(s.series((1+h)**(m+1)/(1+2*h),h,0,m+1).removeO()).coeff(h,m)
 ==s.Rational(1+(-1)**m,2) for m in range(1,13))
checks['quadric_two_local_terms']=all(
 s.Matrix([2*eps,-2*eps]).dot(s.diag(4*eps,4*eps).inv()*s.Matrix([2*eps,-2*eps]))==2*eps
 for eps in [s.Integer(1),s.Integer(-1)])
checks['generic_conic_parametrization']=s.expand(-T*(r*q)**2+r*r*(T*q*q))==0
checks['three_surface_gram_correction']=s.ones(1,3)*s.eye(3)*s.ones(3,1)==s.Matrix([[3]])
a2,a3,a4,d=s.symbols('a2 a3 a4 d')
H=d*(a2+a3+a4); alpha=a2-a3
coef=lambda poly:s.Poly(s.expand(poly),a2,a3,a4).coeff_monomial(a2*a3*a4)
checks['cover_negative_height']=-2*coef(H**3)==-12*d**3
checks['cover_positive_height']=-2*coef(H*alpha**2)==4*d
checks['cover_mixed_height']=coef(H**2*alpha)==0
incidence=s.Matrix([[0,-1],[-1,0]])
checks['full_incidence_opposite_signs']=(incidence.det()==-1 and
 (s.Matrix([[1,1]])*incidence*s.Matrix([1,1]))[0]==-2 and
 (s.Matrix([[1,-1]])*incidence*s.Matrix([1,-1]))[0]==2)
# The cubic proof uses characteristic-five derivatives. Each affine projective
# chart has the unit ideal for the ambient gradient; this is an exact finite
# algebra computation, not a smoothness theorem for arbitrary characteristics.
x=s.symbols('x0:6')
F=x[0]**3+x[1]**3+x[2]**3+x[3]**2*x[4]+x[4]**3+x[5]**3
grad=[s.diff(F,z) for z in x]
checks['cubic_gradient_char5_all_charts']=all(
 list(s.groebner(grad+[x[j]-1],*x,modulus=5))==[s.Integer(1)]
 for j in range(6))
checks['cubic_ruling_normal_degree']=(1-3==-2)
checks['elliptic_threefold_incidence_coefficients']=(
 s.Poly((a2+a3)**2,a2,a3).coeff_monomial(a2*a3)==2 and
 s.Poly((a2-a3)**2,a2,a3).coeff_monomial(a2*a3)==-2 and
 s.Poly((a2+a3)*(a2-a3),a2,a3).coeff_monomial(a2*a3)==0)
n=s.symbols('n',integer=True,positive=True)
checks['vanishing_dimension_catalan_identity']=s.simplify(
 2*s.binomial(2*n-1,n-2)-s.binomial(2*n,n-1)
 +s.binomial(2*n,n)/(n+1))==0
checks['catalan_ratio_bound_first_hundred']=all(
 s.Rational(2*(2*r+1),r+2)<=r+1 for r in range(1,101))
g11,g22,g12,e1,e2=s.symbols('g11 g22 g12 e1 e2')
D=s.Matrix([[3*t**2*e1+g11/t**2,g12/t**2],[g12/t**2,3*t**2*e2+g22/t**2]])
checks['two_centres_surface_axis_leading_determinant']=s.limit(D.det()/t**4,t,s.oo)==9*e1*e2
result={'checks':checks,'passed':all(checks.values()),'scope':'exact polynomial identities, characteristic-five ambient-gradient unit ideals, a symbolic Catalan identity, and explicitly finite coefficient/inequality checks; geometric and uniform proofs are printed in the paper'}
print(json.dumps(result,indent=2))
raise SystemExit(not result['passed'])
