"""Instrument the original deterministic G2 run to retain the physical sources of its rows."""
from pathlib import Path
import re
import sys
import numpy as np

OUT = Path(__file__).resolve().parent
SCRATCH = Path.home()/'.gemini/antigravity/brain/58b2795f-e44a-4123-8409-43c381cac4cc/scratch'
sys.path.insert(0,str(SCRATCH))
from inspect_D3_dual import solve_with_dual

def save_support(matrix, bounds, sources):
    assert len(sources) == len(matrix)
    _, value, indices, weights = solve_with_dual(matrix, bounds)
    assert abs(value - 0.0909554333) < 1e-6
    arrays = {'weights': weights, 'indices': indices, 'tau': value}
    for rank, ix in enumerate(np.argsort(-weights)):
        c,r,y = sources[indices[ix]]
        for name, a in zip(('c','R','Y'),(c,r,y)):
            arrays[f'{rank+1}_{name}'] = a
    np.savez_compressed(OUT/'support.npz', **arrays)

original = SCRATCH/'torture_D3_D2.py'
src = original.read_text().replace('parts_c6 = []; parts_g2 = []','parts_c6 = []; parts_g2 = []; sources=[]')
src = re.sub(r'(?m)^( +)(parts_g2.append.+)$',r'\1\2\n\1sources.extend([(c,R,Y)]*len(sm))',src)
src = src.replace('if vg > 1e-6: add_g.append(rg_row)','if vg > 1e-6: add_g.append(rg_row); sources.append((c,R,Y))')
src = src[:src.index('                print("Exceeded')] + '                save_support(Dg, bds, sources)\n                raise SystemExit\n'
exec(compile(src,str(original),'exec'))
