"""Warm-start the exact-checkable switched-planted proposal family."""
import argparse
from fractions import Fraction as F
import json
import os
from pathlib import Path
import sys

from .check_switched import accept

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parents[1] / "qutrit-075" / "independent" / "fit_pinch.py"


def fit(left, right, warm):
    source = ARCHIVE.read_text()

    def adapt(old, new):
        nonlocal source
        assert source.count(old) == 1, old
        source = source.replace(old,new)

    adapt("P=np.linspace(0,1/3,npb+1);S=np.geomspace(ml,mh*R,nsb+1);maxs=len(S)",
          "P=np.linspace(0,1,npb+1)**1.3/3;S=ml*(mh*R/ml)**(np.linspace(0,1,nsb+1)**1.3);maxs=len(S)")
    adapt("xx=np.linspace(0,1,num_x)[:,None]*xMax",
          "xx=(1-np.linspace(1,0,num_x)[:,None]**2)*xMax")
    adapt(" if spec:=os.environ.get('WARM'):\n  data=json.loads(Path(spec).read_text())\n"
          "  assert data['nodes']==[list(x) for x in nodes]\n"
          "  zz=np.r_[data['coefs'][:-3],data['polar'],data['retention'],data['coefs'][-3:]]",
          """ template = {tuple(node): [*warm['coefs'][5*i:5*i+5],0,0]
                  for i,node in enumerate(warm['nodes'])}
 def plane(node):
  if node not in template:
   node=min(template,key=lambda key: sum((a-b)**2 for a,b in zip(key,node)))
  return template[node]
 zz=np.r_[[c for node in nodes for c in plane(node)],warm['polar'],0,warm['coefs'][-3:]]""")
    adapt("if mx<=.000015 and it:break", "if mx<=.000002 and it:break")
    adapt("for it in range(80):", "for it in range(45):")
    adapt("limit=-3", "limit=.00001")
    env = {"__file__":str(ARCHIVE),"__name__":"archived_switched","warm":warm}
    exec(compile(source,str(ARCHIVE),"exec"),env)
    env["here"] = HERE / "proposals"
    env["here"].mkdir(exist_ok=True)
    options = {"SWITCH":"1","NUM_X":"80","PAD":"0.00002","SLAB_ENDS":"1"}
    os.environ.update(options)
    v,left_float,right_float = float(F(143,200)),float(left),float(right)
    env["fit"](v,left_float,right_float,16,14)
    proposal = env["here"] / f"switch_{v}_{left_float}_{right_float}_16_14.json"
    if proposal.is_file():
        for pad in (F(0),F(5,10**6),F(15,10**6)):
            if accept(proposal,pad):
                break


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left", type=F)
    parser.add_argument("right", type=F)
    parser.add_argument("warm", type=Path)
    args = parser.parse_args()
    fit(args.left,args.right,json.loads(args.warm.read_text()))


if __name__ == "__main__":
    main()
