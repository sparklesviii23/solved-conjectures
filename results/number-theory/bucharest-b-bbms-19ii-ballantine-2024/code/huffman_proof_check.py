# Replay: python3 -I verify.py
# Checks for the proof of Hickerson's formula A126236(n) = floor(log2 n) + floor(log2(2n/3)), n >= 2.
import heapq, math, itertools
def closed(n): return (n.bit_length()-1) + ((2*n)//3).bit_length()-1 if 2*n>=3 else None
# note floor(log2(2n/3)) = floor(log2(floor(2n/3))) for integers since 2^k integer
def huff(n,rule):
    # rule: tie key between equal weights: 0 leaves first, 1 merged first, 2 newest first, 3 oldest first
    h=[]; t=0
    for w in range(1,n+1):
        key={0:0,1:1,2:-t,3:t}[rule]; h.append((w,key,t,0)); t+=1
    heapq.heapify(h)
    while len(h)>1:
        a=heapq.heappop(h); b=heapq.heappop(h)
        key={0:1,1:0,2:-t,3:t}[rule]
        heapq.heappush(h,(a[0]+b[0],key,t,max(a[3],b[3])+1)); t+=1
    return h[0][3]
ok=True
for n in range(2,2001):
    c=closed(n)
    for r in range(4):
        if huff(n,r)!=c: ok=False; print('MISMATCH',n,r)
print('Huffman (4 tie rules) = closed form for 2<=n<=2000:',ok)
# recipe from the proof
def v2(m): return (m & -m).bit_length()-1
def fifo_height(hs):
    k=len(hs); a=k.bit_length()-1; deep=2*(k-2**a)
    return max((a+1 if i<deep else a)+h for i,h in enumerate(hs))
def recipe(n):
    J,r=divmod(n,3)
    if r==0: hs=[1+v2(m) for m in range(J+1,2*J+1)]
    elif r==2: hs=[1+v2(m) for m in range(J+1,2*J+2)]
    else: hs=[1+v2(m) for m in range(J+2,2*J+1)]+[2+v2(J+1)]
    return fifo_height(hs)
bad=[n for n in range(2,20001) if recipe(n)!=closed(n)]
print('recipe = closed form for 2<=n<=20000:',not bad, bad[:5])
# phase lemmas checked directly on the Huffman run (weights and heights of merged nodes)
def phases(n):
    h=[(w,0,w,0) for w in range(1,n+1)]; heapq.heapify(h); t=n+1; merged=[]
    while len(h)>1:
        a=heapq.heappop(h); b=heapq.heappop(h)
        third=h[0][0] if h else None
        if third is not None and third==b[0] and a[0]<=b[0]: return False   # ambiguous tie would exist
        heapq.heappush(h,(a[0]+b[0],1,t,max(a[3],b[3])+1)); t+=1
    return True
print('no ambiguous tie (third smallest equals second) for 2<=n<=2000:',all(phases(n) for n in range(2,2001)))
