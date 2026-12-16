# Replay: python3 -I drift.py -- for base sequences u with cycle length C, the family (u, c) realises (P, C) for many P.
exec(open("hel.py").read().split("if __name__")[0])
bases={1:(1,),2:(11,5,1),4:(0,35,13,1,21,35),8:(425,157,271,251,308,719,201),16:(842,382,115,539,691,591,838,182)}
import sys
CM=int(sys.argv[1])
for C,b in bases.items():
    got={}
    for c in range(0,CM):
        r=layers(b+(c,),200000)
        if r: got.setdefault(r,c)
    Ps=sorted(p for p,cc in got if cc==C)
    first_gap=next((p for p in range(Ps[0],Ps[-1]+1) if p not in Ps),None)
    print('C',C,'base',b,'P realised with cycle C: min',Ps[0],'max',Ps[-1],'count',len(Ps),'first gap',first_gap,'other C',sorted(set(cc for p,cc in got)-{C}),flush=True)
