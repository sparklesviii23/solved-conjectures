# ratio ||x||*_{p,s}/||x||_{p,s} for nonincreasing x>=0 (definitions of arXiv 2603.25856, Sec.1)
# ||x||_{p,s}^s = sum n^{s/p-1} x_n^s ; ||x||*_{p,s}^s = sum n^{s/p-1} ((x_1+..+x_n)/n)^s
from fractions import Fraction
import math, sys
def zeta(a, N=200000):
    # Euler-Maclaurin tail: sum_{n<=N} n^-a + N^{1-a}/(a-1) - N^-a/2 + a N^{-a-1}/12
    s = math.fsum(n**-a for n in range(1, N+1))
    return s + N**(1-a)/(a-1) - 0.5*N**-a + a*N**(-a-1)/12
def blockratio(p, s, K, N=200000):
    # u^K = (1,..,1 (K times),0,...): x**_n = 1 for n<=K, K/n after
    w = lambda n: n**(s/p-1)
    num = math.fsum(w(n) for n in range(1, K+1))
    a = s/p - 1 - s
    tail = math.fsum(n**a for n in range(K+1, N+1)) + N**(a+1)/(-a-1)  # crude integral tail
    num += K**s * tail
    den = math.fsum(w(n) for n in range(1, K+1))
    return (num/den)**(1/s)
if __name__ == "__main__":
    for p, s in [(100,1.1),(10,1.1),(4,1.5),(3,2),(2,1.5),(1.5,1.2),(2,4),(1.5,3),(3,1.01),(5,2)]:
        pp = p/(p-1)
        r1 = zeta(1+s/pp)**(1/s)
        bk = max(blockratio(p,s,K) for K in (1,2,3,5,10,30,100))
        print(f"p={p} s={s} p'={pp:.6f} u1-ratio={r1:.6f} maxblock={bk:.6f} exceeds_p'={r1>pp}")
