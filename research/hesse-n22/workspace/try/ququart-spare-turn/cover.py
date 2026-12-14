"""FLOAT discovery with immediate exact recheck of every exported table."""
import sys, os, time, subprocess, json, contextlib, io
from pathlib import Path
from fractions import Fraction as F
import fit4 as f
root=Path(__file__).resolve().parent
def run(v,lo,hi,ns,npg,out):
    b=f.Band(v,'.763',lo,hi,f.pgrid(npg),f.sgrid(lo,hi,v,ns))
    m=b.solve(verbose=False)
    print("FLOAT",v,lo,hi,ns,npg,m,flush=True)
    if m is None or m<1.e-7:return False
    file=out/f'{lo.numerator}-{lo.denominator}_{hi.numerator}-{hi.denominator}.json'
    b.export(path=file)
    r=subprocess.run([sys.executable,'-IS',str(root/'verify4.py'),'.763',str(file)])
    if not r.returncode:return True
    file.unlink()
    return False
if __name__=='__main__':
    v,lo,hi,output=sys.argv[1:5]
    dest=Path(output);dest.mkdir(exist_ok=True,parents=True)
    lo,hi=F(lo),F(hi)
    widths=list(map(F,sys.argv[5].split(','))) if len(sys.argv)>5 else [F(x,100) for x in [9,6,4,3,2,1]]
    while lo<hi:
        for wid in widths:
            h=min(hi,lo+wid)
            if run(v,lo,h,6,8,dest):break
        else:raise ArithmeticError('stopped at '+str(lo))
        lo=h
    print('covered through',hi,flush=True)
