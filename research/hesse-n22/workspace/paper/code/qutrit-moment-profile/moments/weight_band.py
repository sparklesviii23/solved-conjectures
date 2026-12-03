"""Exact all-trace, all-overlap certificate on bands of Parseval contact weights."""
from fractions import Fraction as F
from itertools import product
from math import comb
from pairs import polynomials, plus, variable_times, root_check, int_coeff, binverse

def verify(data):
    v=F(data['v'])
    knots=list(map(F,data['knots']))
    n=data['n']
    l,h=knots[0],knots[-1]
    assert 3<=n<=9 and 0<=l<=F(1,n)<=h<=F(1,3)
    assert len(knots)>=2 and all(a<b for a,b in zip(knots,knots[1:]))
    tab=[tuple(map(F,row)) for row in data['planes']]
    assert len(tab)==len(knots) and all(len(row)==5 and min(row[3:])>=0 for row in tab)
    raw,same,bx,by,U,V=polynomials(v)
    for t,(A,B,C,pos,neg) in zip(knots,tab):
        for w in (l,h):
            base=plus((w,U),(t,V),(1,(-A-(pos-neg)*w,-B,0,0)))
            gain=plus((w,by),(-t,bx),(1,(-C,0,0,0)))
            for poly in [base,plus((1,base),(1,gain),(-1,variable_times(gain)))]:
                assert root_check(int_coeff(poly),F(0),F(1)), (n,v,t,w)
    inv=binverse(3)
    min_slack=None
    for k in range(len(knots)-1):
        values=[]
        for j in range(4):
            z=F(j,3)
            t=(1-z)*knots[k]+z*knots[k+1]
            A,B,C,pos,neg=[(1-z)*a+z*b for a,b in zip(tab[k],tab[k+1])]
            lower=(1-t)*A+(F(1,3)-t)*B+C/3
            lower+=pos*(1-t)**2/(n-1)-neg*((l+h)*(1-t)-(n-1)*l*h)
            values.append(raw-v+3*v*same*t*t+3*lower)
        coeff=[sum(a*b for a,b in zip(row,values)) for row in inv]
        assert min(coeff)>0, (n,v,l,h,min(coeff))
        min_slack=min(coeff) if min_slack is None else min(min_slack,*coeff)
    print('All m and all E, v',v,'n',n,'contact weights c in',3*l,3*h,
          'row surplus above',F(int(min_slack*10**8),10**8),flush=True)
