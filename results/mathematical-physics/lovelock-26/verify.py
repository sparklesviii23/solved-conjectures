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

CASES={'directed': [(0, 2, 0), (1, 2, 0), (2, 2, 0), (3, 2, 0), (4, 2, 0), (5, 2, 0), (6, 2, 0), (7, 2, 0), (8, 2, 0), (9, 2, 0), (10, 2, 0), (11, 2, 0), (12, 2, 0), (13, 2, 0), (14, 2, 0), (15, 2, 0), (16, 2, 0), (17, 2, 0), (18, 2, 0), (19, 2, 0), (20, 2, 0), (21, 2, 0), (22, 2, 0), (23, 2, 0), (24, 2, 0), (25, 2, 0), (26, 2, 0)], 'binary': [(0, 2, 0), (1, 2, 0), (2, 2, 0), (3, 2, 0), (4, 2, 0), (5, 2, 0), (6, 2, 0), (7, 2, 0), (8, 2, 0), (9, 2, 0), (10, 2, 0), (11, 2, 0), (12, 2, 0), (13, 2, 0), (14, 2, 0), (15, 2, 0), (16, 2, 0), (17, 2, 0), (18, 2, 0), (19, 2, 0), (20, 2, 0), (21, 2, 0), (22, 2, 0), (23, 2, 0), (24, 2, 0), (25, 2, 0), (26, 2, 0)], 'parallel': [(0, 2, 0), (1, 2, 0), (2, 2, 0), (3, 2, 0), (4, 2, 0), (5, 2, 0), (6, 2, 0), (7, 2, 0), (8, 2, 0), (9, 2, 0), (10, 2, 0), (11, 2, 0), (12, 2, 0), (13, 2, 0), (14, 2, 0), (15, 2, 0), (16, 2, 0), (17, 2, 0), (18, 2, 0), (19, 2, 0), (20, 2, 0), (21, 2, 0), (22, 2, 0), (23, 2, 0), (24, 2, 0), (25, 2, 0), (26, 2, 0)], 'both': [(0, 2, 0), (1, 2, 0), (2, 2, 0), (3, 2, 0), (4, 2, 0), (5, 2, 0), (6, 2, 0), (7, 2, 0), (8, 2, 0), (9, 2, 0), (10, 2, 0), (11, 2, 0), (12, 2, 0), (13, 2, 0), (14, 2, 0), (15, 2, 0), (16, 2, 0), (17, 2, 0), (18, 2, 0), (19, 2, 0), (20, 2, 0), (21, 2, 0), (22, 2, 0), (23, 2, 0), (24, 2, 0), (25, 2, 0), (26, 2, 0)]}
TARGETS=[('directed', 26, 2, 0), ('binary', 26, 2, 0), ('parallel', 26, 2, 0), ('both', 26, 2, 0)]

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
    for model,seq in [('directed',219889),('binary',5641),('parallel',307180),('both',6372)]:
        check(seq,[d[model,n,2,0] for n in range(27)])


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
