"""A rational bad triple rules out all credits >= 3/10 in this family."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import gain as g
from gain import F
z=F(119,250)
assert z>4*(g.TL/9)*(1-g.TL/9)
assert g.CREDIT==F(1,4)
for w in (g.WL,g.WH):
    value=(w+g.extra/5).at(0,0,z,1-z)
    assert value>F(21,100000)
print("Bad triple (0,0,119/250,131/250), both endpoint values > 21/100000 at credit 3/10")
print("PASS")
