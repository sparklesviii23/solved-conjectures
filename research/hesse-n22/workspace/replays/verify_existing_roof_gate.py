from fractions import Fraction as Q
a,b=Q(17,25),Q(19631,100000)
v=Q(3911649,5000000)
c=(1-v)*(1-3*a-b)/4
q=v*(1-a)+c
other=-v*a+c
flag=-v*b+c
assert q>0>other and flag<0
top=3*q
B=Q(549207,1000000)
assert top==Q(1098411448557,2000000000000)<B
print("Exact gate: every noisy rival has score at most",top,"versus certified roof",B)
