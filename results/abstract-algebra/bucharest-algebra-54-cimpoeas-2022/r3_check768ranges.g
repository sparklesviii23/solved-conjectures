# r3_check768ranges.g : checks the SmallGroups ordering statement for order 768 (SmallGroupsInformation(768))
# at the range boundaries and on 300 random ids of the middle range. Writes r3_check768ranges.log.
out:=OutputTextFile("r3_check768ranges.log",false);; SetPrintFormattingStatus(out,false);;
S3:=function(G) local P; P:=SylowSubgroup(G,3); return [IsNormal(G,P), Index(G,Centralizer(G,P))]; end;;
S2:=G->IsNormal(G,SylowSubgroup(G,2));;
for i in [56092,56093] do AppendTo(out,i," nilpotent ",IsNilpotentGroup(SmallGroup(768,i)),"\n"); od;
Reset(GlobalMersenneTwister,1);;
ids:=Concatenation([56093,1083472],List([1..300],k->Random([56093..1083472])));;
bad:=Filtered(ids,i->S3(SmallGroup(768,i))<>[true,2]);;
AppendTo(out,"middle range: ",Length(ids)," ids checked (normal Sylow 3 with centralizer of index 2), failures ",bad,"\n");
for i in [1083473,1085323,1085324,1090235] do G:=SmallGroup(768,i);
  AppendTo(out,i," normal Sylow 2 ",S2(G)," normal Sylow 3 ",S3(G)[1],"\n"); od;
CloseStream(out); QUIT;
