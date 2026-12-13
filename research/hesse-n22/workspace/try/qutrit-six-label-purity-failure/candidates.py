from probe import *
from round_effects import pack,SCALE
import json
def main():
    data={}
    for key,V in sample():
        g=score(V)[0]
        c,A=stats(V,g)
        costs=pack(A+2.e-8*I).tolist()
        y=np.rint(c[24:]*SCALE).astype(np.int64).reshape(-1,10).tolist()
        data[key]=[g.tolist(),costs,y]
    Path("witness.json").write_text(json.dumps([SCALE,data],separators=(',',':'))+"\n")
if __name__=="__main__":main()
