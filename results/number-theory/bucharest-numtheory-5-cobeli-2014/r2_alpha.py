# r2_alpha.py : check the closed expression for the Farey gap g(Q,d)
#   g(Q,d) = 1 + #{1<=a<sQ : s*sigma(a) > a, gcd(a, ceil(a d/Q)-1) = 1},
#   s = min{s>=1 : gcd(sd-1,Q)=1},  sigma(a) = (a d mod Q) or Q if Q | a,
# against direct enumeration of F_Q (d = denominator of the right neighbour of the Q-fraction).
# Replay: python -I r2_alpha.py QMAX
import sys
from math import gcd
def g_formula(Q,d):
    s=1
    while gcd(s*d-1,Q)!=1: s+=1
    cnt=0
    for a in range(1,s*Q):
        sig=(a*d)%Q or Q
        if s*sig>a and gcd(a,-(-a*d//Q)-1)==1: cnt+=1
    return 1+cnt
def g_direct(Q):
    a,b=1,Q; i=1; pos=[]; seq=[]
    while True:
        if b==Q: pos.append(i)
        seq.append(b); a,b=b,((Q+a)//b)*b-a; i+=1
        if a==1 and b==Q: break
    per=i-1; out={}
    for k,p in enumerate(pos):
        nxt=pos[k+1] if k+1<len(pos) else pos[0]+per
        out[seq[p%per]]=nxt-p      # seq[p] is the denominator right after position p
    return out
QM=int(sys.argv[1]); bad=0; tot=0
for Q in range(2,QM+1):
    for d,g in g_direct(Q).items():
        tot+=1
        if g_formula(Q,d)!=g: bad+=1
print('pairs checked',tot,'mismatches',bad)
