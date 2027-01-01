"""Verify the stored ledgers, or repeat both transfers with --full."""
import argparse, os, subprocess, tempfile
from functools import lru_cache
from pathlib import Path
from math import gcd

def bound(mode,n):
    if mode=='f':
        return 1 << (n*n)
    a,b=2,1
    for _ in range(n):
        a,b=b,a+b
    return a**n

def moduli(mode,n,bits):
    m=(1<<bits)-1
    v=1
    result=[]
    while v<=bound(mode,n):
        if gcd(v,m)==1:
            v*=m
            result.append(m)
        m-=2
    return result

def restore(rows):
    v=0
    b=1
    for n,p,z in rows:
        assert 0<=z<p and gcd(p,b)==1
        v+=b*((z-v)*pow(b,-1,p)%p)
        b*=p
    return v,b


if not __debug__:
    raise RuntimeError("Run without -O")
os.chdir(Path(__file__).resolve().parent)
args=argparse.ArgumentParser(description=__doc__)
args.add_argument('--full',action='store_true')
opt=args.parse_args()

def brute(mode,n):
    near=[0]*(n*n)
    steps=[(1,1),(1,-1)] if mode=='f' else [(1,0),(0,1)]
    for i in range(n*n):
        r,c=divmod(i,n)
        for dr,dc in steps:
            if r+dr>=n: continue
            j=n*(r+dr)+(c+dc)%n
            near[i]|=1<<j
            near[j]|=1<<i
    @lru_cache(None)
    def count(s):
        if not s: return 1
        i=s.bit_length()-1
        t=s^(1<<i)
        return count(t)+count(t&~near[i])
    return count((1<<(n*n))-1)

with tempfile.TemporaryDirectory() as tmp:
    n=33
    m='w'
    known=dict(tuple(map(int,line.split())) for line in Path('previous.txt').read_text().splitlines())
    assert sorted(known)==list(range(1,n)) and known[1]==2
    for k in range(2,6): assert brute(m,k)==known[k]
    totals=[]
    for bits,src in [(31,'transfer'),(63,'scan')]:
        data=Path(src+'.txt').read_bytes()
        rows=[tuple(map(int,line.split())) for line in data.splitlines()]
        mods=moduli(m,n,bits)
        assert [(k,p) for k,p,z in rows]==[(n,p) for p in mods]
        total,product=restore(rows)
        assert 0<=total<=bound(m,n)<product
        assert all(total%p==z for k,p,z in rows)
        totals.append(total)
        print("A212270",bits,len(rows),'moduli, product bits',product.bit_length(),'bound bits',bound(m,n).bit_length(),flush=True)
        if opt.full:
            exe=Path(tmp)/src
            if not exe.exists():
                subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',src+'.cpp','-o',exe],check=True)
            def run(k,ps):
                return subprocess.check_output([exe,str(k),*map(str,ps)])
            p=mods[0]
            for k in range(2,n):
                assert tuple(map(int,run(k,[p]).split()))==(k,p,known[k]%p)
            print('  matched previous terms 2 through',n-1,'modulo',p,flush=True)
            assert run(n,mods)==data
            print('  regenerated all residues',flush=True)
    assert totals[0]==totals[1]==int(Path('count.txt').read_text())
    print("A212270",n,totals[0],flush=True)
