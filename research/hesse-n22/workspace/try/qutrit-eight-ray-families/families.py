"""Reproducible Gaussian-rational unitary orientations of a second tetrahedron."""
import random
from fractions import Fraction as F

def orientation(index):
    rng = random.Random(39173+index)
    signs = [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    rows = [[(F(x),F(0)) for x in v] for v in signs]
    result = rows
    for _ in range(3):
        v = [(rng.randint(-5,5),rng.randint(-5,5)) for j in range(3)]
        den = sum(a*a+b*b for a,b in v)
        if not den:
            continue
        transformed = []
        for row in result:
            s=sum(a*x+b*y for (a,b),(x,y) in zip(v,row))
            t=sum(a*y-b*x for (a,b),(x,y) in zip(v,row))
            transformed.append([(x-2*(a*s-b*t)/den,y-2*(a*t+b*s)/den)
                                for (a,b),(x,y) in zip(v,row)])
        result=transformed
    return rows+result
