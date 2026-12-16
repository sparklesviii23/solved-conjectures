# Conjecture 3 of arXiv 1511.04315: W(2^g+1) = core(2^g+1) (squarefree part).
# Unconditional parity identity: v_p(W(m)) = sum_{s submask of m-1} v_p(s+1) mod 2 whenever all left-edge
# exponents are <= 1; for m-1 = 2^g the only submasks are 0 and 2^g, giving v_p(2^g+1) mod 2.
# Here W(2^g+1) is computed with the general submask formula (valid for m <= 524289 by ../B-CPZ-2)
# and compared with core(2^g+1) for g = 0..19.
def core(n):
    c=1; q=2
    while q*q<=n:
        e=0
        while n%q==0: n//=q; e+=1
        if e%2: c*=q
        q+=1
    return c*n
def W(m):
    par={}
    M=m-1; s=M
    while True:
        x=s+1; q=2
        while q*q<=x:
            while x%q==0: x//=q; par[q]=par.get(q,0)^1
            q+=1
        if x>1: par[x]=par.get(x,0)^1
        if s==0: break
        s=(s-1)&M
    w=1
    for q,e in par.items():
        if e: w*=q
    return w
ok=True
for g in range(20):
    m=2**g+1; a=W(m); b=core(m); ok&=(a==b)
    print(g,m,a,b,"OK" if a==b else "MISMATCH")
print("all g<=19 agree:",ok)
