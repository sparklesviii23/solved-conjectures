# Fixed threshold proof for cores, independent integer replay of degree envelope.
def passes(n,m,t):
    L=max(2,3*n-5-m); N=n-t+n%2
    if L>n-1: return True
    R4=2*m-3*(t+4)
    if R4<=0: return False
    # Compare 3*q + R + variance/R <= m using denominator 4*(N-1)*R4.
    for z in range(2,n):
        if z>=L:
            tops=([n-1]*j+[z]*(t-j) for j in range(t+1))
        else:
            tops=([n-1]*j+[L]*(k-j)+[z]*(t-k) for j in range(t+1) for k in range(max(j,3),t+1))
        for a in tops:
            S=sum(a)
            Q2=t*(N-1)+2*(m-S+t*(t-1)//2)
            V=(N-1)*sum((a[j]-a[j+1])**2 for j in range(0,t,2))+N*((z-2)*(2*m-S-2*(n-t))+4*(n%2))
            if 6*Q2*R4+R4*R4*(N-1)+16*V > 4*m*(N-1)*R4:
                return False
    return True
for n in range(17,81):
    for m in range((9*n-18+3)//4,(7*n+1)//2):
        assert any(passes(n,m,t) for t in (2,4,6)), (n,m)
print("Verified n=17..80 entirely in integers.")
