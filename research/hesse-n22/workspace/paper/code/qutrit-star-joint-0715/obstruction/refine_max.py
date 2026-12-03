from edge_fit import *
from scipy.optimize import minimize
best=1
for k,init in [(5,[.144,.604,.45,.32]),(4,[.165,.5,.5,.4]),(3,[.175,.53,.52,.4]),(6,[.128,.6,.5,.35])]:
 y=init
 for den in (16,24):
  def test(y):
   global best
   u,m,ca,cb=np.round(y,4)
   if not(.10<u<min(.30,.96/k) and .32<m<.66 and .2<ca<.90 and .1<cb<.90):return .25
   r=fit(k,u,m,ca,cb,den=den)
   if not r:return .25
   if r[0]<best:
    best,d=r;print(best,k,den,list(np.round(y,4)),flush=True);(here/'max_refined_virtual.json').write_text(json.dumps(d))
   return r[0]
  sol=minimize(test,y,method='Nelder-Mead',options={'maxiter':80,'xatol':.0005,'initial_simplex':np.vstack([y,np.array(y)+np.diag([.005,.025,.04,.04])])})
  y=sol.x
