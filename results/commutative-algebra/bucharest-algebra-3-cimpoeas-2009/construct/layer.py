# layer.py: tight case n = d + q(d+1), k = d + q. Layer 1 (bracket rule): every d-set F gets [F, F u Y_F],
# Y_F = the q points left unmatched when each point of F opens q brackets and every other point closes one
# (cyclic bracket matching on Z_n). Functions shared by the remainder experiments.
def Y(n,F,q):
    # linear bracket scan from every start s; the first start that leaves no pending opener gives the cyclic answer
    Fs=set(F)
    for s in range(n):
        pend=0; um=[]; ok=True
        for j in range(n):
            i=(s+j)%n
            if i in Fs: pend+=q
            elif pend>0: pend-=1
            else: um.append(i)
        if pend==0:
            return frozenset(um)
    raise Exception("no start")
