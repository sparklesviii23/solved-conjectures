import numpy as np
from scipy.optimize import differential_evolution,linprog,minimize
a,b,c,e,f,g,L=np.array([-32327674,54527537,156613169,83124848,-61567614,-28609282,2391429])*9994e-12
def cost(x,sg,vec=False):
 t,alpha,beta=x
 ray=np.array([np.cos(alpha),np.sin(alpha)*np.cos(beta),np.sin(alpha)*np.sin(beta)])
 p=ray**2
 T=np.array([1+t,1-t,0]);V=T*T-T;dot=T@p
 h=1/3+a*(dot+t*t-3/4)+b*(V@p/2-1/16)
 B=np.diag([h+L*(dot*y-t*t*l-(dot-2*t*t)/3)+(c*(2*y-l)+e*(2*z-2*y*l-(4*t*t-2*dot)/3)+f*(2*t*t*y-dot*l/2-(2*t*t-dot)/3)+g*(l*l*y-((1-t*t)*p[1-i] if i<2 else 0)-2*z*y))/3 for i,(y,l,z) in enumerate(zip(p,T,V))])
 for i,j in [(0,1),(0,2),(1,2)]:
  extra=(1-t*t)*(i==0 and j==1)
  B[i,j]=B[j,i]=(L*dot+(2*c-e*(T[i]+T[j])+f*(2*t*t+extra*(1+sg)/2)+g*(T[i]*T[j]-V[i]-V[j]-sg*extra))/3)*ray[i]*ray[j]
 vals,U=np.linalg.eigh(B)
 return (ray,U[:,0]) if vec else 3*vals[0]/max((1-t*t)*p[2],1e-16)
cuts=[]
for sg in [-1,1]:
 opt=differential_evolution(cost,[(0,.99999999),(1e-7,np.pi/2),(1e-7,np.pi/2)],args=(sg,),seed=134,tol=1e-9)
 for start in [(t,a,b) for t in [0,.49,.75] for a in [.3,.85,1.3,np.pi/2] for b in [.4,.85,np.pi/2]]:
  trial=minimize(cost,start,args=(sg,),bounds=[(0,.99999999),(1e-7,np.pi/2),(1e-7,np.pi/2)],method="L-BFGS-B",tol=1e-13)
  if trial.fun<opt.fun:opt=trial
 from scipy.optimize import minimize_scalar
 edge=minimize_scalar(lambda t:cost([t,np.pi/2,np.pi/2],sg),bounds=(.81,.88),method="bounded")
 if edge.fun<opt.fun:opt.fun=edge.fun;opt.x=[edge.x,np.pi/2,np.pi/2]
 ray,y=cost(opt.x,sg,True)
 cuts.append(opt.fun)
 print(sg,opt.fun,round(opt.x[0]*1e8),np.rint(1e7*ray).astype(int),np.rint(1e7*y).astype(int),flush=True)
# Small positive minimum line response. Keep the seven old coefficients fixed.
print(linprog([-1,1],A_ub=[[1,1] for x in cuts],b_ub=cuts,bounds=[(0,None),(.0000014,None)]).x)
