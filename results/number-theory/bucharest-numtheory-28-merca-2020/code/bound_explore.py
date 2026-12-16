from fractions import Fraction as Fr
# c(t)=#{3a+5b=t}; zeta(t)=c(t)-(t+4)/15 periodic mod 15
def c(t):
    if t<0: return None
    return sum(1 for b in range(t//5+1) if (t-5*b)%3==0)
def chat(t): return t//15 + (1 if t%15 not in (1,2,4,7) else 0)
assert all(c(t)==chat(t) for t in range(0,500)); assert all(chat(t)==0 for t in range(-7,0))
zeta=[Fr(chat(t))-Fr(t+4,15) for t in range(15)]
assert sum(zeta)==0
P=[Fr(0)]
for z in zeta*2: P.append(P[-1]+z)
B=max(P)-min(P)       # any window sum of zeta lies in [min-max, max-min]
print('B =',B)
def Mfun(n,k,i):
    D=2*k+1; L=2*n+8-2*k
    return Fr(D*L+(2*L-4*D*D)*i-12*D*i*i-8*i**3,30)
def A(n,k,i):
    D=2*k+1; L=2*n+8-2*k
    M=Mfun(n,k,i); Mp=Fr(2*L-4*D*D-24*D*i-24*i*i,30); M3=Fr(-48,30)
    return M/2-Mp/4+M3/48
e=lambda k,i:2*i*i+(4*k+1)*i
def Smain(n,k):
    I=0
    while e(k,I+1)<=n: I+=1
    return A(n,k,0)+(-1)**I*A(n,k,I+1),I
# sanity: Smain equals direct alternating sum of M
for k in (1,3):
    for n in (50,333,1000):
        S,I=Smain(n,k); assert S==sum((-1)**i*Mfun(n,k,i) for i in range(I+1))
worst={}
for k in range(1,30):
    for n in range(0,20000,1):
        S,I=Smain(n,k)
        d=2*I+2*k+1; Cl=sum(Fr(u+15,15) for u in range(8,d+1)) if I%2 else 0
        marg=S-(I+1)*B-Cl
        if marg<=0: worst[k]=max(worst.get(k,0),n)
print('largest n<20000 with nonpositive margin, per k:',worst)
