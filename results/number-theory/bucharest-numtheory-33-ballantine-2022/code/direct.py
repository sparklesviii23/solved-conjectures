# exact b3e(n), b3o(n): 3-regular partitions of n with even / odd number of parts
import sys
M=int(sys.argv[1])
# P[n][par] via prod_{k not = 0 mod 3} 1/(1 - z q^k), z^2=1 tracked by parity
E=[0]*(M+1); O=[0]*(M+1); E[0]=1
for k in range(1,M+1):
    if k%3==0: continue
    for n in range(k,M+1):   # multiplying by 1/(1 - z q^k): new[n] = old[n] + z*new[n-k]
        E[n],O[n]=E[n]+O[n-k],O[n]+E[n-k]
for n2 in map(int,sys.argv[2:]):
    print('n=%d: b3e(2n)=%d (%s), b3o(2n)=%d (%s)'%(n2,E[2*n2],'odd' if E[2*n2]%2 else 'even',O[2*n2],'odd' if O[2*n2]%2 else 'even'))
