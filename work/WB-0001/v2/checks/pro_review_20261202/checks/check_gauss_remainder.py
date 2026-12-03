#!/usr/bin/env python3
"""Exact finite-field and cyclotomic checks of the Gauss-remainder formula.
GPT-6 Astra Pro (OpenAI), 2 December 2026. CC0.
New implementation after reading the submitted proof, not historical-code replay.
All character values lie in Z[z]/(1+z+...+z^(p-1)); no complex floats.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import time
import warnings

import sympy as sp
from sympy.utilities.exceptions import SymPyDeprecationWarning

warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)
HERE=Path(__file__).resolve().parent
T=sp.symbols('T')


class Cyclotomic:
    def __init__(self,p):
        self.p=p
        self.zero=(0,)*(p-1)
        self.one=(1,)+(0,)*(p-2)

    def frequency(self,counts):
        assert len(counts)==self.p
        return tuple(v-counts[-1] for v in counts[:-1])

    def add(self,a,b):return tuple(x+y for x,y in zip(a,b))
    def scale(self,a,n):return tuple(n*x for x in a)

    def mul(self,a,b):
        counts=[0]*self.p
        for i,x in enumerate(a):
            for j,y in enumerate(b):counts[(i+j)%self.p]+=x*y
        return self.frequency(counts)

    def power(self,a,n):
        answer=self.one
        while n:
            if n&1:answer=self.mul(answer,a)
            n>>=1
            if n:a=self.mul(a,a)
        return answer

    def conjugate(self,a):
        counts=[0]*self.p
        for i,x in enumerate(a):counts[-i%self.p]+=x
        return self.frequency(counts)


class Field:
    """Explicit F_p[X]/G with integer labels in the power basis."""
    def __init__(self,p,degree):
        self.p,self.degree,self.Q=p,degree,p**degree
        if degree==1:
            modulus=[0,1]
        else:
            for coefficients in itertools.product(range(p),repeat=degree):
                if coefficients[0]==0:continue
                expression=T**degree+sum(a*T**i for i,a in enumerate(coefficients))
                if sp.Poly(expression,T,modulus=p).is_irreducible:
                    modulus=list(coefficients)+[1]
                    break
            else:raise AssertionError('No irreducible polynomial')
        self.modulus=modulus
        vectors=[]
        for label in range(self.Q):
            digits=[]
            for _ in range(degree):digits.append(label%p);label//=p
            vectors.append(digits)
        def encode(v):return sum((a%p)*p**i for i,a in enumerate(v))
        self.add=[[encode([a+b for a,b in zip(x,y)]) for y in vectors] for x in vectors]
        self.neg=[encode([-a for a in x]) for x in vectors]
        self.mul=[]
        for x in vectors:
            row=[]
            for y in vectors:
                product=[0]*(2*degree-1)
                for i,a in enumerate(x):
                    for j,b in enumerate(y):product[i+j]+=a*b
                for power in range(len(product)-1,degree-1,-1):
                    coefficient=product[power]%p
                    for j in range(degree):product[power-degree+j]-=coefficient*modulus[j]
                row.append(encode(product[:degree]))
            self.mul.append(row)
        self.trace=[]
        for x in range(self.Q):
            value,conjugate=0,x
            for _ in range(degree):
                value=self.add[value][conjugate]
                conjugate=self.power(conjugate,p)
            assert value<p and conjugate==x
            self.trace.append(value)
        assert all(self.trace.count(a)==self.Q//p for a in range(p))
        self.chi=[]
        for x in range(self.Q):
            value=self.power(x,(self.Q-1)//2) if x else 0
            assert value in [0,1,p-1]
            self.chi.append(0 if x==0 else (1 if value==1 else -1))
        self.square=[self.mul[x][x] for x in range(self.Q)]
        self.square_trace=[self.trace[x] for x in self.square]

    def power(self,x,n):
        answer=1
        while n:
            if n&1:answer=self.mul[answer][x]
            n>>=1
            if n:x=self.mul[x][x]
        return answer

    def determinant_values(self,h,k):
        d0=d1=1
        coefficient=self.mul[self.square[h]][pow(4,-1,self.p)]
        if k==1:return d1,d0
        for _ in range(2,k+1):
            d0,d1=d1,self.add[d1][self.neg[self.mul[coefficient][d0]]]
        return d1,d0


def joint_tuple_counts(field,wanted):
    """Count tuples by (sum adjacent products, absolute trace of sum squares).

    State also retains the last coordinate. This does not use determinants,
    diagonalization, quadratic characters or the Gauss formula under test.
    """
    Q,p=field.Q,field.p
    states={(x,0,field.square_trace[x]):1 for x in range(Q)}
    answer={}
    for k in range(2,max(wanted)+1):
        next_states=defaultdict(int)
        for (last,cross,phase),count in states.items():
            for y in range(Q):
                key=(y,field.add[cross][field.mul[last][y]],(phase+field.square_trace[y])%p)
                next_states[key]+=count
        states=next_states
        if k in wanted:
            joint=[[0]*p for _ in range(Q)]
            for (last,cross,phase),count in states.items():joint[cross][phase]+=count
            assert sum(map(sum,joint))==Q**k
            if Q**k<=20000:
                brute=[[0]*p for _ in range(Q)]
                for values in itertools.product(range(Q),repeat=k):
                    cross=0
                    for x,y in zip(values,values[1:]):cross=field.add[cross][field.mul[x][y]]
                    phase=sum(field.square_trace[x] for x in values)%p
                    brute[cross][phase]+=1
                assert brute==joint
            answer[k]=joint
    return answer


def determinant_poly(p,k):
    d0=d1=sp.Poly(1,T,modulus=p)
    for _ in range(2,k+1):d0,d1=d1,d1-sp.Poly(pow(4,-1,p)*T*T,T,modulus=p)*d0
    return d1 if k else d0


def signed_cycles(p,k):
    """Frobenius on the anti-invariant H0 from irreducible closed points.

    Over a degree-d point its dth power is the quadratic character of
    D_(k-1) there, computed independently as a resultant norm in F_p.
    """
    polynomial=determinant_poly(p,k)
    previous=determinant_poly(p,k-1)
    assert sp.gcd(polynomial,polynomial.diff()).degree()==0
    # Poly.factor_list avoids the expression-wrapper ordering of FLINT nmods.
    lead,factors=polynomial.factor_list()
    cycles=[]
    characteristic=sp.Integer(1)
    for factor,multiplicity in factors:
        assert multiplicity==1
        factor=factor.monic()
        norm=int(sp.resultant(factor.as_expr(),previous.as_expr(),T))%p
        assert norm
        sign=1 if pow(norm,(p-1)//2,p)==1 else -1
        degree=factor.degree()
        cycles.append(dict(degree=degree,sign=sign,norm=norm,
                           factor_coefficients_low_to_high=[int(factor.nth(i))%p for i in range(degree+1)]))
        characteristic*=T**degree-sign
    characteristic=sp.Poly(sp.expand(characteristic),T)
    assert characteristic.degree()==k
    return cycles,[int(characteristic.nth(i)) for i in range(k+1)]


def check_field(field,ks):
    Q,p,degree=field.Q,field.p,field.degree
    ring=Cyclotomic(p)
    frequencies=[field.square_trace.count(i) for i in range(p)]
    gauss=ring.frequency(frequencies)
    assert ring.mul(gauss,ring.conjugate(gauss))==ring.scale(ring.one,Q)
    # Exact entries of Fourier K K*: depend only on row difference delta.
    for delta in range(Q):
        counts=[0]*p
        for y in range(Q):counts[field.trace[field.mul[delta][y]]]+=1
        assert ring.frequency(counts)==ring.scale(ring.one,Q if delta==0 else 0)
    conic_count=sum(field.add[field.add[field.mul[x][y]][x]][y]==0 for x in range(Q) for y in range(Q))
    assert conic_count==Q-1 and Q*conic_count-Q*Q==-Q
    joints=joint_tuple_counts(field,ks)
    cases=[]
    for k in ks:
        joint=joints[k]
        N=ring.frequency(joint[0])
        R=ring.add(ring.scale(N,Q),ring.scale(ring.power(gauss,k),-1))
        h_values=[]
        sum_quadratic=ring.zero
        char_sum=0
        degenerate_sum=0
        affine_points=0
        for h in range(Q):
            counts=[0]*p
            for cross,row in enumerate(joint):
                shift=field.trace[field.mul[h][cross]]
                for phase,count in enumerate(row):counts[(phase+shift)%p]+=count
            direct=ring.frequency(counts)
            determinant,minor=field.determinant_values(h,k)
            affine_points+=sum(square==determinant for square in field.square)
            if determinant:
                predicted=ring.scale(ring.power(gauss,k),field.chi[determinant])
            else:
                assert minor
                predicted=ring.scale(ring.power(gauss,k-1),Q*field.chi[minor])
                degenerate_sum+=field.chi[minor]
            assert direct==predicted
            if h:
                sum_quadratic=ring.add(sum_quadratic,direct)
                char_sum+=field.chi[determinant]
            else:
                assert determinant==1 and direct==ring.power(gauss,k)
            h_values.append(dict(h=h,determinant=determinant,leading_minor=minor,direct_character_sum=direct,
                                 predicted_character_sum=predicted,degenerate=(determinant==0)))
        assert R==sum_quadratic
        formula=ring.add(ring.scale(ring.power(gauss,k),char_sum),
                         ring.scale(ring.power(gauss,k-1),Q*degenerate_sum))
        assert R==formula
        polynomial=determinant_poly(p,k)
        squarefree=sp.gcd(polynomial,polynomial.diff()).degree()==0
        a=(-1)**(k//2)*pow(pow(4,-1,p),k//2,p)%p
        chi_a=field.chi[a]
        assert chi_a==(1 if pow(a,(p-1)//2,p)==1 else -1)**degree
        points_at_infinity=1+chi_a
        case=dict(p=p,extension_degree=degree,Q=Q,k=k,gauss_sum=gauss,
                  weighted_hypersurface_sum=N,remainder=R,determinant_character_sum=char_sum,
                  degenerate_minor_character_sum=degenerate_sum,squarefree=squarefree,
                  joint_tuple_counts=joint,tuple_count=Q**k,
                  brute_enumeration_crosscheck=(Q**k<=20000),h_values=h_values,outcome="PASS")
        if squarefree:
            curve_points=affine_points+points_at_infinity
            H1_trace=Q+1-curve_points
            assert char_sum==-H1_trace-chi_a-1
            cycles,V_characteristic=signed_cycles(p,k)
            V_trace=sum(c['degree']*c['sign']**(degree//c['degree']) for c in cycles if degree%c['degree']==0)
            assert V_trace==degenerate_sum
            gamma_power=ring.scale(gauss,-1)
            W_trace=ring.add(ring.scale(ring.power(gamma_power,k),H1_trace+1+chi_a),
                            ring.scale(ring.power(gamma_power,k-1),Q*V_trace))
            assert W_trace==ring.scale(R,-1)
            # Test twists with a nonsemisimple 2x2 Frobenius having eigenvalues 2,2.
            # Its degree-n trace is 2*2^n, independently of its Jordan entry.
            twist_trace=2*2**degree
            twisted_remainder=ring.scale(R,twist_trace**k)
            assert ring.scale(W_trace,twist_trace**k)==ring.scale(twisted_remainder,-1)
            case.update(curve_affine_points=affine_points,curve_infinity_points=points_at_infinity,
                        curve_total_points=curve_points,H1_trace=H1_trace,H1_dimension=k-2,
                        V_signed_cycles=cycles,V_characteristic_polynomial_low_to_high=V_characteristic,
                        V_trace=V_trace,V_dimension=k,W_dimension=2*k,W_trace=W_trace,
                        twist_trace=twist_trace,twisted_remainder=twisted_remainder)
        cases.append(case)
    return dict(p=p,degree=degree,Q=Q,modulus_low_to_high=field.modulus,
                trace_map=field.trace,gauss_sum=gauss,gauss_norm_squared=Q,
                Fourier_identity="K K*=Q I, all row differences checked exactly",
                conic_count=conic_count,conic_remainder=-Q,cases=cases)


def main():
    started=time.monotonic()
    definitions=[(3,1,[2,4,6,8]),(5,1,[2,4,6,8]),(7,1,[2,4,6,8]),
                 (11,1,[2,4,6,8]),(13,1,[2,4,6,8]),(3,2,[2,4,6,8]),
                 (5,2,[2,4,6]),(3,3,[2,4,6,8]),(7,2,[2,4,6]),(3,4,[2,4,6])]
    fields=[]
    for p,degree,ks in definitions:
        fields.append(check_field(Field(p,degree),ks))
        print('F_%d, k=%s: PASS'%(p**degree,ks),flush=True)
    index={(x['p'],x['degree']):x for x in fields}
    lifting=[]
    for data in fields:
        p,degree=data['p'],data['degree'];ring=Cyclotomic(p)
        for base_degree in [d for d in range(1,degree+1) if degree%d==0 and (p,d) in index]:
            n=degree//base_degree
            gamma=ring.scale(tuple(index[p,base_degree]['gauss_sum']),-1)
            predicted=ring.scale(ring.power(gamma,n),-1)
            assert predicted==tuple(data['gauss_sum'])
            lifting.append(dict(p=p,base_q=p**base_degree,n=n,E=p**degree,
                                equality="g_E=-gamma_base^n",outcome="PASS"))
    curve_polynomials=[]
    for p,k in [(3,2),(3,4),(3,6),(7,4)]:
        dimension=k-2
        traces=[]
        for degree in range(1,dimension+1):
            data=index[p,degree]
            case=next(x for x in data['cases'] if x['k']==k)
            traces.append(case['H1_trace'])
        coefficients=[Fraction(1)]
        for j in range(1,dimension+1):
            coefficients.append(-sum(coefficients[j-i]*traces[i-1] for i in range(1,j+1))/j)
        assert all(x.denominator==1 for x in coefficients)
        coefficients=[int(x) for x in coefficients]
        assert coefficients[-1]==p**(dimension//2)
        for i in range(dimension+1):
            assert Fraction(coefficients[i])==Fraction(p)**(i-dimension//2)*coefficients[dimension-i]
        curve_polynomials.append(dict(p=p,k=k,H1_traces=traces,
                                      characteristic_coefficients_high_to_low=coefficients,outcome="PASS"))
    cases=[c for f in fields for c in f['cases']]
    result=dict(date="2026-12-02",reviewer="GPT-6 Astra Pro (OpenAI); separate mode/effort not exposed",
                provenance="New exact implementation; no original code replay claimed",
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sympy_version=sp.__version__,
                method="Independent tuple-count DP and small brute enumeration; exact cyclotomic characters; independent closed-point norm model of V_k",
                field_count=len(fields),case_count=len(cases),squarefree_W_cases=sum(c['squarefree'] for c in cases),
                quadratic_form_sums_checked=sum(c['Q'] for c in cases),
                brute_enumeration_cases=sum(c['brute_enumeration_crosscheck'] for c in cases),
                Frobenius_gauss_lifting_checks=lifting,curve_characteristic_polynomials=curve_polynomials,
                fields=fields,outcome="PASS",elapsed_seconds=time.monotonic()-started)
    (HERE/'gauss_remainder_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:result[key] for key in ['outcome','field_count','case_count','squarefree_W_cases',
                                               'quadratic_form_sums_checked','brute_enumeration_cases','elapsed_seconds','source_sha256']}))


if __name__=='__main__':main()
