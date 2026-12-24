# Test: hdepth(path) = hdepth(cycle)  <=>  frac(c0 n + c1_path) >= delta, on the exact data n <= 3019.
import json
from decimal import Decimal as D, getcontext
getcontext().prec=40
rows=[json.loads(l) for f in ('../B-BC-1/hd2000.jsonl','../B-BC-1/hd4000.jsonl') for l in open(f)]
for name,(c0,c1p,c1c,kp,kc) in {'ideals':(D('0.7842408178217176086454608'),D('-0.94130650202226981158'),D('-1.0959342901129023167'),'hI','hJ'),
                     'quotients':(D('0.4381986761017090639070927'),D('-0.63649498391646594071'),D('-0.99485445565710793605'),'hSI','hSJ')}.items():
    delta=c1p-c1c
    for lo in (100,1000):
        dis=[];eq=0;N=0;pred=0
        for r in rows:
            n=r['n']
            if n<lo: continue
            x=c0*n+c1p; f=x-int(x)
            e=r[kp]==r[kc]; p=f>=delta; N+=1; eq+=e; pred+=p
            if e!=p: dis.append((n,float(min(abs(f-delta),f,1-f))))
        print(name,'n>=%d'%lo,'N=%d observed equal %.4f, predicate %.4f, 1-delta %.6f, disagreements %d, max dist to boundary %.4f'%(N,eq/N,pred/N,1-float(delta),len(dis),max([d for _,d in dis],default=0)))
