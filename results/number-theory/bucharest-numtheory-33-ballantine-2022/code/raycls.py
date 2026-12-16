# Arithmetic in (O/m)^*/{+-1}, O=Z[sqrt-6], m = 12Z + 6sqrt(-6)Z ; element (a,b) = a + b sqrt(-6), a mod 12, b mod 6
import math,sys
def mul(u,v): a,b=u; c,d=v; return ((a*c-6*b*d)%12,(a*d+b*c)%6)
def norm_(u): return (u[0]%12,u[1]%6)
def eqpm(u,v): u=norm_(u); v=norm_(v); return u==v or u==norm_((-v[0],-v[1]))
def pw(u,k):
    r=(1,0)
    for _ in range(k): r=mul(r,u)
    return r
def order(u):
    for k in range(1,25):
        if eqpm(pw(u,k),(1,0)): return k
def inv(u):
    for a in range(12):
        for b in range(6):
            if eqpm(mul(u,(a,b)),(1,0)): return (a,b)
g=(1,2); go=(5,2)
print('order of g=[1+2sqrt-6]:',order(g))
print('order of g_o/5:',order(mul(go,inv((5,0)))))
print('order of [5]:',order((5,0)))
def r_of(p):
    for b in range(1,p):
        a2=p*p-6*b*b
        if a2<0: break
        a=math.isqrt(a2)
        if a*a==a2 and a%p: return order(mul((a,-b),inv((p%12,0))))
for p in (7,31):
    print('p=%d: order of r=[conj(p)/p]:'%p, r_of(p))
# literal progressions
L=4000000
e=bytearray(L+1); o=bytearray(L+1)
k=0
while 24*k*k<=L:
    if k==0 or k%3:
        m=1
        while m*m+24*k*k<=L:
            N=m*m+24*k*k; r=m%12
            if r in (1,11): e[N]^=1
            elif r in (5,7): o[N]^=1
            m+=1
    k+=1
def val(n2):  # b3e(2n'),b3o(2n') parity for n'
    N=24*n2+1
    return e[N],o[N]
def c14(p):
    s=next(s for s in range(-(p-1),0) if (24*s-1)%p==0)  # 24_p^{-1} with 1 <= -s <= p-1
    bad=0;tot=0
    for a in range(p):
        if a==p//24: continue
        n=0
        while 24*(p*p*n+p*a-s)+1<=L:
            tot+=1; x=val(p*p*n+p*a-s)
            if x[0] or x[1]: bad+=1
            n+=1
    return tot,bad
for p in (79,103,223,241,337):
    print('Conj 3 literal p=%d: (cases, violations)'%p, c14(p))
def c6(p):
    inv24=pow(24,-1,p*p); bad=0;tot=0
    for a in range(p):
        if (a+inv24)%p==0: continue
        n=0
        while 24*(p**3*n+p*p*a-inv24)+1<=L:
            if p**3*n+p*p*a-inv24>=0:
                tot+=1; x=val(p**3*n+p*p*a-inv24)
                if x[0] or x[1]: bad+=1
            n+=1
    return tot,bad
for p in (7,31): print('Conj 4 literal p=%d:'%p, c6(p))
for p in (5,13,17,19,23):
    inv24=pow(24,-1,p*p); bad=0;tot=0
    for a in range(1,p):
        n=0
        while 24*(p*p*n+p*a-inv24)+1<=L:
            if p*p*n+p*a-inv24>=0:
                tot+=1; x=val(p*p*n+p*a-inv24); bad+= (x[0] or x[1])
            n+=1
    if p>5: print('Conj 2 literal p=%d:'%p,(tot,bad))
