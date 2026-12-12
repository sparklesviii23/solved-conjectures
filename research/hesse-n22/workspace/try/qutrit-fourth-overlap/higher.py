"""Increase the overlap degree of the signed centering identities."""
import os,sys
import spherical,quartic
def setup():
    engine=spherical.setup()
    old=quartic.gram
    def high(d,*args):
        yield from old(int(os.getenv("DEG",3)),*args)
    quartic.gram=high
    return engine
if __name__=="__main__":
    setup().fit(4,0,float(sys.argv[1]),.4,12,10,6)
