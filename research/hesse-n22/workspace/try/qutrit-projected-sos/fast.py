from search import *
blocks=SB.blocks
def sub(D):
    for k,gn,g,it in blocks(D):
        if k not in ('nrm','vec') and (gn!='1' or k!='sca'):continue
        if k=='nrm' and gn!='1':continue
        if gn=='detG' and k!='vec':continue
        if len(it)<int(os.getenv('MIN',4)):continue
        if os.getenv('FAST'):
            it=[t for t in it if sum(abs(i) for i in SB.charge(t[-1]))<=2]
            if len(it)<4:continue
        yield k,gn,g,it
SB.blocks=sub
if __name__=='__main__':solve(list(map(int,sys.argv[1:4])),int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]),sys.argv[7])
