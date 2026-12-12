from library import *
from interpolate import prior,n
def six():
    yield 'two-trine',list(prior.special())[1][1]
    yield 'icosahedron',list(prior.special())[-2][1]
    V=n.F.T[[0,1,2,3,4,4]].copy()
    f=V[4].copy()
    for e in [0.,1.e-5,.01,.1,.3,.5]:
        B=V.copy()
        Z=np.sqrt(1-e*e)
        for i in range(2):
            B[i],B[i+4]=Z*V[i]+e*f,Z*f-e*V[i]
        yield f'rotated-{e}',B
    for label,row in prior.rows.items():
        if int(row['n'])==6:
            yield label,prior.frame(label)[0]
if __name__=='__main__':
    for i,r in six():
        x=[solve(r,m)[-1] for m in range(4)]
        print(i,*(round(v,8) for v in x),flush=True)
