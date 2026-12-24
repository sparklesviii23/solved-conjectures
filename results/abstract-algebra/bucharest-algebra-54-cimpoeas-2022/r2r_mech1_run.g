IDS:=[[24,3],[48,28],[48,29],[48,33],[60,5],[72,3],[72,25],[96,67],[96,74],[96,192],[108,15],[120,5],[120,15],[120,34],[120,35],[144,36],[144,121],[144,122],[144,157],[160,199],[168,22],[168,42],[180,19],[192,187],[192,204],[192,963],[216,3],[216,25],[216,38],[216,88],[216,100],[240,89],[240,90],[240,91],[240,92],[240,93],[240,102],[240,103],[240,154],[240,189],[264,12],[288,77],[288,400],[288,638],[288,860],[288,903],[300,22],[312,25],[320,1581],[320,1582],[320,1586],[324,111],[336,114],[336,115],[336,116],[336,170],[336,208],[336,209],[360,14],[360,51],[360,89],[360,118],[360,119],[360,122],[375,2],[384,582],[384,620],[384,5614],[408,14],[420,13],[432,42],[432,57],[432,239],[432,240],[432,241],[432,273],[432,275],[432,329],[432,531],[456,22],[480,217],[480,218],[480,220],[480,221],[480,257],[480,660],[480,943],[480,946],[480,1020],[480,1046],[504,22],[504,126],[504,156],[504,157],[528,87],[528,88],[528,125],[540,31],[540,41],[552,12],[600,14],[600,54],[600,144],[600,147],[576,207],[576,1988],[576,3624],[576,5472],[576,8273],[576,8274],[576,8276],[576,8277],[576,8281],[576,8282],[576,8360]];; OUTF:="r2r_mech1.txt";;
# r2r_mech1.g : mechanism (1). For each core group in IDS and each faithful non-monomial block (central character theta),
# list for every abelian subgroup T >= Z(G) the multiset {Ind_T^G mu : mu in Lin(T), mu|Z = theta} (block coordinates).
# Each such multiset sums to Ind_Z^G theta.
Read("r2r_orbit.g");
out:=OutputTextFile(OUTF,false); SetPrintFormattingStatus(out,false);
for p in IDS do
  G:=SmallGroup(p[1],p[2]); irr:=Irr(G); r:=Length(irr); ZG:=Centre(G);
  mons:=MonVecs(G,irr);
  nonmon:=Filtered([1..r],j->not ForAny(mons,m->m[j]=1 and Sum(m)=1));
  fn:=Filtered(nonmon,j->Size(KernelOfCharacter(irr[j]))=1);
  keys:=List(irr,x->BlockKey(G,x));
  Ts:=Filtered(List(ConjugacyClassesSubgroups(G),Representative),T->IsAbelian(T) and IsSubset(T,ZG));
  for k in Set(keys{fn}) do
    I:=Filtered([1..r],j->keys[j]=k);
    AppendTo(out,"G ",p[1]," ",p[2]," ",List(irr{I},x->x[1]),"\n");
    for m in mons do if ForAll([1..r],j->m[j]=0 or j in I) then AppendTo(out,"M ",m{I},"\n"); fi; od;
    for T in Ts do
      L:=[];
      for mu in LinearCharacters(T) do
        v:=List(irr,x->ScalarProduct(InducedClassFunction(mu,G),x));
        if ForAll([1..r],j->v[j]=0 or j in I) then Add(L,v{I}); fi;
      od;
      AppendTo(out,"T ",StructureDescription(T)," ",L,"\n");
    od;
  od;
od;
CloseStream(out);
QUIT;
