# W(m) for candidate m (cand.txt) via the parity formula
#   v_p(W(m)) = (sum over binary submasks s of m-1 of v_p(s+1)) mod 2,
# valid when every left-edge exponent is <=1 (verified for m<=524289 in ../B-CPZ-2).
# Non-candidates have W(m) >= some prime q > m/2. Prints all m<=N with W(m) <= 1100,
# and the sorted distinct values <= 1100 (Sloane's A222313 question).
import sys
N=int(sys.argv[1]); B=1100
spf=list(range(N+1))
for i in range(2,int(N**.5)+1):
    if spf[i]==i:
        for j in range(i*i,N+1,i):
            if spf[j]==j: spf[j]=i
def W(m):
    par={}
    M=m-1; s=M
    while True:
        x=s+1
        while x>1:
            q=spf[x]; x//=q; par[q]=par.get(q,0)^1
        if s==0: break
        s=(s-1)&M
    w=1
    for q,e in par.items():
        if e: w*=q
    return w
small={}
for line in open('cand.txt'):
    m=int(line)
    if m>N: continue
    w=W(m)
    if w<=B: small.setdefault(w,[]).append(m)
# non-candidates m with m/2 < B could still be small: handle m<=2B directly
for m in range(1,min(N,2*B)+1):
    w=W(m)
    if w<=B and m not in small.get(w,[]): small.setdefault(w,[]).append(m)
vals=sorted(small)
print("distinct W values <= %d among m<=%d:"%(B,N),vals)
for v in vals:
    if v<=105: print(v, sorted(small[v])[:12], "count",len(small[v]))
