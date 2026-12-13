from stress_flow import *
from scipy.linalg import null_space
def fields(U,J,T,r):
    B=star(U)[:,None,None]@pieces(r)[J]@U[:,None,None]
    z=np.einsum("tjljj->tjl",B).real
    grad=2*np.einsum('akj,tjlkj->tjla',K.conj(),B).real
    G=np.zeros((len(r),4))
    np.add.at(G,J.ravel(),(z*T[:,:,None]).reshape(-1,4))
    D=np.einsum("tjla,tji,tj->ilt a",grad,np.eye(len(r))[J],T,optimize=True)
    return G.ravel(),D.reshape(4*len(r),len(J),6)
def val(x):
    a=x.reshape(-1,4)
    return np.max(a[:,0]+norm(a[:,1:]))
def balance(r,u,count=6):
    J,T,q,U=system(r,u)
    w=moments(r,u,2)[2];w/=w.sum()
    L=null_space(np.tile([1.,0.,0.,0.],len(r))[None,:]).T
    # Inverse cost of a tangent direction is proportional to the inverse triple probability.
    h=1/np.sqrt(w)
    history=[]
    for i in range(count+1):
        a,b=fields(U,J,T,r)
        D=L@(b*h[None,:,None]).reshape(len(a),-1)
        g=L@a
        H=D@D.T
        ev=np.linalg.eigvalsh(H)
        history.append([val(a),norm(g),ev[0],ev[-1]])
        if i==count or ev[0]<1.e-10 or norm(g)<1.e-15:break
        x=-(D.T@np.linalg.solve(H,g)).reshape(-1,6)*h[:,None]
        Y=np.einsum("ta,aij->tij",x,K)
        U=U@(2*np.linalg.inv(I-.5*Y)-I)
    return np.array(history),U
def main():
    from collections import Counter
    count=Counter()
    with open('balance.csv','w',buffering=1)as fp:
        fp.write('name,initial,best,final,initial_eig,final_dev,iterations,unitarity\n')
        for name,r,u in list(frames())+list(paths()):
            H,U=balance(r,u)
            row=(name,H[0,0],H[:,0].min(),H[-1,0],H[0,2],H[-1,1],len(H)-1,np.max(abs(star(U)@U-I)))
            fp.write(','.join(map(str,row))+'\n')
            if '_'not in name or name.startswith('hesse_9_')and name.endswith('_1e-06'):print(*row,flush=True)
            count[(name.split('_')[0],row[2]<=ah+1.e-12)]+=1
    print(count)
if __name__=="__main__":main()
