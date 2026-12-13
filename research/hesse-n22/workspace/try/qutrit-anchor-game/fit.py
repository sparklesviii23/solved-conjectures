from family import *
import json
a=.613
u=.4612
x=(1-a)/(2*u)
y=1-1/(3-a-2*u)
al=.0689572
d1,d2,t,w,c,b=np.array([354189,416112,243251,859552,16223,991808])/1.e6
D=np.diag([(x/(1-x))**.5,1,((1-y)/y)**.5])
def labels():
    m=np.diag([0,d1,d2])
    def g(s):return t*P(np.array([(1-x)**.5,-s*x**.5,0]))+np.diag([0,0,w])
    def h(s):return b*P(np.array([0,(1-y)**.5,-np.exp(1j*s*np.pi/3)*y**.5]))+np.diag([c,0,0])
    return m,g(1),g(-1),h(0),h(1),h(-1)
def dual3(C):
    E=psd(I)
    m=np.zeros((3,21,11))
    for j in range(3):
        m[j,:,:8]=psd(H).T
        m[j,:,8+j]=E
    q=np.r_[np.zeros(8),-np.ones(3)]
    cones=[cl.PSDTriangleConeT(6) for _ in range(3)]
    settings=cl.DefaultSettings()
    settings.verbose=False
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=2.e-10
    so=cl.DefaultSolver(sp.csc_matrix((11,11)),q,sp.csc_matrix(m.reshape(-1,11)),psd(C).ravel(),cones,settings).solve()
    h=np.array(so.x)
    L=np.einsum("i,ijk->jk",h[:8],H)
    L=L.real
    return L,h[8:]
if __name__=="__main__":
    L=np.array(labels())
    C=L-al*L.trace(axis1=1,axis2=2).real[:,None,None]*I
    out=[]
    for T in [[0,1,2],[0,1,3],[0,4,5]]:
        A,h=dual3(C[T])
        print(T,'sum',h.sum(),'slacks',np.linalg.eigvalsh(C[T]-A-h[:,None,None]*I)[:,0])
        m=np.rint((D@A@D)*1.e8).astype(int).tolist()
        s=(np.rint(h*1.e8)-50).astype(int).tolist()
        out.append([m,s]);print(m,s)
    for i,j in [(0,1),(0,3),(1,2),(1,3),(4,5)]:
        print(i,j,[float(np.linalg.eigvalsh(C[k]-C[l])[0]+C[l].trace().real) for k,l in [(i,j),(j,i)]])
    with open('proof.json','w') as f:json.dump(out,f);f.write('\n')
