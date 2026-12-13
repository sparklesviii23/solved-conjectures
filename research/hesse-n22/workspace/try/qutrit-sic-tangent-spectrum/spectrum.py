import numpy as np
from itertools import product
om=np.exp(2j*np.pi/3)
def frame(t):
    M=np.zeros((9,3),complex)
    T=np.zeros((9,4,3),complex)
    for i,(a,b) in enumerate(product(range(3),repeat=2)):
        z=np.exp(1j*t)*om**b
        M[i]=np.roll([1,-z,0],a)/np.sqrt(2)
        T[i,0]=np.roll([1,z,0],a)/np.sqrt(2)
        T[i,1]=1j*T[i,0]
        T[i,2]=np.roll([0,0,om**(2*b)],a)
        T[i,3]=1j*T[i,2]
    return M,T
def derivative(t):
    M,T=frame(t);I=np.eye(9)
    G=M.conj()@M.T
    z=2*np.real(np.einsum("iak,jk,ij->ija",T.conj(),M,G.conj()))
    d=z[:,:,None,:]*I[:,None,:,None]
    F=d+d.swapaxes(0,1)
    return F.reshape(81,36)
def report(t):
    F=derivative(t)
    B=F.T@F
    z=np.linalg.eigvalsh(B)
    print(round(t,6),np.round(z[8:16],6),np.round(z[-4:],6))
    for k in [0,1,3,4,5]:
        i,j=divmod(k,3)
        w=np.array([om**(i*a+j*b)for a,b in product(range(3),repeat=2)])
        H=np.einsum("ijkl,k->jl",B.reshape(9,4,9,4)[:1],w)
        print(k,np.round(np.linalg.eigvalsh(H),6))
if __name__=="__main__":
    for t in [0,.03,.067,.1,.132,.18,.269,np.pi/9]:report(t)
