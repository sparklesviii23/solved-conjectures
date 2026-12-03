"""Check the obstruction on every admissible x, without factoring or a cache."""
p = 6301
count = 0
for x in range(p//5+1, 3*p//5+1):
    r = 5*x-p
    assert (x+x*x) % r and (5*x*x+1) % r
    count += 1
x, d = 1270, 2
r = 5*x-p
v = (x//d)**2
assert (x+v) % r == 0
a, b = p*v, p*d*d
assert a*b == (p*x)**2
assert (p*x+a) % r == (p*x+b) % r == 0
y, z = (p*x+a)//r, (p*x+b)//r
assert 5*x*y*z == p*(x*y+x*z+y*z)
print(f"Excluded v=x² at all {count} x for p={p}; verified triple {(x,y,z)}.")
