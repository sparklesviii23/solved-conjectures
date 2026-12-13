from subsets import *
from scipy.optimize import linprog
def rays(t=0.):
    z=np.exp(2j*np.pi/3)
    return np.array([np.roll([1.,-np.exp(1j*t)*z**i,0.],-j) for j in range(3)for i in range(3)])/np.sqrt(2)
alpha=(1-(1+4*np.cos(np.pi/9))/6)/3
def generate(V):
    Y=planes(V)
    M=[]
    for J in combinations(range(9),3):
        x=V[list(J)].T
        if abs(np.linalg.det(x))<.05:continue
        u,s,w=np.linalg.svd(x)
        U=u@w
        B=np.zeros((9,3))
        for i,r in zip(J,U.T):
            p=adj(Y[i])@r
            B[i]=[abs(p[0])**2-alpha,(p[0]*p[1].conj()).real,(p[0]*p[1].conj()).imag]
        M.append((J,B.ravel()))
    return M
def run():
    V=rays();M=generate(V)
    print("full rank",np.linalg.matrix_rank([r for t,r in M]))
    K={}
    for k in range(3,10):
        good=0;z=None;S={}
        for J in combinations(range(9),k):
            X=[np.r_[1.,t]for G,t in M if set(G)<=set(J)]
            if X:
                r=linprog(np.zeros(len(X)),A_eq=np.array(X).T,b_eq=np.r_[1.,np.zeros(27)])
                T=(len(X),np.linalg.matrix_rank(np.array(X)[:,1:],tol=1.e-10),r.success)
                S[T]=S.get(T,0)+1
                if r.success:good+=1;z=(J,sum(r.x>1.e-6))
                if T not in K and k==6:
                    print("sample",T,J)
                    if r.success:
                        L=[G for G,t in M if set(G)<=set(J)]
                        print("weights",r.x.round(10))
                        print("incidence",np.array([sum(q for g,q in zip(L,r.x)if i in g)for i in J]))
                    K[T]=J
        print(k,good,z,S)
if __name__=="__main__":run()
