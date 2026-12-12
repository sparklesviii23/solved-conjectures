"""Run from an empty directory with python3 -IS /.../replay.py [workers]."""
from pathlib import Path
import sys,json
from fractions import Fraction as F
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
import cert,tables

TARGET=F(29,40)
if not __debug__:raise RuntimeError('Assertions required')
@lru_cache(None)
def rule(name):
    v,T=cert.load(ROOT/name)
    assert v==TARGET and len(T)==36 and all(isinstance(t,F) for t in T)
    return T
def test(path):
    data=json.loads(path.read_text())
    assert F(data['v'])==TARGET and type(data['scale']) is int and data['scale']>0
    return tables.verify(data,rule(data["file"]))
def gaps(rows):
    reach=F(11,100)
    assert reach<=1/(3/(1-TARGET)-2)
    for v,l,h,*_ in sorted(rows):
        assert v==TARGET and 0<l<h<=1
        if l>reach:yield reach,l
        reach=max(reach,h)
    if reach<1:yield reach,F(1)
def main():
    files=sorted((ROOT/'bands').glob('*.json'))
    with ProcessPoolExecutor(max_workers=int(sys.argv[1]) if len(sys.argv)>1 else 4) as pool:
        rows=list(pool.map(test,files))
    missing=list(gaps(rows))
    assert not missing,missing
    print('Exact coverage at',TARGET,'bands',len(rows),'cells',sum(r[3] for r in rows),'pair vertices',sum(r[4] for r in rows))
if __name__=='__main__':main()
