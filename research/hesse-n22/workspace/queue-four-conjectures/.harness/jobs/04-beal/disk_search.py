"""Search normalized rational coordinates in a stated finite box."""
from math import gcd
import json
from harness_cache import cached_exact


def cube_root(n):
    if n==0:return 0
    v=abs(n)
    t=1<<((v.bit_length()+2)//3)
    while True:
        nxt=(2*t+v//(t*t))//3
        if nxt>=t:break
        t=nxt
    return (-t if n<0 else t) if t**3==v else None


def compute(params):
    found=[]
    tested=0
    for d in range(2,params['dmax']+1,2):
        c=2*d**15
        for m in range(-params['mmax'],params['mmax']+1):
            if gcd(m,d)!=1:continue
            tested+=1
            n=cube_root(m**5+c)
            if n is not None:found.append([m,n,d])
    return dict(tested=tested,solutions=found)


if __name__=='__main__':
    print(json.dumps(cached_exact(compute,{'dmax':64,'mmax':5000},inputs=['harness_cache.py'])))
