from itertools import product,combinations
from collections import Counter,defaultdict
from functools import lru_cache
def possible(m):
    t=set()
    signs=[(0,0),(1,0),(0,1),(1,1),(1,-1)]
    def use(a):
        shapes=[s if s[0] > 0 or s[0]==0 and s[1]>=0 else (-s[0],-s[1]) for s in a]
        c=Counter(shapes)
        v=[not any(sh) or c[sh]>=3 for sh in shapes]
        if v[0] or v[-1]: return
        if any(v[i] and any(v[j] or c[shapes[j]]>1 for j in [i-1,i+1]) for i in range(1,m-1)): return
        p=0
        q=next((j for j in range(1,m) if shapes[j]!=shapes[p] and any(shapes[j])),None)
        if q==None:return
        x,y=a[p];z,w=a[q]; k=x*w-y*z
        # if all nonparallel pairs have determinant 2, the rows span two disjoint support vectors
        if abs(k)==2:
            q=next((j for j in range(1,m) if abs(a[j][0]*y-a[j][1]*x)==1),q)
            z,w=a[q]; k=x*w-y*z
        basis=[]
        for j,(r,s) in enumerate(a):
            if j==p or j==q:continue
            b=[0]*m;b[j]=1
            assert (z*s-r*w)%k==0 and (r*y-x*s)%k==0
            b[p]=(z*s-r*w)//k;b[q]=(r*y-x*s)//k
            basis.append(tuple(b))
        t.add(tuple(basis))
    def gen(a):
        if len(a)==m:
            use(a);return
        for x,y in product(range(-1,2),repeat=2):
            if a and (a[-1][0]*x>0 or a[-1][1]*y>0):continue
            if not a and (x,y) not in [(1,0),(1,1)]:continue
            gen(a+[(x,y)])
    gen([])
    return t
def make(m):
    gen=possible(m)
    C=[[(-1)**abs(i-j)*3**(m-1-abs(i-j)) for j in range(m)] for i in range(m)]
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    @lru_cache(None)
    def row(w):return tuple(dot(c,w) for c in C)
    def cp(w,v):return dot(row(w),v)
    def bounds(w):
        lo=hi=a=b=0
        for z in w: lo,hi,a,b=min(lo,a+z),max(hi,b+z),lo,hi
        return lo,hi
    @lru_cache(None)
    def keys(w):return sum(w),cp(w,w),bounds(w)
    sought={w for U in gen for w in U}
    by=defaultdict(set)
    for w in sought:
        a,b,c=keys(w)
        by[c].add((a,b))
    candidates=defaultdict(list)
    for (L,H),z in by.items():
        def tryw(w,lo,hi,a,b,ss,cc):
            i=len(w)
            if i==m:
                if (lo,hi)==(L,H) and (ss,cc) in z: candidates[ss,cc,(lo,hi)].append(w)
                return
            hh=2*dot(w,C[i])
            for x in range(L-a,H-b+1):
                tryw(w+(x,),min(lo,a+x),max(hi,b+x),lo,hi,ss+x,cc+x*(hh+C[i][i]*x))
        tryw((),0,0,0,0,0,0)
    for U in sorted(gen):
        V=sorted(U,key=lambda w:len(candidates[keys(w)]))
        row0=[]
        def recur(A):
            i=len(A)
            if i==len(V):
                row0.append(A);return
            w=V[i]
            for z in candidates[keys(w)]:
                if all(cp(w,V[j])==cp(z,a) for j,a in enumerate(A)):recur(A+(z,))
        recur(())
        yield tuple(V),row0
def minors(m,U):
    groups=defaultdict(lambda:[0]*m)
    for x in range(1,1<<m):
        if x & (x<<1):continue
        I=[j for j in range(m) if (x>>j)&1]
        n=m-len(I)
        c=len(I)+1-(I[0]==0)-(I[-1]==m-1)
        k=3**c*2**(n-c)
        r=groups[tuple(sum(w[j] for j in I) for w in U)]
        for j in I:r[j]+=k
    p=1009
    basis={}
    for row in groups.values():
        for i,a in enumerate(row):
            if a%p:
                if i not in basis:
                    basis[i]=[(b*pow(a,-1,p))%p for b in row];break
                row[:]=[(u-a*v)%p for u,v in zip(row,basis[i])]
    return len(basis)

if __name__=='__main__':
    for m,ref in ((6,512),(7,744),(8,316)):
        cnt=0
        for U,As in make(m):
            assert set(As)=={U,tuple(w[::-1] for w in U)} and len(As)==2
            assert minors(m,U)==m
            cnt+=1
        assert cnt==ref
        print(m,cnt,"all forced up to reversal and full derivative rank")
