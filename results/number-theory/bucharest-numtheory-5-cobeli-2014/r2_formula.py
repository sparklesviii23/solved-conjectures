# r2_formula.py : C(r) from the Farey-gap formula  C(r) = sum_{D=3}^{r+1} (r+2-D) N(D) - (r-1),
# N(D) read from r2_gaps_*.log (output of r2_gaps.c); cross-check with r2_count.log (tile enumeration).
# Replay: python -I r2_formula.py r2_gaps_2500.log r2_count.log
import sys
N={}
for l in open(sys.argv[1]).readlines()[1:]:
    D,n,q=map(int,l.split()); N[D]=n
DM=max(N)
C={r:sum((r+2-D)*N[D] for D in range(3,r+2))-(r-1) for r in range(1,DM)}
T={int(l.split()[0]):int(l.split()[1]) for l in open(sys.argv[2])}
print('tile-enumeration check r=1..%d:'%max(T), 'all equal' if all(C[r]==T[r] for r in T) else [r for r in T if C[r]!=T[r]])
pub={1:0,2:3,3:15,4:41,5:84,6:153,7:247,8:367,9:523,10:721,11:961,12:1251,13:1588,14:1983,15:2437,16:2963,17:3548,18:4219,19:4954,20:5761}
print('published C(1..20) reproduced:', all(C[r]==v for r,v in pub.items()))
for r in (10,20,50,100,150,200,250,300,350,399):
    print('r=%d C=%d C/r^3=%.5f'%(r,C[r],C[r]/r**3))
S1=sum(N[D] for D in range(3,DM+1)); print('sum_{D<=%d} N(D) / (D^2/2) = %.4f'%(DM,S1/(DM*DM/2)))
with open('r2_C_values.txt','w') as f:
    for r in range(1,DM): f.write('%d %d\n'%(r,C[r]))
