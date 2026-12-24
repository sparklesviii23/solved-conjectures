# Sanity check of the row identities of answer_r2.md (Section 1) on real modular data:
# the S-matrix of the Drinfeld double D(A5), N = 3600, computed exactly from characters.
# s_{(a,chi),(b,psi)} = |G|/(|C(a)||C(b)|) * sum over g in G with a and g b g^-1 commuting of
#                       conj(chi(g b g^-1)) * conj(psi(g^-1 a g)).
G := AlternatingGroup(5);; N := Size(G)^2;;
reps := List(ConjugacyClasses(G), Representative);;
objs := [];;
for a in reps do C := Centralizer(G, a); for chi in Irr(C) do Add(objs, [a, C, chi]); od; od;
m := Length(objs);;
s := NullMat(m, m);;
for i in [1..m] do for j in [1..m] do
  a := objs[i][1];; b := objs[j][1];; Ca := objs[i][2];; Cb := objs[j][2];;
  x := 0;;
  for g in G do
    bg := g * b * g^-1;;
    if a * bg = bg * a then
      x := x + GaloisCyc(bg ^ objs[i][3], -1) * GaloisCyc((g^-1 * a * g) ^ objs[j][3], -1);
    fi;
  od;
  s[i][j] := Size(G) / (Size(Ca) * Size(Cb)) * x;
od; od;
d := List([1..m], j -> s[1][j]);;
Print("dims ", d, "\n");
Print("s symmetric: ", s = TransposedMat(s), ";  s*conj(s) = N*I: ",
      s * ComplexConjugate(s) = N * IdentityMat(m), "\n");
# class-sum rows c^B_W = sum_{X in B} s_{WX}/d_W
ok := true;;
for D in Set(d) do
  B := Filtered([1..m], j -> d[j] = D);; n := Length(B);;
  c := List([1..m], w -> Sum(B, x -> s[w][x]) / d[w]);;
  S := List([1..4], k -> Sum([1..m], w -> d[w]^2 * c[w]^k));;
  if D = 1 then t1 := N; else t1 := 0; fi;
  good := ForAll(c, IsInt) and S[1] = t1 and S[2] = n * N
          and IsInt(S[3] / N) and S[3] >= 0 and IsInt(S[4] / N)
          and ForAll([1..m], w -> IsInt(c[w] / (D / Gcd(D, d[w]))))
          and ForAll([2..m], w -> AbsInt(c[w]) <= n * D);
  Print("class dim ", D, " size ", n, ": integer class row with S1,S2,S3/N,S4/N = ",
        [S[1], S[2], S[3] / N, S[4] / N], "  all conditions: ", good, "\n");
  ok := ok and good;
od;
# Galois-fixed objects: rows with all s_{XW} rational
fixed := Filtered([1..m], x -> ForAll([1..m], w -> IsRat(s[x][w])));;
Print("Galois-fixed objects (dims): ", List(fixed, x -> d[x]), "\n");
for x in fixed do
  c := List([1..m], w -> s[w][x] / d[w]);;
  S := List([1..4], k -> Sum([1..m], w -> d[w]^2 * c[w]^k));;
  # N_{XX}^X by Verlinde directly
  Nxxx := Sum([1..m], w -> s[x][w]^3 / d[w]) / N;;
  good := ForAll(c, IsInt) and S[2] = N and S[3] / N = Nxxx and IsInt(S[4] / N);
  ok := ok and good;
od;
Print("rational rows of Galois-fixed objects consistent with Verlinde: ", ok, "\n");
QUIT;
