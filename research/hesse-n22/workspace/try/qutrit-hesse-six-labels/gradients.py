from distributions import *
from proof import calc,base,image,affine_maps,interval
def gradients():
    V=rays();Y=planes(V)
    W={g:float(interval(t)[0])for g,t in calc().items()}
    Ms={}
    for p in affine_maps():
        S=image(base,p)
        if S in Ms:continue
        M=np.zeros((9,3,3),complex)
        for t,w in W.items():
            G=image(t,p)
            a,b,c=np.linalg.svd(V[list(G)].T)
            U=a@c
            for i,r in zip(G,U.T):M[i]+=w*outer(r,r)
        Ms[S]=M
    G=np.stack(list(Ms.values()))
    P=outer(V,V)
    T=(I-P)@G@P+P@G@(I-P)
    return G,T,Ms
def run():
    G,T,Ms=gradients()
    s=np.linalg.svd(np.column_stack([T.real.reshape(72,-1),T.imag.reshape(72,-1)]),compute_uv=False)
    print("singular",s[:32])
    print("norm",np.linalg.norm(T[0]),np.linalg.norm(T.sum(axis=0)))
    print("minimum incidence",np.min(tr(G)[tr(G)>1.e-6]))
    M=T[0];print("block norms",np.linalg.norm(M,axis=(1,2)))
if __name__=="__main__":run()
