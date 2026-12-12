from active import *
import mass
def projected(g):
    g=active(g,g.lo*(1/g.al-2),n=10)
    return g
mass.polygon=projected
if __name__=='__main__':mass.run(*map(float,sys.argv[1:5]),*map(int,sys.argv[5:]))
