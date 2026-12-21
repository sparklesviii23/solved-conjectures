# (c) 2026 Vlad-Andrei Pomirleanu
"""Exact modular channels and explicit base-million carry discharge."""
import numpy as np
from codec import PRIMES,MODULUS,crt,reconstruct

OPS=("+","-","*","%")
BASE=1_000_000

def residues(a):
    s=str(a).encode()
    return tuple(map(int,crt(s)[0][-1]))

def add(x,y,sign=1):
    return reconstruct([(a+sign*b)%p for a,b,p in zip(x,y,PRIMES)])

def convolve(x,y):
    # Each cross coefficient is bounded by 2*(10^6 - 1)^2 < MODULUS.
    a,b=divmod(x,BASE)
    c,d=divmod(y,BASE)
    a,b,c,d=map(residues,(a,b,c,d))
    def mul(u,v):
        return [(r*s)%p for r,s,p in zip(u,v,PRIMES)]
    lo=reconstruct(mul(b,d))
    mid=add(mul(a,d),mul(b,c))
    hi=reconstruct(mul(a,c))
    carry,low=divmod(lo,BASE)
    top,middle=divmod(mid+carry,BASE)
    return ((hi+top)*BASE+middle)*BASE+low

def exact(a,b,op):
    if op=="*":
        return convolve(a,b)
    x,y=residues(a),residues(b)
    if op=="+":
        return add(x,y)
    if op=="-":
        return add(x,y,-1) if a>=b else -add(y,x,-1)
    if op=="%":
        return (x[0]+y[0])%PRIMES[0]
    raise ValueError(op)

def answer(a,b,op):
    if op=="+":return a+b
    if op=="-":return a-b
    if op=="*":return a*b
    if op=="%":return (a+b)%97
    raise KeyError(op)

def examples(seed,number,part):
    rng=np.random.default_rng(seed+{"train":190003,"test":480007}[part])
    data=[]
    for op in OPS:
        for i in range(number):
            a,b=map(int,rng.integers(10**11,10**12,2))
            if op=="-" and b>a:
                a,b=b,a
            q=(f"({a}+{b})%97=" if op=="%" else f"{a}{op}{b}=").encode()
            y=(str(answer(a,b,op))+"\n").encode()
            data.append((op,a,b,q,y))
    return data

def audit(seed,number=256):
    test=examples(seed,number,"test")
    groups={}
    for op in OPS:
        selected=[(a,b) for k,a,b,_,_ in test if k==op]
        direct=sum(exact(a,b,op)==answer(a,b,op) for a,b in selected)
        overflow=sum(abs(answer(a,b,op))>=MODULUS for a,b in selected)
        groups[op]=dict(cases=len(selected),correct=direct,single_word_overflow=overflow)
    return groups
