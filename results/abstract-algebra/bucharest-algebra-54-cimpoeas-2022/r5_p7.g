# r5_p7.g : G = 7^{1+2}_+ : 2.S4^- (order 16464), proof_r5.md Theorem 3.3 (case p = 7). -> r5_p7.txt
Read("r5_lib.g");
out:=OutputTextFile("r5_p7.txt",false);; SetPrintFormattingStatus(out,false);;
for G in HeisTop(7,48) do
  Q:=G/FittingSubgroup(G);
  Print(Size(G)," ",StructureDescription(Q)," ",IdGroup(Q),"\n");
  if IdGroup(Q)=[48,28] then
    ci:=CoreInfo(G); Print(ci,"\n");
    AppendTo(out,"# ",ci,"\n");
    WriteBlocks(G,"7^(1+2):2.S4-",out);
  fi;
od;
CloseStream(out); QUIT;
