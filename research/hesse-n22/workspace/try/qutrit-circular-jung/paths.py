from price import *
def simple(W,R,r=np.sqrt(3)/2):
    B=W.copy()
    for i in [0,1]:
        C=(R[:,i]==2);B[7+i,C]=r*np.sqrt(np.maximum(0,1-B[3+i,C]))
        C=(R[:,i]==3);B[7+i,C]=r
    return B
def single(s,x,y,fit):
    v,sup=fit.solve(point(s,x,y))
    return v,s,x,y
def test():
    fit=Fit([4,8,12])
    rr=np.array(fit.rules)
    a=fit.W.copy()
    print("base",a.shape)
    M=simple(a,rr)
    for r in [0,.5,1.]:
        fit.W=r*a+(1-r)*M
        print("r",r)
        for case in ["end","mid"]:
            z=[]
            for x in np.linspace(0,1,11):
                for y in np.linspace(0,1,11):
                    if case=="mid" and (x>y or x+y>1):continue
                    z.append(single(case,x,y,fit))
            print(case,sorted(z)[:3])
if __name__=="__main__":test()
