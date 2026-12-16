import random, sys
exec(open("hel.py").read().split("if __name__")[0])
random.seed(int(sys.argv[1])); best={}
for t in range(int(sys.argv[2])):
    N=random.randint(5,40); mode=random.random()
    if mode<0.4: u=[random.randint(0,10**random.randint(1,8)) for _ in range(N)]
    elif mode<0.8:
        e=random.randint(1,8); m=random.randint(3,40); u=[i**e for i in range(m,0,-1)]+[random.randint(0,1) for _ in range(random.randint(1,15))]
    else:
        u=sorted([random.randint(0,10**6) for _ in range(N)],reverse=True)+[random.randint(0,2) for _ in range(random.randint(1,10))]
    r=layers(u,20000)
    if r and r not in best: best[r]=u
import json; json.dump({str(k):v for k,v in best.items()},open("best_%s.json"%sys.argv[1],"w")); ps=sorted(best); print(len(ps),"pairs; max P",max(p for p,c in ps),"max C",max(c for p,c in ps)); print("C values",sorted(set(c for p,c in ps))); print("P values",sorted(set(p for p,c in ps)))
