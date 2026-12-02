from fractions import Fraction as F
assert F(16,27)*F(9,8)==F(2,3)
assert F(28,33)*F(9,8)==F(21,22)
assert F(20,21)+F(1,48)==F(109,112)
assert F(20,21)+F(11,21*32)==F(31,32)
assert F(20,21)+F(11,21*8)==F(57,56)
a,b,c=F(109,112),F(57,56),F(20,21)
assert max(a*a,a*b,b*c)==F(6213,6272)<1
for p in (1,3,5,7,11):
    for x in range(1,21):
        for y in range(1,21):
            u=F(x+y,p)
            assert (y+u)-u==y
print('Exact long-gap bounds and output difference passed')
