# Compare exact beta^Q_k with the saddle-point model (real saddle + conjugate pair) at one n.
import sys,json
from exact import beta
from saddle import *
mp.mp.dps=30
mod=sys.argv[1]; n=int(sys.argv[2])
rows={json.loads(l)['n']:json.loads(l) for f in ('../B-BC-1/hd2000.jsonl','../B-BC-1/hd4000.jsonl') for l in open(f)}
Q=rows[n]['h'+mod]+1
G=g if mod in ('J','SJ') else (lambda w:1)
c=mp.mpf(Q)/n
def model(k):
    kap=mp.mpf(k)/n; wr,wc=saddles(c,kap); w=wc[0]
    A=lambda z: R(z)*G(z)/z
    Zc=-mp.exp(n*h(w,c,kap))*A(w)/mp.sqrt(2*mp.pi*n*h2(w,c,kap))  # orientation sign fixed against exact values
    if mod in ('I','J'):
        free=mp.binomial(n-Q+k-1,k); return free, 2*mp.re(Zc), free-2*mp.re(Zc)
    x=wr[0]; Zr=mp.exp(n*h(x,c,kap))*A(x)/mp.sqrt(2*mp.pi*n*h2(x,c,kap))
    return Zr, 2*mp.re(Zc), Zr+2*mp.re(Zc)
kc={'I':0.2396,'J':0.2396,'SI':0.1647,'SJ':0.1647}[mod]
for k in list(range(int(kc*n)-60,int(kc*n)+61,10))+[int(0.12*n),int(0.3*n)]:
    e=beta(mod,n,Q,k); a,bb,tot=model(k)
    print(k,'exact/main=%.6f'%float(mp.mpf(e)/a),' model/main=%.6f'%float(tot/a),' osc/main=%.4f'%float(bb/a))
