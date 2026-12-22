# (c) 2026 Vlad-Andrei Pomirleanu
"""An equal numerical value does not imply the same byte representation."""

import numpy as np
import pytest
from numerical_replay import equal


@pytest.mark.parametrize("kind",("signed_zero","subnormal","dtype","shape","name","finite"))
def test_binary_identity(kind):
    x=np.arange(12,dtype="f").reshape(3,4)
    a=dict(value=x,aux=np.array(-1.,dtype="f"))
    b={k:v.copy() for k,v in a.items()}
    assert equal(a,b)==52
    if kind=="signed_zero":
        b["value"][0,0]=-0.
        assert np.array_equal(b["value"],x)
    elif kind=="subnormal":
        b["value"].view(np.uint32)[0,0]=1
    elif kind=="dtype":
        b["value"]=x.view(np.uint32)
    elif kind=="shape":
        b["value"]=x.reshape(2,6)
    elif kind=="name":
        b["other"]=b.pop("aux")
    elif kind=="finite":
        b["aux"][...]=np.float32(-1.0001)
    with pytest.raises(ValueError):
        equal(a,b)

