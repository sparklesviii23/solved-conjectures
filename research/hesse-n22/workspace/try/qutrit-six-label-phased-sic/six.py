from gradients import *
def sub(sign):
    return tuple(i for i in range(9) if i not in (0,3,6+sign))
def analyze(t,sign,kind=0):
    S=sub(sign);P=rays(t)
    return many(P[list(S)],v=(1+4*np.cos(np.pi/9))/6)
def orbit(t,sign):
    # The unnormalized angles with the omitted root at phase
    # t+sign*2*pi/9 in all three coordinate planes.
    d=t+sign*2*np.pi/9
    return np.array([np.roll([1.,-np.exp(1j*(d+b*2*np.pi/3)),0.],-j) for j in range(3)for b in (1,2)])/np.sqrt(2)
def run():
    opt=(1+4*np.cos(np.pi/9))/6
    for t in (0.,.0001,.001,.005,.01,.025,.05,.1,.15,.2,.3,np.pi/9):
        x=[many(orbit(t,k),v=opt)[0]for k in [-1,1]]
        y=[analyze(t,k)[0]for k in [1,2]]
        print(round(t,8),*x,*y,flush=True)
if __name__=="__main__":run()
