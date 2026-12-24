# r5_g2_1152.g : the six (G2) groups of order 1152 (proof_r4 Thm 3.3) under the round-5 criteria. -> r5_g2_1152.txt
Read("r5_lib.g");
out:=OutputTextFile("r5_g2_1152.txt",false);; SetPrintFormattingStatus(out,false);;
for i in [157464,157465,157466,157475,157476,157477] do
  PrintBlockData(Concatenation("1152_",String(i)),SmallGroup(1152,i),out);
od;
CloseStream(out); QUIT;
