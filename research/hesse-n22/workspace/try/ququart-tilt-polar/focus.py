from grid import *
v=sys.argv[1]
for r in sys.argv[2:]:
    os.environ['ROT']=r
    for m in ['.59','.60','.61','.58','.62','.57','.56']:
        ml=F(m);mh=ml+F(1,100)
        for k in [3,5,4]:
            b=cases(v,ml,mh,k);t=b.solve(verbose=False)
            print('probe',v,ml,mh,k,'rot',b.c,'t',t,'eta',b.z[b.iE] if t else 0,'glob',b.z[b.iG] if t else 0,flush=True)
            if t and t>1.e-7:break
