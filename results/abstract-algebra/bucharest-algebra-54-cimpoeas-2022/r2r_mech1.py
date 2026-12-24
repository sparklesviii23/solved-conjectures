# r2r_mech1.py FILE : mechanism (1). For each core block, the factorisations of Ind_Z^G theta through abelian T >= Z(G).
# If two such factorisations consist of atoms and differ as multisets, they form a nontrivial relation.
import sys
exec(open('r2r_atoms.py').read().split("for g in parse")[0])
blocks=[];cur=None
for line in open(sys.argv[1]):
    t=line.split()
    if t[0]=='G': cur={'id':(t[1],t[2]),'degs':line.split(' ',3)[3].strip(),'mons':[],'T':[]}; blocks.append(cur)
    elif t[0]=='M': cur['mons'].append(tuple(eval(line[2:])))
    elif t[0]=='T':
        i=line.index('[');cur['T'].append((line[2:i].strip(),[tuple(v) for v in eval(line[i:])]))
yes=0
for b in blocks:
    at=set(atoms_of(b['mons']))
    good=[(n,tuple(sorted(L))) for n,L in b['T'] if all(v in at for v in L)]
    pair=None
    for i in range(len(good)):
        for j in range(i+1,len(good)):
            if good[i][1]!=good[j][1]: pair=(good[i],good[j]);break
        if pair: break
    if pair: yes+=1
    print(b['id'],b['degs'],'abelian T>=Z:',len(b['T']),'all-atom factorisations:',len(good),
          ('MECH1 '+pair[0][0]+' vs '+pair[1][0]+' : '+str(list(pair[0][1]))+' = '+str(list(pair[1][1]))) if pair else 'no mech1 pair')
print('blocks',len(blocks),'with mechanism (1) relation',yes)
