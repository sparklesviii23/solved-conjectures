from rules import *
from scipy.optimize import linprog
def box(r):
    # Every conditioned S satisfies u*Su <= 2 v*Sv for all unit u,v.
    P=r[:,:,None]*r[:,None,:].conj();rows=[];cuts=[]
    A=np.empty((0,7));bounds=[]
    for coord in range(7):
        pair=[]
        for sign in (1,-1):
            c=np.eye(7)[coord]*sign
            for _ in range(350):
                z=linprog(c,A_ub=A if len(A) else None,b_ub=np.zeros(len(A)) if len(A) else None,A_eq=[np.ones(7)],b_eq=[1],bounds=(0,1))
                if not z.success:raise ValueError(z.message)
                w=z.x;vals,U=np.linalg.eigh(np.einsum('i,ijk->jk',w,P))
                if vals[-1]-2*vals[0]<2e-7:break
                u,v=U[:,-1],U[:,0];cuts.append((u,v))
                rows.append(abs(r.conj()@u)**2-2*abs(r.conj()@v)**2);A=np.array(rows)
            d=np.maximum(0,-z.ineqlin.marginals)
            # lower bound c.w >= min_i (c + dA)_i.
            pair.append((float(z.fun),[(cuts[i],x) for i,x in enumerate(d) if x>1e-10]))
        bounds.append(pair)
    return bounds
def pack(a,g=10**10):return [np.rint(a.real*g).astype('int64').tolist(),np.rint(a.imag*g).astype('int64').tolist()]
def main():
    c=saved()['library-barrier'];r=unit(c['r']);x=np.rint(r.real*1e9)+1j*np.rint(r.imag*1e9);r=unit(x)
    w=np.array(c['w'],float);w/=sum(w)
    # Strictify the original sandwich on rounded rays if needed.
    e,U=np.linalg.eigh((r.T*w)@r.conj())
    if e[-1]/e[0]>1.999999:
        h=(U*np.sqrt(np.maximum(e,e[-1]/1.999999)/e))@U.conj().T;x=r@h.T;w*=np.sum(abs(x)**2,axis=1);w/=w.sum()
        x=np.rint(unit(x).real*1e10)+1j*np.rint(unit(x).imag*1e10);r=unit(x)
    e=np.linalg.eigvalsh((r.T*w)@r.conj());assert e[-1]<2*e[0]
    bounds=box(r);grid=10**10
    cut=[[[[pack(u),pack(v),round(a*grid)] for (u,v),a in comb] for val,comb in pair] for pair in bounds]
    h,tr,keys,B,d,V=build(r,True)
    y=np.array(next(o['y'] for o in map(json.loads,open('envelope.jsonl')) if o['name']=='library-barrier'))*.9998;y[:,0]+=.0002/7
    Y=matrices(y[None],V)[0]
    # Rational outward component bounds with slack for rounded cuts.
    interval=[[max(0,int(np.floor(pair[0][0]*1e5))-3),min(100000,int(np.ceil(-pair[1][0]*1e5))+3)] for pair in bounds]
    out=dict(r=pack(x,1),cost=[pack(m) for m in Y],bases=[pack(b) for b in B],cuts=cut,box=interval,w=np.rint(w*grid).astype('int64').tolist(),m=round((e[0]+e[-1]/2)/2*grid))
    print(interval,flush=True)
    s=y[:,0];st=s[np.array(T)].sum(1);H=np.einsum('iz,izn->n',y,h);G=H[35:].reshape(-1,4)
    L=(G[:,0]-np.linalg.norm(G[:,1:],axis=1)).reshape(35,3)
    lo,hi=np.array(interval).T/1e5;lo=lo[np.array(T)].prod(1);hi=hi[np.array(T)].prod(1)
    for rule in [H[:35],L.mean(1),np.minimum(H[:35],L.min(1))]:
        gap=(rule-st/12)*d*st;print('box lower normalized payoff of loss over budget',sum(np.maximum(gap,0)*lo+np.minimum(gap,0)*hi)/sum(hi*d*st**2))
    open('box.json','w').write(json.dumps(out))
if __name__=='__main__':main()
