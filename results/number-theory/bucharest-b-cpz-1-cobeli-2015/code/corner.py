"""Corner lemma check: for root m with v_p(m)=g and j<p^g, the right corner e[j,m] and the left corner
e[j,m-j+1] both equal R_j where R_1=g, R_{j+1}=|R_j - W_j|, W_j = e[j,1] (west edge of the p-tomography).
Compare the corner exit depth J_g = max{j: R_i>=2 for all i<=j} with the soliton depth D_g."""
import numpy as np, json, sys
from local import window_row, triangle
def west(p,K):
    r=np.array([0]+[0]*0,dtype=np.int16)
    def vp(n):
        c=0
        while n%p==0: n//=p; c+=1
        return c
    r=np.array([vp(n) for n in range(1,K+1)],dtype=np.int16); W=[int(r[0])]
    for j in range(1,K): r=np.abs(r[:-1]-r[1:]); W.append(int(r[0]))
    return W
rows=sum((json.load(open(f'logs/local_{x}.json')) for x in 'abc'),[])
out={}
for p in sorted(set(r['p'] for r in rows)):
    Wp=west(p,4000)
    assert max(Wp[1:])<=1
    res=[]
    for r in rows:
        if r['p']!=p or r['thr']!=2 or r['adj']!=0: continue
        g=r['g']; R=g; j=1
        while True:
            Rn=abs(R-Wp[j-1])
            if Rn<2: break
            R=Rn; j+=1
        res.append((g,j,r['depth']))
    eq=sum(1 for g,J,D in res if J==D); ge=all(D>=J for g,J,D in res)
    out[p]=dict(n=len(res),corner_exit_equals_depth=eq,depth_ge_exit=ge,first=res[:8])
    print(p,'west edge <=1 up to row 4000:',True,'#g with D_g==J_g:',eq,'/',len(res),'D>=J always',ge,'sample (g,J,D):',res[:6])
# direct check of the corner values for a few (p,g)
for p,g,W in ((3,9,40),(13,5,200),(17,4,200),(31,6,300)):
    A,valid=triangle(window_row(p,g,W)); Wp=west(p,W)
    R=g; ok=True
    for j in range(1,W):
        if A[j-1,W]!=R or A[j-1,W-j+1]!=R: ok=False;break
        R=abs(R-Wp[j-1])
    print('corner recursion exact for',(p,g),'rows 1..%d:'%(W-1),ok)
