# linrel.py FITFILE : exponent columns (binomial, side, var); report constant columns and an
# integer basis of affine linear relations among the non-constant columns (over all examples).
import sys, re, sympy as sp
rows=[]; names=None
for line in open(sys.argv[1]):
    g,rest=line.split('#',1); vec=[]; nm=[]
    for part in rest.split(';'):
        name,b=part.strip().split('=',1)
        for ti,t in enumerate(re.findall(r'\(([^)]*)\)',b)):
            for vi,v in enumerate(t.split(',')):
                vec.append(int(v)); nm.append(f'{name}:{ti}:x{vi+1}')
    if names is None: names=nm
    if nm!=names: continue
    if len(sys.argv)>2: vec=[v if not any(nm[i].startswith(p) for p in sys.argv[2].split(",")) else 0 for i,v in enumerate(vec)]
    rows.append(vec)
cols=list(zip(*rows)); const={}; var=[]
for i,c in enumerate(cols):
    if len(set(c))==1: const[names[i]]=c[0]
    else: var.append(i)
print(len(rows),'rows; constants:',' '.join(f'{k}={v}' for k,v in const.items() if v!=0))
M=sp.Matrix([[r[i] for i in var]+[1] for r in rows[:400]])
ns=M.nullspace()
print('free (non-constant) columns:',len(var),' relations:',len(ns))
for v in ns:
    v=v*sp.ilcm(*[x.q for x in v]); terms=[]
    for j,c in enumerate(v):
        if c!=0: terms.append(f'{c}*{names[var[j]]}' if j<len(var) else f'{c}')
    print('  0 =',' + '.join(terms))
print('variable columns:',' '.join(names[i] for i in var))
