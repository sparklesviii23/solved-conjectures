# Replay: python3 -I cert2.py -- for each C = 2^k (k <= 11) find u* on a T-cycle of length C, a drift D > 0 and c > M + D with
# layers(u*, c) = (P_c, C). By the drift lemma, (u*, c + kD) has (P_c + kC, C) for all k >= 0, and T^j of these give every P >= 0.
import json, random
exec(open("hel.py").read().split("if __name__")[0])
def T(x):
    for _ in range(6): x=ups(x)
    return x
b={eval(k):v for k,v in json.load(open('best_1.json')).items()}
random.seed(0); out={}
for C in [2**k for k in range(0,12)]:
    cands=sorted((v for k,v in b.items() if k[1]==C),key=lambda v:(len(v),max(v)))
    done=False
    for u in cands[:5]:
        P0,C0=layers(tuple(u),10**6); us=tuple(u)
        for _ in range(P0): us=T(us)
        big=10**60; y=us+(big,)
        for _ in range(C): y=T(y)
        if y[:-1]!=us: continue
        D=big-y[-1]
        if D<=0: continue
        M=max(max(us),D)
        for t in range(60):
            c=random.randint(M+D+1,M+2*D)
            r=layers(us+(c,),10**6)
            if r and r[1]==C:
                out[C]={'base':list(us),'D':D,'c':c,'P':r[0]}; done=True; break
        if done: break
    print('C',C,'certificate' if done else 'NOT FOUND', out.get(C,{}).get('P'),'D',out.get(C,{}).get('D'),flush=True)
json.dump({str(k):v for k,v in out.items()},open('cert2.json','w'))
