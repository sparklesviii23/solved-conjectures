from itertools import combinations_with_replacement
from subprocess import check_output
import sys
n,po,total=map(int,sys.argv[1:4])
for m in range(n,total+1):
 for s in combinations_with_replacement(range(1,m+1),4-po):
    if sum(s)!=m:continue
    print(check_output([sys.argv[4],*map(str,[n,po,*s])],text=True).strip(),flush=True)
