# subfam.py FITFILE OUTPREFIX : group semigroups of one shape by the rational coefficients that
# express every minimal binomial vector through a fixed basis of three of them.
import sys, re, collections
from fractions import Fraction as Fr
import sympy as sp
groups=collections.defaultdict(list)
for line in open(sys.argv[1]):
    g,rest=line.split('#',1); vs=[]; names=[]
    for part in rest.split(';'):
        name,b=part.strip().split('=',1)
        t=[tuple(map(int,x.split(','))) for x in re.findall(r'\(([^)]*)\)',b)]
        vs.append(tuple(t[0][i]-t[-1][i] for i in range(4))); names.append(name)
    basis=[]
    for i,v in enumerate(vs):
        if sp.Matrix([vs[j] for j in basis+[i]]).rank()==len(basis)+1: basis.append(i)
        if len(basis)==3: break
    B=sp.Matrix([vs[j] for j in basis]).T
    sig=[]
    for i,v in enumerate(vs):
        if i in basis: continue
        c=B.solve_least_squares(sp.Matrix(v)) if False else (B.T*B).inv()*B.T*sp.Matrix(v)
        sig.append((names[i],tuple(c)))
    key=(tuple(names[j] for j in basis),tuple(sig))
    groups[key].append(line)
for i,(k,v) in enumerate(sorted(groups.items(), key=lambda kv:-len(kv[1]))):
    open(f'{sys.argv[2]}_{i}.txt','w').writelines(v)
    print(i,len(v),'basis',k[0],' '.join(f'{n}={list(map(str,c))}' for n,c in k[1]))
