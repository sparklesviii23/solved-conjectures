# Compare exact hdepth data (B-BC-1, n <= 3019) with floor(c0 n + c1).
import json,sys
C={'hI':(0.7842408178217176086,-0.94130650202227),'hJ':(0.7842408178217176086,-1.09593429011290),
   'hSI':(0.4381986761017090639,-0.63649498391647),'hSJ':(0.4381986761017090639,-0.99485445565711)}
rows=[json.loads(l) for f in ('../B-BC-1/hd2000.jsonl','../B-BC-1/hd4000.jsonl') for l in open(f)]
from fractions import Fraction
from decimal import Decimal,getcontext
getcontext().prec=40
lo=int(sys.argv[1]) if len(sys.argv)>1 else 200
for key,(c0,c1) in C.items():
    c0=Decimal(repr(c0)) ; c1=Decimal(repr(c1))
    bad=[];resid=[]
    for r in rows:
        n=r['n']
        if n<lo: continue
        x=c0*n+c1; h=r[key]
        # h should equal floor(x + E), E >= 0 small: record x - h (in (-1,0] if h = floor(x)+...)
        d=float(x-h)   # h = floor(x+E) <=> d in (-1-E, -E]
        resid.append((d,n))
        if not (-1<d<=0): bad.append((n,round(d,4)))
    ds=[d for d,_ in resid]
    print(key,'n>=%d'%lo,'#',len(ds),'mismatch with floor(c0 n+c1):',len(bad),bad[:8],' max(x-h)=%.4f (n=%d) min(x-h)=%.4f (n=%d)'%(max(resid)[0],max(resid)[1],min(resid)[0],min(resid)[1]))
