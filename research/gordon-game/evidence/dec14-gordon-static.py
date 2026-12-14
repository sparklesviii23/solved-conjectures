from itertools import product,combinations
def trap(p,f,k=3,x=0,T=frozenset(),V=frozenset((0,))):
    if k==0:return
    for a in range(1,p):
        y=(x+a)%p
        if a in T or y in V:continue
        b=f[a];z=(y+b)%p
        if b==a or b in T or b==0 or z==y or z in V:
            return [a]
        s=trap(p,f,k-1,z,T|{a,b},V|{y,z})
        if s:return [a]+s
def small(p):
    wins=[]
    for t in product(*[[b for b in range(1,p) if b not in (a,p-a)] for a in range(1,p)]):
        if not trap(p,(0,)+t):
            wins.append(t)
    print('p',p,'survivors',len(wins),wins[:8])
if __name__=='__main__':
    for p in (5,7):small(p)
