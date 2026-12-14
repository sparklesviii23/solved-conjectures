"""FLOAT continuation on the same polynomial space. The input is a prior numerical seed."""
import polish,sys
v=sys.argv[1]
P=polish.load(float(v))
s=sys.argv[2]
for j,(a,f,n) in enumerate(((.70,1.e-11,170),(.80,1.e-11,120),(.74,1.e-11,170))):
    try:polish.polish(P,s,'h'+v.split('.')[1]+'_c'+str(j),a,f,n)
    except Exception as e:print('projection error',type(e),str(e),flush=True)
