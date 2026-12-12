"""Cross-check shift, vertex and Bernstein arithmetic by direct reconstruction."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
from row import *
from copy import deepcopy
def check_table(data,record):
    o=Change(data)
    al,ah,tl,th=map(F,record['box'])
    n=0
    table=list(fast_inequalities(o,al,1))
    for k,(p,s,e,g) in enumerate(product([F(0),F(1,3)],[F(1),F(10)],[0,1],[0,1])):
        for seg in (0,1):
            P=table[k*10+5*seg:k*10+5*seg+5]
            r=F(4+k,25)
            x=(seg+r)/2;y=(1-x)*e;z=(1-x)*g
            w=[comb(4,j)*r**j*(1-r)**(4-j) for j in range(5)]
            basis=[sum(b*v for b,v in zip(w,col)) for col in zip(*P)]
            K=(10*s-1)/12;J=(10-s)/12
            g0=s*y
            main=[K-g0,J-z,g0-z-(1-x)*(s-1-K),z-g0+(1-x)*(s-1+J)]
            for j in range(1,4):
                t=F(j,3)
                for c,d,b in [(K,g0,z),(J,z,g0)]:
                    main.append(c-d+x*((c+b)*t*t-2*c*t))
            m=[a*b*c for a in [p,F(1,3)-p] for b in [x,1-x] for c in main]
            cap=(1-3*p)*(1-3*al)-9*al*p*x
            m.extend(cap*b*c for b in [x,1-x] for c in [s-1,10-s,g0,s*(1-x)-g0,z,1-x-z])
            assert basis[:-5]==[1,s,x,z]+m
            for ut,vt in [(F(0),F(1)),(F(2,7),F(3,5)),(F(1),F(0))]:
                # Reconstruct the transport value in actual a,T, including the trace penalty.
                a=al+ut*(ah-al);T=tl+vt*(th-tl)
                terms=[];c=F(0)
                for j,(u,C) in enumerate(linear(o,[al,ah,tl,th])):
                    k0,k1=divmod(j,2)
                    b=comb(2,k0)*ut**k0*(1-ut)**(2-k0)*vt**k1*(1-vt)**(1-k1)
                    terms.append(b*(dot(basis[-5:],u)-(1-al)*u[-1]))
                    c+=C*b
                assert c==o.C(a,T)
                penalty=((1-vt)*abs(tl-o.T)+vt*abs(th-o.T))*o.um
                assert sum(terms)==o.H(a,T,p,s,x,y,z)-(1-al-p)*penalty
                n+=1
    print('reference',o.A,'reconstructions',n,flush=True)
def reject(name,fn,*args):
    try:fn(*args)
    except AssertionError:print('rejected mutation',name,flush=True)
    else:raise AssertionError(name)
if __name__=='__main__':
    root=replay.ROOT
    table=json.loads((root/'cover325.json').read_text())
    for rec in table:check_table(load(root/rec['file']),rec)
    bad=deepcopy(table)
    bad[0]['box'][0]='1/1000'
    reject('gap',replay.validate,bad,F(13,4))
    bad=deepcopy(table[0])
    bad['lower'][0][0]='100'
    reject('row',check_row,load(root/bad['file']),bad)
    bad=deepcopy(table[-1])
    bad['lower'][-1][-1]='-1/100000'
    reject('negative multiplier',check_row,load(root/bad['file']),bad)
