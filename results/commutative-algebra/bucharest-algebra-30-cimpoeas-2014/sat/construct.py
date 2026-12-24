# Recursive construction C_n -> C_{n+3} (result.md, Theorem 2). Vertices 1..N, bit i-1 = vertex i.
# usage: construct.py START_FILE n0 k0 NMAX OUTDIR   (START_FILE: intervals "F G" of a partition of Ind(C_n0), tops >= k0)
import sys
B=lambda v: 1<<(v-1)
def subs_ok(F,G): return F & ~G == 0
def path_partition(vs):
    """partition of Ind(path vs[0]-vs[1]-...) into intervals with tops >= ceil(len/3) (Lemma P)."""
    L=len(vs)
    if L==0: return [(0,0)]
    if L==1: return [(0,B(vs[0]))]
    if L==2: return [(0,B(vs[0])),(B(vs[1]),B(vs[1]))]
    if L==3: return [(0,B(vs[0])|B(vs[2])),(B(vs[1]),B(vs[1]))]
    # path vs[:L-3] = 1..j, then a=vs[L-3], b=vs[L-2], c=vs[L-1]
    j=L-3; a,b,c=B(vs[j]),B(vs[j+1]),B(vs[j+2])
    out=[]
    for F,G in path_partition(vs[:j]):          # T in {0,c}: [F, G+c];  T={b}: [F+b, G+b]
        out.append((F,G|c)); out.append((F|b,G|b))
    for F,G in path_partition(vs[:j-1]):        # T in {a, ac}: [F+a, G+a+c]
        out.append((F|a,G|a|c))
    return out
def cycle_step(P,n,m):
    """P: partition of Ind(C_n) with tops >= m. Returns partition of Ind(C_{n+3}) with tops >= min(m+1, ceil((n-4)/3)+3)."""
    one,nn=B(1),B(n); a,b,c=B(n+1),B(n+2),B(n+3)
    out=[]
    for F,G in P:
        out.append((F|b,G|b))                                   # (4) T={b}, S' in Ind(C_n)
        if bin(G).count('1')==m:
            if not G&nn:                                        # lift by a
                out.append((F,G|a))                             # T in {0,a}
                if not G&one:
                    out.append((F|c,G|c)); out.append((F|a|c,G|a|c))   # T={c}; T={a,c}
                elif not F&one:
                    out.append((F|c,(G&~one)|a|c))              # Y_I: T in {c, ac}
            else:                                               # n in G, so 1 not in G: lift by c
                out.append((F,G|c))                             # T in {0,c}
                if not F&nn:
                    out.append((F|a,(G&~nn)|a|c))               # Y_I: T in {a, ac}
                # n in F: T={a}, {a,c} copies empty; T={a,c} copy needs 1,n not in S': empty since n in F
        else:
            out.append((F,G))                                   # T = 0
            if not F&nn: out.append((F|a,(G&~nn)|a))            # T={a}
            if not F&one: out.append((F|c,(G&~one)|c))          # T={c}
            if not F&(one|nn): out.append((F|a|c,(G&~(one|nn))|a|c))  # T={a,c}
    for U,V in path_partition(list(range(3,n-1))):              # (5) {1,n} u R, T in {0,b}
        out.append((U|one|nn,V|one|nn|b))
    return out
if __name__=="__main__":
    start,n0,k0,nmax,outdir=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
    P=[tuple(map(int,l.split())) for l in open(start) if l.strip()]
    # complete a truncated base: faces of size > k0 in no interval become singleton intervals [H,H]
    full=(1<<n0)-1; cov=set()
    for F,G in P:
        T=G&~F; s=T
        while True:
            cov.add(F|s)
            if s==0: break
            s=(s-1)&T
    for x in range(1<<n0):
        if x & (((x<<1)|(x>>(n0-1)))&full)==0 and x not in cov and bin(x).count('1')>k0: P.append((x,x))
    n,m=n0,k0
    while n+3<=nmax:
        newm=min(m+1,-(-(n-4)//3)+3)
        P=cycle_step(P,n,m); n+=3; m=newm
        mins=min(bin(G).count('1') for F,G in P)
        with open(f"{outdir}/c{n}.txt","w") as o:
            for F,G in P: o.write(f"{F} {G}\n")
        print(f"n={n} intervals={len(P)} claimed_k={m} min_top={mins}")
