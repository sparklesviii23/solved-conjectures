"""Compare DD Eq. (7.1) directly in its variable-length order to candidate §2.
No window membership rule is used by the comparator.
"""
from itertools import product

def pref_cmp(a,b):
    odd=0
    for x,y in zip(a,b):
        if x!=y:
            # At the first divergence, 1<0 unless common prefix was odd.
            return ((x<y)-(x>y))*(-1 if odd else 1)
        odd^=x
    if len(a)==len(b):return 0
    return ((len(a)>len(b))-(len(a)<len(b)))*(-1 if odd else 1)

def brgc(t,n):
    raw=(1<<n)-t
    return tuple(int(b) for b in f"{raw^(raw>>1):0{n}b}")

def run():
    tests=0; integral=0; cases=0
    lists={n:[brgc(t,n) for t in range(1,(1<<n)+1)] for n in range(1,11)}
    for d in range(2,12):
        B=1<<d
        for A in range(1,B//3+2,2):
            w=brgc(A,d)
            if sum(w)%2!=1:continue
            if any(pref_cmp(w,w[s:]+w[:s])>=0 for s in range(1,d)):
                continue
            f=w[:-1]+(1-w[-1],)
            for n,ranks in lists.items():
                # k blocks yield length > n, making the comparison stable for all larger k.
                k=n//d+1
                lo=w+f*(k-1);hi=f*k
                direct={i for i,x in enumerate(ranks,1) if pref_cmp(lo,x)<=0 and pref_cmp(x,hi)<=0}
                if d>n: expected=set()
                elif d==n:expected={A,A+1}
                else:
                    Q=1<<(n-d);m=A*Q
                    C=(A*Q+B-2)//(B-1)
                    L=C-(C%2)
                    expected=set(range(m-L+1,m+L+1))
                    if A*Q%(B-1)==0:integral+=1
                assert direct==expected,(n,d,A,direct^expected)
                cases+=1;tests+=len(ranks)
    print(f"Verified {cases} $(n,d,\u03bb)$ cases, {tests} direct comparisons; {integral} integral-radius actual tests.")
if __name__=="__main__":run()
