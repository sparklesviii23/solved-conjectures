from run import cases
from solve import *
from scipy.optimize import minimize_scalar
import cvxpy as cp,json
from pathlib import Path
cs=cases();rows=list(map(json.loads,open('results.jsonl')))
for a in json.load(open('refined.json')):
    next(row for row in rows if row['name']==a['name'])['both']=a
sur=[r for r in rows if 'survivor' in r['groups']]
def group(name):
    return [r for r in rows for _ in range(r['groups'].count(name))]
def stats(rr,k):
    v=[s[k]['v'] for s in rr];which=min(rr,key=lambda s:s[k]['v'])
    return len(v),min(v),np.median(v),sum(x<.75 for x in v),which['name']
print('pure',stats(group('survivor'),'pure'))
for g in ['survivor','finalist','barrier','top100']:print(g,stats(group(g),'both'))
print('all',stats(rows,'both'))
print('barrier pure',group('barrier')[0]['pure']['v'])
for low,high in [(0,.45),(.45,.55),(.55,.65),(.65,1.01)]:
    sel=[r['both']['polar'] for r in rows if low<=r['both']['D']<high]
    print('bin',low,high,len(sel),np.quantile(sel,[0,.25,.5,.75,1]).tolist() if sel else None)
formula=[]
for r in sorted(sur,key=lambda r:r['pure']['v'])[:12]:
    geo=cs[r['name']]['r'];geo=geo/np.linalg.norm(geo,axis=1)[:,None]
    P=geo[:,:,None]*geo[:,None,:].conj()
    w=cp.Variable(7,nonneg=True);k=cp.Variable();S=sum(w[j]*P[j] for j in range(7))
    cp.Problem(cp.Minimize(k),[S-np.eye(3)>>0,k*np.eye(3)-S>>0]).solve(solver='CLARABEL')
    weight=np.maximum(w.value,0);weight/=weight.sum()
    h,tr,_,_,d,_=build(geo,False);p=weight[np.array(T)].prod(1);ok=(p>1e-14)&(d>1e-14)
    def score(alpha,detail=False):
        z=np.log(p[ok])+alpha*np.log(d[ok]);a=np.zeros(35);a[ok]=np.exp(z-z.max());a/=sum(a)
        mass=tr@a;H=h@a;active=mass>1e-14
        v=1-3*np.max((H[:,0]+np.linalg.norm(H[:,1:],axis=1))[active]/mass[active])
        return (float(v),float(sum(abs(a-np.array(r['pure']['x'])))/2)) if detail else -v
    grid=np.linspace(-12,32,221);j=np.argmin([score(x) for x in grid]);af=minimize_scalar(score,bounds=(grid[max(0,j-1)],grid[min(220,j+1)]),method='bounded').x
    formula.append(dict(name=r['name'],optimal=r['pure']['v'],kappa=k.value.item(),w=weight.tolist(),alpha=float(af),volume=score(1,True),fit=score(af,True)))
Path('formula.json').write_text(json.dumps(formula,indent=2))
for k in ('volume','fit'):
    diff=[a['optimal']-a[k][0] for a in formula]
    print(k,'vis range',np.quantile([a[k][0] for a in formula],[0,.5,1]),'deficit',np.quantile(diff,[0,.5,1]),'wins',sum(a[k][0]>=.75 for a in formula),'median TV',np.median([a[k][1] for a in formula]))
print('alphas',[round(a['alpha'],2) for a in formula])
