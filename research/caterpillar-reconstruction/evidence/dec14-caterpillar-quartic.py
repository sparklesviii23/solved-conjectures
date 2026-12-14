"""Finite automaton check, unrestricted polynomials; no dependencies."""

def possible(height):
    # state (previous three low-to-high digits, carry, has a nonzero occurred)
    M=(height-1)//4
    todo=[(0,0,0,0,False)]
    seen=set(todo)
    for a,b,c,r,active in todo:
        for x in range(-M,M+1):
            if (x+r)%2:continue
            if abs(6*a+23*b+16*c+3*x)>height:continue
            if x and max(abs(6*b+23*c+16*x),abs(6*c+23*x),abs(6*x))<=height:
                return True,len(seen)
            s=(b,c,x,-(x+r)//2,active or bool(x))
            if s not in seen:
                seen.add(s)
                todo.append(s)
    return False,len(seen)

if __name__=="__main__":
    print("height 24",possible(24))
    print("height 25",possible(25))
    assert not possible(24)[0] and possible(25)[0]
    # Sharp for this sub-check: K*(2−3x+2x²−x⁴)
    T=[2,-3,2,0,-1]
    assert sum(x*(-2)**i for i,x in enumerate(T))%32==0
    P=[0]*8
    for i,x in enumerate(T):
        for j,y in enumerate((3,16,23,6)):P[i+j]+=x*y
    assert max(map(abs,P))==25
    print("height 25 witness",P)
