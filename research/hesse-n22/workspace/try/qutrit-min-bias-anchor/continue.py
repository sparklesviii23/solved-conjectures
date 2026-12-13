from search import *
def follow(par):
    source,idx=par
    x=np.load('global/'+str(source)+'.npz')
    n=len(x['u'])
    z=pack(x['r'][1:]*np.sqrt(x['u'][1:,None])/np.sqrt(np.array([1.,1.,1-x['u'][0]])))
    a=.00015
    vals=[]; out={}
    for d in [.1,.09,.08,.07,.06,.05,.04,.03]:
        ans=minimize(value,z,args=(a,d),method='L-BFGS-B',jac=True,options={'maxiter':55,'maxls':10,'ftol':2.e-10,'gtol':3.e-5})
        z=ans.x
        r,u,_=param(z,a)
        v,g,A,Y=game(r,[0],d,grad=True)
        if v>1.e-6:
            out[str(int(round(100*d)))]=dict(r=r,u=u,A=A,seed=source,v=v,delta=d)
        vals.append((n,source,d,v,ans.nit,ans.status))
    return vals,out
if __name__=="__main__":
    src=[5201,5200,5202,5204,5203,5214,5215,5249]
    best={}
    with ProcessPoolExecutor(int(sys.argv[1]))as ex:
        for vals,out in ex.map(follow,[(s,i)for i,s in enumerate(src)]):
            for x in vals:print(*x,flush=True)
            for k,q in out.items():
                if k not in best or q['v']>best[k]:
                    best[k]=q['v']
                    np.savez('d'+k+'.npz',**q)
    print("best",best,flush=True)
