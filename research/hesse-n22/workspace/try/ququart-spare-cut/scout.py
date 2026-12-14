from knots import *
for v in sys.argv[1:]:
    for cut in ['1.45','1.16','2','1']:
        os.environ['CUT']=cut
        print(v,cut)
        b=trygrid(v,'.82','.83',1,8,True)
