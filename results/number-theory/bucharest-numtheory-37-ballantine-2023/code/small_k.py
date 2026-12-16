# Replay: python3 -I small_k.py
import sys, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cert.py')).read().split("if __name__")[0])
Nk={1:344401,2:20945}
def gamma(k,N):
    g=[0]*(N+1)
    for sgn in (-1,1):
        j=-k-1 if sgn<0 else k
        while True:
            e=(3*j*j+j)//2
            if e>N: break
            g[e]+=(-1)**((j+k)%2); j+=sgn
    for f in (3,5,7):
        for n in range(f,N+1): g[n]+=g[n-f]
    return g
def onem(e): f=[0]*(e+1); f[0]=1; f[e]=-1; return f
# X numerator over (q^2;q^2)_6
K0=6
NX=[0]
for k in range(0,K0+1):
    t=[0]*(k*k+8*k+1); t[-1]=1
    for i in range(k+1,K0+1): t=polymul(t,onem(2*i))
    if len(t)>len(NX): NX=NX+[0]*(len(t)-len(NX))
    for i,x in enumerate(t): NX[i]+=x
NX=polymul(polymul(polymul(NX,[1,1]),onem(10)),onem(14))
for k in (1,2):
    g=gamma(k,Nk[k]); negs=[n for n in range(len(g)) if g[n]<0]
    B=max(negs)+1
    p=g[:B+1]
    print(f'k={k}: last negative at {max(negs)}, p = gamma^k restricted to [0,{B}]; rest nonnegative by Liu (2) + finite check')
    okA,wA=check(polymul(p,NX),[2*i for i in range(1,K0+1)]+[18])
    okB,wB=check(polymul(p,[1,1]),[2,4,6,8,12,18])
    print('   (a) p*X/(1-q^18) >= 0:',okA,wA,'   (b) p(1+q)/[(1-q^2)(1-q^4)(1-q^6)(1-q^8)(1-q^12)(1-q^18)] >= 0:',okB,wB,flush=True)
