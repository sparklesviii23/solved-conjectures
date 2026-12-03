"""Find an exact orbit mixture of the optimum Hesse polar triples."""
from seeds import *
from itertools import combinations
from scipy.optimize import linprog
from lock import perp_basis
def fit():
 R=hesse()[:7];Ts=list(combinations(range(7),3)); cols=[];subs=[]
 for T in Ts:
    A=R[list(T)].T;u,s,v=np.linalg.svd(A)
    if np.linalg.det(A.conj().T@A).real<.1:continue
    U=u@v;c=np.zeros((7,3))
    for j,i in enumerate(T):
        h=perp_basis(R[i]).conj().T@U[:,j];M=np.outer(h,h.conj())
        c[i]=[float(M[0,0].real-M[1,1].real),2*M[0,1].real,2*M[0,1].imag]
    cols.append(c.ravel());subs.append(T)
 C=np.array(cols).T
 lp=linprog(np.zeros(len(subs)),A_eq=np.vstack([np.ones(len(subs)),C]),b_eq=np.r_[1,np.zeros(21)],bounds=(0,None),method='highs')
 print('n',len(subs),'rank',np.linalg.matrix_rank(C,tol=1.e-10),'solved',lp.success)
 if lp.success:
    print([(T,round(x,9)) for T,x in zip(subs,lp.x) if x>1e-8])
    from fractions import Fraction
    print([(T,str(Fraction(x).limit_denominator(10000))) for T,x in zip(subs,lp.x) if x>1e-8])
if __name__=='__main__':fit()
