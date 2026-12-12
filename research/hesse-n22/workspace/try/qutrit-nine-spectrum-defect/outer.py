"""Spectral cap and second-design defect in a single certificate."""
import band as b, fitcap as f
import os,sys
def setup():
    assert b.spherical.N==9
    f.sdp.scatter=f.sc
    return b.setup()
if __name__=="__main__":
    setup().fit(4,0,float(os.getenv("VIS",".79313")),.4,*map(int,sys.argv[1:4] or (10,8,6)))
