# A finite cell test for covers of any matched pair of pentagons, including Petersen

Status: proved in the specified homogeneous model, not Watanabe Conjecture 1 in general. Source of the conjecture and ferromagnetic first-zero monotonicity used below: Y. Watanabe, arXiv:2612.02542v1. No priority claim.

**Theorem.** Let G be any simple cubic graph obtained by matching the vertices of two disjoint pentagons, with any of the 5! matchings. All edges have J=log 2. In a connected nontrivial m-sheet cover H, the inverse images of those two pentagons partition the vertices into rings of lengths 5j. Count a ring of length 5j with weight j: it contributes j to the “flat” count F if j=1, and j to the defect count b if j≥2. Thus F+b=2m. If F>6m/5 (equivalently b<4m/5, or >60% flat fiber positions), then t_H<t_G. For b=0 this holds for every m≥2. For all connected covers with m≥3 the proof supplies an explicit witness subgraph independently of the size, ranks, or expansion. In Petersen there are six unordered pairs of complementary pentagons: any one suffices. More generally the local witnesses below apply independent of defects elsewhere.

**Base lower bound.** Set t=atan(1/6) and fix one of the cubic graphs of order 10 as above. Write s_k=Σ_{|S|=k}4^{-|∂S|}. After dividing the partition function by its all-agree edge normalization and pairing opposite spins, half its real value is
Σ_{k=0}^4 s_k cos((10−2k)t) + (s_5/2).
All coefficients are nonnegative, so the real function decreases as the angle runs from 0 to t, since 10t<π. The constants s_0=1, s_1=10/64 and s_2=15/256+30/4096 are exact for any simple cubic graph of order ten. For triples S, |∂S|=9−2e(S), 16^{e(S)}≥1+15e(S)+225 binom(e(S),2); summing gives s_3≥(120+1800+6750)/262144=8670/262144 since the last count is the thirty wedges. The angles for k=1..5 have positive cosine. The scaled lower bound using k=0..3, multiplied by 262144·37^5, equals **367733395830>0** by summing A_k 37^k Re((6+i)^{10−2k}) with A=(262144,40960,17280,8670). Consequently t_G>t. This checks every base in the stated class rather than transferring Petersen's first zero unchecked.

**Four signed configurations.** A bridge of the configurations denotes just one retained rung (edge). Discard all extraneous edges. At the same t the partition function for each configuration below is strictly negative. P7 below is a linear seven-vertex path attached by a rung at its midpoint.
A. Chain of five flat pentagons.
B. Chain of four flat pentagons capped by a P7 attached to the final one.
C. Two flat pentagons joined by two distinct rungs, each capped (at an unused port) by a different P7.
D. Three flat pentagons in a chain; the first two have a second rung between them. The third is capped by a P7. Rung ports incident to any one pentagon are distinct.
For A–D there are 8, 8, 36, 24 normalized cases respectively, after rotating and reflecting each labeled pentagon; no port order is excluded. The code at the end checks signs with Gaussian integers only. Any of A–D gives t_H<t_G by continuity, positivity at zero and first-zero monotonicity on adding ferromagnetic edges (including initially isolated unused vertices; these have positive cos t).

**Combinatorial proof.** Make a bipartite multigraph K of flat pentagons, retaining every matching rung between two flat pentagons. Any rung from a flat vertex not counted by K belongs to a nonflat ring at its other endpoint; such a ring has at least ten vertices and thus supplies the P7 centered at that endpoint. Longer rings contribute at most 5b such rungs in total. Assume no signed configuration. In any component of the underlying simple graph of K, a five-vertex path is impossible by A. If a component contains a cycle, it must be C4 (longer cycles or any vertex adjoining C4 would give a five-vertex path). If it is a tree, it is a star, double star, singleton, or a single edge. If the component is C4 with any outgoing rung, take an outgoing rung at a desired endpoint of a four-vertex spanning path: B applies. Any genuine double star (at least one leaf on each side other than the centers) has a leaf with an outgoing rung (otherwise all five of its edges hit its neighbor, saturating that neighbor and isolating a pair); that leaf is an endpoint of a four-vertex path, giving B. In a star with at least two leaves, a doubled link and any other leaf give D using an outgoing rung at that other leaf. If a component is K2 with a multiple link and any outgoing rung, each of its two sides has the same positive number of outgoing rungs; the two chosen nonflat rings are necessarily distinct, being above opposite pentagons, giving C. Any isolated component without outgoing rungs is the full connected cover, hence b=0; in that case, if m≥3 it has ≥6 vertices, has simple minimum degree ≥2, and cannot be P5-free by the cycle/tree argument. For m=2 use Watanabe's general two-sheet theorem (m=1 is not claimed).

It follows that in an exceptional connected cover with b>0 every component of K is a star with each multiplicity one, including K1 and K2. With f≤6 vertices it uses f−1 rungs and leaves B=5f−2(f−1)=3f+2≥10f/3 outgoing. Summing yields (10/3)F≤5b, i.e. F≤3b/2, contradicting F>6m/5.

**Exact replay (Python 3, no dependencies).** Real-imaginary integer pairs encode the factor 6±i per spin, and the same-spin edge weight is four relative to the opposite-spin edge weight one. Positive omitted factors do not affect signs. At a positive prescribed spin keep its complex conditional sum; the negative one is its conjugate. Constants and extrema were independently computed by a JavaScript BigInt implementation.

```python
from itertools import product
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scl(a,k): return (a[0]*k,a[1]*k)
def bar(a): return (a[0],-a[1])
def edge(a): return add(scl(a,4),bar(a))
def same(a,b): return int(a==b)
def bit(x,h): return x>>h&1
V=range(5)
pre=[]
for x in range(32):
    v=(1,0); eq=0
    for i in V:
        h=bit(x,i); eq+=same(h,bit(x,(i+1)%5))
        v=mul(v,(6,1 if h else -1))
    pre.append(scl(v,4**eq))
def cell(d,a=(1,0)):
    r=(0,0)
    for x,v in enumerate(pre):
        if bit(x,d): r=add(r,mul(v,a if bit(x,0) else bar(a)))
    return r
s=(1,0)
for _ in range(3): s=edge(mul((6,1),s))
head=mul((6,1),mul(s,s)); h=edge(head)
A,B,C,D=[],[],[],[]
for ds in product((1,2),repeat=3):
    a=cell(1)
    for d in ds: a=cell(d,edge(a))
    A.append(cell(1,edge(a))[0])
    B.append(mul(edge(a),head)[0])
for l,r in product((1,2),repeat=2):
    # double rung: 0↔0 and l↔r
    for y in set(V)-{0,r}:
        dbl=(0,0)
        for u,v in product(range(32),repeat=2):
            wt=4**(same(bit(u,0),bit(v,0))+same(bit(u,l),bit(v,r)))
            if bit(v,y): dbl=add(dbl,scl(mul(pre[u],pre[v]),wt))
        for d in (1,2):
            D.append(mul(edge(cell(d,edge(dbl))),head)[0])
        for x in set(V)-{0,l}:
            val=0
            for u,v in product(range(32),repeat=2):
                wt=4**(same(bit(u,0),bit(v,0))+same(bit(u,l),bit(v,r)))
                a=h if bit(u,x) else bar(h); b=h if bit(v,y) else bar(h)
                val+=wt*mul(mul(pre[u],pre[v]),mul(a,b))[0]
            C.append(val)
assert [len(x) for x in (A,B,C,D)]==[8,8,36,24]
assert [max(x) for x in (A,B,C,D)]==[
-2748738330876511774316556705063684096,
-751132686250002310359163628099127058944,
-165623403732943032916525300864430304,
-105361904895087730386537481589568]
```

## Sharpening: 15/26, not 60%, suffices

One more local tree of pentagons E improves the bound. E consists of a central C5 attached to three different leaf C5's; one of these leaves has a P7 attached at an otherwise unused port. It has negative partition function at the same t for every port order (60 configurations). A star component with at least three leaves has such a subgraph, because any given leaf must have an outgoing rung (otherwise all five hit its neighbor and saturate the neighbor). Therefore every remaining component has f≤3. From B=3f+2≥11f/3 one gets F≤15b/11, i.e. F/(F+b)≤15/26. Strictly more than 15/26 flat positions guarantees strict comparison. This improvement preserves the 60% theorem and all of its other assumptions. Exact replay, appended to the file's preceding Python:
```python
from itertools import combinations
E=[]
typ=edge(cell(1))
for S in combinations(range(5),3):
    for r in S:
        for d in (1,2):
            ext=edge(cell(d,h))
            tot=0
            for x,v in enumerate(pre):
                for i in S:
                    a=ext if i==r else typ
                    v=mul(v,a if bit(x,i) else bar(a))
                tot+=v[0]
            E.append(tot)
assert len(E)==60 and max(E)==-9361420156168657353256816876620517843968
```
