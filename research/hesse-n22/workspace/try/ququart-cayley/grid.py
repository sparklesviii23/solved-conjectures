from fit4 import *
def pp(k):
    return [pgrid(8),pgrid(10),pgrid(12),sorted(pgrid(8)+[F(3,64),F(5,64),F(7,64)]),sorted(pgrid(8)+[F(1,64),F(3,64),F(5,64)])][k]
def cases(v,ml,mh,k):
    n,j=[(6,1),(6,3),(7,0),(6,4),(7,2),(6,2),(8,0),(8,2)][k]
    return Band(v,'.763',ml,mh,pp(j),sgrid(ml,mh,v,n))
if __name__=='__main__':
    v='.625'
    for m in ['.62','.63','.64','.65']:
        for k in [0,1,2,3,4,5,6,7]:
            ml=F(m);mh=ml+F(1,100)
            b=cases(v,ml,mh,k);t=b.solve(verbose=False)
            print('probe',v,ml,mh,k,'rot',b.c,'t',t,'eta',b.z[b.iE] if t else 0,'glob',b.z[b.iG] if t else 0,flush=True)
            if t and t>1.e-7:break
