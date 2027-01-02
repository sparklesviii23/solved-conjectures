"""Cross-check the [1,4] numerator polynomials and signs without integer packing."""
import json
from pathlib import Path
from math import comb
from interval import inputs, transformed, point, sigs, add, scale, mul, matmul
from audit import literal

def at(p,t):
    y=0
    for a in reversed(p):y=y*t+a
    return y

def sum_exact(rows,weights):
    items=[(rows[i],c) for i,c in weights]
    s=[0]*len(items[0][0])
    for row,c in items:
        assert len(row)==len(s) and c>0
        for i,k in enumerate(row):s[i]+=c*k
    return s

def compare(left,right,raw,corr,Z,spins):
    a,x,g=left
    b,y,h=right
    common=((512+a)*(512+b))**8
    for j in range(41):
        p=a+j*b
        q=512*(1+j)
        power=[p**k*q**(16-k) for k in range(17)]
        norm=10**14*(1+j)*q**8*common
        # Independently evaluate f=(1+lambda)^d times the linear interpolation
        # of f(endpoint)/(1+endpoint)^d. Multiply through by norm.
        def interp(v,w,d):
            l=(common//((512+a)**d))*v
            r=(common//((512+b)**d))*w
            return (l+j*r)*(512*(p+q))**d*q**(8-d)
        z=sum(c*p**k*q**(15-k) for k,c in enumerate(Z))
        first=sum(k*c*p**k*q**(15-k) for k,c in enumerate(Z))
        params=[first*norm,30*z*norm]+[30*z*interp(v,w,2) for v,w in zip(x,y)]
        for idx,terms in enumerate(spins):
            literal_value=sum(c*params[t]*power[k] for t,k,c in terms)
            assert len(raw[idx])<=41 and at(raw[idx],j)==literal_value
            correction=0
            for d in range(5):
                coefficient=interp(g[idx][d],h[idx][d],8)
                correction+=coefficient*(p*(2*q+p))**d*q**(16-2*d)
            assert len(corr[idx])<=41 and at(corr[idx],j)==30*z*correction

def main():
    if not __debug__:raise RuntimeError('Assertions required')
    knots=[point(v) for v in json.loads(Path(__file__).with_name('interval.json').read_text())]
    Z,basis,empty,chords,contacts=inputs()
    spins=[]
    for s in sigs:
        row=[]
        for i in range(17):
            v=literal(s,[[int(i==j)] for j in range(17)])
            row.extend((i,k,c) for k,c in enumerate(v) if c)
        spins.append(row)
    for left,right in zip(knots,knots[1:]):
        raw,corr,p,q,r=transformed(left,right,Z,basis)
        compare(left,right,raw,corr,Z,spins)
        for s,w in chords:
            assert min(add(corr[s],sum_exact(raw,w)))>0
        h=[sum_exact(raw,w) for w in empty]
        for t in (5,6,7):
            rows={(k,s):mul(v,mul(p[k],q[t-k])) for s,v in enumerate(h) for k in range(t+1)}
            for count,hm,patterns in contacts:
                if count==t:
                    for m,row in hm.items():
                        if m:assert min(sum_exact(rows,row))>0
        print('Checked through',right[0],'/ 512',flush=True)
    print('All degree-40 identities and all packed signs confirmed by direct arithmetic.')
if __name__=='__main__':main()
