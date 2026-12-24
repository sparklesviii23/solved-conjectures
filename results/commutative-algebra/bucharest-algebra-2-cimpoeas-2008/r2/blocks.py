import sys; sys.path.insert(0,'.')
from satfam import solve, pc
TMP='$TMPDIR'
def blockfam(w,j,closing):
    # blocks B_0..B_j each w bits; conditions min A_{i+1} <= max A_i ; closing '+': min A_0 < max A_j ; '=': min A_0 >= max A_j
    out=[]
    import itertools
    nb=j+1
    for m in range(1<<(nb*w)):
        A=[(m>>(i*w))&((1<<w)-1) for i in range(nb)]
        if any(a==0 for a in A): continue
        mn=[ (a&-a).bit_length()-1 for a in A]; mx=[a.bit_length()-1 for a in A]
        if any(mn[i+1]>mx[i] for i in range(nb-1)): continue
        if closing=='+' and not mn[0]<mx[j]: continue
        if closing=='=' and not mn[0]>=mx[j]: continue
        out.append(m)
    return out
for (w,j) in [(3,1),(4,1),(5,1),(6,1),(4,2)]:
    for cl in '+=':
        M=blockfam(w,j,cl)
        sol=solve(M,w,TMP)
        print(w,j,cl,len(M),'SAT' if sol is not None else 'UNSAT',flush=True)
