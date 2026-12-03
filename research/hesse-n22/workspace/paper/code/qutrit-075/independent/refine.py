"""Refine an exact bilinear profile while preserving every original potential."""
from bisect import bisect_right
from fractions import Fraction as F
from itertools import product
from math import lcm

from pairs import required_cells


def refine(data, modes):
    old_p, old_s=(list(map(F,data[key])) for key in ('P','S'))
    v,ml=map(F,(data['v'],data['ml']))

    def refined(lst, axis):
        if axis not in modes:
            return lst
        return [node for a,b in zip(lst,lst[1:]) for node in (a,(a+b)/2)]+[lst[-1]]

    def bracket(grid, x):
        i=min(bisect_right(grid,x)-1,len(grid)-2)
        t=(x-grid[i])/(grid[i+1]-grid[i])
        return [(i,1-t),(i+1,t)]

    new_p=refined(old_p,'p')
    new_s=refined(old_s,'s')
    scale=data['scale']
    table={tuple(k):[F(x,scale) for x in value] for k,value in zip(data['nodes'],data['values'],strict=True)}
    nodes=sorted({(ip+a,js+b) for ip,js in required_cells(v,ml,new_p,new_s) for a,b in product(range(2),repeat=2)})
    values=[]
    for ip,js in nodes:
        corners=[(pd*sd,table[i,j]) for (i,pd),(j,sd) in
                 product(bracket(old_p,new_p[ip]),bracket(old_s,new_s[js])) if pd and sd]
        values.append([sum(weight*value[d] for weight,value in corners) for d in range(len(corners[0][1]))])
    new_scale=lcm(*(x.denominator for row in values for x in row))
    return {**data,'P':list(map(str,new_p)),'S':list(map(str,new_s)),
            'scale':new_scale, 'nodes':nodes,
            'values':[[int(x*new_scale) for x in row] for row in values]}
