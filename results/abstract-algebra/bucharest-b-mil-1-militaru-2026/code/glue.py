# Replay: python3 -I glue.py
# All braid solutions on sets of size 1 and 2 (and a sample on size 3); glue by flip on mixed pairs; check braid.
import itertools
def braid(R,X):
    for x in X:
        for y in X:
            for z in X:
                a,b=R[(x,y)]; c,d=R[(b,z)]; e,f=R[(a,c)]; L=(e,f,d)
                g,h=R[(y,z)]; i,j=R[(x,g)]; k,l=R[(j,h)]; M=(i,k,l)
                if L!=M: return False
    return True
def sols(X):
    pairs=[(x,y) for x in X for y in X]
    out=[]
    for img in itertools.product(pairs,repeat=len(pairs)):
        R=dict(zip(pairs,img))
        if braid(R,X): out.append(R)
    return out
S1=sols([0]); S2=sols([0,1]); print('solutions on 1,2 points:',len(S1),len(S2))
S3=sols(['a','b','c']) if False else None
bad=0; tested=0
blocks=[(S1,[0]),(S2,[0,1])]
def relabel(R,f): return {(f[x],f[y]):(f[a],f[b]) for (x,y),(a,b) in R.items()}
for (SA,XA),(SB,XB) in itertools.product(blocks,repeat=2):
    fa={x:('A',x) for x in XA}; fb={x:('B',x) for x in XB}
    for RA in SA:
        for RB in SB:
            R={}; R.update(relabel(RA,fa)); R.update(relabel(RB,fb))
            X=list(fa.values())+list(fb.values())
            for x in X:
                for y in X:
                    if (x,y) not in R: R[(x,y)]=(y,x)
            tested+=1
            if not braid(R,X): bad+=1
print('glued pairs tested',tested,'non-solutions',bad)
# three blocks
for RA in S2:
    for RB in S2:
        for RC in S1:
            R={}; parts=[('A',RA,[0,1]),('B',RB,[0,1]),('C',RC,[0])]
            X=[]
            for tag,Rp,Xp in parts:
                f={x:(tag,x) for x in Xp}; R.update(relabel(Rp,f)); X+=list(f.values())
            for x in X:
                for y in X:
                    if (x,y) not in R: R[(x,y)]=(y,x)
            tested+=1
            if not braid(R,X): bad+=1
print('total tested',tested,'non-solutions',bad)
