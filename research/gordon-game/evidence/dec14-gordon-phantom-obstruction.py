"""Integer replay of the failure of thin joint deletion.
No memoization or move pruning. All variables are signed as ordinary integers.
"""
K=4
H={s*i for i in (2,3,5,6,10) for s in (1,-1)}
D=H|{K}
Y=H|{-K}
calls=0
def moves(D,Y,s):
    for d in sorted(D):
        y=s-d
        if y in Y:
            yield d,(D-{d},Y-{y},y)
def wins(D,Y,s):
    global calls
    calls+=1
    return [d for d,pos in moves(D,Y,s) if not wins(*pos)]
whole=wins(D,Y,K)
replies={d:wins(*pos) for d,pos in moves(D,Y,K)}
omitted={b:wins(D-{b},Y-{b},K) for b in sorted(H)}
print('whole',whole)
print('replies',replies)
print('omitted',omitted)
print('calls',calls)
assert not whole and all(K in z for z in replies.values())
assert all(omitted.values()) and len(omitted)==10
for p in (29,):
    assert all((s-d-y)%p or s-d==y
               for s in (Y|{K}) for y in Y for d in D)
