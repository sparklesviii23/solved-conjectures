#!/usr/bin/env python3
"""Exact coordinate-change checks for the run-and-tumble ambiguity."""
from fractions import Fraction as F

count = 0
for L in (F(1),F(3,2),F(2)):
    for span in (F(1,4),F(1,2),F(2,3)):
        K = L + span
        for i in range(6,12):
            b = F(i,12)*L
            scale = (L-b)/(K-b)
            travel = lambda x: x if x <= b else b+(x-b)/scale
            assert travel(0)==0 and travel(L)==K and travel(b)==b
            assert travel(L/8)==L/8 and travel(L/3)==L/3
            for p in (F(1,3),F(2,5),F(3,4)):
                for direction in (-1,1):
                    h = (L-b)/4
                    x = b + (L-b)/2
                    dt = h/(scale*p)
                    assert (travel(x+direction*h)-travel(x))/dt == direction*p
                    count += 1
assert F(1,4)/(F(5,4)-F(3,4)) == F(1,2)
assert F(1,8)/(F(5,4)-F(7,8)) == F(1,3)
print(f"{count} exact coordinate-change fixtures passed.")
