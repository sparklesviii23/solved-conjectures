from validate import *
def dataset():
    yield from feed()
    for name,r,a in structured(160):
        if name in ['structured5','structured7','structured24','structured116','structured140']:
            for k in range(6):yield name,k,r,a
    z=I
    for f in np.linspace(.05,.95,9):
        for x in [.2,.5]:
            H=np.array([np.sqrt(f),np.sqrt(x*(1-f)),np.sqrt((1-x)*(1-f))],complex)
            r=np.vstack([I,H,H,H])
            yield 'discrete%.2f-%.2f'%(f,x),3,r,np.r_[np.ones(3),np.zeros(3)]
if __name__=='__main__':
    w=fit(list(dataset()))
    np.save('refined.npy',w)
