"""Standalone rational replay of the whole complex two-trine family."""
from algebra import *
from pathlib import Path
import json
import subprocess
import sys
import zipfile


def grid(change=None):
    target = Path(sys.argv[0]).resolve()
    with zipfile.ZipFile(target) as bundle:
        records = json.loads(bundle.read('uniform_trines.json'))
    if change == 'domain':
        records.pop(40)
    assert len(records)==150
    one, z, omega = C(1), C(), C(F(-1,2),F(1,2))
    E = [[z,z,one],[z,z,one],[z,one,z]]
    worst = F(1)
    for it,rec in enumerate(records):
        x = F(201+2*it,1000)
        a,b = roots(x)[0],roots(1-x)[0]
        A = [list(c) for c in zip([C(a),C(b),z],[C(a),omega*b,z],[C(a),z,C(b)])]
        N = [[C(b),C(-a),z],[C(b),-omega*a,z],[C(b),z,C(-a)]]
        U,H = [matrix(rec[k],10**10) for k in ('U','H')]
        defect = frob(sub(mul(adj(U),U),eye()))
        assert defect < F(1,10**8)
        assert H == adj(H) and pd(sub(H,eye(F(3,10)))) and frob(H)<2
        residual = frob(sub(A,mul(U,H))) + F(3,10**14) + 2*defect
        u_error = defect+2*residual/F(3,10)
        pair = rec['pair']
        assert len(pair)==2 and len(set(pair))==2 and all(i in (0,1,2) for i in pair)
        R = eye()
        Q = matrix(rec['R'],10**10)
        for ii,i in enumerate(pair):
            for jj,j in enumerate(pair):
                R[i][j] = Q[ii][jj]
        if change=='rotation':
            R=eye()
        r_error = frob(sub(mul(adj(R),R),eye()))
        assert r_error<F(1,10**8) and u_error < F(1,10**6)
        M = mul(U,R)
        # Exact polar of U's target and exact unitary polar of R correct
        # product error by < u_error + (1+u_error)*r_error.
        assert u_error+(1+u_error)*r_error < F(2,10**6)
        for Z in [E,N]:
            vals=mul(adj([list(c) for c in zip(*Z)]),M)
            score=F(1,4)-sum(vals[i][i].norm2() for i in range(3))-F(1,10000)
            worst=min(score,worst)
    assert worst>F(3,125)
    # Global lower bound for sigma_min(A) by |det A|/(3/2).
    assert min(3*F(1,5)*F(4,5)**2,3*F(1,2)*F(1,2)**2)*(F(2,3)**2)>F(2,5)**2
    # Uniform derivative of individual projectors and Frobenius polar motion.
    assert 4*F(1,5)*F(4,5)==F(16,25)
    assert F(15,4)+3*F(5,4)/F(2,5)<14
    floor=F(3,125)-F(14,1000)
    assert floor>=F(1,100) and F(3,4)+floor>=F(19,25)
    if change=='visibility':
        assert F(3,4)+floor>=F(77,100)
    # Transport the certified orbit under independent complex ray movement.
    delta = F(1,1000)
    rel = F(1001,1000)
    assert 2 <= rel**2*(1+roots(1-delta**2)[0])
    err = F(1733,1000)*rel*delta
    eta = 2*err/(F(4,5)-err)
    assert (roots(F(2,25))[1]+delta+eta)**2 < F(1,12)
    print("EXACT all-cost 3/4 over independent projector perturbations of radius 1/1000 throughout the two-trine interval")
    print("EXACT two trines, all x in [1/5,1/2], all costs, arbitrary seventh ray: rotation-rule visibility >= 19/25; 150 closed cells")
    print("EXACT smallest rounded center payoff lower bound at 3/4 exceeds",F(3,125))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    if sys.argv[1:]==['--mutations']:
        for m in ['domain','rotation','visibility']:
            proc=subprocess.run([sys.executable,'-IS',str(Path(sys.argv[0]).resolve()),m],capture_output=True,text=True,cwd='/tmp')
            assert proc.returncode and 'AssertionError' in proc.stderr,(m,proc.stdout,proc.stderr)
            print('REJECTED',m)
    else:
        assert len(sys.argv)==1 or sys.argv[1] in ('domain','rotation','visibility')
        grid(sys.argv[1] if len(sys.argv)>1 else None)
