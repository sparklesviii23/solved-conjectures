"""Run all new certificates under isolated, no-site Python."""
import json
from fractions import Fraction as F
import sys
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("The verifier requires enabled assertions.")

import verify_blocks as block
import identities
import verify_coupling
import reducible_qutrit
from archived_poles import certify_volume_weights,VOLUME_PROFILES
from replay import run
from cover import verify_cover


def branch_checks(name,tup,data):
    _,P,c,A,s=tup
    def convert(H):
        return block.matrix(lambda i,j:block.Z(*H[i][j]))
    P=list(map(convert,P))
    A=list(map(convert,A))
    excluded=sum(block.all_poles_above([a],F(44749839,10**9)) for a in A)
    if name in ('archived','weyl'):
        assert excluded==9 and block.axial_pinching_excluded(c,P,A)
        print('All axes fail the un-reweighted B3 test at the stronger floor; every label exceeds the baseline B4 cutoff.')
    if name in data:
        axis=block.projector([block.Z(*x) for x in data[name]])
        J=block.axial_leakage(c,P,A,axis)
        assert block.axial_with_archived_split_passes(c,P,A,axis)
        ceiling=F((J*10**8).__ceil__(),10**8)
        print(f'Passing B3 axis has J <= {ceiling}.')
    if name in ('portfolio','belt','polar_failure','heterogeneous'):
        assert min(s)>F(1953,10000)
        assert excluded >= (8 if name=='heterogeneous' else 9)
        print('Conditioned low-pole subframe gate excludes all subsets at these costs.')


def main():
    target=F(3,4)
    u,a,b=VOLUME_PROFILES[9]
    assert certify_volume_weights(9,u,a,b)>0
    assert F(1,6)-2*(1-u)/3==F(77,15000)
    print('Target',target,'; necessary normalized directional excess for B1 failure > 77/15000.')
    identities.check()
    verify_coupling.main()
    block.replay()
    with ZipFile(sys.argv[0]) as z:
        read=lambda name:json.loads(z.read(name+'.json'))
        axis=read('axes')
        for name in ('archived','weyl','polar_failure','portfolio','heterogeneous','belt','minimax_upper'):
            print('Fixture',name)
            d=read(name)
            tup,scores=run(d)
            branch_checks(name,tup,axis)
            if name in ('portfolio','heterogeneous','belt'):
                verify_cover(d,read(name+'_cover'))
            if name=='belt':
                lower=read('minimax_lower')
                verify_cover(d,lower)
                gamma=3*F(lower['gamma'])
                reference_rays=d['rays']
            if name=='minimax_upper':
                assert d['rays']==reference_rays and d['polar']==read('belt')['polar']
                upper=max(v[1] for v in scores.values())
                ul=F((upper*10**8).__ceil__(),10**8)
                assert 0<gamma<=ul and ul-gamma<F(1,100000)
                print(f'Fixed-frame infimum of the best B1/B2 surplus lies in [{gamma}, {ul}].')
    reducible_qutrit.replay()
    print('Verified conditional qutrit 3/4 results. Unrestricted 3/4 remains open.')


if __name__=='__main__':
    main()
