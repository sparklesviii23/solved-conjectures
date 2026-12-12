"""Minimum as a shared fourth cost, with no assumed kernel for that extra label."""
from wide import *
import sdp
def pieces(H,i=-1):
    for key,m in polynomials(H,i):
        for f,v in m.items():yield key,f,v
def tp(H,e):
    return {(e,0,5,i,m):w for i,m,w in pieces(H) if w}
def merge(C,D,a=1):
    for k,v in D.items():C[k]=C.get(k,0)+v*a
def markcols(terms):
    U0={}
    for e,H in terms:
        for ep,r in mapto(e):U0[ep]=U0.get(ep,A())+H.perm(r)
    return {k:v for ep,M in U0.items() for k,v in tp(M,ep).items()}
def orient(i,j,H):
    # Hermitian H. Return (P_i H P_j + P_j H P_i)/2
    v=H.c*G[i,j]+sum((m*G[i,k]*G[l,j] for (k,l),m in H.B.items()),P())
    return (outer(i,j)*v+outer(j,i)*v.star())*F(1,2)
def hermtimes(T,H):
    # T Hermitian
    v={}
    for (i,j),m in T.B.items():
        v[i,j]=v.get((i,j),P())+m*H.c
        for (k,l),z in H.B.items():
            v[i,l]=v.get((i,l),P())+m*z*G[j,k]
    for (i,j),m in H.B.items():v[i,j]=v.get((i,j),P())+m*T.c
    return (A(T.c*H.c,v)+A(T.c*H.c,{(j,i):x.star() for (i,j),x in v.items()}))*F(1,2)
def ordered(D,H):
    # Matrix basis linear in H
    B=herm(0,1)*F(1,2)
    a=[M*f for M in (I,X,Y,B) for f in [hermtimes(V,H).tr() for V in (X,Y,B)]]
    a.extend([H,hermtimes(X,H),hermtimes(Y,H),orient(0,1,H),hermtimes(B,H)])
    r=one
    for _ in range(D+1):
        for v in a:yield v*r
        r=r*(2*xx-1)
def markgenerate(D):
    # Third moment is (9p_k)(P_k-I/3) minus the mean over the seven remaining.
    A0=list(ordered(D,Z-I*F(1,3)))
    Ax=list(ordered(D,X-I*F(1,3)))
    Ay=list(ordered(D,Y-I*F(1,3)))
    for e in [ZERO,U,V,UV]:
        for a,b,c in zip(A0,Ax,Ay):
            yield [(add(e,W),a),(add(e,U),b*F(1,7)),(add(e,V),c*F(1,7))]
        r=one
        for _ in range(D+2):
            for M in (I,X,Y,herm(0,1)*F(1,2)):
                yield [(add(e,W),M*r),(e,M*(r*F(-9,7))),(add(e,U),M*(r*F(1,7))),(add(e,V),M*(r*F(1,7)))]
            r=r*(2*xx-1)
    for e in [ZERO,U]:
        yield [(add(e,V),Y),(e,I*F(-3,8)),(add(e,U),X*F(1,8))]
        yield [(add(e,V),X*xx),(e,X*F(-3,8)),(add(e,U),X*F(1,8))]
        yield [(add(e,V),X),(e,X*F(-9,8)),(add(e,U),X*F(1,8))]
    yield [(U,X),(ZERO,I*F(-1,3))]
def emit(mode,i,alpha,h,e,H):
    out={}
    for ep,r in mapto(e):
        v=H.perm(r)
        def y(k,V):
            if k==3:merge(out,tp(V*h,ep))
            else:
                for l,f,g in pieces(V,r[k]):
                    key=(ep,0,2+r[k],l,f);out[key]=out.get(key,0)+g
        L=v-I*(v.tr()*alpha)
        if mode=='T':
            # additional ternary. Labels r[0],r[1],star. r[2] is excluded.
            y(i,L)
            gap=v-I*v.tr() if i==3 else v
            for l,f,g in pieces(gap):
                key=ep,0,6+3*r[2],l,f
                out[key]=out.get(key,0)+g
            for j in (0,1):
                if i not in (3,j):continue
                for f,g in v.tr().items():
                    key=ep,0,7+3*r[2]+j,0,f
                    # common trace with the marked effect, index by ordinary label rank
                    z=r[j]-(r[j]>r[2])
                    key=ep,0,7+3*r[2]+z,0,f
                    out[key]=out.get(key,0)+g*(-1 if i==3 else 1)
        elif mode=='S':y(3,v)
        else:
            assert mode=='B'
            y(i,I*(v.tr()*(1-2*alpha))-v)
            y(3 if i==0 else 0,L)
    return out
def pairbasis(d):
    # Scalar, normal and pair covariant operator Grams.
    r=2*xx-1
    N=I*(one-xx)-X-Y+herm(0,1)
    for K in [I,N]:
        for g in [one,xx,1*one-xx]:
            z=one;terms=[]
            for _ in range(2*d+1):terms.append(K*(g*z));z=z*r
            yield [[terms[i+j] for j in range(d+1)] for i in range(d+1)]
    H=herm(0,1)*F(1,2)
    for K in [[[X,H],[H,Y*xx]],[[Y,H],[H,X*xx]]]:
        for g in [one,1*one-xx]:
            z=one;terms=[]
            for _ in range(2*d+1):terms.append(g*z);z=z*r
            yield [[K[i%2][j%2]*terms[i//2+j//2] for j in range(2*d+2)] for i in range(2*d+2)]
def pairgram(alpha,h,d):
    for name,G,poly in [('uv',[(1,UV)],[ZERO]),('u',[(1,U)],[ZERO,V]),('r',[(3,UV),(-1,UUV)],[ZERO]),('c',[(3,ZERO),(-1,U)],[ZERO,V]),('b',[(1,ZERO)],[ZERO,U])]:
        for mode,i in [('T',0),('T',1),('T',3),('B',0),('B',3),('S',3)]:
            for no,B in enumerate(pairbasis(d)):
                n=len(B);size=n*len(poly)
                cols=[]
                for a in range(size):
                    for b in range(a+1):
                        l=1 if a==b else 2
                        H=B[a%n][b%n]
                        col={}
                        for m,e in G:
                            w=add(e,add(poly[a//n],poly[b//n]))
                            merge(col,emit(mode,i,alpha,h,w,H),m*l)
                        cols.append(col)
                yield (name,mode,i,no),size,cols
def markgram(alpha,h,d):
    yield from pairgram(alpha,h,d)
    for e in [ZERO,U,UV,UVW,UU,UUV]:
        for bi,n,ops in wt.raw(6,False):
            yield ('star',e,bi),n,[emit('S',3,alpha,h,e,H) for H in ops]
def gram(D,inc,alpha,m,a,b,c,k=0):
    assert inc
    h=float(os.getenv('TOP',1))
    for j,l in enumerate(markgenerate(int(os.getenv('D',1)))):
        yield ('new',j),0,[markcols(l)]
    yield from original(D,inc,alpha,m,a,b,c,k)
    yield from markgram(alpha,h,int(os.getenv('DEG',1)))
original=sdp.gram
sdp.gram=gram
if __name__=='__main__':run(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
