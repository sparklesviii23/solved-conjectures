# Five jets and five affine moment levels uniquely determine gain

In the ideal one-pressure model of [the fourth-jet criterion](pass469-fourth-jet-discriminator.md), there is no calibrated standard. The first five positive moment levels M_j=b+a m_j share an unknown positive monitor gain and unknown offset. The science intensity has unknown positive gain G and an additive offset. Five exact nonconstant Taylor coefficients in squared frequency, and the five moment levels, determine G uniquely for a nondegenerate smooth even aperture. This gives a universal finite upper bound in this model and, together with [the four-jet aliases](pass470-sharp-fourth-jet-contrast.md), shows sharpness among matched prefixes (not all designs with other moments or controls).

Use the first-three-jet reduction and normalize temporarily by the first world's gain. Write size-biased W moments y,z,w,k such that m1=x,m2=xy,m3=xz,m4=xw,m5=xk. Let R=(1-z)/(1-y), and let μ=R−1, ν, τ be the first, second, third moments of the size-biased law further tilted by (1−W). In particular R∈(1,2), A4=(1−w)/(1−y)=1+μ+ν, A5=(1−k)/(1−y)=A4+τ. The only possible alternative inverse gain in normalized units is v/x, with v=(5y−R)/15>0. Put u=x−v, nonzero if distinct. Its monitor-implied moments are n_j=v[q_j+3u(1−q_j)/(1−y)] for q=(1,y,z,w,k), and the alternative gain is G'=G x/v in physical units.

Let E4 and E5 be true-minus-alternative Taylor predictions scaled by 8!/2 and 10!/2 respectively, with alternating Taylor signs removed. Explicitly E4=G(m4+28m1m3+35m2²)−G'(n4+28n1n3+35n2²), and E5=G(m5+45m1m4+210m2m3)−G'(n5+45n1n4+210n2n3). The fourth bracket is
  E4/(Gxu)=N−315xv,    N=7(2−R)²−3 A4.
The fifth bracket, before simplification, is
  E5/(Gxu)=45w+210yz−3A5−v[135A4+630(yR+z)+1890uR].
Substitute s=5y−R, v=s/15, z=1−R+Ry, w=1−(1−y)A4. All terms linear and quadratic in s cancel, leaving
  (E5−6R E4)/(Gxu)=45−126R+126R²−(168/5)R³+(27R−48) A4−3τ.
Equivalently this residual is
  F=−(12/5)(1−4μ)(4−μ)(1+μ)+(27μ−21)(ν−μ²)−3(τ−μ³).
Both moment gaps are nonnegative by Jensen. For 0<μ<1/4 the first term is strictly negative and the others nonpositive, so F<0. Hence both E4 and E5 cannot vanish. For 1/4≤μ<1, N=(1−4μ)(4−μ)−3(ν−μ²)≤0, so E4 cannot vanish since xv>0. This exhausts the two-root ambiguity. Once G is unique, these moments and the distinct first two levels also determine the affine monitor gain and offset. The result is a model-specific identifiability statement, not an instrument validation or independent novelty claim.

