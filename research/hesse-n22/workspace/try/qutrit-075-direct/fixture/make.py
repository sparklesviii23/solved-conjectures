"""Freeze a numerical search tuple into integer rays and independent polar proposals."""
import argparse
import json
from pathlib import Path
import sys
from itertools import combinations
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'qutrit-075'/'independent'/'verify_fixture.pyz'))
from replay import load, pairs, volume, zrange, decimal_interval


def complex_matrix(pairs):
    a=np.asarray(pairs,dtype=float)
    return a[...,0]+1j*a[...,1]


def quantize(a,scale):
    return np.stack((np.rint(a.real*scale),np.rint(a.imag*scale)),axis=-1).astype(np.int64).tolist()


def freeze(source,out):
    data=json.loads(source.read_text())
    if 'factors' in data and 'rays' in data:
        physical={k:data[k] for k in ('rays','factors')}
    else:
        frame=complex_matrix(data['frame'])
        costs=complex_matrix(data['cost'])
        factors=[]
        for cost in costs:
            eigen,U=np.linalg.eigh(cost)
            factors.append(quantize((U*np.sqrt(np.maximum(eigen,0))).reshape(-1),10**8))
        physical={'rays':quantize(frame,10**8),'factors':factors}
    tup=load(physical)
    r=complex_matrix(physical['rays'])
    r/=np.linalg.norm(r,axis=1)[:,None]
    z=[float(zrange(ci)[0]) for ci in tup[2]]
    weighted=r*np.sqrt(z)[:,None]
    scale=10**12
    polar=[]
    for S in combinations(range(9),3):
        u,_,vh=np.linalg.svd(weighted[list(S)].T)
        polar.append(quantize((u@vh).reshape(-1),scale))
    physical.update(polar=polar,polar_scale=scale)
    if data.get('theta') is not None:
        physical['operator_cap']='1551/20000'
    physical['expected']={name:decimal_interval(*result) for name,result in
                          [('B1',volume(physical,tup)),('B2',pairs(tup))]}
    out.write_text(json.dumps(physical,separators=(',',':'))+'\n')
    print(out.name,physical['expected'])


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('input',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    freeze(args.input,args.output)
