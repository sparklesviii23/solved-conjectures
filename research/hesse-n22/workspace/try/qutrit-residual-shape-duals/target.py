from expand import *
import tight
def collect(i):
    d=np.load("../qutrit-adaptive-filter-triples/rows.npz")
    z=np.load("../qutrit-adaptive-filter-triples/full.npz")
    r=d["rows"][i]
    J=np.einsum("ijk,i->jk",augment(r[None],z['args'])[0][0],z['z'])
    saved=[];parts=[]
    old=tight.addcuts;old2=tight.onecut
    def track(r,c,k):
        v,C,aux=propose(r,c,k)
        for t in np.flatnonzero(v<-1.e-8):
            for m in range(3):parts.append((t,m,aux[0][t],aux[1][t],aux[2][t]))
        return old(r,c,k)
    def single(r,c,cache,it):
        cuts,val=old2(r,c,cache,it)
        if len(cuts):
            i,j,E,w,F=cache[-1]
            t=np.where((pair==[i,j]).all(axis=1))[0][0]
            g=g4 if i==j else g5
            for m in range(3):parts.append((t,m,I+np.sqrt(g)*E,w,F))
        return cuts,val
    tight.addcuts=track;tight.onecut=single
    try:
        v,c,h,Z=tight.fix(r,d["cost"][i],J,.79313,8432+i,35,4)
    finally:
        tight.addcuts=old;tight.onecut=old2
    raw=Z[99:];assert len(parts)==len(raw)
    print("tracked",i,v,len(raw))
    v,t,c,z,u=optimize(r,raw,1)
    print("maximin",i,v,t,np.flatnonzero(u>1.e-6))
    k,b,T,rho,P=zip(*parts)
    np.savez("target%d.npz"%i,row=r,c=c,margin=v,z=z,u=u,k=k,b=b,T=T,rho=rho,P=P,raw=raw)
if __name__=="__main__":
    for i in [10,13]:collect(i)
