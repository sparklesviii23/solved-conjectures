from fit4 import *
for v in sys.argv[1:]:
    for m in ['.82','.75','.9','.96','.7','.85']:
        ml=F(m);mh=min(F(1),ml+F(2,100))
        b=Band(v,'.763',ml,mh,pgrid(8),sgrid(ml,mh,v,6))
        t=b.solve(verbose=False)
        print('probe',v,ml,mh,'rot',b.c,'t',t,'eta',b.z[b.iE] if t else 0,flush=True)
