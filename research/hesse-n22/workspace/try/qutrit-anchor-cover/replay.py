"""Verify every rectangle and its coverage, using exact arithmetic."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from row import *
ROOT=Path(__file__).resolve().parent
def validate(obj,T):
    assert 1<T<6
    end=F(0);count=0
    for rec in obj:
        a,b,lo,hi=map(F,rec['box'])
        assert a==end and b>a and lo<=T and hi>=6-9*a
        file=Path(rec['file'])
        assert len(file.parts)==1 and file.suffix=='.gz'
        data=load(ROOT/file)
        assert F(data['v'])==F(3,4)
        count+=check_row(data,rec)
        end=b
    assert 6-9*end<=T
    print('PASS for all minimum weights when total >=',T,'rectangles',len(obj),'inequalities',count,flush=True)
if __name__=='__main__':
    validate(json.loads((ROOT/'cover325.json').read_text()),F(13,4))
