"""Enlarge the phase sectors on four-contact effects."""
import fit, four, split, kernels, minors
import os,sys
def phase_blocks(d,inc):
    assert not inc
    for mode in 'TBSR':
        for k in (['sca'] if mode=='R' else ['col','nor','sca']):
            h=3 if mode=='T' and k=='col' else 2 if mode=='T' and k=='nor' else 1
            for gen in four.generator(k,d,h):
                yield mode,k,gen
four.blocks4=phase_blocks
os.environ.update(UNIT='2',MINORS='1',KER='SBR',KINDS='TBS')
kernels.setup()
if __name__=='__main__':fit.fit(4,0,float(sys.argv[1]),.4,12,10,6)
