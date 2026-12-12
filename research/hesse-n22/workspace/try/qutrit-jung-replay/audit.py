"""Quick audit of the arithmetic and completeness of a full Python replay."""
import runpy,re
from pathlib import Path
from itertools import product
from random import Random
if not __debug__:
    raise RuntimeError("Run without -O")
p=Path(__file__).parent
ns=runpy.run_path(str(p/'check.py'))
q=ns['Q']
def test():
    g=Random(507)
    vals=[0,1,-1,q,-q,q//3,-(q//3),2*q,-2*q]+[g.randrange(-5*q,5*q) for _ in range(13)]
    intervals=[(a,b) for a,b in product(vals,repeat=2) if a<=b]
    for x,y in product(intervals,repeat=2):
        corners=[a*b for a,b in product(x,y)]
        assert ns['prod'](x,y)==(min(corners)//q,-(-max(corners)//q))
    print("PASS",len(intervals)**2,"corner products")
def complete(txt):
    rows=re.findall(r'^PASS \((\d+), (\d+), (\d+)\) (\d+) boxes',txt,re.M)
    expected={(j,0,1) for j in range(12)}|{(j,i,16) for i in range(16) for j in range(12,16)}
    jobs=[(int(j),int(i),int(m)) for j,i,m,n in rows]
    return (len(jobs)==len(expected) and set(jobs)==expected and
            all(int(n)>0 and int(n)%2==1 for j,i,m,n in rows) and
            sum(int(n) for j,i,m,n in rows)==25679192)
test()
txt=(p/'python42.log').read_text()
assert complete(txt)
assert not complete(txt.replace("PASS (15, 15, 16)","SKIP (15, 15, 16)"))
assert not complete(txt.replace("PASS (1, 0, 1)","PASS (0, 0, 1)"))
print("PASS 76 distinct tasks and two missing-task controls")
