"""Reconstruct every listed orbit directly. The full check also repeats the census."""
import argparse
import collections
import math
import os
from pathlib import Path
import subprocess
import tempfile

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
os.chdir(Path(__file__).parent)
RULE = 110
WIDTHS = [35, 36, 37, 38]
EXPECTED = {
    35: [(1, 1, 1), (5, 2, 70), (7, 15, 525), (14, 1, 1), (105, 1, 1), (350, 21, 21), (525, 1, 1), (595, 1, 1), (1050, 1, 1), (2065, 1, 1), (2205, 1, 1), (3920, 1, 1)],
    36: [(1, 1, 1), (2, 1, 2), (3, 1, 3), (7, 7, 225), (9, 3, 8), (18, 1, 2), (27, 4, 8), (54, 225, 450), (60, 3, 18), (72, 2, 8), (81, 1, 2), (162, 1, 2), (180, 7, 13), (1584, 1, 1)],
    37: [(1, 1, 1), (7, 50, 1850), (37, 1, 1), (555, 6, 6), (1369, 1, 1), (4403, 1, 1)],
    38: [(1, 1, 1), (7, 10, 380), (19, 1, 2), (57, 367, 734), (76, 12, 24), (95, 4, 8), (190, 9, 17), (228, 8, 14), (285, 10, 19), (342, 1, 1), (798, 1, 2), (1064, 1, 1), (2166, 1, 2), (6270, 1, 1), (10260, 1, 1)]}

def local(w):
    # The low bit is the leftmost input in the labelled coordinate convention.
    if RULE == 20:
        return (20 >> bin(w).count('1')) & 1
    j = ((w & 1) << 2) + (w & 2) + (w >> 2)
    return (RULE >> j) & 1

R = 2 if RULE == 20 else 1
lookup = [sum(local((w >> j) & ((2 << (2*R))-1)) << j for j in range(8))
          for w in range(1 << (8+2*R))]

def step(x, n):
    t = (x << R) | (x >> (n-R)) | ((x & ((1<<R)-1)) << (n+R))
    y = 0
    for j in range(0,n,8):
        y |= lookup[(t >> j) & (len(lookup)-1)] << j
    return y & ((1<<n)-1)

def direct(n):
    seen = set()
    counts = collections.Counter()
    for x in range(1<<n):
        path = {}
        while x not in seen:
            path[x] = len(path)
            seen.add(x)
            x = step(x,n)
        if x in path:
            counts[len(path)-path[x]] += 1
    return counts

def check(raw,n):
    *lines,last = raw.splitlines()
    fields = last.split()
    assert fields[::2] == ['width','classes','deepest','labelled_cycles','periodic_words','maximum','witness']
    classes = sum(1 << math.gcd(n,j) for j in range(n))//n
    assert int(fields[1]) == n and int(fields[3]) == classes
    mask = (1<<n)-1
    phases = set()
    labelled = collections.Counter()
    quotient = collections.Counter()
    witnesses = {}
    for line in lines:
        tag,q,m,p,w = line.split()
        q,m,p,x = int(q),int(m),int(p),int(w,16)
        assert tag == "cycle" and 0 <= x <= mask and 1 <= q <= p
        assert m>0 and n%m==p%q==(q*m)%p==0
        rotations = {((x << j) | (x >> (n-j))) & mask for j in range(n)}
        assert min(rotations)==x and len(rotations)==m
        y=x
        for t in range(1,p+1):
            if t<=q:
                rep=min(((y << j)|(y >> (n-j))) & mask for j in range(n))
                assert rep not in phases
                phases.add(rep)
            y=step(y,n)
            assert (y==x)==(t==p)
            if t<=q:
                assert (y in rotations)==(t==q)
        quotient[p]+=1
        labelled[p]+=q*m//p
        witnesses[x]=p
    assert max(labelled)==witnesses[int(fields[-1],16)]==int(fields[11])
    total=sum(labelled.values())
    words=sum(k*v for k,v in labelled.items())
    assert total==int(fields[7]) and words==int(fields[9])
    if n<=14:
        assert labelled==direct(n)
    data=[(p,quotient[p],labelled[p]) for p in sorted(labelled)]
    if n in EXPECTED:
        assert data==EXPECTED[n]
    print(n,classes,len(lines),total,words,len(labelled),max(labelled),flush=True)
    return len(labelled) if RULE==110 else max(labelled)

def repeat(n,tmp):
    exe=Path(tmp)/'scan'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-DWIDTH='+str(n),
                    'census.cpp','-o',str(exe)],check=True)
    return subprocess.check_output([exe],stderr=subprocess.DEVNULL,text=True)

parser=argparse.ArgumentParser()
parser.add_argument('--full',action='store_true')
args=parser.parse_args()
prior=dict(tuple(map(int,x.split())) for x in Path('previous.txt').read_text().splitlines()
           if x.strip() and not x.startswith('#'))
print('width classes quotient_cycles labelled_cycles periodic_words distinct_periods maximum')
with tempfile.TemporaryDirectory() as temp:
    for n in range(6, min(max(prior),23 if args.full else 14)+1):
        assert check(repeat(n,temp),n)==prior[n]
    for n in WIDTHS:
        saved=Path(f'width{n}.txt').read_text()
        if args.full:
            assert repeat(n,temp)==saved
        check(saved,n)
print("Full census reproduced" if args.full else "Cycle records and small widths verified")
