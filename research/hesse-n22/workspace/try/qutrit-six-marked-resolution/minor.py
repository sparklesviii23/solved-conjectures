from marked import *
def minor(d):
    # All placements of subsets relative to each marked slot. Extended orientation.
    for mode in env('MINORS','TBS'):
        for sub in itertools.chain(itertools.combinations(range(4),2),itertools.combinations(range(4),3)):
            # distinct placements relative to (mark,mode)
            fac=list(four.detterms(sub,sub))
            for t in dict(T=(0,1,3,N-1),B=(0,1,2,N-1),S=(0,1,N-1),R=(0,1,2,N-1))[mode]:
                allowed=dict(T=(1,2),B=(2,3),S=(1,2,3),R=(2,3))[mode]
                allowed=[i for i in allowed if i!=t]
                if [j for j in sub if j in allowed]!=allowed[:sum(j in allowed for j in sub)]:continue
                for k in ('col','nor'):
                    for g in four.generator(k,d-(len(sub)+1)//2):
                        if len(g)<int(env("QMIN",1)):continue
                        cols=[]
                        for a,x in enumerate(g):
                            for b,y in enumerate(g[:a+1]):
                                C={}
                                for c,(i,j,M) in four.pair(k,x,y):
                                    for h,f in fac:
                                        G=decode((i,j,M+f))
                                        push(C,op0(mode,0,1,G,pad((1,)*4),t),h*c*(1+(a!=b)))
                                cols.append(C)
                        yield ('minor',mode,k,t,sub),len(g),cols
def allblocks(d,D):
    yield from blocks(d,D)
    if d:yield from minor(d)
if __name__=="__main__":
    import marked
    marked.blocks=allblocks
    run(*map(int,sys.argv[1:3]))
