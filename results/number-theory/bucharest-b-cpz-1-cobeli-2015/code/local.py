"""Exact local computation of the Z-soliton S(p,g) of the p-tomography of T_{N*}.
Row 1 of the exponent matrix: e[1,n] = v_p(n), n>=1.  e[j,k] = |e[j-1,k]-e[j-1,k+1]|.
Cell (j,k) depends exactly on row-1 cells k..k+j-1.
We take the row-1 window [m-W, m+W] (m=p^g, W<m) and compute the full sub-triangle over it:
cell (j,k) is exact iff m-W <= k and k+j-1 <= m+W.
Soliton = connected component of {e>=thr} containing (1,m), adjacency HEX (brick layout) or SQ8.
The component is certified complete if it has no cell adjacent to a non-computed cell."""
import numpy as np
from scipy import ndimage
HEX=np.array([[0,1,1],[1,1,1],[1,1,0]])
SQ8=np.ones((3,3),int)
def vp(n,p):
    c=0
    while n%p==0: n//=p; c+=1
    return c
def window_row(p,g,W):
    m=p**g
    assert W<m
    # v_p(m+r) = v_p(|r|) for 0<|r|<p^g ; exact
    r=np.arange(-W,W+1)
    out=np.empty(len(r),dtype=np.int16)
    for i,x in enumerate(r):
        out[i]= g if x==0 else vp(abs(int(x)),p)
    return out
def triangle(row):
    L=len(row); A=np.full((L,L),0,dtype=np.int16); valid=np.zeros((L,L),bool)
    r=row.astype(np.int16); A[0]=r; valid[0]=True
    for j in range(1,L):
        r=np.abs(r[:-1]-r[1:]); A[j,:L-j]=r; valid[j,:L-j]=True
    return A,valid
def soliton(p,g,W,thr=2,struct=HEX):
    row=window_row(p,g,W); A,valid=triangle(row); L=len(row)
    M=(A>=thr)&valid
    lab,_=ndimage.label(M,structure=struct)
    c=lab[0,W]
    C=(lab==c)
    # boundary: valid cells adjacent (under struct) to invalid cells (outside window). Left edge col 0 has left neighbours outside; hypotenuse cells have right/lower neighbours outside.
    J,K=np.nonzero(C)
    complete=True
    offs=[(dj-1,dk-1) for dj in range(3) for dk in range(3) if struct[dj,dk] and not (dj==1 and dk==1)]
    for j,k in zip(J,K):
        for dj,dk in offs:
            jj,kk=j+dj,k+dk
            if jj<0: continue  # above row 1: nothing
            if kk<0 or kk>=L or jj>=L or not valid[jj,kk]:
                complete=False;break
        if not complete: break
    roots=[int(k)-W for k in np.nonzero(C[0])[0]]   # offsets r of row-1 cells in component
    return dict(p=p,g=g,W=W,complete=complete,cells=int(C.sum()),depth=int(J.max()+1),
                left=int(W-K.min()),right=int(K.max()-W),roots=roots,maxval=int(A[C].max()),C=C,A=A)
def solve(p,g,thr=2,struct=HEX,W0=16,Wmax=6000):
    W=W0
    while True:
        W=min(W,p**g-1)
        s=soliton(p,g,W,thr,struct)
        if s['complete'] or W>=min(Wmax,p**g-1): return s
        W*=2
if __name__=='__main__':
    import sys
    p=int(sys.argv[1]); G=int(sys.argv[2])
    for g in range(2,G+1):
        s=solve(p,g)
        print(p,g,'complete',s['complete'],'W',s['W'],'cells',s['cells'],'depth',s['depth'],'cols [m-%d,m+%d]'%(s['left'],s['right']),'roots',s['roots'])
