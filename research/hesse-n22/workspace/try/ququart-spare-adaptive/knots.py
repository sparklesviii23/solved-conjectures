"""FLOAT probes of tighter trace grids for adaptive spare rule."""
from fit4 import *
def knots(v,ml,mh,style):
    a=F(ml);b=(4/(1-F(v))-3)*F(mh)
    grids=[['1','1.25','1.7','2.3','3.4','5'],['.9','1','1.16','1.45','2','3.5','5'],
      ['.97','1.15','1.4','1.85','2.6','4'],['.95','1.08','1.25','1.5','1.85','2.2','3','4.5']]
    return sorted(set([a,b]+[F(x) for x in grids[style] if a<F(x)<b]))
def trygrid(v,ml,mh,k,np,verb=False):
    b=Band(v,'.763',ml,mh,pgrid(np),knots(v,ml,mh,k))
    t=b.solve(verbose=verb)
    print('probe',v,ml,mh,k,np,'t',t,'eta',b.z[b.iE] if t else 0,flush=True)
    return b
if __name__=='__main__':
    for i in [1,0,2,3]:
        for m in ['.79','.8','.81','.82','.83','.85']:
            trygrid('.61',m,F(m)+F(1,100),i,8)
