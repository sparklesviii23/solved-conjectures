from run import cases
from solve import *
from pathlib import Path
import json,sys,cvxpy as cp
def pack(a,grid):return [np.rint(a.real*grid).astype('int64').tolist(),np.rint(a.imag*grid).astype('int64').tolist()]
def generate():
    data=list(map(json.loads,open('results.jsonl')));cs=cases()
    ranking=[]
    for row in sorted(data,key=lambda a:a['both']['v'])[:10]:
        key=row['name'];res=solve(cs[key]['r'],steps=25);ranking.append((res['v'],key,res))
    Path('refined.json').write_text(json.dumps([dict(name=k,**res) for _,k,res in ranking]))
    vv,key,res=min(ranking);r=cs[key]['r'];grid=10**14
    q=r/np.linalg.norm(r,axis=1)[:,None];P=q[:,:,None]*q[:,None,:].conj()
    h,tr,keys,B,d,V=build(r,True);x=np.array(res['x'])
    # Save the original binary64 components as exact rational numbers.
    out=dict(name=key,r=[[[float(z.real).hex(),float(z.imag).hex()] for z in row] for row in r],grid=grid,v_num=int(vv*1000),polar=[],anch=[])
    for i,w in enumerate(x[:35]):
        if w>1e-6:out['polar'].append([T[i],round(w*grid),pack(B[i],grid)])
    for (i,j,l),(w,*b) in zip(keys,x[35:].reshape(-1,4)):
        if w<=1e-6:continue
        X=((I-P[i])+.999999*np.einsum('k,kij->ij',b,V[i]@SIG@V[i].conj().T)/max(w,np.linalg.norm(b)))/2
        out['anch'].append([[i,j,l],round(w*grid),pack(X,grid)])
    w=cp.Variable(7,nonneg=True);m=cp.Variable();g=cp.Variable();S=sum(w[i]*P[i] for i in range(7))
    cp.Problem(cp.Maximize(g),[cp.sum(w)==1,S-(m+g)*I>>0,(2*m-g)*I-S>>0]).solve(solver='CLARABEL')
    out['weights']=np.rint(w.value*grid).astype('int64').tolist();out['floor']=round(m.value*grid)
    Path('certificate.json').write_text(json.dumps(out));print(key,vv,len(out['polar']),len(out['anch']),g.value)
if __name__=='__main__':generate()
