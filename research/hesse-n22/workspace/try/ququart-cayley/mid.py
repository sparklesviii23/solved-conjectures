from fit4 import *
v=sys.argv[1]
for r in sys.argv[2:]:
    os.environ['ROT']=r
    for m in ['.63','.62','.6','.58','.65','.55','.5','.45','.7']:
        ml=F(m);mh=min(F(1),ml+F(2,100))
        b=Band(v,'.763',ml,mh,pgrid(8),sgrid(ml,mh,v,6))
        t=b.solve(verbose=False)
        print('probe',v,ml,mh,'rot',b.c,'t',t,'eta',b.z[b.iE] if t else 0,'glob',b.z[b.iG] if t else 0,flush=True)
