# sample.py : pick sample members of each family (deterministic) for the Singular cross-check
import random
random.seed(44)
_d={"__name__":"x"}; exec(open('fam3.py').read().split("fams = {")[0].replace("log, N = sys.argv[1], int(sys.argv[2])","log, N = 'e80.log', 80"), _d)
T,U,V=_d['T'](),_d['U'](),_d['V']()
_e={"__name__":"x"}; exec(open('fam2.py').read().split("for name, fam, key")[0].replace("log, N = sys.argv[1], int(sys.argv[2])","log, N = 'e80.log', 80"), _e)
F1,F2=_e['F1'](80),_e['F2'](80)
groups={'F1':set(F1),'F2':set(F2),'T':set(T),'U-only':set(U)-set(T),'V-only':set(V)-set(T)-set(U)}
for k,S in groups.items():
    for g in random.sample(sorted(S),6): print(k,*g)
