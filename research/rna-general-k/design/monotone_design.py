"""Construct the word of proof.md for a finite admissible dot-bracket input."""

def design(db):
    tree=[[]]
    marks=[False]
    opener=[-1]
    end=[-1]
    stack=[0]
    for i,c in enumerate(db):
        if c=='(':
            u=len(tree)
            tree[stack[-1]].append(u)
            tree.append([])
            marks.append(False)
            opener.append(i)
            end.append(-1)
            stack.append(u)
        elif c==')' and len(stack)>1:
            end[stack.pop()]=i
        elif c=='.':
            marks[stack[-1]]=True
        else:
            raise ValueError('invalid dot-bracket input')
    if len(stack)!=1:raise ValueError('unbalanced target')
    direct=['G']*len(tree)
    word=['A']*len(db)
    inv=dict(G='C',C='G',A='U',U='A')
    for u,kids in enumerate(tree):
        degree=len(kids)+int(u!=0)
        if degree>4 or (marks[u] and degree>2):
            raise ValueError('forbidden motif')
        starts_helix=u==0 or marks[u] or len(kids)!=1
        for i,v in enumerate(kids):
            if starts_helix and (marks[v] or len(tree[v])!=1):
                raise ValueError('maximal length-one helix')
            c='GCAU'[i] if u==0 else (direct[u]+'AU')[i]
            direct[v]=('C' if c=='C' else 'G') if u==0 else direct[u]
            word[opener[v]]=c
            word[end[v]]=inv[c]
    return ''.join(word)


if __name__=='__main__':
    import sys
    print(design(sys.argv[1]))
