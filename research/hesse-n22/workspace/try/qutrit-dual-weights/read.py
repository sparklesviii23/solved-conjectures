from quartic import *
from dual import *
def read(path):
    d=np.load(path)
    y={(tuple(i[:3]),*i[3:]):w for i,w in zip(d['ids'],d['d'])}
    E[:]=list(sorted(set(i[0] for i in y)))
    def evalp(terms):
        col=writefields(fields(terms))
        if not col.keys()<=y.keys():return np.nan
        return float(sum(g*y[k] for k,g in col.items()))/6
    def avg(e,H=I,t=0):
        return evalp([(e,t,H)])
    return avg,evalp
def show(path):
    avg,evalp=read(path)
    print(path)
    for t in (0,3):
        print('s' if not t else 'M')
        for e in sorted(set(r for e in E for r in itertools.permutations(e) if r[1]>=r[2])):
            print(''.join(map(str,e)),' '.join('%.7g'%avg(e,h,t) for h in [I,I*xx,I*(xx*xx),Y if not t else I*(xx*xx*xx)]))
if __name__=='__main__':
    for p in sys.argv[1:]:show(p)
