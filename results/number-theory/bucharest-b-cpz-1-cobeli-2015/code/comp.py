import numpy as np, sys
from scipy import ndimage
def vp(n,p):
    c=0
    while n%p==0: n//=p; c+=1
    return c
def tri(p,K):
    A=np.zeros((K,K),dtype=np.uint8)
    r=np.array([vp(n,p) for n in range(1,K+1)],dtype=np.int16)
    A[0]=r
    for j in range(1,K):
        r=np.abs(r[:-1]-r[1:]); A[j,:K-j]=r
    return A
HEX=np.array([[0,1,1],[1,1,1],[1,1,0]])  # rows dj=-1,0,1 ; cols dk=-1,0,1 : (-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0)
SQ8=np.ones((3,3),int)
def analyse(p,K,thr=2,struct=HEX):
    A=tri(p,K)
    M=A>=thr
    lab,n=ndimage.label(M,structure=struct)
    hyp=np.zeros_like(M); 
    for j in range(K): hyp[j,K-1-j]=True
    trunc=set(np.unique(lab[hyp&M]))-{0}
    res=[]
    g=thr
    while p**g<=K:
        c=lab[0,p**g-1]; res.append((g,int(c),c in trunc)); g+=1
    # roots per component
    roots={}
    for k in np.nonzero(M[0])[0]:
        roots.setdefault(int(lab[0,k]),[]).append(k+1)
    multi={c:r for c,r in roots.items() if len(r)>1}
    west=np.nonzero(A[:,0]>=2)[0]
    return A,lab,res,multi,trunc,west
if __name__=='__main__':
    p=int(sys.argv[1]);K=int(sys.argv[2]); thr=int(sys.argv[3]) if len(sys.argv)>3 else 2
    for name,st in (('hex',HEX),('sq8',SQ8)):
        A,lab,res,multi,trunc,west=analyse(p,K,thr,st)
        labs=[c for g,c,t in res]
        print(name,'p',p,'K',K,'S(p,g) labels',res,'distinct',len(set(labs))==len(labs))
        print('  multi-root comps (non-trunc):',{c:r[:6] for c,r in multi.items() if c not in trunc} if multi else {}, 'n multi',len(multi))
        print('  west E2 rows:',west[:10]+1)
