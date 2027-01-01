from math import factorial, isqrt, prod
from pathlib import Path
import os, shlex, subprocess, tempfile

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def recover(residues, bound):
    total=0
    modulus=1
    for p,r in residues:
        total+=modulus*((r-total)*pow(modulus,-1,p)%p)
        modulus*=p
    assert total<=bound<modulus
    assert all(total%p==r for p,r in residues)
    return total

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'tours'
        subprocess.run(shlex.split(os.environ.get('CXX','c++'))+
                       ['-O3','-std=c++17','tours.cpp','-o',str(exe)],check=True)
        data=subprocess.check_output([str(exe)],text=True)
    assert data==Path('table.txt').read_text()
    known=dict(tuple(map(int,l.split())) for l in Path('previous.txt').read_text().splitlines())
    rows=[tuple(map(int,l.split())) for l in data.splitlines()]
    primes={r[1] for r in rows}
    assert len(primes)==8 and all(map(prime,primes))
    assert len(rows)==48 and sorted(known)==list(range(2,7))
    for n in range(2,8):
        v=2*n
        m=n+(n%2==0)
        pairs=[]
        for i,p,z,reps,tuples,r in rows:
            if i!=n:continue
            assert 1<z<p and pow(z,m,p)==1 and prime(m)
            assert tuples==m**v and 0<reps<=tuples and 0<=r<p
            pairs.append((p,r))
        assert len(pairs)==8 and set(p for p,r in pairs)==primes
        bound=v*2**(v*(n-1))*(n-1)**(v-1)
        a=recover(pairs[:4],bound)
        assert a==recover(pairs[4:],bound)
        t,rem=divmod(a*factorial(n-2)**v,2*v)
        assert rem==0
        if n<7: assert known[n]==t
        print(n,'root sum',a,'undirected tours',t)

if __name__=='__main__': main()
