SIZES:=[16];; OUTF:="r6_hx81_16.txt";;
# r6_heisext.g : non-split-centre core groups 3^{1+4}_+ : Qhat, where Qbar <= Sp(4,3) (no invariant isotropic
# subspace, |Qbar| in SIZES) and Qhat = R/K runs over the central extensions of Qbar by a cyclic 2-group A/K
# (R -> Qbar a Schur cover, A/K cyclic of even order); Qhat acts on 3^{1+4} through Qbar. G is the fibre
# product of (3^{1+4}:Qbar) and Qhat over Qbar. Z(G) = C_3 x A/K, and theta extends to G iff the class of
# A/K is trivial on the relevant Sylow subgroups; these give the non-extension blocks (G2', non-extension G1').
Read("r6_lib.g");
S:=Sp(6,3);; v:=[1,0,0,0,0,0]*One(GF(3));;
K0:=Stabilizer(S,v,OnRight);; RE:=PCore(K0,3);;
hom:=NaturalHomomorphismByNormalSubgroup(K0,RE);; img:=ImagesSource(hom);;
out:=OutputTextFile(OUTF,false);; SetPrintFormattingStatus(out,false);;
cls:=Filtered(List(ConjugacyClassesSubgroups(img),Representative),
       Q->Size(Q) in SIZES and IsSolvableGroup(Q) and not IsAbelian(Q));;
for Q in cls do
  G1:=PreImagesSet(hom,Q);
  if not CoreInfo(Image(IsomorphismPcGroup(G1))).core then continue; fi;
  h1:=RestrictedMapping(hom,G1);
  P:=Image(IsomorphismPcGroup(Q)); isoP:=IsomorphismPcGroup(Q);
  epi:=EpimorphismSchurCover(P); pr:=IsomorphismPcGroup(Source(epi)); Rc:=Image(pr); A:=Image(pr,Kernel(epi));
  Ks:=Filtered(List(ConjugacyClassesSubgroups(A),Representative),
        K->K<>A and IsCyclic(A/K) and IsPrimePowerInt(Size(A)/Size(K)) and IsEvenInt(Size(A)/Size(K)));
  AppendTo(out,"# Qbar=",StructureDescription(Q)," M(Q)=",AbelianInvariants(A)," 2-quotients=",Length(Ks),"\n");
  for K in Ks do
    nh:=NaturalHomomorphismByNormalSubgroup(Rc,K); Qh:=ImagesSource(nh);
    # map Qh -> Q: Qh -> Rc/A = P -> Q
    piQ:=GroupHomomorphismByImages(Qh,Q,List(GeneratorsOfGroup(Qh),
          g->PreImagesRepresentative(isoP,Image(epi,PreImagesRepresentative(pr,PreImagesRepresentative(nh,g))))));
    G:=SubdirectProduct(G1,Qh,h1,piQ);
    G:=Image(IsomorphismPcGroup(G)); ci:=CoreInfo(G);
    AppendTo(out,"#   |A/K|=",Size(A)/Size(K)," |G|=",Size(G)," core=",ci.core," |Z|=",ci.Z," |F/Z|=",ci.FZ,"\n");
    if ci.core and ci.FZ=81 then
      t0:=Runtime();
      BlockData6(G,Concatenation("HX_",StructureDescription(Q),"_",String(Size(A)/Size(K))),out);
      AppendTo(out,"# time ",Int((Runtime()-t0)/1000)," s\n");
    fi;
  od;
od;
CloseStream(out); QUIT;
