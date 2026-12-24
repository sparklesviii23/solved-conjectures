# mkgroup.py n spec out : write generators (one permutation of 0..n-1 per line).
#  spec "none" | "cyc:M" (floor(n/M) M-cycles on consecutive blocks, rest fixed) |
#  "aff:p:a" (points 0..p-1 = F_p: x->x+1 and x->a*x mod p; points p..n-1 fixed)
import sys
n=int(sys.argv[1]); spec=sys.argv[2].split(':'); gens=[]
if spec[0]=='cyc':
    M=int(spec[1]); c=n//M
    gens.append([(i//M)*M+((i%M)+1)%M if i<c*M else i for i in range(n)])
elif spec[0]=='aff':
    p,a=int(spec[1]),int(spec[2])
    gens.append([(i+1)%p if i<p else i for i in range(n)])
    if a!=1: gens.append([(a*i)%p if i<p else i for i in range(n)])
with open(sys.argv[3],'w') as o:
    for g in gens: o.write(' '.join(map(str,g))+'\n')
