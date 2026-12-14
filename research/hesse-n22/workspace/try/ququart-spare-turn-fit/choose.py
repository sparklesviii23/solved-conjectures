"""Round the candidate vector from a float log. Recheck PSD by exact Bernstein."""
import ast,sys
from star_reference import certify_box,F
def chosen(name, shrink=0):
    z=ast.literal_eval('['+open(name+'.log').readlines()[-1].split(' [')[-1])
    c=[F(round(x*10**10),10**10)*(1-F(shrink)) for x in z]
    return c[:-1]+[F(0)]*4+c[-1:]
if __name__=='__main__':
    p=chosen(*sys.argv[1:])
    print('parameters', list(map(str,p)),flush=True)
    for k in (0,1,2,3):print('order',k,certify_box(p,k,True,4),flush=True)
