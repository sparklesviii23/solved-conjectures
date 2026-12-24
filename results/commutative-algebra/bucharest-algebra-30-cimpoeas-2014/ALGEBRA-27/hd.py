# hdepth of S/J_n (J_n = edge ideal of the n-cycle), via the squarefree formula
#   hdepth = max{q : beta^q_k >= 0 for all 0<=k<=q},  beta^q_k = sum_{j<=k} (-1)^{k-j} C(q-j,k-j) alpha_j,
#   alpha_j = number of independent j-sets of C_n = n/(n-j) C(n-j,j).
import sys
from math import comb
def alpha(n,j):
    if j==0: return 1
    if 2*j>n: return 0
    return n*comb(n-j,j)//(n-j)
def hdepth(n):
    best=0
    for q in range(0,n+1):
        if all(sum((-1)**(k-j)*comb(q-j,k-j)*alpha(n,j) for j in range(k+1))>=0 for k in range(q+1)): best=q
    return best
for n in range(3,int(sys.argv[1])+1):
    h=hdepth(n); c=-(-n//3)
    flag='  <-- hdepth < ceil(n/3)' if h<c else ''
    if n%3==1 or flag: print(n, 'hdepth',h,'ceil(n/3)',c,flag)
