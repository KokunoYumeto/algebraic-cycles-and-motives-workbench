"""Exact representation arithmetic only; not a geometric or monodromy proof."""
import json
import sympy as S
z,c=S.symbols("z c")
rows=[]
for trivial,nontrivial,fixed_euler in [(2,5,0),(0,6,729)]:
    poly=S.expand((1+z)**trivial*(1-z+z*z)**nontrivial)
    traces=[poly.coeff(z,i) for i in range(5)]
    dims=[S.binomial(12,i) for i in range(5)]
    trace_v=fixed_euler-traces[4]-2*sum((-1)**i*traces[i] for i in range(4))
    rank_v=3600*c-165
    rank_inv=S.simplify((rank_v+2*trace_v)/3)
    rank_chi=S.simplify((rank_v-trace_v)/3)
    assert S.simplify(rank_inv+2*rank_chi-rank_v)==0
    rows.append({"H1_trivial":trivial,"H1_each_nontrivial":nontrivial,"fixed_Euler_input":fixed_euler,"traces_H0_H4":[int(x) for x in traces],"trace_V_g":int(trace_v),"rank_invariant":str(rank_inv),"rank_each_character":str(rank_chi),"invariant_rank_after_one_fixed_center":str(rank_inv-1)})
print(json.dumps({"scope":"Exact character arithmetic; geometry and trace hypotheses are inputs.","cases":rows},indent=2))
