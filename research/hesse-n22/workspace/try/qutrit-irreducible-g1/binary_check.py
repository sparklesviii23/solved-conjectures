"""Float check of the binary rescue on low-visibility witnesses, including isotropic mixtures."""
import json
import numpy as np
from alignment import HERE, COST, lift, cay_objective, hamiltonian
from polish_cut import lower_bound

def surplus(R,y):
    # Positive entries mean the contact-axis, repeated-label test exceeds budget.
    s=2*y[:,0]
    Y=lift(R,y)
    contact=np.einsum('ia,jab,ib->ij',R.conj(),Y,R).real
    return s[None,:]-contact-(s[:,None]+2*s[None,:])/12

def main():
    rows=[]
    for n in (10,12):
        winners=json.loads((HERE/f'final{n}.json').read_text())['winners']
        for key,d in winners.items():
            R=np.array(d['re'])+1j*np.array(d['im'])
            c=np.array(d['c']);y=np.array(d['y'])
            g=surplus(R,y)
            record=dict(n=n,rule=key,status='float',min_binary_surplus=float(g.min()),pair=list(map(int,np.unravel_index(g.argmin(),g.shape))))
            if key=='cost CAY':
                iso=np.zeros_like(y);iso[:,0]=1/6
                gi=surplus(R,iso)
                # Isotropic costs can themselves fail some binary tests.
                left,right=0.,1.
                for a,b in zip(g.flat,(gi-g).flat):
                    if b>0: left=max(left,(1e-6-a)/b)
                    elif b<0: right=min(right,(1e-6-a)/b)
                    elif a<=1e-6: right=-1.
                if left<=right:
                    obj=cay_objective(c,R)
                    def value(t):
                        return 1-3*obj((1-t)*y+t*iso)
                    grid=np.linspace(left,right,31)
                    for t in sorted(grid,key=value):
                        z=(1-t)*y+t*iso
                        if value(t)>=.75:
                            break
                        lo=lower_bound(hamiltonian(c,R,lift(R,z)))
                        if lo>COST:
                            record.update(mix=t,mixture_v=value(t),axis_sdp_lower=lo,
                                          mixture_binary_surplus=float(surplus(R,z).min()))
                            break
            rows.append(record)
    print(json.dumps(rows,indent=2))
if __name__=='__main__': main()
