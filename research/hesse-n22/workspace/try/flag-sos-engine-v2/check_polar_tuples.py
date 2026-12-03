"""Numerical diagnostics of the exact majorization on available physical tuples."""
import json
from itertools import combinations
from pathlib import Path
import numpy as np
from tuple_checks import qutrit_tuples

def evaluate(c,rays,costs):
    p=[2.595681,-2.434773,.756177]
    weights=true=upper=0.
    worst=0.
    overlaps_with_basis = rays[np.arange(len(rays)), np.argmax(abs(rays), axis=1)]
    phase_fixed = rays * (overlaps_with_basis.conj()/abs(overlaps_with_basis))[:, None]
    real_case = np.max(abs(phase_fixed.imag)) < 1e-13
    real_cost_error = 0.
    for ix in combinations(range(len(c)),3):
        labels=list(ix);T=rays[labels].T
        U,s,V=np.linalg.svd(T)
        polar=U@V
        prob=float(np.prod(c[labels])*np.prod(s)**2)
        L=T@T.conj().T
        Y=(p[0]*np.eye(3)+p[1]*L+p[2]*(L@L))@T
        err=np.eye(3)-Y.conj().T@Y
        a=costs[labels]
        vals=np.einsum('mi,imn,ni->i',polar.conj(),a,polar).real
        if real_case and prob>1e-20:
            real_left, _, real_right = np.linalg.svd(phase_fixed[labels].real.T)
            real_polar = real_left @ real_right
            real_vals = np.einsum('mi,imn,ni->i', real_polar, a.real, real_polar)
            real_cost_error = max(real_cost_error, float(np.max(abs(real_vals-vals))))
        est=1.02*np.einsum('mi,imn,ni->i',Y.conj(),a,Y).real+51*a.trace(axis1=1,axis2=2).real*np.sum(abs(err)**2,axis=0)
        worst=min(worst,float(np.min(est-vals)))
        weights+=prob;true+=prob*sum(vals);upper+=prob*sum(est)
    assert abs(weights-1)<1e-12 and upper-true>=-1e-12 and worst>=-1e-11
    if real_case:
        assert real_cost_error < 1e-12
    return dict(probability=weights,polar_cost=true,majorant=upper,least_column_slack=worst,
                real_ray_cost_error=real_cost_error if real_case else None)
if __name__=='__main__':
    out={name:evaluate(c,r,a) for name,c,r,a in qutrit_tuples()}
    assert out['Hesse_SIC_aniso_a0.5']['majorant']<.25
    assert all(abs(row['polar_cost'] - 1/9)<1e-12 for name,row in out.items() if name.startswith('real_tet_'))
    Path(__file__).with_name('polar_tuples.json').write_text(json.dumps(out,indent=2))
    print(len(out),'passed; Hesse',out['Hesse_SIC_aniso_a0.5'])
