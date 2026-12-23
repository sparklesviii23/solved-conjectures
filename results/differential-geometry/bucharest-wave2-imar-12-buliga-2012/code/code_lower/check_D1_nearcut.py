import sys, json, numpy as np
sys.path.insert(0,'.')
import heis1 as H, perturb as P
for fn in ['best_config_su2.json','best_config_chiamp.json']:
    Cf=[np.array(p) for p in json.load(open(fn))['config']]
    # pairs with the largest |theta| and smallest r/L
    th=[(abs(H.geod_params(H.mul(H.inv(Cf[i]),Cf[j]))[2]*H.geod_params(H.mul(H.inv(Cf[i]),Cf[j]))[0]),i,j) for i,j in H.pairs(6)]
    th.sort(reverse=True)
    for _,i,j in th[:2]:
        p,q=Cf[i],Cf[j]
        L,phi,c=H.geod_params(H.mul(H.inv(p),q)); gp,_=H.grads(p,q)
        for name,(Ya,Yb) in {"a":P.gamma2_pert(1,0,0),"b":P.gamma2_pert(0,1,0),"c":P.gamma2_pert(0,0,1)}.items():
            hs=1e-4; vals=[]
            for sg in (1,-1):
                sh=P.Shooter(P.X1+sg*hs*Ya,P.X2+sg*hs*Yb)
                Ls,_,res=sh.dist(p,q,-gp*L); vals.append(Ls)
            fd=(vals[0]-vals[1])/(2*hs); an=H.D1(p,q,P.make_Yfun(Ya,Yb),200)
            print(fn,(i,j),f"theta={c*L:+.4f}",name,f"D1 {an:+.10f} FD {fd:+.10f} diff {abs(an-fd):.1e}")
