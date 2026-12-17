"""© 2026 Vlad-Andrei Pomirleanu. Shared channel bases for the reference H² contraction."""
from planar_trimul import H2Operator
from src.audit_math import basis


class SharedOperator(H2Operator):
    def row_basis(self,x,sk):
        g=(x.permute(0,1,3,2,4)@x.permute(0,1,3,4,2)).sum((0,2))
        return basis(g)[0][None,:,:,:self.r].expand(len(x),-1,-1,-1)

    def col_basis(self,a,b):
        def gram(t):
            t=t.permute(0,1,3,2,4)
            return (t.mT@t).sum((0,1))
        return basis(gram(a)+gram(b))[0][None,:,:,:self.r].expand(len(a),-1,-1,-1)
