from mix import *
def solve_full(r,alpha=.068):
    keys=list(combinations(range(5),3))
    D=cost(r)
    t=cp.Variable()
    c=[]
    weights=[]
    counts=[0]*5
    totals=[0]*5
    data=[]
    for ids in keys:
        W=cp.Variable(nonneg=True)
        M=[cp.Variable((3,3),hermitian=True) for i in ids]
        weights.append(W)
        for i,j in enumerate(ids):
            totals[j]+=M[i]
            counts[j]+=W
            c.extend([M[i]>>0,cp.real(cp.trace(M[i]))==W])
        c.append(sum(M)==W*I)
        data.append((ids,W,M))
    c.append(sum(weights)==1)
    for k in range(5):
        S=totals[k]
        if k<4:
            Y=D[k]@S@D[k]
            c+=[(alpha*counts[k]-t)*I-(Y+Y.H)/2 >>0]
        else:c+=[cp.real(S[2,2])+t<=alpha*counts[k]]
    prob=cp.Problem(cp.Maximize(t),c)
    val=prob.solve(solver="CLARABEL")
    return val,[(u.value,ids,[m.value for m in M]) for ids,u,M in data if u.value>1.e-6]
if __name__=='__main__':
    r=rays4()
    for alpha in [.05,.04,.035,.03,.025,.02,.015]:
        v,mix=solve_full(r,alpha)
        print(alpha,v,len(mix),flush=True)
    val,solution=solve_full(r,.044)
    print("chosen",val,len(solution))
    records=[]
    for weight,ids,mats in solution:
        denominator=10**10
        W=int(round(float(weight)*denominator))+3000
        parts=[]
        for X in mats[:2]:
            M=np.rint(np.stack([X.real,X.imag],axis=2)*denominator).astype(np.int64)
            M[0,0,0]+=1000
            M[1,1,0]+=1000
            M[2,2,0]=W-M[0,0,0]-M[1,1,0]
            assert np.array_equal(M[:,:,0],M[:,:,0].T)
            assert np.array_equal(M[:,:,1],-M[:,:,1].T)
            parts.append(M.tolist())
        records.append([W,ids,*parts])
    Path('mixture.json').write_text(json.dumps(records,separators=(',',':'))+"\n")
