LO:=1083473;; HI:=1090235;;
# r3_scan768.g : necessary-condition prefilter for core groups of order 768 (proof_r3.md, Lemma 6.1).
# Set LO, HI before reading. Writes ids passing the filter to r3_scan768_LO_HI.txt.
pre:=function(G) local F,Z;
  F:=FittingSubgroup(G); if Size(F)=Size(G) then return false; fi;
  if Size(DerivedSubgroup(F))>2 then return false; fi;
  Z:=Centre(G); if not IsCyclic(Z) then return false; fi;
  return Size(Centre(F))=Size(Z);
end;;
OUTF:=Concatenation("r3_scan768_",String(LO),"_",String(HI),".txt");;
out:=OutputTextFile(OUTF,false);; SetPrintFormattingStatus(out,false);;
t:=Runtime();;
for i in [LO..HI] do
  if pre(SmallGroup(768,i)) then AppendTo(out,i,"\n"); fi;
od;
AppendTo(out,"done ",LO," ",HI," ms ",Runtime()-t,"\n");
CloseStream(out);
QUIT;
