from adversary import *
def fam(a,s):
    w=np.exp(2j*np.pi/3)
    r=np.array([np.sqrt(a)*I[:,0]+w**k*np.sqrt(1-a)*I[:,b] for b in (1,2)for k in range(3)]+[I[:,0]])
    U=np.array([1/(3*(1-a))]*6+[(1-3*a)/(1-a)])
    A=[]
    for j in range(6):
        F=P(I[:,2-j//3])
        A.append(s*(I-P(r[j])-F)+(1-s)*F)
    return r,U,np.stack(A+[.5*(I-P(r[6]))])
def bound(a,s):
    x=1-3*a*(1-a);c=np.sqrt((1+np.sqrt(x))/2);d=np.sqrt(1-c*c)
    t=s*c*d/(s*c*c+s-1) if s*c*c+s>1 else 1
    t=min(t,1.)
    return (s*(d-c*t)**2+(1-s)*(1-t**2))/2
if __name__=='__main__':
    for a,s in [(4/13,.75),(.31,.74),(.3085,.74),(.3,.75),(.32,.75),(1/3,.74)]:
        r,u,A=fam(a,s)
        print(a,s,'bound',bound(a,s))
        y,w,R=instance(True,1.e-10).eval(A[[6,0,3]])
        print('axis',y,w,'costs',inn(A[[6,0,3]],R))
        if a==4/13:
            print('r',np.real_if_close(R))
            t=[(instance(True,1.e-9).eval(A[j])[0],j) for j in triples(7)]
            print(min(t,key=lambda p:p[0]))
