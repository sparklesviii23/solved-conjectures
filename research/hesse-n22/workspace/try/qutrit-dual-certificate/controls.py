"""Negative controls for the exact checker."""
import auditcone as q
import numpy as np
from contextlib import redirect_stdout
import io
def rejects(label,f):
    try:
        with redirect_stdout(io.StringIO()):f()
    except AssertionError:print("rejected",label)
    else:raise ArithmeticError(label)
if __name__=="__main__":
    assert __debug__
    for tag in "pf":
        t=q.get
        L,y=t(tag)
        q.get=lambda _: (L+1,y)
        rejects(tag+" wrong denominator",lambda:q.test(tag))
        q.get=t
    for A,N in [([[1,0],[0,-1]],[]),([[1,1],[1,1]],[[1,1]]),
             ([[1,1],[1,1]],[[1,-1],[-1,1]]),([[1,1],[1,1]],[])]:
        rejects(str([A,N]),lambda:q.psd(np.array(A,dtype=object),N))
    assert q.psd(np.array([[1,1],[1,1]],dtype=object),[[1,-1]])==1
    print("PASS")
