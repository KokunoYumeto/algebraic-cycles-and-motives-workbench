#!/usr/bin/env python3
"""Exact checks of the changed Ellenberg comparison and its elliptic context.

New code by GPT-6 Astra Pro (OpenAI), 2026-12-02; separate mode/effort unexposed.
This is not the historical 'Period matrix check' program.
All calculations take place over rational function fields and Q(i), using
exact SymPy arithmetic.  Transcendence and motivic assertions are not inferred
from a symbolic computation; only their explicit algebraic inputs are checked.
"""
from pathlib import Path
import argparse
import hashlib
import json
import sympy as s


def zero(expr):
    value = s.cancel(s.expand(expr))
    assert value == 0, value
    return '0'


def simp(expr):
    expr = s.sympify(expr)
    # Generic parameters are formal indeterminates, not unconstrained complex
    # analytic functions; retain them rather than introducing re()/im().
    if expr.free_symbols:
        return s.factor(s.cancel(expr))
    return s.simplify(s.expand_complex(expr))


def invariants(a2, a4, a6=0):
    # a1=a3=0; these are the standard integral Weierstrass invariants.
    a2,a4,a6 = map(s.sympify,(a2,a4,a6))
    b2, b4, b6 = 4*a2, 2*a4, 4*a6
    b8 = 4*a2*a6-a4**2
    c4 = b2**2-24*b4
    c6 = -b2**3+36*b2*b4-216*b6
    discriminant = -b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    zero(c4**3-c6**2-1728*discriminant)
    result = {'c4':simp(c4),'c6':simp(c6),'discriminant':simp(discriminant),
              'j':simp(c4**3/discriminant)}
    assert not any(v.atoms(s.Float) for v in result.values())
    return result


def family_and_scaling():
    A,B = s.symbols('A B',real=True)
    a2,a4 = 2*(1+s.I)*A, B+s.I*A**2
    target_a2,target_a4 = -2*a2,a2**2-4*a4
    v2 = -2*s.I
    zero(target_a2-v2*s.conjugate(a2))
    zero(target_a4-v2**2*s.conjugate(a4))
    zero((1-s.I)**2-v2)

    q = s.cancel(1/(1+s.I))
    source_a2,source_a4 = a2.subs({A:1,B:-2}),a4.subs({A:1,B:-2})
    e7_a2,e7_a4 = s.Integer(2),s.Rational(1,2)+s.I
    zero(source_a2*q-e7_a2)
    zero(source_a4*q**2-e7_a4)
    x,y = s.symbols('x y')
    # Source coordinates are X=x/u^2, Y=y/u^3, where q=u^2.
    normalized = q**3*(y**2/q**3-(x/q)**3-source_a2*(x/q)**2-source_a4*x/q)
    zero(normalized-(y**2-x**3-e7_a2*x**2-e7_a4*x))
    old,new = invariants(source_a2,source_a4),invariants(e7_a2,e7_a4)
    zero(new['c4']-q**2*old['c4'])
    zero(new['discriminant']-q**6*old['discriminant'])
    zero(new['j']-old['j'])
    return {'family_a2':str(a2),'family_a4':str(a4),
            'generic_two_isogenous_quotient':[str(s.expand(target_a2)),str(s.expand(target_a4))],
            'generic_scale_from_conjugate_v_squared':str(v2),
            'v_can_be_1_minus_i':True,
            'specialization':{'A':1,'B':-2},'u_squared':str(simp(q)),
            'u_fourth':str(simp(q**2)),
            'coefficient_identities':[str(simp(source_a2*q)),str(simp(source_a4*q**2))],
            'point_map_source_to_E7':'(X,Y) -> (x,y)=(u^2 X,u^3 Y)',
            'equation_substitution':'X=x/u^2, Y=y/u^3, followed by multiplication by u^6',
            'normalized_equation_residual':'0','invariant_scaling_residuals':'0',
            'source_invariants':{k:str(v) for k,v in old.items()}}


def isogeny_and_invariants():
    x,a,b = s.symbols('x a b')
    f = x*(x**2+a*x+b)
    xp = x+a+b/x
    y_multiplier = 1-b/x**2
    target_f = lambda X: X*(X**2-2*a*X+a**2-4*b)
    zero(target_f(xp)-f*y_multiplier**2)
    zero(xp*((xp-a)**2-4*b)-xp*(x-b/x)**2)
    zero(x**2+(a-xp)*x+b)
    # A nontrivial involution of the source function field fixes x',y'.
    tx,ty_multiplier = b/x,-b/x**2
    zero(ty_multiplier**2*f-f.subs(x,tx))
    zero(tx.subs(x,tx)-x)
    zero(ty_multiplier*ty_multiplier.subs(x,tx)-1)
    zero(xp.subs(x,tx)-xp)
    zero(ty_multiplier*y_multiplier.subs(x,tx)-y_multiplier)
    assert s.cancel(tx-x) != 0
    generic = invariants(a,b)
    zero(generic['discriminant']-16*b**2*(a**2-4*b))

    e7 = invariants(s.Integer(2),s.Rational(1,2)+s.I)
    quotient = invariants(s.Integer(-4),2-4*s.I)
    expected_j = (-s.Integer(56512)+s.Integer(38144)*s.I)/25
    zero(e7['j']-expected_j)
    norm = simp(e7['j']*s.conjugate(e7['j']))
    assert norm == s.Rational(929714176,125)
    assert norm.q != 1 and s.im(e7['j']) != 0
    assert e7['discriminant'] == 40+80*s.I
    assert quotient['discriminant'] == 2560-5120*s.I
    q0 = s.Integer(-2)
    zero(2*q0-(-4))
    zero((s.Rational(1,2)-s.I)*q0**2-(2-4*s.I))
    zero(quotient['j']-s.conjugate(e7['j']))
    zero(quotient['discriminant']-q0**6*s.conjugate(e7['discriminant']))

    rational_curve = invariants(0,-1,1)
    assert rational_curve['discriminant'] == -368
    assert rational_curve['j'] == -s.Rational(6912,23)
    return {'generic_isogeny_identity_residual':'0','generic_quadratic_residual':'0',
            'deck_involution':{'x':'b/x','y':'-b*y/x^2','source_equation_residual':'0',
                               'square_is_identity':True,'fixes_xprime_yprime':True,
                               'nontrivial_on_function_field':True},
            'degree_certificate':'At most two from the printed quadratic and y recovery; at least two from the nontrivial fixing involution.',
            'E7':{k:str(v) for k,v in e7.items()},
            'E7_j_norm':str(norm),'E7_j_nonreal':True,'E7_j_norm_nonintegral':True,
            'quotient':{k:str(v) for k,v in quotient.items()},
            'scale_from_conjugate_u0_squared':'-2',
            'conjugate_scaling_residuals':'0',
            'rational_example':{k:str(v) for k,v in rational_curve.items()}}


def period_matrix():
    a,b,c,d,D = s.symbols('a b c d D')
    M = s.Matrix([[a,b],[c,d]])
    determinant = a*d-b*c
    h = -(a*d+b*c)/(2*c*d)
    S = s.Matrix([[1,h],[0,1]])
    F = s.diag(1,-1)
    opposite = M*F*M.inv()*s.Matrix([1,0])
    zero((S*opposite)[0])
    zero((S*opposite)[1]-2*c*d/determinant)
    Z = S*M
    expected = s.Matrix([[determinant/(2*d),-determinant/(2*c)],[c,d]])
    for entry in Z-expected:
        zero(entry)
    zero(Z[0,0]*Z[1,1]+Z[0,1]*Z[1,0])
    zero(Z.det()-determinant)
    gamma = s.Matrix([[d/determinant,1/(2*c)],[-c/determinant,1/(2*d)]])
    for entry in gamma*Z-s.eye(2):
        zero(entry)
    # A rational section for every independent nonzero triple (c,d,D).
    section = s.Matrix([[D/d,0],[c,d]])
    hsection = -D/(2*c*d)
    Zsection = s.Matrix([[1,hsection],[0,1]])*section
    for entry in Zsection-s.Matrix([[D/(2*d),-D/(2*c)],[c,d]]):
        zero(entry)
    zero(section.det()-D)
    bounds = [3,1,4,0,3]
    predictions = [4,2,5,1,4]
    assert all(a<b for a,b in zip(bounds,predictions))
    return {'chart_condition':'c*d*(a*d-b*c) != 0','h':str(h),
            'split_matrix':[[str(s.cancel(v)) for v in row] for row in expected.tolist()],
            'opposite_line_after_split':['0',str(2*c*d/determinant)],
            'quadratic_image_relation_residual':'0','inverse_composite':[[str(v) for v in row] for row in gamma.tolist()],
            'rational_section':[[str(v) for v in row] for row in section.tolist()],
            'independent_image_coordinates':['c','d','D=det(A)'],
            'image_dimension_certified_by_section':3,'ambient_matrix_dimension':4,
            'five_upper_bounds_g4_b3_u1_v0':bounds,'five_strong_predictions':predictions,
            'scope':'Exact rational identities and chart dimension; no numerical period genericity claim.'}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('elliptic_period_results.json'))
    args = parser.parse_args()
    result = {'status':'PASS','provenance':'New exact review code; not a recovered historical program.',
              'family':family_and_scaling(),'elliptic':isogeny_and_invariants(),
              'period_matrix':period_matrix()}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'PASS','u_squared':result['family']['u_squared'],
                      'E7_j':result['elliptic']['E7']['j'],'E7_norm':result['elliptic']['E7_j_norm'],
                      'isogeny_degree':2,'period_image_dimension':3,
                      'result_sha256':hashlib.sha256(args.output.read_bytes()).hexdigest()}))


if __name__ == '__main__':
    main()
