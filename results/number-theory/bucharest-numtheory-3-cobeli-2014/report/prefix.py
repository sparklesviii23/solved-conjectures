from math import gcd
from pathlib import Path


def initial():
    row=list(range(1,1026))
    first={}
    for m in range(1,len(row)+1):
        if row[0]<=105:
            first.setdefault(row[0],m)
        if m==128:
            print('through 128',sorted(first.items()))
        row=[a*b//(gcd(a,b)**2) for a,b in zip(row,row[1:])]
    print('through 1025',sorted(first.items()))
    allowed={d for d in range(1,106,8) if all(d%(p*p) for p in range(2,11))}
    print('unaccounted candidates',sorted(allowed-first.keys()))
    assert set(first)=={1,2,3,5,6,15,17,33,41,55,57,65,70,105}
    assert allowed-first.keys()=={73,89,97}


if __name__=='__main__':
    initial()
