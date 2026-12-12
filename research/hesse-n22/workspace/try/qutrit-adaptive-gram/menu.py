"""Nonnegative weight polynomials with family-dependent geometry degrees."""
from verify4 import *
import os
ALL=(0,0,0);AB=(0,0,1);BC=(0,1,1);DIFF=(0,1,2)
def menu(base,middle,side,plus=0):
    one=[ZERO];all4=[ZERO,U,V,W]
    # name, stabilizer, coefficients, weight rows, TBSR degrees
    yield 'xyz',ALL,[(1,UVW)],one,(base,base,base,6)
    yield 'xy',AB,[(1,UV)],one,(6,6,6,6)
    yield 'x',BC,[(1,U)],[ZERO,V,W],(middle,min(middle,10),min(middle,10),min(middle,10))
    for j,(part,h,poly,degree) in enumerate(schemes(6,6,6,2)):
        if j<3:continue
        if j==8:part=AB
        if j==7 and plus:continue
        yield 'base'+str(j),part,h,poly,(6,6,6,6)
    for j,(part,h,poly,degree) in enumerate(more_specs(6,6,6,6)):
        if j==2:part=DIFF
        if j==4:part=AB
        if j==5:part=BC
        d=side if j in [3,4,5,9] else 6
        if plus and j in [0,5]:continue
        yield 'more'+str(j),part,h,poly,(d,d,d,6)
    if plus:
        yield 'pos',ALL,[(1,ZERO)],all4+[UV,add(U,W),add(V,W)],(6,6,6,6)
        yield 'lower',BC,[(1,U)],all4,(side,side,side,6)
        yield 'upper',BC,[(3,ZERO),(-1,U)],all4,(6,6,6,6)
        yield 'box',AB,[(9,ZERO),(-3,U),(-3,V),(1,UV)],all4,(6,6,6,6)
        yield 'cube',ALL,[(27,ZERO),(-9,U),(-9,V),(-9,W),(3,UV),(3,add(U,W)),(3,add(V,W)),(-1,UVW)],one,(6,6,6,6)
    if plus>=2:
        # Products of nonnegative weight factors. No higher powers than 311? check each.
        yield 'cw',BC,[(3,U),(-1,UV)],[ZERO,V,W],(6,6,6,6)
def specs(base,middle,side,plus=0):
    for name,color,co,poly,degs in menu(base,middle,side,plus):
        for md,i,j in orbits(color):
            d=degs['TBSR'.index(md)]
            if d:yield name,md,i,j,co,poly,d
    for e,inds in [(U,[0,1]),(UV,[0,2]),(UU,[0,1]),(UUV,[0,1,2]),(UVW,[0])]:
        for i in inds:yield 'cap','P',i,0,[(1,e)],[ZERO],6
def select(name,op,i,j,h,k,g,rows,lean):
    if not lean or h<=6:return True
    if op=='T':return k!='sca'
    if op=='R':return h<=8 or len(g)>2
    if op in 'SB':
        if k=='sca' or (op=='B' and len(g)==2):return False
        if lean>=2 and op=='B' and k=='nrm' and i!=0:return False
        if lean>=2 and op=='S' and len(g)>1:return False
    return True
