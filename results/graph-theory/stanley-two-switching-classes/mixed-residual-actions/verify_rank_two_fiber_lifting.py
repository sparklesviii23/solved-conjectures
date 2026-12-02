from math import prod
def v2(n):
    k=0
    while n%2==0:
        k+=1
        n//=2
    return k
assert [v2(prod(3**d-3**i for i in range(d))) for d in range(1,9)]==[1,4,5,9,10,13,14,19]
for x in range(3):
 for y in range(3):
    u=(x,y); refl=(-x%3,y)
    orbit=set()
    for _ in range(4):
        orbit.add(u)
        u=(-u[1]%3,u[0])
    assert refl in orbit
print('eight 2-primary order checks and nine affine orbit reflections passed')
