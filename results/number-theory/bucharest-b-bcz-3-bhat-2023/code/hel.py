import sys
def ups(u):
    w=[];r=list(u)
    while r:
        w.append(r[0]); r=[abs(r[i+1]-r[i]) for i in range(len(r)-1)]
    return tuple(w)
def layers(u,maxit=100000):
    seen={};x=tuple(u);k=0
    while x not in seen:
        seen[x]=k
        for _ in range(6): x=ups(x)
        k+=1
        if k>maxit: return None
    return seen[x], k-seen[x]   # precycle P, cycle C
if __name__=='__main__':
    u=[i**7 for i in range(77,0,-1)]+[0,1,0,0,0,0,0,1,0,0]
    P,C=layers(u); print('example: P',P,'C',C,'distinct',P+C)
