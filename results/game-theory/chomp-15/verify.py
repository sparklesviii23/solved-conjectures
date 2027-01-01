"""Check the first-move table and optionally recompute every position twice."""
import argparse
from functools import lru_cache
import math
import os
from pathlib import Path
import subprocess
import tempfile

if not __debug__:
    raise RuntimeError("Enable assertions")
os.chdir(Path(__file__).parent)
parser=argparse.ArgumentParser()
parser.add_argument('--full',action='store_true')
args=parser.parse_args()

def mex(s):
    k=0
    while k in s:
        k+=1
    return k

@lru_cache(None)
def value(cells):
    moves=set()
    for i,j in cells:
        if i or j:
            moves.add(value(frozenset((r,c) for r,c in cells if r<i or c<j)))
    return mex(moves)

prior=dict(tuple(map(int,x.split())) for x in Path('previous.txt').read_text().splitlines()
           if x.strip() and not x.startswith('#'))
for n in range(1,7):
    assert value(frozenset((i,j) for i in range(n) for j in range(n)))==prior[n]
saved=Path('table.txt').read_text()
rows=saved.splitlines()
assert rows[0]=='states '+str(math.comb(30,15))
prior[15]=18
for i in range(1,16):
    assert rows[i]==f'square {i} {prior[i]}'
matrix=[s.split() for s in rows[16:]]
assert len(matrix)==15 and all(len(r)==15 for r in matrix)
assert matrix[0][0]=='-' and list(zip(*matrix))==list(map(tuple,matrix))
children=[int(matrix[i][j]) for i in range(15) for j in range(15) if i+j]
assert len(children)==224 and mex(set(children))==18
print('15 x 15 Chomp, 155117520 shapes including the empty diagram')
print('224 legal moves, minimum excluded value 18')
print('Direct subset recursion through side 6 and previous terms through 14 verified')
if args.full:
    with tempfile.TemporaryDirectory() as d:
        for name in ['chomp','rows']:
            exe=Path(d)/name
            subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',name+'.cpp','-o',exe],check=True)
            assert subprocess.check_output([exe],text=True)==saved
            print(name+'.cpp reproduced all entries')
