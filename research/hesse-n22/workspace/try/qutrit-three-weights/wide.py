from sdp import *
import sdp
original=sdp.scatter
def sc(H,e,mode,i,j,alpha,m,inc):
    if mode=='H':m=float(os.getenv('TOP',1))
    return original(H,e,mode,i,j,alpha,m,inc)
sdp.scatter=sc
if __name__=='__main__':run(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
