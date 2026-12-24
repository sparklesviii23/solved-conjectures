# r5_g2_more.g : further (G2) groups (Q' abelian, theta not extending), proof_r5.md Section 5. -> r5_g2_more.txt
# CentralProd(A,B): A x B / <(zA,zB)> for central involutions zA, zB.
Read("r5_lib.g");
CentralProd:=function(A,B)
  local D,e1,e2,zA,zB;
  D:=DirectProduct(A,B); e1:=Embedding(D,1); e2:=Embedding(D,2);
  zA:=First(Elements(Centre(A)),x->Order(x)=2 and ForAll(Irr(A),c->true));
  zB:=First(Elements(Centre(B)),x->Order(x)=2);
  return Image(IsomorphismPcGroup(D/Subgroup(D,[Image(e1,zA)*Image(e2,zB)]))) ;
end;;
out:=OutputTextFile("r5_g2_more.txt",false);; SetPrintFormattingStatus(out,false);;
A:=SmallGroup(1152,157464);;
Print("Z(A) ",StructureDescription(Centre(A)),"\n");
PrintBlockData("1152_157464 o C4",CentralProd(A,CyclicGroup(IsPcGroup,4)),out);
PrintBlockData("1152_157475 o C4",CentralProd(SmallGroup(1152,157475),CyclicGroup(IsPcGroup,4)),out);
CloseStream(out); QUIT;
