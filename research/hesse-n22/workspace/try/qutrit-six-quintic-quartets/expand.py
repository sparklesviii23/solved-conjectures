"""Numerical higher-charge and degree-five quartet extensions."""
import spherical,split,four,os,sys,fit
from collections import Counter
env=os.getenv
orig=four.blocks4
def blocks(d,inc,limit=1):
    for kind in env('QALL','TBSR'):
        cutoff=int(env('EXTRA','1')) if kind in env('KINDS5','TBSR') else 1
        for k in (['sca'] if kind=='R' else ['col','nor','sca']):
            h=d if kind in 'TS' else min(d,int(env('B4',d)))
            e=int(k in env('TUP','col nor sca').split() and kind in env('UP',''))
            lim=(cutoff if k=='col' else min(cutoff,2))
            for g in four.generator(k,h+e,lim):
                if len(g)<int(env('SZ',1)):continue
                if e and env('FILTER'):
                    def accept(term):
                        a,x=term
                        if len(x)<h+e-int(k=='nor'):return True
                        visits=[(i in a)+sum(i in divmod(j,4) for j in x) for i in range(4)]
                        if env('FILTER')=='thin':return min(visits)==0 and max(visits)<=4
                        if env('FILTER')=='centre':return min(visits)>=2 and max(visits)<=3
                        if env('FILTER')=='pairs':return max(visits)>=5
                        if env('FILTER')=='one':return max(visits)>=5 and 0 in a
                        return 3 not in a and visits[3]==0
                    g=[term for term in g if accept(term)]
                if g:yield kind,k,g
def setup():
    four.blocks4=blocks
    oldrels=four.rels
    four.rels=lambda d:oldrels(int(env("RANK",d)))
    return spherical.setup()
if __name__=="__main__":
    eng=setup()
    d=int(env("D",4))
    if env('COUNT'):
        for e in (fit.U4,fit.U3,fit.U3V,fit.U2V2):
            if e not in fit.E:fit.E.append(e)
        sizes=[len(g) for k,t,g in split.pieces(d,0)]
        print('sizes',len(sizes),max(sizes),sum(n*(n+1)//2 for n in sizes))
        g,z,o=eng.add4(d,0,.06895666666667,.4,12)
        print(len(g),len(z),len(o))
    else:eng.fit(d,0,float(env("VIS",".79313")),.4,*map(int,sys.argv[1:4] or (10,8,6)))
