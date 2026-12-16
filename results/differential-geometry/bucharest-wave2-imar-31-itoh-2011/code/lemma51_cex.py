"""Counterexample search for Lemma 5.1 of arXiv 1103.1764 in the NON-orientable case:
a strip C (1 boundary), an unswitched edge e, switching e gives >=2 boundary components.
Uses K4 with its planar frame (rotation induced by a plane drawing)."""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ribbon import faces, is_orientable
# K4 drawn in the plane: outer triangle 0,1,2 (counterclockwise), vertex 3 in the centre.
edges=[(0,1),(1,2),(2,0),(0,3),(1,3),(2,3)]
# counterclockwise rotations from the plane drawing
# vertex 0 at bottom-left, 1 bottom-right, 2 top, 3 centre
import math
P={0:(0,0),1:(4,0),2:(2,4),3:(2,1.5)}
rot=[]
for v in range(4):
    ds=[]
    for e,(a,b) in enumerate(edges):
        if a==v: ds.append(((e,0),b))
        if b==v: ds.append(((e,1),a))
    ds.sort(key=lambda t: math.atan2(P[t[1]][1]-P[v][1],P[t[1]][0]-P[v][0]))
    rot.append([d for d,_ in ds])
print("planar check, all unswitched faces =",faces(4,edges,rot,[0]*6),"(expect 4)")
cnt=0
for s in itertools.product((0,1),repeat=6):
    s=list(s)
    if faces(4,edges,rot,s)!=1: continue
    for e in range(6):
        if s[e]==0:
            t=s[:]; t[e]=1
            f=faces(4,edges,rot,t)
            if f!=1:
                cnt+=1
                if cnt<=3: print("strip s=",s,"orientable=",is_orientable(4,edges,s),"switch unswitched edge",edges[e],"-> boundary components",f)
print("total (strip, unswitched edge) pairs failing:",cnt)
