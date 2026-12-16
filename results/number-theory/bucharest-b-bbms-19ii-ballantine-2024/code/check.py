# chi(ImB2(n)) = number of distinct integers occurring as parts of pre_2(lambda), lambda binary partition of n (BBMS 2409.11268 Sec. 5).
import heapq, math, sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 120
def binparts(n,maxe=None):
    if maxe is None: maxe=n.bit_length()-1 if n else 0
    if n==0: yield (); return
    for e in range(min(maxe,n.bit_length()-1),-1,-1):
        for r in binparts(n-2**e,e): yield (2**e,)+r
def chi(n):
    S=set()
    for l in binparts(n):
        for i in range(len(l)):
            for j in range(i+1,len(l)): S.add(l[i]*l[j])
    return len(S)
formula=lambda n: (n.bit_length()-1)+((2*n)//3).bit_length()-1 if n>=2 else None   # floor(log2 n)+floor(log2(2n/3))
def fl2(x): # floor(log2 x) for rational x=num/den>0
    return x.bit_length()-1
def formula(n):
    from fractions import Fraction
    L=n.bit_length()-1; f=Fraction(2*n,3); m=0
    while 2**(m+1)<=f: m+=1
    return L+m
def huffman_maxlen(n):  # weights 1..n; ties broken by insertion order (leaves first)
    h=[(w,i,0) for i,w in enumerate(range(1,n+1))]; heapq.heapify(h); c=n
    while len(h)>1:
        w1,_,d1=heapq.heappop(h); w2,_,d2=heapq.heappop(h)
        heapq.heappush(h,(w1+w2,c,max(d1,d2)+1)); c+=1
    return h[0][2]
oeis=[1,2,3,3,4,4,5,5,5,5,6,6,6,6,7,7,7,7,7,7,7,7,8,8,8,8,8,8,8,8,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11]  # A126236(2..) from oeis.org/A126236/list
bad=[]
for n in range(0,N+1):
    c=chi(n)
    if n<2:
        print('n=%d chi=%d (A126236 has offset 2: undefined)'%(n,c)); continue
    if c!=formula(n): bad.append(('formula',n,c,formula(n)))
    if n-2<len(oeis) and c!=oeis[n-2]: bad.append(('oeis',n,c,oeis[n-2]))
print('chi vs floor(log2 n)+floor(log2(2n/3)), and vs OEIS data, 2<=n<=%d: mismatches'%N,bad)
hb=[n for n in range(2,4001) if huffman_maxlen(n)!=formula(n)]
print('Huffman (leaf-first ties) max length vs formula, 2<=n<=4000: mismatches',hb[:10])
