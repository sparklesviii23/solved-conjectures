# Conjecture 4 with 24^{-1} = -(p^2-1)/24 (negative representative mod p^2), via the proved formula for e(N), o(N)
L=4000000
e=bytearray(L+1); o=bytearray(L+1); k=0
while 24*k*k<=L:
    if k==0 or k%3:
        m=1
        while m*m+24*k*k<=L:
            N=m*m+24*k*k; r=m%12
            if r in (1,11): e[N]^=1
            elif r in (5,7): o[N]^=1
            m+=1
    k+=1
for p in (7,31):
    s=-(p*p-1)//24; tot=bad=0
    for a in range(p):
        if (a+s)%p==0: continue
        n=0
        while 24*(p**3*n+p*p*a-s)+1<=L:
            N=24*(p**3*n+p*p*a-s)+1; tot+=1; bad+=e[N] or o[N]; n+=1
    print('Conjecture 4, p=%d, 24^{-1}=%d: cases %d, violations %d'%(p,s,tot,bad))
