from fractions import Fraction as F
times=0
for K in range(2,27):
    a,b,d=F(2*K),F(4*K),F(1,3)
    for t in (a, a+d, (a+b)/2, b-d, b):
        assert min(b,t+d)-max(a,t-d)>=d
        times+=1
for w in [(F(1,3),F(1,3),F(1,3)),(F(1,2),F(1,3),F(1,6)),(F(1),)]:
    assert sum(x*x for x in w)>=F(1,len(w))
print(f'{times} exact band endpoint checks and weight-square bounds')
