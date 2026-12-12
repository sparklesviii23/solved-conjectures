"""One group per orbit of the phase charges and a parity split."""
import four
def project(kind,k,gen):
    a,b=(1,2) if kind=='T' else (2,3)
    p=list(four.V4);p[a],p[b]=p[b],p[a];p=tuple(p)
    gidx={z:i for i,z in enumerate(gen)}
    def act(z):
        ij,x=z;sl=tuple(p[i] for i in ij)
        s=-1 if k=='nor' and sl[0]>sl[1] else 1
        return s,(tuple(sorted(sl)),four.edge(four.P4x[p][i] for i in x))
    s,f=act(gen[0])
    if f not in gidx:
        def ch(z):
            t=four.charge(z[1])
            return tuple(y+((1 if k=='col' else -1) if i in z[0] else 0) for i,y in enumerate(t))
        if ch(gen[0])<ch(f):yield [[(1,x)] for x in gen]
        return
    for parity in [1,-1]:
        out=[]
        for i,z in enumerate(gen):
            sig,y=act(z);j=gidx[y]
            if j<i:continue
            if j==i:
                if sig==parity:out.append([(1,z)])
            else:out.append([(1,z),(sig*parity,y)])
        if out:yield out
def pieces(d,inc):
    for kind,k,gen in four.blocks4(d,inc):
        for g in project(kind,k,gen):yield kind,k,g
def gram(d,inc,alpha,lo,hi):
    for kind,k,gen in pieces(d,inc):
        cols=[]
        for a,b1 in enumerate(gen):
            for j,b2 in enumerate(gen[:a+1]):
                C={}
                # Opposite cross terms agree after summing the involution.
                for s,y in b2:
                    for m,z in four.pair(k,b1[0][1],y):
                        four.emit(C,kind,z,len(b1)*s*m*(1+(a!=j)),alpha,lo,hi)
                cols.append(C)
        yield (kind,k),len(gen),cols
four.qgram=gram
if __name__=='__main__':
    from fit import fit
    import sys
    fit(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
