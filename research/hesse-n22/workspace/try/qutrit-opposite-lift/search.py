"""Save late search iterates to permit exact screening before solver termination."""
import os,sys
sys.path.insert(0,'../qutrit-conditional-harmonics')
import spherical,solver,inspect
s=inspect.getsource(solver.solve)
key='        if err<best:'
assert s.count(key)==1
s=s.replace(key,'''        if it>=38 and f<0 and (it%3==0 or it==44):
            np.savez(os.environ['SAVE']+'_'+str(it),z=Z@z,x=np.concatenate([b.x[:-1]*b.sc for b in blocks]))
'''+key)
exec(s,vars(solver))
spherical.setup().fit(4,0,float(sys.argv[1]),.4,12,10,6)
