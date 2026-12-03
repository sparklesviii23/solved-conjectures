from rules import *
r,w,pts=boundary(0);h,tr,keys,B,d,V=build(r,True)
row=next(t for t in json.load(open('polish.json')) if t['name']=='boundary-0')
y=np.array(row['y'])*.9998;y[:,0]+=.0002/7
M=matrices(y[None],V)[0]
scale=10**11
def pack(a):return [np.rint(a.real*scale).astype('int64').tolist(),np.rint(a.imag*scale).astype('int64').tolist()]
p=w[np.array(T)].prod(1)*d;p/=p.sum()
s=y[:,0];st=s[np.array(T)].sum(1);m=p*st;m/=m.sum()
b=np.einsum('iz,izn->n',y,h);g=b[35:].reshape(-1,4);ids=np.array([T.index(tuple(sorted(key))) for key in keys])
print('float residual, polar, anchored',residual(y[None],V),1-3*(m@b[:35])/(m@st),1-3*((m[ids]/3)@(g[:,0]-np.linalg.norm(g[:,1:],axis=1)))/((m[ids]/3)@st[ids]))
cert=dict(scale=scale,points=pts,w=[18,18,10,13,13,0,0],cost=[pack(a) for a in M],bases={str(i):pack(B[i]) for i in np.flatnonzero(p>1e-12)})
open('counterexample.json','w').write(json.dumps(cert))
print('float library on new obstruction',solve(r,steps=22)['v'])
