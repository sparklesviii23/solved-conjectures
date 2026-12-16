# Huffman max codeword length for weights 1..n under two tie rules (leaf-first, internal-first) and min/max-depth tie rules.
import heapq
def hm(n,rule):
    # rule key: (weight, tiebreak); tiebreak for depth d: leaf-first uses (is_internal), shallow-first uses d, deep-first uses -d
    def key(w,d,internal,c):
        return {'leaf':(w,internal,c),'internal':(w,-internal,c),'shallow':(w,d,c),'deep':(w,-d,c)}[rule]
    h=[];c=0
    for w in range(1,n+1): heapq.heappush(h,(key(w,0,0,c),w,0)); c+=1
    while len(h)>1:
        _,w1,d1=heapq.heappop(h); _,w2,d2=heapq.heappop(h); d=max(d1,d2)+1
        heapq.heappush(h,(key(w1+w2,d,1,c),w1+w2,d)); c+=1
    return h[0][2]
F=lambda n: (n.bit_length()-1)+((2*n)//3).bit_length()-1
bad={r:[n for n in range(2,3001) if hm(n,r)!=F(n)] for r in ['leaf','internal','shallow','deep']}
print({r:v[:8] for r,v in bad.items()})
