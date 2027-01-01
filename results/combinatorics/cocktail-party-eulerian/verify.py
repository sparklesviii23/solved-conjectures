from pathlib import Path
from math import prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fixed import calc
from average import weighted

def main():
    if not __debug__: raise RuntimeError('Enable assertions')
    lines=['pairs matchings fixed sum']
    known={int(k):int(v) for k,v in (s.split() for s in Path('previous.txt').read_text().splitlines())}
    assert sorted(known)==list(range(1,8))
    for n in range(1,10):
        a=calc(n)
        b=weighted(n)
        m=prod(range(1,2*n,2))
        assert a*m==b
        if n in known: assert a==known[n]
        row=f'{n} {m} {a} {b}'
        lines.append(row)
        print(row,flush=True)
    assert lines==Path('table.txt').read_text().splitlines()

if __name__=='__main__':main()
