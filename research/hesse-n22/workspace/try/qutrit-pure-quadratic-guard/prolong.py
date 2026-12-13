from guard import *
def designed(points):
    d=np.load('stress.npz')
    for j in np.argsort(d['vals'])[:4]:yield d['rows'][j]
    for x,y,r,b in points:
        phi=np.angle(r+1j*b)
        h=.54+.095*x/.637415
        t=-.39+.32*y/.637415
        yield h,h,t,np.sqrt(1-t*t)
        yield h,.54+.095*y/.637415,t,np.sqrt(1-t*t)
        yield x,y,r,b
        yield x,x,r,np.sqrt(1-r*r)
        yield x,y,r,0.
        yield x,0.,r,b
        yield (.1*x,.12*y,r,0.)
        yield x,y,np.cos(phi),np.sin(phi)
if __name__=="__main__":
    cut.__globals__['ladder']=designed
    cut.__globals__['Minors']=checked
    cut(*sys.argv[1:3],*map(int,sys.argv[3:]))
