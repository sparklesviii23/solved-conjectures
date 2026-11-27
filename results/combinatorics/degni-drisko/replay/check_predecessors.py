#!/usr/bin/env python3
"""Independent orbit marking check of the three periodic predecessor formulas."""
import sys
end = int(sys.argv[1]) if len(sys.argv)>1 else 18
def brgc(n):
    if not n: return [0]
    old=brgc(n-1)
    return old+[x|(1<<(n-1)) for x in reversed(old)]
def power(word,d,exponent):
    out=0
    for _ in range(exponent):
        out=(out<<d)|word
    return out
for n in range(1,end+1):
    m=(1<<n)-1; seen=set(); out=[]
    categories=[0,0,0]
    for x in reversed(brgc(n)):
        if x in seen: continue
        w=x; d=0
        while w not in seen:
            seen.add(w); d+=1; w=(w<<1&m)|(w>>(n-1))
        if d<n and out:
            q=x>>(n-d); k=n//d; f=q^1
            if q.bit_count()%2==0:
                expect=power(f,d,k)
                categories[0]+=1
            elif k%2==0:
                expect=power((q<<d)|f,2*d,k//2)
                categories[1]+=1
            else:
                expect=(((q<<d)|f)<<((k-2)*d))|power(q,d,k-2)
                categories[2]+=1
            assert out[-1]==expect, (n,d,q,x,out[-1],expect)
        out.append(x)
    print(n,*categories)
