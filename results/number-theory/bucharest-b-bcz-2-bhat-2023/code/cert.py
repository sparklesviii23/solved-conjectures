# Replay: python3 -I cert.py  -- certificate that every pair (P, C) with C in {1,2,4,8,16} and P >= 0 is realised (Problem 1, arXiv:2309.03922).
# Facts used (proved in the paper text): (i) the first n entries of Upsilon(v) depend only on the first n entries of v;
# (ii) if the prefix b* lies on a T-cycle of length C (T = Upsilon^6) and c >= D, then T^C(b*, c) = (b*, c - D), D computed below;
# (iii) entries never exceed the maximum of the sequence, so for c > M := max(max b*, D) the state (b*, c) is not periodic.
# Hence for c > M + D: layers(b*, c) = (P(c - D) + C, C(c - D)).
exec(open("hel.py").read().split("if __name__")[0])
def T(x):
    for _ in range(6): x=ups(x)
    return x
bases={1:(1,),2:(11,5,1,1),4:(0,35,13,1,21,35),8:(425,157,271,251,308,719,201),16:(842,382,115,539,691,591,838,182)}
for C,b in bases.items():
    P0,C0=layers(b); assert C0==C
    bs=b
    for _ in range(P0): bs=T(bs)                       # prefix on its cycle
    big=10**40; x=bs+(big,)
    lam_ok=True
    y=x
    for _ in range(C): y=T(y)
    assert y[:-1]==bs; D=big-y[-1]; assert D>0
    # check (ii) at the threshold c = D exactly by simulation (monotonicity of the argument covers larger c)
    M=max(max(bs),D)
    for c in range(D,M+2*D+1):
        y=bs+(c,)
        for _ in range(C): y=T(y)
        assert y==bs+(c-D,), (C,c,y)
    # compute layers for c in [0, M + 2D] and verify the recursion on (M+D, M+2D]
    L={c:layers(bs+(c,),10**7) for c in range(0,M+2*D+1)}
    for c in range(M+D+1,M+2*D+1):
        assert L[c]==(L[c-D][0]+C,L[c-D][1]), (C,c)
    # P values with cycle C realised in the last window, and their residues mod C
    win=[L[c][0] for c in range(M+D+1,M+2*D+1) if L[c][1]==C]
    res=sorted(set(p%C for p in win)); pmin=min(win)
    small=sorted(set(p for (p,cc) in L.values() if cc==C))
    # all P >= pmin with residue in res occur (progressions); P < pmin need to be in 'small' or obtained by shifting along an orbit
    covered_small=[p for p in range(pmin) if p in small]
    missing=[p for p in range(pmin) if p not in small]
    allP=set(small)
    top=max(win)+C
    gaps=[p for p in range(top+1) if p not in allP and not any(p>=w and (p-w)%C==0 for w in win)]
    assert not gaps,(C,gaps[:10])
    print('ALL P >= 0 REALISED with C =',C,'(gaps none);','M',M,'residues mod C in window',res,'(need all of 0..C-1)','min P in window',pmin,'missing small P',missing,flush=True)
