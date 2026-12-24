# r2_quasi.py : test whether C(r) agrees with a quasi-polynomial of degree <= 3 and period P on a range.
# Uses exact rational linear algebra (fourth differences along each residue class must vanish).
# Replay: python -I r2_quasi.py r2_C_values.txt R0 R1 PMAX
import sys
C={}
for l in open(sys.argv[1]):
    r,c=map(int,l.split()); C[r]=c
R0,R1,PM=map(int,sys.argv[2:5])
def fits(P):
    for i in range(P):
        seq=[C[r] for r in range(R0,R1+1) if (r-R0)%P==i]
        for _ in range(4): seq=[seq[k+1]-seq[k] for k in range(len(seq)-1)]
        if any(seq): return False
    return True
ok=[P for P in range(1,PM+1) if (R1-R0+1)//P>=5 and fits(P)]
print('range r=%d..%d: periods P<=%d (>=5 points per class) admitting a quasi-cubic fit:'%(R0,R1,PM), ok if ok else 'none')
