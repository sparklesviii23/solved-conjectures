"""Check stored tables. Add --full to regenerate every entry."""
import os,sys,math,subprocess,tempfile
from pathlib import Path
from functools import cache
if not __debug__: raise RuntimeError('Enable assertions')
os.chdir(Path(__file__).parent)
def brute(w,h):
    n=w*h
    edges=[sum(1<<j for j in range(n) if abs(i%w-j%w)+abs(i//w-j//w)==1) for i in range(n)]
    @cache
    def connected(s):
        x=s&-s
        while True:
            prev=x
            for i in range(n):
                if (x>>i)&1:x|=edges[i]&s
            if x==prev:return x==s
    @cache
    def partitions(s):
        if not s:return 1
        a=s&-s
        t=s^a
        z=0
        while True:
            if connected(t|a):z+=partitions(s^t^a)
            if t==0:return z
            t=(t-1)&(s^a)
    return partitions((1<<n)-1)
prev=dict(tuple(map(int,l.split(','))) for l in open('previous.csv'))
assert set(prev)==set(range(1,13)) and prev[1]==1
moduli=[2**k-1 for k in (63,62,61,59,55,53)]
assert math.lcm(*moduli)==math.prod(moduli)>2**312
values={(1,1):1}
for w in range(2,14):
    table=Path(f'{w}.txt').read_text().splitlines()
    assert len(table)==w
    for h,row in enumerate(table,1):
        a,b,v=row.split()
        assert int(a)==w and int(b)==h
        x=values[w,h]=int(v,16)
        assert 0<x<=2**(2*w*h-w-h)
        if w*h<=16:assert x==brute(w,h)
    if w<13:assert prev[w]==values[w,w]
entries=Path('reflect13.txt').read_text().splitlines()
assert len(entries)==13
for h,l in enumerate(entries,1):
    assert list(map(int,l.split()))==[13,h]+[values[13,h]%p for p in moduli]
assert int(Path('count.txt').read_text())==values[13,13]
print('13 by 13',values[13,13])
print('All stored widths checked, nonsquare tests and smaller published squares passed')
full='--full' in sys.argv
with tempfile.TemporaryDirectory() as td:
    for name in ('transfer','reflect'):
        prog=td+'/'+name
        subprocess.run(['c++','-std=c++17','-O3',name+'.cpp','-o',prog],check=True)
        for w in range(2,14 if full else 9):
            if name=='reflect' and w in (10,11,12):continue
            got=subprocess.check_output([prog,str(w)],stderr=subprocess.DEVNULL,text=True)
            if name=='transfer':
                assert got==Path(f'{w}.txt').read_text()
            else:
                assert len(got.splitlines())==w
                for h,row in enumerate(got.splitlines(),1):
                    assert list(map(int,row.split()))==[w,h]+[values[w,h]%p for p in moduli]
print('Full recomputation passed' if full else 'Small recomputation passed')
