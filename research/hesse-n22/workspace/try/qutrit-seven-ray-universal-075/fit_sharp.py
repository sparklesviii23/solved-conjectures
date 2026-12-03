"""Fit a square system for the balanced mixture of optimal Hesse polar triples."""
from seeds import ROOT,np,json
from itertools import combinations
from scipy.optimize import linprog
def fit():
 om=np.exp(2j*np.pi/3);base=np.array([[0,1,-om**s] for s in range(3)])
 Z=np.concatenate([np.roll(base,-d,axis=1) for d in range(3)])[:7]
 cols=[];subs=[]
 for T in combinations(range(7),3):
    A=Z[list(T)].T;u,s,v=np.linalg.svd(A)
    if min(s)<.1:continue
    U=u@v;eq=np.zeros((7,3))
    for j,i in enumerate(T):
        z=Z[i];inds=np.flatnonzero(abs(z)>.2);f=z.copy();f[inds[0]]*=-1
        e=np.eye(3)[np.argmin(abs(z))]
        a=np.vdot(e,U[:,j]);b=np.vdot(f,U[:,j])
        eq[i]=[2*abs(a)**2-abs(b)**2,(a*b.conjugate()).real,(a*b.conjugate()).imag/np.sqrt(3)]
    cols.append(np.r_[1,eq.ravel()]);subs.append(T)
    coeff=np.linalg.solve(np.vander(s*s,3,increasing=True),1/s)
 M=np.array(cols).T;b=np.eye(len(M))[0]
 lp=linprog(np.zeros(len(cols)),A_eq=M,b_eq=b,bounds=(0,None),method='highs')
 sel=np.flatnonzero(lp.x>1e-7);assert len(sel)==22
 K=M[:,sel];inv=np.linalg.inv(K);D=10**12
 enc=lambda a:np.rint(a*D).astype('int64').tolist()
 rec=dict(scale=D,poly=enc(coeff),triples=[subs[i] for i in sel],inverse=enc(inv),masses=enc(lp.x[sel]))
 print('float reference',min(lp.x[sel]),np.linalg.norm(inv,ord=np.inf),coeff)
 (ROOT/'hesse-sharp.json').write_text(json.dumps(rec))
if __name__=='__main__':fit()
