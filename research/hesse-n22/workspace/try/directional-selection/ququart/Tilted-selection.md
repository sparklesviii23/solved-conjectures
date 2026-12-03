# Sharp transfer for arbitrary qutrit frames with a flag and common witness offsets

**Theorem.** Let Σ_i c_i P_i=I₃ be any finite rank-one qutrit POVM. Embed its effects in dimension four and adjoin a single sharp flag F on the fourth axis. For every b,g∈ℝ the witness W_i=P_i+bI₄+gF, W_f=0, has labeled projective support at least its score on this POVM depolarized at the [exact flagged-Hesse visibility](../../Exact-threshold.md). Hesse itself attains its threshold with a witness of this form, so the uniform value for the stated witness slice is sharp. The qutrit rays and positive weights can be arbitrary. The theorem leaves general ququart Helstrom costs open.

The proof chooses a triple of useful labels and a rotation into the flag. A rotation with the Hesse cosine works alone when the qutrit design defect δ is at most 1/12500 or at least .009. On the intervening range the rotation adapts to the flag cost g and the selected triple. The constant-rotation proof also gives visibility 48783/62500 for every input in the theorem.

## Spectral witness

On a triple of selected rays let h≥m≥d be the singular values of its ray matrix, L diag(h,m,d) R*. The three useful columns of a physical 4D basis are obtained by rotating the smallest left singular axis of the polar basis into the flag with cosine u. Complete with the fourth orthogonal column and assign it to the flag. The three useful overlap amplitudes are the nonnegative diagonal entries of R diag(h,m,ud) R*. Their sum is h+m+ud and their squared sum is at least (h+m+ud)²/3. The useful trace is three; the useful label mass on the flag is 1−u². At v=(4u²−1)/3 these last two quantities agree exactly with the noisy flagged input, while the intended overlap target is 3u². Thus h+m+ud≥3u certifies the witness for every b,g. Labels outside the selected triple can be omitted because the noisy support evaluation depends only on Σc_i=3, in addition to these three common statistics.

## Sampling identities

Draw three labels independently with q_i=c_i/3. Write x,y,z for the squared overlaps, e=3−x−y−z, D=det G with G the three-ray Gram, E=e−9/4, and δ=E_sample[x²]−1/6. We denote sampling averages by brackets. Take a tight weight vertex on the given rays, so at most nine positive labels remain. The previously proved qutrit determinant-moment identities give

    ⟨D⟩=2/9,  ⟨DE⟩=δ,  ⟨D²⟩≥1/12+5δ²,
    ⟨DE²⟩≤3(δ−ε),     ε=(9/16)(Σq_i²−1/9).

The last bound retains the diagonal correction. Indeed Cauchy–Schwarz on the three pair terms and the conditional determinant formula yield ⟨DE²⟩≤3⟨(1−x)(x−1/4)²⟩; remove diagonal pairs and drop 1−x on all remaining terms. [Derivation](../../global-door/Sharp-qutrit-isotropic.md)

There is a sharper cubic correction at small δ:

    ⟨D²⟩ ≥ 1/12 + δ/2 − 3.065 δ^(3/2).

In the notation of the preceding derivation subtract I/6 from T on the six-dimensional symmetric square, and subtract I/12 from the restriction of K to the eight-dimensional complement of its identity eigenvector. The two centered matrices have trace zero and squared Frobenius norm δ. Expanding their third moments gives the constant and linear terms in the formula. In dimension n, trace zero and second moment δ imply a third moment of at least −(n−2)δ^(3/2)/√(n(n−1)). Indeed stationarity on the traceless unit sphere gives at most two distinct eigenvalues. For negative value of multiplicity k and positive value of multiplicity n−k the third moment equals (2k−n)/√(n k(n−k)) after unit normalization, an increasing function of k. For n=6,8 twice the sum of the two absolute lower constants is below 3.065.

## Rational spectral exclusions

The verifier proves that failure h+m+ud<3u implies

    D + aE − bE² < 3/8 + c

for each row below. All decimals are exact rationals.

| u | a | b | c |
|---|---:|---:|---:|
| .91226 | .42483 | .14161 | 0 |
| .91474 | .42439 | 0 | .02564 |
| .91474 | .488 | .723 | .0100 |

For this implication put p=hm and use h²+m²+d²=3. The Cauchy bound p≤(3−d²)/2 and the hypothesized failure imply p≤[u²(3−d)²−3+d²]/2. The ordering also requires p²≥d²(3−2d²). Now D=d²p² and E=p²+d²(3−d²)−9/4. Subdivision over 0≤d≤1 supplies upper bounds on p and E. For a box [l,r], let c₀ be a lower bound on d²(3−d²)−9/4. Then D≤r²(E−c₀). Maximizing the resulting concave quadratic in E below its verified upper endpoint gives a rational bound on the left side. The program certifies every box or splits it. Strict pointwise margins and tree termination are checked without numerical optimization.

If every triple failed, averaging the scalar exclusion after multiplication by D would give a strictly negative margin, since D≥0 and ⟨D⟩>0. For row one the true margin is ≥5δ²+(a−3b)δ+3bε≥0. For row two it is ≥5δ²+aδ−(2/9)c>0 at δ≥.012. For .009≤δ≤.012 the improved cubic lower bound gives margin ≥(a+1/2)δ−3.065δ^(3/2)−(2/9)c, increasing and strictly positive throughout. If there are at most eight labels then ε≥1/128 and δ≥ε. For 1/128≤δ≤.009, row three gives at least (a+1/2−3.065×.095)δ−3b(δ−1/128)−(2/9)c>0 at both endpoints, hence throughout.

## Distinct ordered triples and the stronger uniform bound

Write A_ij=x_ij−1/4 and pad the weights with zeros to nine labels. Set w=Σ(q_i−1/9)² and M=Σ_{i≠j}q_iq_j A_ij²=δ−9w/16. Tightness gives r_i=Σ_{j≠i}q_j A_ij=1/12−3q_i/4. In the expansion of E² on distinct triples, each square gets the third label mass 1−q_i−q_j. The mixed products sharing vertex i give r_i²−Σ_{j≠i}q_j²A_ij². Combining them gives the identity

    ⟨1_distinct E²⟩ = 3 Σ_{i≠j} q_i q_j (1−2q_i−2q_j)A_ij² + 6 Σ_i q_i r_i².

Cauchy–Schwarz, after projecting onto the hyperplane of coordinate sum zero, gives q_i+q_j≥2/9−√(14w/9) and q_i≤1/9+√(8w/9). Consequently the identity is bounded above by

    3(5/9+2√(14w/9))(δ−9w/16) + (27/8)(1/9+√(8w/9))w.

For δ>0 set w=16δt²/9, where 0≤t≤1. Dividing by δ yields 5/3−t²+(8√14/3)t√δ+[(16√2−8√14)/3]t³√δ. It is at most 5/3+25δ by completing the square. For δ=0 the bound follows directly from M=w=0.

If all triples fail at u=.914, all fail at U=.91474 since 3−d is positive. A rational scalar exclusion at U gives D<.448, and repeated labels have D=0. Therefore under the failure hypothesis

    ⟨DE²⟩ ≤ .448(5/3+25δ)δ.

For u=.914 the following rational rows all obey the scalar exclusion. Negative values of c are permitted because the left-hand side includes the negative quadratic term.

| a | b | c |
|---:|---:|---:|
| .380 | 2.19 | −.0060 |
| .435 | 1.63 | −.0047 |
| .465 | 1.2 | −.0023 |
| .4754 | .943 | 0 |
| .4774 | .7724 | .0022 |
| .4755 | .6512 | .0041 |
| .4718 | .5651 | .0057 |
| .4219 | 0 | .0192 |

For each row the D-weighted expected margin has lower bound

    [a+1/2−3.065√δ]δ − .448 b(5/3+25δ)δ − 2c/9.

The verifier covers 0≤√δ≤.11 by 1100 equal closed rational intervals. On each interval it verifies strict positivity of at least one row by endpoint interval bounds. Above δ=.012 the stronger U already passes. This proves the .780528 bound on the whole common-offset slice.

## Sharp algebraic tilt at small positive defect

For a distinct triple the three relevant unordered pairs contribute twice to M. Cauchy–Schwarz therefore gives E²≤(3/2)M/(min_i q_i)² for positive weights. Each weight is at least 1/9−√(8w/9). For δ≤1/12500 this lower bound is positive. Maximizing the ratio (δ−9w/16)/(1/9−√(8w/9))² gives the bound 81δ/(1−128δ). It follows either by differentiation in √w or by completing the square. In particular |E|≤1/10 at every distinct triple in this defect range.

Let u_H be the exact Hesse cosine, h₀ its smallest singular value, and p(d)=[u_H²(3−d)²−3+d²]/2. Put D₀(d)=d²p(d)², E₀(d)=p(d)²+d²(3−d²)−9/4 and a=−D₀′(h₀)/E₀′(h₀). At the Hesse point p(h₀)=3/2−h₀², D₀(h₀)=3/8, E₀(h₀)=0. The function f(d)=D₀(d)+aE₀(d)−E₀(d)² has f(h₀)=3/8 and f′(h₀)=0 exactly.

For all distinct triples with E≥−1/10 that strictly fail the tilt test, one has D+aE−E²<3/8. To verify this scalar claim, the script isolates h₀ in (.48368952529595,.48368952529596) by its sextic. For d outside [.475,.495] it applies the same rational subdivision, pruning boxes with E_max<−1/10, increasing the tilt cosine to .914739044, and allowing the rigorously enclosed slope error. On [.475,.495] it interval-checks 200 equal subintervals. Because d²+a−2E₀(d)>0, the left side is strictly smaller than f(d) under strict failure. The same intervals give f″(d)<0 throughout. Thus f(d)≤f(h₀)=3/8.

Multiplying by D and averaging now gives a contradiction for all δ≤1/12500 with the previous distinct-triple variance. The expected margin is at least

    δ [a+1/2−3.065√δ − .448(5/3+25δ)] ≥ 0,

while strict failure would make it negative, including at δ=0 since some triples have positive determinant. This gives an explicit neighborhood of the SIC locus using the squared-overlap defect alone.

## The zero-defect limit

At δ=0 on a reduced frame the nine rays are a SIC. The qutrit cubic moments supply a triple with D≥3/8; non-Hesse SICs have a triple with strict inequality by the qutrit rigidity theorem. Here e=9/4 identically on distinct triples, so hm=3/2−d² exactly and h+m=√(6−3d²). Interlacing against a two-ray Gram gives d≤1/√2. D=d²(3/2−d²)² increases on this interval, hence d≥d_H whenever D≥3/8, with d_H denoting the Hesse value. At u_H=(h_H+m_H)/(3−d_H) the function √(6−3d²)+u_H d is strictly concave. Its left endpoint at d_H is 3u_H, and its right endpoint (3+u_H)/√2 is strictly greater. This gives the exact selection test there.

## Adaptive tilt closes the intermediate defect range

Fix the two witness offsets b and g. A triple with singular values h,m,d can now use any cosine z∈[0,1]. Its three useful columns have total trace three, as does the depolarized useful part, so b cancels. Their total mass in the flag is 1−z². At u_H the flag mass of the target useful effects is 1−u_H². The triple's score minus the input score is therefore at least

    (h+m+zd)²/3 − 3u_H² + g(u_H²−z²).

The expression accounts for the changed flag mass at each z. If all strategies fail for a given g, each tested z obeys h+m < √(3[(3−g)u_H²+g z²])−zd wherever the radical is positive. On 2/5≤g≤3/5 increase the cosine to U=.91474 only inside the radical. The coefficient 3−g there is positive. For a rational strip g∈[g₀,g₁] bound k(z)=√(3[(3−g)U²+g z²]) from above, separately for each admissible rational z. Use g₁ for z≥U, and g₀ otherwise. The standalone rational checker verifies that on each strip there is a constant slope a≥.218 such that, for every failing triple,

    D + aE < 3/8 + .00014.

For a box d∈[l,r] and a trial z with rigorously bounded k(z), both hm≤(3−l²)/2 and hm≤[(k(z)−zl)²−3+r²]/2 hold; the quantity being squared is positive. The smaller upper bound on hm suffices to bound D and E directly. Infeasible boxes are pruned by the ordering m≥d. The square-root upper bounds use integer square roots, and each box takes the smallest rational upper bound over its admissible trial tilts. The final partition contains 11 finite g-strips, with 5,431 accepted d-boxes across the strips and tails. For g≤2/5 the z=1 test at 2/5 remains valid by monotonicity of the score difference. For g≥3/5 the tests at 3/5 use only z≤.90<u_H, so increasing g preserves every passing score.

For 1/12500≤δ≤.009 the D-weighted expected margin is at least

    [a+1/2−3.065√δ]δ − (2/9)(.00014) > 0

by the cubic determinant correction and a≥.218. Universal failure would make this margin negative, since ⟨D⟩>0. This closes the sharp proof for every reduced frame. For longer input lists use any tight weight vertex on the given rays. The basis strategies produced on its labels are also available on the original list. The target witness score only depends on Σc_i=3, so the reduction preserves it exactly.

## Full noisy support on scalable witness lists

Suppose a finite qutrit list P_i admits nonnegative weights with Σ_i c_iP_i=I₃. At v equal to the sharp flagged-Hesse threshold, every witness W_i=P_i+bI₄+gF, W_f=0 then passes **every input ququart POVM**. For this corollary the input need not be block diagonal or related to the rays. To see this let C=b+(1−v)(1+g)/4 and L=C+vg. The depolarized useful witnesses have qutrit block vP_i+C I₃ and flag entry L. Their Helstrom optimum is exactly 3(C+v)_+ + L_+. For the upper bound each qutrit block is at most (C+v)_+ I₃, including the zero witness, and each flag entry is at most L_+. The tight qutrit weights attain the qutrit part if C+v≥0, and the zero label otherwise. The flag independently takes a maximizing label.

If C+v≤0 the maximizing measurement can be projective. Its depolarization is simulable, since it mixes the given PVM with constant-label PVMs. If C+v≥0 and L≤0, the preceding flagged-frame theorem applies. In the remaining case the noisy optimum equals 4b+g+1+2v. Take the projective qutrit strategy from the [sharp equal-trace isotropic theorem](../../global-door/Sharp-qutrit-isotropic.md), and assign the spare flag column to any useful label. Its raw score is at least 4b+g+1+2t₃, which exceeds the required optimum since t₃>v. Ties may be included in either adjacent case.

The argument requires scalability of the witness ray list. For a general non-scalable list the Helstrom optimum may use different qutrit contact rays. Reducing a tight decomposition on the original witness rays to a vertex presupposes the existence of such a decomposition.

Run `python3 -IS verify_tilt.py` and `python3 -IS check_flag_offsets.py` from this directory. The scripts check the scalar exclusions, moment-margin intervals, adaptive tilts and cubic constants with the Python standard library.
