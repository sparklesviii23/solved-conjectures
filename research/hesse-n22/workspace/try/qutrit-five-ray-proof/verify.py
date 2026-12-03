"""Exact certificate on archived binary64 inputs. No third-party dependencies."""
import ast
import itertools
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import struct
import zipfile

ARCHIVE = Path(__file__).resolve().parents[1] / 'qutrit-whole-frame-budget/cases.npz'

def array(archive, name):
    data = archive.read(name + '.npy')
    assert data[:8] == b'\x93NUMPY\x01\x00'
    size = int.from_bytes(data[8:10], 'little')
    header = ast.literal_eval(data[10:10+size].decode().strip())
    assert not header['fortran_order']
    return header, data[10+size:]

def inputs():
    with zipfile.ZipFile(ARCHIVE) as archive:
        header, data = array(archive, 'names')
        names = data.decode('utf-32-le')
        width = int(header['descr'].split('U')[1])
        ids = [i for i in range(header['shape'][0])
               if names[i*width:(i+1)*width].rstrip('\x00') == 'n5/10/Core-4']
        i, = ids
        h, data = array(archive, f'{i}c')
        assert h['descr']=='<f8' and h['shape']==(5,)
        c = list(map(F, struct.unpack('<5d',data)))
        h, data = array(archive, f'{i}R')
        assert h['descr']=='<c16' and h['shape']==(5,3)
        z = [tuple(map(F,a)) for a in struct.iter_unpack('<dd',data)]
        return c, [z[j:j+3] for j in range(0,15,3)]

def certify(mix, bound):
    c,r = inputs()
    assert all(v[2]==(0,0) for v in r[:4]) and r[4]==[(0,0),(0,0),(1,0)]
    bloch, norms = [], []
    for (a,b),(d,e),_ in r[:4]:
        u,v = a*a+b*b,d*d+e*e
        norms.append(u+v)
        bloch.append(tuple(t/(u+v) for t in (2*(a*d+b*e),2*(a*e-b*d),u-v)))
    plane,flag = [F(0)]*4,[F(0)]*4
    scalar,vector = F(0),[F(0)]*3
    for i,j in itertools.combinations(range(4),2):
        sine2=(1-sum(x*y for x,y in zip(bloch[i],bloch[j])))/2
        scale=10**14
        sine_low=F(isqrt(int(sine2*scale**2)),scale)
        mass=c[i]*c[j]*c[4]*norms[i]*norms[j]*sine2
        for a in (i,j):
            plane[a]+=mass*mix*(1-sine_low)/2
            flag[a]+=mass*(1-mix)/2
            scalar+=mass*(1-mix)/4
            for k in range(3):
                vector[k]-=mass*(1-mix)*bloch[a][k]/4
    assert all(max(plane[i],flag[i]) <= bound*c[i] for i in range(4))
    slack=bound*c[4]-scalar
    assert slack>=0 and slack**2>=sum(v*v for v in vector)

mix=F(844949,10**6)
certify(mix,F(77526,10**6))
assert F(77526,10**6)<F(1,12)
for altered in [(F(1),F(1,12)),(F(0),F(1,12)),(mix,F(77525,10**6))]:
    try: certify(*altered)
    except AssertionError: continue
    raise RuntimeError('invalid certificate accepted')
print('exact PASS: archived five-ray upper bound 77526/1000000; three mutations rejected')
