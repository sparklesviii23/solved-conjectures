"""Recompute small boards by exact cover. Use --full for the large transfer."""
import argparse
from functools import lru_cache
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

def direct(width,height):
    # Generate every translation once, then cover the first open square.
    tiles=[[] for _ in range(width*height)]
    for shape in shapes(width,height):
        for y in range(height-max(dy for dx,dy in shape)):
            for x in range(width-max(dx for dx,dy in shape)):
                bits=sum(1<<((y+dy)*width+x+dx) for dx,dy in shape)
                tiles[(bits&-bits).bit_length()-1].append(bits)
    @lru_cache(None)
    def visit(free):
        if not free:return 1
        i=(free&-free).bit_length()-1
        return sum(visit(free^tile) for tile in tiles[i] if free&tile==tile)
    result=visit((1<<(width*height))-1)
    visit.cache_clear()
    return result

def load(path):
    return dict(tuple(map(int,x.split())) for x in Path(path).read_text().splitlines()
                if x.strip() and not x.startswith('#'))

previous=load('previous.txt')
saved=Path('table.txt').read_text()

def shapes(width,height):
    for k in range(min(width,height)):
        yield {(j,0) for j in range(k+1)}|{(k,j) for j in range(1,k+1)}

def check(text,n):
    lines=text.splitlines()
    rows=[row.split() for row in lines if not row.startswith('tails')]
    assert len(rows)==n and int(rows[-1][2])==1
    for i,(w,h,s,x) in enumerate(rows,1):
        assert (int(w),int(h))==(n,i) and int(s)>0 and 1<=int(x,16)<2**128
    total=int(rows[-1][-1],16)
    if n>=2:
        parts=[(int(i),int(v,16)) for k,i,v in (s.split() for s in lines if s.startswith('tails'))]
        assert [i for i,v in parts]==list(range(n+1))
        assert sum(v for i,v in parts)==total==int(rows[-2][-1],16)
    assert total==previous[n]
    print(n,total,flush=True)

previous[12]=3042688701839256277256
rect=load('rectangles.txt')
for w in range(9):
    for h in range(w+1):
        x=direct(w,h)
        assert x==rect[(w+h)*(w+h+1)//2+h]
        if w==h:assert x==previous[w]
print('Direct exact cover verified on 45 rectangles up to side 8')
for n in range(12):
    assert previous[n]==rect[2*n*(n+1)]
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'frontier'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','frontier.cpp','-o',exe],check=True)
    for n in list(range(1,12 if args.full else 9))+[12]:
        if n<12 or args.full:
            text=subprocess.check_output([exe,str(n)],text=True)
            if n==12:assert text==saved
        else:text=saved
        check(text,n)
print("Full recomputation passed" if args.full else "Small boards and table verified")
