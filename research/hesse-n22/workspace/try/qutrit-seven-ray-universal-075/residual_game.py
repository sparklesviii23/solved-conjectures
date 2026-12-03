"""Minimize two Givens gain bounds on the live repeated-label residual."""
from responses import *
def run():
    data=json.loads((ROOT/'quadratic-test.json').read_text());out=[]
    for kind,row in data.items():
        c=row['geometry'];r=unpack(c['r']);w=np.array(c['weights']);F,meta,_,V=geometry(r)
        wt=np.array([np.prod(w[list(T)])*abs(np.linalg.det(r[list(T)].T))**2 for T in TS]);wt/=wt.sum()
        v=cp.Variable((7,4));vec=cp.reshape(v,(28,),order='C');con=[cp.SOC(v[:,0],v[:,1:],axis=1),2*cp.sum(v[:,0])==1]
        Y=[sum(v[i,k]*(W@P[k]@W.conj().T) for k in range(4)) for i,W in enumerate(V)]
        for i,j in itertools.permutations(range(7),2):
            con.append(((5/3)*v[i,0]-v[j,0]/6)*np.eye(3)-Y[i]+Y[j]>>0)
        dm=cp.hstack([2*(v[TS[t][a],0]+v[TS[t][b],0]) for t,k,a,b in meta])
        s=cp.Variable(35);rhs=s[np.repeat(np.arange(35),12)];obj=(wt@s if kind=='weighted' else cp.max(s))
        field=[F[:,h]@vec for h in range(4)]
        for improved in (False,True):
            # For the better column assignment, replace -d by |d|. Each
            # branch is represented by its own rotated second-order cone.
            ac=list(con)
            for sign in ((-1,1) if improved else (-1,)):
                h=rhs-field[0]-sign*field[3]
                ac.append(cp.norm(cp.vstack([2*field[1],2*field[2],h-dm]),axis=0)<=h+dm)
            problem=cp.Problem(cp.Minimize(obj),ac);problem.solve(solver='CLARABEL')
            if v.value is None:
                out.append(dict(kind=kind,improved=improved,status=problem.status));continue
            y=v.value.copy();y[:,0]=np.maximum(y[:,0],np.linalg.norm(y[:,1:],axis=1));y/=2*y[:,0].sum()
            g=F@y.ravel();den=np.array([2*(y[TS[t][a],0]+y[TS[t][b],0]) for t,k,a,b in meta])
            value=g[:,0]+(abs(g[:,3]) if improved else -g[:,3])+(g[:,1]**2+g[:,2]**2)/den
            oracle=g[:,0]+np.linalg.norm(g[:,1:],axis=1)
            M=[W@np.einsum('k,kmn->mn',yy,P)@W.conj().T for W,yy in zip(V,y)]
            pair=max(y[i,0]*(-5/3)+y[j,0]/6+np.linalg.eigvalsh(M[i]-M[j])[-1] for i,j in itertools.permutations(range(7),2))
            score=lambda z: wt@z.reshape(35,12).max(1) if kind=='weighted' else z.max()
            out.append(dict(kind=kind,improved=improved,name=row['name'],status=problem.status,
                            absolute_bound=score(value),G1=score(oracle),max_repeated=pair,cost=y.tolist()))
    (ROOT/'residual-game.json').write_text(json.dumps(out,indent=2))
    print([(a['kind'],a['improved'],a.get('absolute_bound'),a.get('G1'),a.get('max_repeated')) for a in out])
if __name__=='__main__':
    import itertools
    run()
