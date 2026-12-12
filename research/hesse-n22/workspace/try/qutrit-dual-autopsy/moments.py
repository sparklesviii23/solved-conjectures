"""Read the unscaled multipliers. Unretained rows use the zero extension."""
import sys,gzip,json,collections,itertools
import fit,moment3 as m
import math
from fractions import Fraction as Q
def freeze(t):
    return tuple(map(freeze,t)) if isinstance(t,list) else t
for e in (fit.U4,fit.U3,fit.U3V,fit.U2V2,(4,0,0)):
    if e not in m.E:m.E.append(e)
def term(e,H,slot=0):
    return m.writefields(m.fields([(e,slot,H)]))
def dual(tag):
    data=json.load(gzip.open(tag+'.json.gz'))
    return {p['n']:{freeze(k):v for k,v in p['moments']} for p in data['layers']}
def value(d,w):
    return math.fsum(d[k]*v for k,v in w.items() if v)
def triple(d,e,H):
    return value(d[3],term(e,H))
def measurements(d):
    m0=triple(d,m.U,m.I)/504
    print("M (expect 1/84)",m0)
    print("total mass ∑ distinct, times s_i / M, conditional means")
    for e in sorted(m.E):
        try:a=triple(d,e,m.I)
        except KeyError:continue
        row=[str(e),f'{a/m0:9.4f}']
        for H in (m.I*m.xx,m.I*m.xx*m.xx,m.Y,m.I*m.det,m.I*m.det*m.det):
            try:row.append(f'{triple(d,e,H)/a:9.6f}')
            except KeyError:row.append('        .')
        print(*row)
    print("∑ u_i s_i marked E[u], E[u²], variance")
    u=triple(d,m.UU,m.I)/(504*m0)
    uu=triple(d,fit.U3,m.I)/(504*m0)
    print(u,uu,uu-u*u)
    print("∑ p_i² averaged", (triple(d,(1,2,0),m.I)/7+triple(d,fit.U3,m.I)/56)/(729*m0))
if __name__=="__main__":
    measurements(dual(sys.argv[1]))
