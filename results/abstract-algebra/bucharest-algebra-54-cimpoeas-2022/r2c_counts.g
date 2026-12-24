L:=[];; tot:=0;;
for n in [301..1000] do
  if not IsPrimePowerInt(n) then
    k:=NrSmallGroups(n); tot:=tot+k;
    if k>2000 then Add(L,[n,k]); fi;
  fi;
od;
Print(tot,"\n",L,"\n");
QUIT;
