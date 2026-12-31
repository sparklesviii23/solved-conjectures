"""Check the exact count or repeat both finite transfers with --full."""
import os
import re
import subprocess
import tempfile
from math import gcd, isqrt
from pathlib import Path
import sys

def load(path):
    data = [list(map(int,l.split())) for l in Path(path).read_text().splitlines()]
    assert len(set(d[0] for d in data))==1
    return data[0][0], [(p,a) for _,p,a in data]

def reconstruct(records,bound):
    t,mod=0,1
    for p,a in records:
        assert 0<=a<p and 2<p<(1<<31) and p%2==1 and all(p%d!=0 for d in range(3,isqrt(p)+1,2))
        assert gcd(p,mod)==1
        t+=mod*(((a-t)*pow(mod,-1,p))%p)
        mod*=p
    assert t<=bound<mod
    assert all(t%p==a for p,a in records)
    print(f'{len(records)} coprime primes, {mod.bit_length()}-bit product, upper bound {bound.bit_length()} bits')
    print(f'{t} ({len(str(t))} digits)')
    return t

def strip(width,height):
    masks = [i for i in range(1<<width) if i & (i>>1)==0]
    v = [1]*len(masks)
    for _ in range(height-1):
        v = [sum(a for x,a in zip(masks,v) if not x&b) for b in masks]
    return sum(v)


HERE = Path(__file__).resolve().parent
NAME, N, ALT, SYMBOL = ('hs', 40, 'hs_wrap', 'hard')
DATA = HERE / f'{NAME}{N}.txt'

def check():
    file = DATA
    n,records = load(file)
    assert n==40
    # Removing the three seams between four 10-by-40 strips can only
    # enlarge the collection of independent sets.
    bound=strip(10,n)**4
    value=reconstruct(records,bound)
    check=Path(file).with_name('check40.txt')
    k,a=map(int,check.read_text().split())
    assert k==n and value%(1<<64)==a
    print('Second recursion with all forty rows agrees modulo 2^64.')
    proof = (HERE / 'Proof.lean').read_text()
    block = proof.split(f'def {SYMBOL}Residues : Ledger := [',1)[1].split(']',1)[0]
    assert [(int(p),int(a)) for p,a in re.findall(r'\((\d+), (\d+)\)',block)] == records
    assert proof.split(f'def {SYMBOL}Count : Nat :=',1)[1].split()[0] == str(value)
    assert (HERE / 'count.txt').read_text().strip() == str(value)

def replay():
    compiler = os.environ.get('CXX','c++')
    workers = os.environ.get('THREADS','4')
    assert 1 <= int(workers) <= 16
    with tempfile.TemporaryDirectory() as work:
        binaries=Path(work)
        for prog in (NAME,ALT):
            subprocess.run([compiler,'-std=c++17','-pthread','-O3',HERE/(prog+'.cpp'),
                            '-o',binaries/prog],check=True)
        primes = [str(p) for p,_ in load(DATA)[1]]
        primary = subprocess.check_output([binaries/NAME,str(N),workers,*primes])
        assert primary == DATA.read_bytes()
        print('Recomputed', DATA.name, flush=True)
        args = ['40',workers]
        other = subprocess.check_output([binaries/ALT,*args])
        assert other == (HERE/f'check{N}.txt').read_bytes()
        print('Independent sweep matches',f'check{N}.txt',flush=True)
        low = 9
        anchors = (HERE/f'anchors_{NAME}.txt').read_text().splitlines()
        assert len(anchors) == N-low
        for i,line in enumerate(anchors,low):
            n,p,r = map(int,line.split())
            assert n == i and p == 2147483647
            out = subprocess.check_output([binaries/NAME,str(i),workers,str(p)],
                                           stderr=subprocess.DEVNULL,text=True)
            assert out.strip() == line
        print(f'Sides {low} through {N-1} agree with previous counts modulo {p}.')

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    if sys.argv[1:] not in ([],['--full']):
        raise SystemExit('Usage: python3 verify.py [--full]')
    check()
    if sys.argv[1:]:
        replay()
    else:
        print('Saved residues checked. Use --full for a complete regeneration.')
