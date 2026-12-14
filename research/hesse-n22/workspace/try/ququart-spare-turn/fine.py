from fit4 import *
v=sys.argv[1]
for r in sys.argv[2:]:
    os.environ['ROT']=r
    for m in ['.67','.65','.69','.71','.64','.6','.75']:
        ml=F(m);mh=min(F(1),ml+F(1,100))
        b=Band(v,'.763',ml,mh,pgrid(8),sgrid(ml,mh,v,7))
        t=b.solve(verbose=False)
        print('probe',v,ml,mh,'rot',b.c,'t',t,'eta',b.z[b.iE] if t else 0,flush=True)
