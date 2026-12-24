# r5_sl23big.g : sanity check of Theorem 3.1 (Q = SL(2,3) on a larger V): G = 3^{1+4}_+ : SL(2,3) with SL(2,3)
# acting diagonally on V = X + X (X the natural plane over F_3; anisotropic because -1 is not a square mod 3).
# Built as ((P1 x P1) restricted to H x H : diag(C)) / <(z, z^-1)>, P1 = 3^{1+2}:SL(2,3) = H : C. -> r5_sl23big.txt
Read("r5_lib.g");
P1:=First(HeisTop(3,24),G->IdGroup(G/FittingSubgroup(G))=[24,3]);;
H:=PCore(P1,3);; C:=ComplementClassesRepresentatives(P1,H)[1];;
D:=DirectProduct(P1,P1);; e1:=Embedding(D,1);; e2:=Embedding(D,2);;
Y:=Subgroup(D,Concatenation(List(GeneratorsOfGroup(H),h->Image(e1,h)),List(GeneratorsOfGroup(H),h->Image(e2,h)),
    List(GeneratorsOfGroup(C),c->Image(e1,c)*Image(e2,c))));;
z:=Centre(H).1;;
G:=Y/Subgroup(Y,[Image(e1,z)*Image(e2,z)^-1]);; G:=Image(IsomorphismPcGroup(G));;
out:=OutputTextFile("r5_sl23big.txt",false);; SetPrintFormattingStatus(out,false);;
ci:=CoreInfo(G);; Print(Size(G)," ",ci,"\n");
AppendTo(out,"# |G|=",Size(G)," core=",ci.core," |Z|=",ci.Z," |F/Z|=",ci.FZ," Q=",ci.Q,"\n");
if ci.core then WriteBlocks(G,"3^(1+4):SL(2,3)diag",out); fi;
CloseStream(out); QUIT;
