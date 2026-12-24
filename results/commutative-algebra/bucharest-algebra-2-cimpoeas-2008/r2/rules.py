import sys; sys.path.insert(0,'.')
from satfam import pc
from brkj import closers
from cand import cyc_all
def arcs(F,U,r):
    us=[i for i in range(r) if U>>i&1]
    return us
def rule_first(F,U,r,e): 
    us=[i for i in range(r) if U>>i&1]; return us[:e]
def rule_last(F,U,r,e):
    us=[i for i in range(r) if U>>i&1]; return us[-e:]
def rule_longarc(F,U,r,e):
    us=[i for i in range(r) if U>>i&1]; q=len(us)
    lens=[(us[k]-us[k-1])%r or r for k in range(q)]  # arc ending at us[k]
    k0=max(range(q),key=lambda k:(lens[k],-k))
    return [us[(k0+t)%q] for t in range(e)]
def rule_longarc_after(F,U,r,e):
    us=[i for i in range(r) if U>>i&1]; q=len(us)
    lens=[(us[k]-us[k-1])%r or r for k in range(q)]
    k0=max(range(q),key=lambda k:(lens[k],-k))
    return [us[(k0+1+t)%q] for t in range(e)]
def rule_shortarc(F,U,r,e):
    us=[i for i in range(r) if U>>i&1]; q=len(us)
    lens=[(us[k]-us[k-1])%r or r for k in range(q)]
    k0=min(range(q),key=lambda k:(lens[k],k))
    return [us[(k0+t)%q] for t in range(e)]
rules=[rule_first,rule_last,rule_longarc,rule_longarc_after,rule_shortarc]
for (w,j) in [(4,2),(5,2),(6,2),(5,3),(6,3),(7,2)]:
    r=(j+1)*w+1; d=w+1
    S=cyc_all(r,w) if r<=22 else None
    if S is None: continue
    bylev={}
    for m in S:
        if pc(m)<d: bylev.setdefault(pc(m),[]).append(m)
    res=[]
    for rule in rules:
        cov=set(); conf=0
        for s in sorted(bylev):
            e=d-s
            for F in sorted(bylev[s]):
                if F in cov: continue
                U=((1<<r)-1)&~closers(F,r,j)&~F
                V=0
                for p in rule(F,U,r,e): V|=1<<p
                sub=V
                while True:
                    X=F|sub
                    if X in cov: conf+=1
                    cov.add(X)
                    if sub==0: break
                    sub=(sub-1)&V
        res.append(conf)
    print(w,j,dict(zip([f.__name__ for f in rules],res)),flush=True)
