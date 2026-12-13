from bound import *
from cut import cut
from adapt import ladder
def danger(points):
    for x,y,r,b in points:
        yield (x,y,r,b)
        yield (x,y,r,0.)
        yield (x,0.,r,b)
        yield (x,x,1.,0.)
        if x>.02:yield (.1*x,.12*y,r,0.)
        yield (x,y,*((np.array([r,b])/np.hypot(r,b)).tolist()))
        yield (x,x,r,np.sqrt(1-r*r))
def checked(row,level=7):
    G=Safe(row,level=level)
    class Instance:
        def extreme(self,M):
            o=Oracle(row)
            if o.extreme(D[0,:9]) is None:return None
            return G.extreme(M)
    return Instance()
if __name__=="__main__":
    cut.__globals__['ladder']=danger
    cut.__globals__['Minors']=checked
    cut(*sys.argv[1:3],*map(int,sys.argv[3:]))
