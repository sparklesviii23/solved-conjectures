from means import *
import means
if __name__=="__main__":
    means.Ma,means.Mb,means.lo,means.hi,means.amin=map(float,sys.argv[1:6])
    rows=np.vstack([list(lattice(6,6)),geometry(int(sys.argv[7]))])
    test.test(rows,4,5,2,sys.argv[6],loops=12)
