# A 3/4 theorem for balanced qutrit contact frames

**Exact, computer-assisted.** Let rank-one projectors on complex three-space resolve
\(\sum p_iP_i=I/3\), with \(p_i>0\). Let \(A_i\) be arbitrary positive semidefinite costs with \(A_iP_i=0\), and write \(s_i=\operatorname{tr} A_i\). If every \(|np_i-1|\) is bounded by the entry below, some orthonormal basis with projectors \(R_a\) and labels \(i_a\) (repetitions allowed) satisfies
\[
 \sum_{a=1}^3 \big[\operatorname{tr}(A_{i_a}R_a)-s_{i_a}/12\big]\le 0.
\]

| contacts n | maximum allowed relative deviation |
|---|---|
| 4 | 25.34% |
| 5 | 19.55% |
| 6 | 15.10% |
| 7 | 10.49% |
| 8 | 4.83% |
| 9 | 0.17% |

There are no restrictions on angles, phases or cost traces. Three contacts give an orthonormal basis directly. This excludes these contact systems as strict separators at visibility 3/4 by [the separation reduction](../qutrit-tilted-bands/Result.md). The weights belong to a maximizing contact system of the separator. An arbitrary input measurement need not have the same weights as that optimizer. Unrestricted 3/4 remains open.

## Replay

From this directory with the sibling qutrit-tilted-bands directory present, use only Python's standard library. The first command checks all six certificates, including the unequal-weight intervals. The second runs independent algebra checks and mutations. See [exact log](exact.log) and [audit](audit.log).

```sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/weights.py"
python3 -IS "$D/audit.py"
```

## 1. Local inequality on arbitrary triples

Suppose every labelled basis has strictly positive loss (the left side in the theorem). All traces are positive by constant assignments. Fix an ordered triple of distinct indices and denote the projectors by X,Y,Z, with \(x=\operatorname{tr}(XY)\), \(L=(n-2)Z-nI/3+X+Y\). Write \(H(W)=W+W^*\) and
\[
 l=(\operatorname{tr}(XL),\operatorname{tr}(YL),\operatorname{Re}\operatorname{tr}(XYL)).
\]
Make an ordered list of nine operators \((I l,Y l,L,H(YL),H(YXL))\). Concatenate this list times \((2x-1)^j\) for j=0,1,2. Append
\[
 (x-(n-3)/(3(n-1)))I,\quad Y-nI/(3(n-1)).
\]
The first 29 integers in certN.json.gz give the linear combination f. Define \(F_X=f(X,Y,Z)+f(X,Z,Y)\) and use cyclic permutations for the others. All operators used against \(A_i\) may be compressed by \(Q=I-X\). For instance \(QH(YXL)Q=Q[(n-2)H(YXZ)+2xY]Q\). The checker uses these simplifications.

**Certificate claim.** With positive rational \(\gamma\) as computed below, each unordered triple obeys
\[
 \sum_{i\text{ in triple}}\operatorname{tr}\big(A_i(F_{P_i}+\gamma I)\big)\le 0.
\]
Here is the derivation. The next integer is a proposed margin M. The remaining integers give the lower triangles of positive Gram matrices in the order T, B, S. For T and S, add the swap of Y,Z. B is ordered with X the repeated label, Y the singleton. The checker uses degree parameter 8 for n through 8 and 12 for n=9. Each matrix is checked by fraction-free elimination with positive pivots and exact divisions.

Write V for the three unit columns, G for their Gram matrix. Each block gives a sum \(g\sum_{a,b} C_{ab}\psi_a\psi_b^*\) with C positive definite and g equal to one, a squared overlap complement, or the Gram determinant. The generators are monomials in the three inner products and their conjugates times a column, or times the conjugate cross product of the other two columns in cyclic order. Scalar blocks use monomials alone and multiply the result by I. These are positive for every triple, including singular ones. [Block order](../qutrit-tilted-bands/sos_blocks.py) and [selection and integer checks](verify.py) specify the generators. For the normal vectors the cross product expansion is checked against every Gram entry in [audit.py](audit.py).

The checker works directly with \(c I+V D V^*\) for polynomial c and D. It may subtract \(h\det G\) from c while adding \(h\operatorname{adj}G\) to D by the adjugate identity. The sum of absolute coefficients bounds the operator norm since each scalar monomial and outer product has norm at most one. For Q-compression discard the X row and column of D. The six packed exponents use base 16. The scalar, trace and outer-product coefficients have total degree at most 12 here, and eliminating a determinant term never raises the degree. This bound uses no inversion of a near-singular Gram matrix.

Put \(U=\sum_{\rm cyc}T_X\), \(\tau=\operatorname{tr}U/3\). Compute a uniform bound
\[
 9h\ \ge\ |3\operatorname{tr} T_X-\operatorname{tr} U|+\|3U-I\operatorname{tr} U\|.
\]
By relabelling it holds for all three outputs. Replace T by
\[
 T'_X=T_X+(\tau-\operatorname{tr}T_X)I/3-(U-\tau I)/3+hI.
\]
Before adding hI the perturbation has norm at most h. Hence the final increment lies between 0 and 2hI. Each new trace is \(\tau+3h\) and the sum is \((\tau+3h)I\). This is a nonnegative mixture of labelled bases. Indeed, after normalization, if all ranks are at least two, traceless perturbations on the three supports have at least nine real dimensions against eight traceless sum constraints, ruling out extremality. A rank-one effect is a projector, leaving two simultaneously diagonalizable complementary effects on a plane. Compact convexity gives the result. Zero mass contributes zero.

For binary tests take the spectral decomposition of B, assigning the singleton column to Y and the complementary plane to X. Write \(W=B(Y,X,Z)\) and let Sym add the Y,Z swap. The total loss operator for X before correcting T is
\[
 C_X=T_X-I\operatorname{tr}T_X/12+
 \operatorname{Sym}\left(W-B+I(10\operatorname{tr} B-\operatorname{tr}W)/12\right).
\]
Correcting T raises it by at most 2hI. The integer checker bounds
\[
 \|Q(C_X+S_X+F_X+MI)Q\|\le\eta,\qquad \gamma=M-2h-\eta>0.
\]
It reports \(9h,d\eta,9d\gamma\) with \(d=12(n-1)\). Since S is positive and the corrected tests have nonnegative total loss against the costs, this proves the certificate claim.

## 2. Passing to the frame

For equal weights, L sums to zero over the n−2 remaining indices. The last two entries sum to zero after contraction with the contact cost and summation over the second index. Thus the positive margin contradicts the local inequalities. The following extension includes unequal weights.

Weight each unordered triple by the product of its probabilities. Fix i,j and put \(p=p_i,q=p_j,y=\operatorname{tr}(A_i Y)/s_i\), so \(0\le y\le1-x\). In summing the ordered term over the third label with weights \(p_k\), L becomes
\[
 (1/n-p)((n-1)X+Y-nI/3)+(1/n-q)(X+(n-1)Y-nI/3).
\]
For the part linear in L, let V(a,b) be the value contracted with \(A_i/s_i\) after substituting \(aX+bY-nI/3\). Its nine entries are, writing \(m=n/3\),
\[
 (u,yu,by-m,2(b-m)y,2bxy),\quad
 u=(a+bx-m,ax+b-m,(a+b-m)x).
\]
Use the first 27 coefficients as before. Let R be the last two terms contracted with the same normalized cost. The ordered residual including half the margin for each order is
\[
 G_{ij}=(1/n-p)V(n-1,1)+(1/n-q)V(1,n-1)+(1-p-q)(R+\gamma/2).
\]
The weighted sum in the local claim is exactly \(\sum_i p_i s_i\sum_{j\ne i} qG_{ij}\).

For a fixed i the following vector sums to zero over j by completeness, contact and counting,
\[
 u_{ij}=(q[(1-p)x+p-1/3],q[(1-p)y-1/3],1-p-(n-1)q).
\]
[weights.py](weights.py) proves \(q(1-p)G_{ij}+(a+(np-1)b)\cdot u_{ij}>0\) with integer triples a,b from [radii.json](radii.json). This implies each row sum is positive, a contradiction. The file gives the radius r in ten-thousandths. Both weights range over \([(1-r)/n,\min(1/3,(1+r)/n)]\). Affinity in y reduces the check to 0 and 1−x. After either substitution the degree in p,q,x is at most 2,2,4. The verifier reconstructs all Bernstein coefficients by exact tensor interpolation on four quarter intervals in x and checks strict positivity, 360 coefficients per n.

## Floating-point search and limits

The searches used NumPy, SciPy and Clarabel. No floating output is trusted by the checker. [Small cases](cases.log), [degree search](f.log), [projection refinement](p12.log), [range search](radius_search.log). Some larger or differently parameterized runs produced numerical errors. The degree-12 proposal for nine contacts was refined by alternating reflected projections, rounded after clipping negative eigenvalues, then independently checked as integers. Search trajectories may vary. To regenerate proposals in a scratch copy with the sibling directory present, run

```sh
export PYTHONPATH=../qutrit-tilted-bands FAST=1
for n in 4 5 6 7 8; do python fast.py 8 8 8 "$n" .75 2 "case$n.npz"; done
python fast.py 12 12 12 9 .75 2 f12.npz
python polish.py f12.npz 3000
cp flat.npz case9.npz
for n in 4 5 6 7 8 9; do python round.py "case$n.npz"; done
python fit.py
python -IS weights.py
```

The radius search at r=1 gives a negative fitted minimum in each case even over the box up to 2/n. A separate [joint numerical pilot](joint.log) optimizes the matrices and additional pair terms together using a finite weight grid from 0 to 1/3 and a row constraint. Replay with the same environment via `python joint.py`. It found no positive margin at 3/4. These failed searches give no impossibility theorem or counterexample.
