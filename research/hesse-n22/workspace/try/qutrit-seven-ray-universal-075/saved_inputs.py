"""Pack the archived minimax, isotropic, and adversarial costs with their original rays."""
from seeds import *
from game import master
from lib56 import bases56
def run():
    data=[]
    def add(name,r,y):
        k,w=kappa_star(r);w=np.maximum(w,0);w=w/w.sum();y=np.array(y)
        S=np.einsum('i,ij,ik->jk',w,r,r.conj());e=np.linalg.eigvalsh(S)
        assert e[-1]<(2+3e-7)*e[0] and abs(2*y[:,0].sum()-1)<1e-6
        data.append(dict(name=name,r=pack(r),weights=w.tolist(),costs=y.tolist()))
    folder=ROOT.parent/'qutrit-dual-anatomy'
    for row in json.loads((folder/'anatomy.json').read_text()):
        r=np.array(row['R_re'])+1j*np.array(row['R_im'])
        add('saddle '+row['name'],r,row['y']);add('iso '+row['name'],r,row['y_iso'])
    lib=json.loads((ROOT.parent/'qutrit-dstar-and-k7/lib56_adv_2.0.json').read_text())
    seeds={'Hesse 7-subset 0123456':hesse()[:7]}
    for row in sorted(lib,key=lambda r:r['v'])[:4]:seeds['lib56 failing %.5f'%row['v']]=conf(row['x'])
    for rule in ('A','J1'):
        for i,row in enumerate(json.loads((OLD/f'rule_adv_{rule}.json').read_text())):
            add(f"{rule}-adversary-{i}",seeds[row['set']],row['y'])
    for name,r in seeds.items():add('56 saddle '+name,r,master(r,bases56(r),1/12)[1])
    (ROOT/'saved-costs.json').write_text(json.dumps(data,separators=(',',':')))
    print('float archived costs',len(data))
if __name__=='__main__':run()
