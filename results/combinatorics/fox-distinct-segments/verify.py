"""Check the supplied matrix and compare small boards with unit-step enumeration."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from collections import Counter
import math
import os
from pathlib import Path
import subprocess
import tempfile

if not __debug__:
    raise RuntimeError("Enable assertions")
os.chdir(Path(__file__).parent)
parser=argparse.ArgumentParser()
parser.add_argument('--full',action='store_true')
args=parser.parse_args()

def direct(n):
    # Unit steps permit a run to keep growing even if its current length is used.
    totals=Counter()
    occupied={(0,0)}
    def walk(x,y,d,k,used,first):
        if (x,y)==(n,n):
            if k not in used: totals[first,len(used)+1]+=1
            return
        for direction in [(1,0),(0,1),(-1,0),(0,-1)]:
            dx,dy=direction
            p=x+dx,y+dy
            if p in occupied or not (0<=p[0]<=n and 0<=p[1]<=n):continue
            occupied.add(p)
            if d==direction:
                walk(*p,d,k+1,used,first)
            elif k not in used:
                walk(*p,direction,1,used|{k},first or k)
            occupied.remove(p)
    occupied.add((1,0))
    walk(1,0,(1,0),1,set(),0)
    return totals

previous=dict(tuple(map(int,x.split())) for x in Path('previous.txt').read_text().splitlines()
              if x.strip() and not x.startswith('#'))
previous[16]=96532352
def check(text,n):
    *lines,last=text.splitlines()
    assert len(lines)==n
    data=Counter()
    for i,line in enumerate(lines,1):
        a,b,*counts=line.split()
        assert a=='first' and int(b)==i and len(counts)==n
        for k,t in enumerate(counts,1):
            assert 0<=int(t)<=2**(k-1)*math.perm(n-1,k-1)
            if int(t):data[i,k]=int(t)
    total=2*sum(data.values())
    assert total==previous[n] and last==f'total {total}'
    if n<=8:assert direct(n)==data
    print(n,total,flush=True)
    return [sum(data[i,k] for i in range(1,n+1)) for k in range(1,n+1)]

def endpoint(n):
    rows=subprocess.check_output([alt,str(n)],text=True).splitlines()
    assert [int(r.split()[0]) for r in rows]==list(range(1,n+1))
    return [int(r.split()[1]) for r in rows]

assert sum(2**i*math.perm(16,i) for i in range(1,17))<2**64
saved=Path('table.txt').read_text()
print("side paths")
with tempfile.TemporaryDirectory() as d, ThreadPoolExecutor(max_workers=1) as pool:
    alt=Path(d)/'endpoint'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','endpoint.cpp','-o',alt],check=True)
    if args.full:
        full_check=pool.submit(endpoint,16)
    exe=Path(d)/'search'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','search.cpp','-o',exe],check=True)
    for n in list(range(1,16 if args.full else 9))+[16]:
        if args.full or n<16:
            text=subprocess.check_output([exe,str(n)],text=True,stderr=subprocess.DEVNULL)
            if n==16:assert text==saved
        else:text=saved
        columns=check(text,n)
        if n<=8:assert columns==endpoint(n)
        if n==16 and args.full:
            assert columns==full_check.result()
            print('Endpoint symmetry gives the same count for each of the 16 run counts.')
print("Full recomputation passed" if args.full else "Small boards and matrix verified")
