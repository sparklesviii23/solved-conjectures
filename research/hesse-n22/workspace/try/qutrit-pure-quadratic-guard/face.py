from fresh import *
def faces(points):
    for x,y,r,b in points:
        h=.46+.176*x/.637415
        t=-.48+.55*y/.637415
        yield h,h,t,np.sqrt(1-t*t)
        yield h,x,r,np.sqrt(1-r*r)
        yield x,x,r,np.sqrt(1-r*r)
        yield x,y,r,b
        yield x,y,r,0.
        yield x,0.,r,b
        yield x,x,1.,0.
        yield x,0.,1.,0.
        yield (.1*x,.12*y,r,0.)
        phi=np.angle(r+1j*b)
        yield x,y,np.cos(phi),np.sin(phi)
if __name__=="__main__":
    fresh.__globals__['danger']=faces
    fresh(sys.argv[1],*map(int,sys.argv[2:5]),sys.argv[5])
