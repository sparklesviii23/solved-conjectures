"""Recompute the evidence in an isolated temporary directory."""
from pathlib import Path
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory
import os
import sys

def require(test, detail):
    if not test:
        raise ValueError(detail)

def run(source):
    with TemporaryDirectory() as scratch:
        exe = Path(scratch) / 'check'
        check_call([os.environ.get('CXX','c++'), '-std=c++17', '-O3', source, '-o', str(exe)])
        return check_output([str(exe)], text=True)

expected = Path('breakdown.txt').read_text()
primary = run('count.cpp')
require(primary == expected, 'primary counts differ')
print(primary, end='', flush=True)

# Reflect 13..25 to 12..0.  Generate the lower half once.  Encode a
# coefficient of (x,y) in digit (x+78)*157 + y+78 in base 2^32.
from collections import defaultdict
from array import array

def half():
    caps = (5,7,6,6,1,1)
    directions = ((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1))
    stride = 157
    layer = {tuple([0]*6):1}
    for i in range(13):
        nxt = defaultdict(int)
        for t,poly in layer.items():
            for j,(u,v) in enumerate(directions):
                if t[j] == caps[j]:
                    continue
                dest = list(t)
                dest[j] += 1
                shift = i*((1+u)*stride+1+v)
                nxt[tuple(dest)] += poly << (32*shift)
        layer = nxt
    return caps, layer

def coefficients(poly):
    buf = array('I')
    require(buf.itemsize==4, '32-bit unsigned int required')
    buf.frombytes(poly.to_bytes(4*157*157,'little'))
    if sys.byteorder=='big':
        buf.byteswap()
    return buf

caps, polys = half()
count = 0
for key,p in polys.items():
    comp = tuple(m-x for m,x in zip(caps,key))
    x,y,z,t,a,b = comp
    du = 25*(x-y+a+b)
    dv = 25*(z-t+a-b)
    u = coefficients(p)
    v = coefficients(polys[comp])
    for index,c in enumerate(u):
        if not c:
            continue
        i,j = divmod(index,157)
        if 0 <= i+du < 157 and 0 <= j+dv < 157:
            count += c*v[(i+du)*157+j+dv]
require(count == 245011658328, ('reflected halves',count))
rows = [tuple(map(int,t.split())) for t in primary.splitlines()]
anchors = [2,140,28490,4117006,695025466,count//2]
require(rows == [(i*2,x*2,x) for i,x in enumerate(anchors,2)], 'reduction or OEIS')
print('Reflected half polynomial agrees.',count//2)
