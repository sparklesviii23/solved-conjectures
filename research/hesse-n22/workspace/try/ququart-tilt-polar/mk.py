from grid import *
from pathlib import Path
import subprocess
v=sys.argv[1]
dst=Path(sys.argv[2]);dst.mkdir(exist_ok=True)
bins=[(34,44),(44,52),(52,56),(56,60),(60,62),(62,63),(63,64),(64,65),(65,66),(66,68),(68,72),(72,76),(76,80),(80,88),(88,100)]
def build(a,b):
    fn=dst/f'{a.numerator}-{a.denominator}_{b.numerator}-{b.denominator}.json'
    if fn.exists():return
    first=[1,3,1,0][int(a*100)-62] if F('.62')<=a<F('.66') else -1
    for k in dict.fromkeys([first,-1,1,3,0,2,4,5]):
        g=cases(v,a,b,k) if k>=0 else Band(v,'.763',a,b,pgrid(8),sgrid(a,b,v,6))
        t=g.solve(verbose=False)
        print('FLOAT',v,a,b,k,t,flush=True)
        if t and t>1.e-7:
            g.export(path=fn)
            run=subprocess.run([sys.executable,'-IS','verify4.py','.763',str(fn)])
            if run.returncode==0:return
            fn.unlink()
    if b-a<F(1,200):raise ArithmeticError((v,a,b))
    h=(a+b)/2
    build(a,h);build(h,b)
for a,b in bins:build(F(a,100),F(b,100))
