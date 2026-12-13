from gradients import *
def operators():
    V=rays();Y=planes(V)
    W={g:float(interval(t)[0])for g,t in calc().items()}
    H=np.array([P[0],P[1],P[2]/np.sqrt(2),P[3]/np.sqrt(2)])
    D=np.zeros((24,9,3,3),complex)
    for k,i in enumerate(base):
        D[k*4:k*4+4,i]=Y[i]@H@adj(Y[i])
    T=[];L=[]
    for J,w in W.items():
        a,b,c=np.linalg.svd(V[list(J)].T)
        U=a@c
        L.append([np.trace(M[:,list(J)]@(np.array([outer(r,r)for r in U.T])-alpha*I),axis1=-1,axis2=-2).real.sum()for M in D[:,None]])
        for i,j in combinations(range(3),2):
            z=np.sqrt(w)*U[:,i].conj()@(D[:,J[i]]-D[:,J[j]])@U[:,j]
            T.extend([z.real,z.imag])
    return np.array(T),np.array(L)
if __name__=="__main__":
    T,L=operators()
    for c in [0,.001,.1,1.,1000.]:
        s=np.linalg.eigvalsh(T.T@T+c*L.T@L)
        print(c,s[:6],s[-1])
