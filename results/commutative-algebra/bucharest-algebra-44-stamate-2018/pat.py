# pat.py LOG : for type-2 NG non-AS lines, d = F - f, sets A={i: n_i-d in H}, B={i: n_i+d in H}
import sys, collections
def mem(g, N):
    S=[False]*(N+1); S[0]=True
    for x in range(1,N+1):
        S[x]=any(x>=a and S[x-a] for a in g)
    return S
cnt=collections.Counter(); ex={}
for line in open(sys.argv[1]):
    if not line.startswith('NG '): continue
    p=line.split(); g=list(map(int,p[1:5])); F=int(p[5][2:]); t=int(p[7][2:])
    pf=list(map(int,p[8][3:].split(','))); B=p[9]
    if t!=2: continue
    d=F-pf[0]; S=mem(g,F+3*max(g))
    inn=lambda x: x>=0 and S[x]
    A=''.join(str(i+1) for i in range(4) if inn(g[i]-d)); Bs=''.join(str(i+1) for i in range(4) if inn(g[i]+d))
    key=(B,A,Bs); cnt[key]+=1; ex.setdefault(key,[]).append((g,d))
for k,v in sorted(cnt.items()): print(k,v,ex[k][:3])
