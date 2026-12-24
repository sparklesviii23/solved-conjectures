import sys,re
from math import comb
def smooth(n,d,K):
    # coefficients of ((1-t^{d-1})/(1-t))^{n+1}
    c=[0]*(K+1)
    base=[1 if i<=d-2 else 0 for i in range(K+1)]
    c=[1]+[0]*K
    for _ in range(n+1): c=[sum(c[j]*base[i-j] for j in range(i+1)) for i in range(K+1)]
    return c
bad=[];tot=0;rows=[]
for line in open(sys.argv[1]):
    if 'HF' not in line: continue
    hf=list(map(int,line.split('HF')[1].split('|')[0].split())); n,d=map(int,line.split('|')[1].split()[:2])
    T=(n+1)*(d-2); tau=hf[-1]; sm=smooth(n,d,len(hf)-1)
    if tau==0: continue
    ct=-1
    for k in range(len(hf)):
        if hf[k]==sm[k]: ct=k
        else: break
    st=len(hf)-1
    while st>0 and hf[st-1]==tau: st-=1
    tot+=1; rows.append((n,d,tau,ct,st,T-ct))
    if st< T-ct: bad.append((n,d,tau,ct,st,T,line.split('|')[0][:80]))
print('tested',tot,'violations',len(bad)); [print(b) for b in bad[:10]]
eq=sum(1 for r in rows if r[4]==r[5]); print('equality st = T-ct in',eq,'cases')
