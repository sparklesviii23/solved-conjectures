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
RULE = 20
WIDTHS = [24, 25, 26, 27, 28, 29, 30, 31, 32]
EXPECTED = {
    24: [(1, 4, 41), (2, 16, 110), (4, 149, 2710), (5, 1, 12), (8, 3642, 66888), (16, 5, 120), (19, 1, 24), (24, 6, 50), (216, 2, 2)],
    25: [(1, 3, 51), (2, 3, 75), (4, 3, 75), (25, 2, 2), (53, 1, 25), (225, 2, 2)],
    26: [(1, 4, 66), (2, 7, 131), (4, 3, 78), (6, 1, 13), (8, 1, 26), (9, 1, 13), (18, 29, 741), (19, 1, 26), (26, 2, 2), (91, 2, 2), (143, 2, 2), (234, 2, 2)],
    27: [(1, 4, 82), (2, 8, 192), (4, 3, 81), (7, 1, 9), (22, 1, 9), (27, 2, 2), (243, 2, 2)],
    28: [(1, 6, 103), (2, 13, 257), (4, 3, 84), (14, 22, 56), (15, 1, 28), (28, 126, 594), (42, 2, 8), (168, 2, 2), (252, 2, 2)],
    29: [(1, 5, 117), (2, 11, 319), (4, 3, 87), (6, 1, 29), (14, 1, 29), (29, 4, 4), (40, 1, 29), (48, 1, 29), (261, 2, 2), (290, 2, 2)],
    30: [(1, 6, 136), (2, 22, 418), (4, 3, 90), (10, 1, 30), (15, 2, 2), (30, 18, 38), (50, 2, 6), (55, 2, 6), (60, 2, 2), (75, 2, 4), (270, 2, 2), (330, 2, 4)],
    31: [(1, 6, 156), (2, 15, 465), (4, 3, 93), (6, 1, 31), (22, 1, 31), (30, 1, 31), (31, 6, 6), (62, 2, 2), (279, 2, 2)],
    32: [(1, 8, 181), (2, 21, 549), (4, 9, 136), (8, 55, 752), (10, 1, 16), (16, 1152, 29378), (22, 1, 32), (26, 1, 8), (32, 6, 6), (36, 2, 16), (64, 2, 2), (288, 2, 2)]}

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
