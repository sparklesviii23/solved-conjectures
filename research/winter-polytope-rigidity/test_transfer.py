"""Numerical LP probe on the existing seeded candidate hulls."""
from itertools import product
import numpy as np
from scipy.optimize import linprog
import search_ladder


def minimum_transfer(p, j, m, k):
    others = [i for i in range(len(p)) if i not in (j,m)]
    # p_j + b p_m = sum c_i p_i, with 1+b=sum c_i.
    v = np.c_[p,np.ones(len(p))]
    mat = np.c_[-v[m],v[others].T]
    cost = np.zeros(len(others)+1)
    cost[1+others.index(k)] = 1
    lp = linprog(cost, A_eq=mat, b_eq=v[j], bounds=(0,None), method="highs")
    assert lp.success
    return lp.fun


if __name__ == '__main__':
    seeds = search_ladder.sample()
    for dim in (4,5):
        for num,p in enumerate(seeds[dim,"2K2"],1):
            for j,k in product((0,1),(2,3)):
                r = minimum_transfer(p,j,1-j,k)
                s = minimum_transfer(p,k,5-k,j)
                print(dim,num,j,k,round(r,6),round(s,6),round(r*s,6))
