"""Generate the root Bernstein data and triangle subdivision formulas."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from local import *
from math import ceil, factorial
from collections import Counter
import itertools as it
ONE=2**42
def array(L):
    return '{'+','.join(array(t) if type(t) in (tuple,list) else str(t) for t in L)+'}'
def root(WW):
    result=[]
    for i,j,k in it.product(range(6),repeat=3):
        data=[]
        for W in WW:
            tmp=[F(0)]*3
            for (p,q,r,t),coef in W.items():
                tmp[t]+=coef*F(comb(i,p)*comb(j,q)*comb(k,r),comb(5,p)*comb(5,q)*comb(5,r))
            data.append(tmp)
        result.append([ceil(max(c)*ONE) for c in zip(*data)])
    print("root max absolute",max(abs(t) for J in result for t in J)/ONE)
    assert max(abs(t) for J in result for t in J)<1024*ONE
    return result
def triangle():
    wi=list(it.combinations_with_replacement(range(3),4))
    s=X+Y+Z;b=[s-X,s-Y,s-Z]
    basis=[4*s**4,-4*s**2*(b[0]*b[1]+b[0]*b[2]+b[1]*b[2]),4*s*b[0]*b[1]*b[2]]
    basis.extend([b[j-1]**2*b[j-2]**2 for j in range(3)])
    # 12 times normalized degree-four Bernstein coefficients
    tab=[]
    for w in wi:
        at=tuple(w.count(i)for i in range(4))
        m=F(12,24)
        for u in at:m*=factorial(u)
        row=[m*C.get(at,0) for C in basis]
        assert all(x.denominator==1 for x in row) and sum(map(abs,row))<=384
        tab.append(list(map(int,row)))
    assert all(wi[i][0]==wi[i][-1] for i in [0,10,14])
    # Images of the three vertices, as sums of two original vertices
    M=[[(i,i),(i,(i+1)%3),(i,(i+2)%3)] for i in range(3)]+[[(1,2),(0,2),(0,1)]]
    code=[]
    for c,mat in enumerate(M):
        code.append(f'case {c}:')
        for i,w in enumerate(wi):
            z=Counter(wi.index(tuple(sorted(t))) for t in it.product(*(mat[u] for u in w)))
            assert sum(z.values())==16
            expr='+'.join(f'{v}*t[{k}]' for k,v in sorted(z.items()))
            code.append(f' u[{i}]=ceil16({expr});')
        code.append(' break;')
    return tab,"\n".join(code)
def main():
    WW=list(reconstruct())
    check(WW)
    R=root(WW)
    B,C=triangle()
    assert f0*ONE==int(f0*ONE) and f1*ONE==int(f1*ONE)
    (base/'data.hpp').write_text(
        f'constexpr I O={ONE}, TU={ceil(tu*ONE)}, H0={int(f0*ONE)}, H1={int(f1*ONE)};\n'
        f'constexpr I root[216][3]={array(R)};\n'
        f'constexpr int forms[15][6]={array(B)};\n'
        'inline void child(int c,const I*t,I*u){switch(c){\n'+C+'\n}}\n')
if __name__=="__main__":main()
