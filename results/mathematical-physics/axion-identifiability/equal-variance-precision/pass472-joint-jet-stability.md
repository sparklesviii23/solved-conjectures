# Five-jet gain inversion is Lipschitz under joint calibration noise on guarded classes

Continue the ideal unanchored [five-jet model](pass471-five-jet-identifiability.md). Define J_j to be the nonconstant science Taylor coefficients with alternating signs removed and multiplied by (2j)!/2. For two admissible worlds let ε be the largest absolute difference of their ten reported data (five J_j and five common-affine monitor levels). Assume both gains belong to [g_-,g_+] with g_->0, both monitor gains are at least a_->0, and both moment contrasts satisfy m1−m2≥η>0. Then |1/G−1/G'|≤C ε with C depending only on those guards. There is no lower guard on distance from a quadratic double root or on R−5/4.

Let m,n be the two moment tuples, λ=G/G', x=m1, y=m2/x, v=λx and u=x−v. Construct surrogate ntilde with first two science coefficients matched exactly:
  ntilde1=v,
  ntilde2=λ(m2+3m1²)−3v²,
then match the affine moment shape, ntilde_j = ntilde1+ (ntilde2−ntilde1)(m_j−m1)/(m2−m1) for j≥3.
These are algebraic surrogate entries, not necessarily a realizable moment vector. From the first two science differences, |n1−ntilde1|≤ε/g_-, and |n2−ntilde2|≤(1+3|n1+v|)ε/g_-. For the monitor, write M_j'−M_1'=(M_j−M_1)+O(2ε); divide by a'≥a_- and subtract the analogous scaled equation at j=2. This gives
 |n_j−n1−(n2−n1)(m_j−m1)/(m2−m1)|≤(2ε/a_-)(1+1/η).
Hence ntilde−n=O(ε) uniformly. Both ntilde and n stay in a compact box depending only on the ratio guard and η; the science polynomials are Lipschitz there. If E_j=J_j(G,m)−J_j(G',ntilde), then |E_j|≤C1 ε for j=3,4,5.

The displayed surrogate is exactly the affine tuple used in the five-jet proof, but here v need not solve the first-three-jet equation. Put R=(1−z)/(1−y), v0=(5y−R)/15, A4=(1−w)/(1−y) and A5=(1−k)/(1−y). For u≠0 the normalized residuals are
  E3/(Gxu)=45(v0−v),
  Q4(v)=E4/(Gxu)=28z+35y²−3A4−v[84R+210y+315(x−v)],
  Q5(v)=E5/(Gxu)=45w+210yz−3A5−v[135A4+630(yR+z)+1890(x−v)R].
Here z,w,k are size-biased moments as in the companion proof. At v0 the same algebra gives Q4(v0)=N−315xv0, and Q5(v0)−6R Q4(v0)=F. For μ≥1/4, N≤0; for μ<1/4, N≤(5/12)|F|. Thus 315xv0≤6|Q4(v0)|+(5/12)|Q5(v0)|, even if v0 is not a physically positive root.
The polynomials Q4,Q5 are Lipschitz in v on |v|,|v0|≤max(1,g_+/g_-), since x,y,z≤1, R≤2 and A4≤3. Multiplying the bound for 315xv0 by Gx|u| and bounding the error of replacing v0 by v using E3 gives
 315xv Gx|u| ≤ 6|E4|+(5/12)|E5|+C2|E3|.
Now d=Gx≥g_-η and xv≥d²/g_+², while Gx|u|=d²|1/G−1/G'|. This proves the claimed uniform pairwise stability. The case u=0 needs no estimate. It is an ideal-model bound requiring positive moment contrast, not an unconditional physical tolerance.

