"""FLOAT continued projections using a .763 seed. Check with screen.sh."""
import polish,sys
v=sys.argv[1]
P=polish.load(float(v))
s='../qutrit-conditional-harmonics/h763.npz'
for i,(a,f,n) in enumerate(((.85,1.e-12,240),(.70,1.e-11,160),(.80,1.e-13,200))):
    try:polish.polish(P,s,'h'+v.split('.')[1]+'_i'+str(i),a,f,n)
    except Exception as e:print('projection error',type(e),str(e),flush=True)
