"""Exact profiles of a single component attached to a chord of a return geodesic."""
import sys
from rooted_books import build, shapes


def width(node):
    return max((width(left)+width(right) for left,right in node),default=1)


def profiles(shape, gaps):
    n, edges = build(shape)
    # Terminals a=0, b=1. The chord b->a is fixed. Distances use infinity
    # until the last step, where an unreachable contribution scores zero.
    inf=10**6
    best={g:[-1,-1,-1] for g in gaps}
    for mask in range(1,(1 << len(edges)),2):
        d=[[0 if i==j else inf for j in range(n)] for i in range(n)]
        for k,(i,j) in enumerate(edges):
            if mask >> k & 1:
                i,j=j,i
            d[i][j]=1
        for k in range(n):
            for i in range(n):
                if d[i][k]<inf:
                    for j in range(n):
                        d[i][j]=min(d[i][j],d[i][k]+d[k][j])
        bipolar=all(d[1][v]<inf and d[v][0]<inf and d[0][v]==inf and d[v][1]==inf
                    for v in range(2,n))
        for g in gaps:
            if d[0][1]<g:
                continue
            entries=[min(d[0][x],g+d[1][x]) for x in range(2,n)]
            exits=[min(d[x][1],d[x][0]+g) for x in range(2,n)]
            strong=max(entries+exits)<inf
            score=sum(t+1 for t in entries+exits if t<inf)
            best[g][strong]=max(best[g][strong],score)
            if bipolar:
                best[g][2]=max(best[g][2],score)
    return best


if __name__=='__main__':
    for t in range(1,int(sys.argv[1])+1):
        count=0
        minimum=10**6
        for shape in shapes(t):
            if len(shape)!=1:
                continue
            s=width(shape)
            if s>6:
                continue
            for g,(bad,good,bipolar) in profiles(shape,range(s,7)).items():
                minimum=min(minimum,good-bad)
                count+=1
                if good<=bad:
                    print('gap or equality',shape,g,bad,good,flush=True)
                    sys.exit()
        print(t,count,minimum,flush=True)
