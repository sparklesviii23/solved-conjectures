"""Replay a failed cone fit with dual output enabled."""
import sys,os
import pairspin,five,fit,recover,solver
if __name__=="__main__":
    v=float(os.getenv('V','.764'))
    recover.record(fit.wt)
    if sys.argv[1]=='p':
        engine=pairspin.setup()
        assert fit.solver is solver
        engine.fit(4,0,v,.4,*map(int,sys.argv[2:5] or (12,10,6)))
    elif sys.argv[1]=='f':
        five.spherical.setup()
        P=five.join(5,3,v,*map(int,sys.argv[2:5] or (12,10,6)))
        solver.solve(P,int(os.getenv("IT",60)),float(os.getenv('TOL',2.e-7)))
    else:raise ValueError(sys.argv[1])
