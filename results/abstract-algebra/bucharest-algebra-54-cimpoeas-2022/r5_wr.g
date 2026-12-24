# r5_wr.g : (G1) examples with top S3 wr C2 on 2^{1+4}_+ (proof_r5.md, Section 4). -> r5_wr.txt
# X wr C2 / <(z,z)> for X = GL(2,3), 2.S4^- (z the central involution), and the versions with Z = C4.
Read("r5_lib.g");
out:=OutputTextFile("r5_wr.txt",false);; SetPrintFormattingStatus(out,false);;
Mk:=function(X)
  local W,emb1,emb2,z,N,G;
  W:=WreathProduct(X,SymmetricGroup(2));
  emb1:=Embedding(W,1); emb2:=Embedding(W,2); z:=Centre(X).1;   # Centre(X) = C2
  N:=Subgroup(W,[Image(emb1,z)*Image(emb2,z)]);
  G:=W/N; return Image(IsomorphismPcGroup(G));
end;;
for pr in [["GL23wrC2",SmallGroup(48,29)],["2Owr C2",SmallGroup(48,28)]] do
  G:=Mk(pr[2]);
  Print(pr[1]," ",Size(G)," ",CoreInfo(G),"\n");
  PrintBlockData(pr[1],G,out);
od;
CloseStream(out); QUIT;
