"""Test the local check against altered dual data."""
from pathlib import Path
import sys
src=Path(__file__).resolve().parent
sys.path.insert(0,str(src))
import check as c
def must_reject(label,fn):
    try:fn()
    except AssertionError:print("rejected",label)
    else:raise ValueError(label)
if __name__=="__main__":
    G,Y=c.json.load(c.gzip.open(src/'witness.gz'))
    T=c.json.load(c.gzip.open(src/'primal.gz'))
    K,J,W=c.gramians()
    c.gramians=lambda:(K,J,W)
    G0=[[0]*72 for _ in range(72)]
    must_reject("zero inverse",lambda:c.run(G0,Y))
    must_reject("zero contact correction",lambda:c.run(G,G0+G0[:9]))
    must_reject("zero input correction",lambda:c.input_check(G,K,J,G0))
    T[0][0]+=10**7
    must_reject("broken centering",lambda:c.input_check(G,K,J,T))
    print("PASS")
