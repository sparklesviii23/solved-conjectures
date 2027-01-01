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
    yield {(0,0)}
    yield {(x,y) for x in range(3) for y in range(3-x)}

def check(text,n):
    header,*body=text.splitlines()
    fields=header.split()
    assert fields[::2]==['width','states','transitions'] and int(fields[1])==n
    if n==24:assert list(map(int,fields[3::2]))==[367411,11014368]
    rows={int(i):int(x,16) for kind,i,x in map(str.split,body) if kind=='height'}
    bands={int(i):int(x,16) for kind,i,x in map(str.split,body) if kind=='anchors'}
    assert set(rows)==set(range(3,n+1)) and set(bands)==set(range(9))
    assert rows[n]==previous[n]==sum(bands.values())
    if n<=8:
        for i,k in rows.items():assert k==direct(n,i)
    print(n,rows[n],flush=True)

previous[24]=28592607555320950560020781182019447473589162
for n in range(3):assert previous[n]==direct(n,n)
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'stairs'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','stairs.cpp','-o',exe],check=True)
    for n in list(range(3,24 if args.full else 9))+[24]:
        if n<24 or args.full:
            text=subprocess.check_output([exe,str(n)],text=True)
            if n==24:assert text==saved
        else:text=saved
        check(text,n)
print("Full recomputation passed" if args.full else "Small boards and table verified")
