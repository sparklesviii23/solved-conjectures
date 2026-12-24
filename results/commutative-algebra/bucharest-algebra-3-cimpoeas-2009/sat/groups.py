# groups.py n : candidate group specs for run2.sh, best first (affine groups on a prime p in {n, n-1, n-2}, then cyclic)
import sys
n=int(sys.argv[1])
def isprime(p): return p>1 and all(p%i for i in range(2,int(p**.5)+1))
def order(a,p):
    x=a%p; o=1
    while x!=1: x=x*a%p; o+=1
    return o
out=[]
for p in (n,n-1,n-2):
    if p>=5 and isprime(p):
        divs=sorted({order(a,p) for a in range(2,p)},reverse=True)
        for m in divs:
            if m==p-1: continue
            a=next(a for a in range(2,p) if order(a,p)==m)
            out.append(f"aff:{p}:{a}")
        out.append(f"cyc:{p}")
out.append(f"cyc:{n}"); out.append("none")
print(' '.join(dict.fromkeys(out)))
