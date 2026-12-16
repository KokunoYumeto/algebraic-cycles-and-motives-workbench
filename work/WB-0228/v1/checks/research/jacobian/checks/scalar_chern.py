"""Finite check of the zero bidegree extraction in the scalar extension."""
from math import factorial
from sympy import symbols, exp, series, expand
P,t,u,v=symbols("P t u v")
for dim in range(1,5):
    d=2*dim-1
    for n in [-2,-1,0,1,2,3]:
        # u tracks the bidegree excess. Every geometric contamination is
        # divisible by u, including products of contaminating monomials.
        logc=n*P*t+u*v*t**2+u**2*t**3
        coef=expand(series(exp(logc),t,0,d+1).removeO()).coeff(t,d).subs(u,0)
        assert expand(factorial(d)*coef-(n*P)**d)==0
    print("dimension",dim,"exponent",d,"scalars -2,-1,0,1,2,3 verified")
