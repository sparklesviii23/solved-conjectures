# ALGEBRA-15: check the exact factorizations S3 = C3*C2, S4 = S3*C4 and that H1*H2 = C2*C4 is not a subgroup of S4.
from itertools import permutations
def comp(a,b): return tuple(a[b[i]] for i in range(4))  # a∘b
def gen(gens):
    e=tuple(range(4)); S={e}; fr=[e]
    while fr:
        nf=[]
        for x in fr:
            for g in gens:
                y=comp(x,g)
                if y not in S: S.add(y); nf.append(y)
        fr=nf
    return S
def cyc(*c):  # cycle on {0..3}
    p=list(range(4))
    for i in range(len(c)): p[c[i]]=c[(i+1)%len(c)]
    return tuple(p)
A=gen([cyc(0,1,2)]); H1=gen([cyc(0,1)]); H2=gen([cyc(0,1,2,3)])
S3={comp(a,h) for a in A for h in H1}
print("|A|,|H1|,|H2| =",len(A),len(H1),len(H2))
print("A*H1 has 6 elements and is a subgroup:",len(S3)==6 and all(comp(x,y) in S3 for x in S3 for y in S3))
E={comp(x,h) for x in S3 for h in H2}
print("S3*H2 = S4 exactly (24 distinct products):",len(E)==24 and len(S3)*len(H2)==24)
P={comp(g,h) for g in H1 for h in H2}
print("|H1*H2| =",len(P),"; closed under product:",all(comp(x,y) in P for x in P for y in P))
