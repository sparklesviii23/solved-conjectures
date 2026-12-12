from sdp import *
import graph as G
import solver
def active(d,v):
    for j,col in enumerate(G.zeroes(2*d+1)):yield ('zero',j),0,[col]
    yield ('margin',),0,[{(0,-1,-1,()):1}]
    yield from G.qgram(d,(1-v)/3)
def fit(n,d,v):
    G.init(n)
    P=wt.info(active(d,v))
    solver.solve([P],int(os.getenv('IT',80)),float(os.getenv('TOL',1.e-8)))
if __name__=='__main__':fit(*map(int,sys.argv[1:3]),float(sys.argv[3]))
