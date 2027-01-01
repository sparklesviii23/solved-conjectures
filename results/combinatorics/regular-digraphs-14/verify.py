# Direct cell-orbit calculation. No use of the gcd formulas from the solver.
from collections import Counter
from itertools import combinations_with_replacement, product
from math import factorial, prod, gcd
from pathlib import Path
import hashlib, os, shlex, subprocess, tempfile

def partitions(n,lo=1):
    if n==0:
        yield ()
    for k in range(lo,n+1):
        for p in partitions(n-k,k):
            yield (k,)+p

def z(p):
    return prod(k**m*factorial(m) for k,m in Counter(p).items())

def direct(mode,p,k,legs):
    # Build labeled cycles. Each coordinate records the degree at one representative.
    sizes=p+(1,)*legs
    d=(k,)*len(p)+(1,)*legs
    perm=[]
    reps=[]
    for a in sizes:
        s=len(perm)
        reps.append(s)
        perm.extend(range(s+1,s+a))
        perm.append(s)
    n=len(perm)
    directed=mode in ('directed','binary','parallel','both')
    ordered=directed or mode=='dual'
    if directed: d=d+d
    cells=set(product(range(n),repeat=2) if ordered else combinations_with_replacement(range(n),2))
    if mode in ('directed','parallel'):
        cells.difference_update((a,a) for a in range(n))
    orbits=[]
    while cells:
        i,j=min(cells)
        row=[0]*n
        col=[0]*n
        while (i,j) in cells:
            cells.remove((i,j))
            row[i]+=1
            if directed: col[j]+=1
            if not ordered and (mode=='legs' or i!=j): row[j]+=1
            if mode=='dual':
                i,j=perm[j],i
            else:
                i,j=perm[i],perm[j]
                if not ordered and j<i: i,j=j,i
        v=tuple(row[x] for x in reps)
        if directed: v+=tuple(col[x] for x in reps)
        assert any(v)
        orbits.append(v)
    # Multiply the geometric or binary factors one at a time in a truncated ring.
    counts={(0,)*len(d):1}
    for v in orbits:
        after=counts.copy()
        for u,w in counts.items():
            a=u
            while True:
                a=tuple(x+y for x,y in zip(a,v))
                if any(x>y for x,y in zip(a,d)): break
                after[a]=after.get(a,0)+w
                if mode not in ('legs','parallel','both'): break
        counts=after
    return counts.get(d,0)

def compile_counter(tmp):
    exe=Path(tmp)/'counter'
    cmd=shlex.split(os.environ.get('CXX','c++'))+['-std=c++17','-O3']
    prefix=os.environ.get('GMP_PREFIX','/opt/homebrew')
    if Path(prefix,'include','gmpxx.h').exists():
        cmd+=['-isystem',str(Path(prefix,'include')),'-L'+str(Path(prefix,'lib'))]
    subprocess.run(cmd+['count.cpp','-lgmpxx','-lgmp','-o',str(exe)],check=True)
    return str(exe)

def replay(mode,cases,exe):
    request=''.join('%s %s %s\n'%t for t in cases)
    data=subprocess.check_output([exe,mode],input=request,text=True)
    lines=iter(data.splitlines())
    for n,k,legs in cases:
        assert next(lines)==f'Case {n} {k} {legs}'
        expected=set(partitions(n))
        rows=Counter()
        mass=Counter()
        digest=hashlib.sha256()
        controls=0
        while True:
            line=next(lines)
            if line.startswith('Total '): break
            digest.update((line+'\n').encode())
            name,y=line.split()
            p=tuple(reversed(list(map(int,name.split(','))))) if name!='-' else ()
            expected.remove(p)
            a=int(y)
            assert a>=0
            if mode!='orient' and (n<=4 or len(p)<=2):
                assert a==direct(mode,p,k,legs),(n,p,k,legs)
                controls+=1
            w,r=divmod(factorial(n),z(p))
            assert r==0
            mass[len(p)]+=w
            rows[len(p)]+=a*w
        assert not expected and sum(mass.values())==factorial(n)
        value,rem=divmod(sum(rows.values()),factorial(n))
        assert not rem and line==f'Total {value}'
        yield (mode,n,k,legs),value,mass,rows,controls,digest.hexdigest()
    assert next(lines,None) is None

CASES={'directed': [(1, 0, 0), (2, 0, 0), (3, 0, 0), (4, 0, 0), (5, 0, 0), (6, 0, 0), (7, 0, 0), (8, 0, 0), (9, 0, 0), (10, 0, 0), (11, 0, 0), (12, 0, 0), (13, 0, 0), (14, 0, 0), (3, 1, 0), (4, 1, 0), (5, 1, 0), (6, 1, 0), (7, 1, 0), (8, 1, 0), (9, 1, 0), (10, 1, 0), (11, 1, 0), (12, 1, 0), (13, 1, 0), (14, 1, 0), (5, 2, 0), (6, 2, 0), (7, 2, 0), (8, 2, 0), (9, 2, 0), (10, 2, 0), (11, 2, 0), (12, 2, 0), (13, 2, 0), (14, 2, 0), (7, 3, 0), (8, 3, 0), (9, 3, 0), (10, 3, 0), (11, 3, 0), (12, 3, 0), (13, 3, 0), (14, 3, 0), (9, 4, 0), (10, 4, 0), (11, 4, 0), (12, 4, 0), (13, 4, 0), (14, 4, 0), (11, 5, 0), (12, 5, 0), (13, 5, 0), (14, 5, 0), (13, 6, 0), (14, 6, 0)]}
TARGETS=[('directed', 14, 0, 0), ('directed', 14, 1, 0), ('directed', 14, 2, 0), ('directed', 14, 3, 0), ('directed', 14, 4, 0), ('directed', 14, 5, 0), ('directed', 14, 6, 0)]

def controls(d):
    def check(seq,values):
        total=0
        for line in Path('previous.txt').read_text().splitlines():
            key,n,x=line.split()
            if key==f'A{seq:06}':
                assert values[int(n)]==int(x),(key,n)
                total+=1
        assert total
        print(f'A{seq:06}',total,'reference values agree')
    def row(n):
        return [d['directed',n,min(k,n-1-k),0] for k in range(n)]
    check(350910,[1]+[x for n in range(1,11) for x in row(n)])
    check(350911,[1]+[sum(row(n)) for n in range(1,15)])
    for k in range(2,7):
        check(219887+k,[row(n)[k] if n>k else 0 for n in range(15)])
    for n in range(12,15): print('Row',n,'sum',sum(row(n)))


def main():
    if not __debug__: raise RuntimeError('Enable assertions')
    checked=0
    table=['model n degree legs orbits sha256_of_fixed_point_rows']
    classes=['model n degree legs cycles permutations weighted_fixed_points']
    result={}
    with tempfile.TemporaryDirectory() as tmp:
        exe=compile_counter(tmp)
        for model,cases in CASES.items():
            for case,value,mass,rows,tests,digest in replay(model,cases,exe):
                result[case]=value
                checked+=tests
                line=' '.join(map(str,case))
                table.append(f'{line} {value} {digest}')
                if case in TARGETS:
                    for m in sorted(mass):
                        classes.append(f'{line} {m} {mass[m]} {rows[m]}')
                    print(line,value)
    assert Path('table.txt').read_text().splitlines()==table
    assert Path('classes.txt').read_text().splitlines()==classes
    controls(result)
    print('Burnside sums',len(table)-1,'direct cell-orbit checks',checked)

if __name__=='__main__': main()
