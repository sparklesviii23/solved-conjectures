# Removing the rival hypotheses for widely separated missing leaves

A one-sided companion to dec14-caterpillar-dual.md. Partial theorem for Bingham et al. Conjecture 6.1. For a binary caterpillar T, i.e. at most one leaf per site of its nonleaf path, let M be its number of spine edges and r the number of bare sites (defects). The two ends have one leaf each. **There is an absolute constant \(C>1\)** such that if the distances separating consecutive elements of the list (left end, all defects, right end) are at least \(C^{r+1}\), then T is distinguished among **all caterpillars** by the full \(P(q,t)\), without degree, spacing, or defect restrictions on the rival. The threshold given is existential, not optimized. Neither this nor the complementary sparse-leaf theorem in dec14-caterpillar-scalar.md settles unrestricted reconstruction.

The crucial new step works already for the four-color scalar \(F=P(q,1)\): it excludes every high-degree site on the rival and every short spacing, using a conjugate eigenbranch at \(q=0\). We then invoke the two-sided result of dual.md for full reconstruction.

## 1. Bounding the number of exceptional rival sites

The number of leaves L and the order, hence M and \(r=M+1-L\), agree for equal F by dec14-caterpillar-five.md §1. Write \(\ell_i\) for leaf counts on the spine \(0,\ldots,M\) of either word and
\[
       e_i=\ell_i-1,\quad b_i=\deg(v_i)-1=2-[i=0]-[i=M]+e_i.
\]
Then \(e_i\ge-1,\ e_0,e_M\ge0,\ \sum e_i=-r\). On T, every nonzero entry is \(-1\). The formulas assume \(M\ge1\).

Put \(t=-1/3\) temporarily and \(R_{ij}=t^{|i-j|}\). The variance of the sum of colors on a uniform proper four-coloring is determined by F. Between any two vertices their centered-label covariance is the single-vertex variance times t raised to their distance, by conditioning along the unique path. Thus the pair-distance sum at t is known. For distance \(j+2>2\), each length-j path on the nonleaf spine extends in \(b_i b_{i+j}\) ways, and at distance two the count is \(\sum_i\binom{b_i+1}2\). Since \(\sum b_i\) is fixed and distance one is fixed, \(b^\top R b\) is known. The vector \(R(b-e)\) has entries \(1-(t^i+t^{M-i})/2\) by geometric sums. Consequently
\[
              e^\top R e-\sum_i e_i(t^i+t^{M-i})
\]
agrees for T and its rival. The expression for T is at most \(2r+3\), by the absolute row sums and geometric series. On the rival let \(A=\sum_i e_i^2\). We have \(e^\top R e\ge A/2\) by the Fourier series \(\sum_{d\in\mathbb Z}t^{|d|}e^{id\theta}=(1-t^2)/|1-te^{i\theta}|^2\ge1/2\), integrated against the squared modulus of the e-polynomial. The boundary vector has Euclidean norm below 3. Thus \(A/2-3\sqrt A\le2r+3\), and in particular
\[
                    \sum_i|e_i|\le A\le8r+48.                          \tag{1}
\]

## 2. Isolate the product of cluster amplitudes

For the four-color palette set \(x=(1,q,q^2,q^3),\ S=\sum x_i,\ B=\operatorname{diag}(S-x_i),\ g_i=x_i B_i,\ G=\operatorname{diag}g,\ K=\mathbf1\mathbf1^\top-I,\ T_0=KG\). As in dual.md, F is evaluated between \(g^\top\) and \(\mathbf1\) with \(T_0\) for each step and \(B^{e_i}\) at each marked site \(e_i\ne0\). Include boundaries at the two ends; use a zero spacing when a mark coincides with an end.

Let \(\lambda\) be the positive Perron eigenvalue for real \(q>1\), with
\[
       v_i=1/(\lambda+g_i),\quad \mu=1/(v^\top G v),\quad
       \Pi=\mu v v^\top G,\qquad g^\top v=1.
\]
Take the initial budget \(B_0=64(r+1)\max(1,C_*)\), where \(C_*\) is the constant from dual.md. For a sufficiently large absolute \(D_0>1\), fold any rival spacing at most \(D_0\) times the current budget into an adjacent cluster, adding its length to the budget. Do this successively until no further fold is possible. By (1) there are at most \(8r+49\) spacings, so the budget \(B_*\) never exceeds \((1+D_0)^{8r+49}B_0\). Choose the absolute C in the theorem so large that the target spacings are all strictly above \(D_0\) times this bound. At least one rival spacing remains, since folding all would charge M to the budget.

In the transfer for each tree, leave folded pieces intact and replace every nonfolded power by \(\lambda^d\Pi\), dividing the final scalar by \(\lambda^M\). The resulting expressions are equal as algebraic functions. For completeness, take \(q\in[3/2,2]\); all eigenvalues are nonzero and simple (the \(g_i\) are distinct and positive there, giving strict interlacing by the secular equation). The subdominant modulus relative to \(\lambda\) is uniformly below a fixed \(\eta<1\), by positivity of \(T_0^2\) and compactness. The normalized error from this replacement is bounded by
\(\exp(O(B_*))\eta^{D_0 B_*}\). This follows by expanding each long power spectrally: all projector entries, fixed matrices and inverse factors are uniformly bounded, there are \(O(B_*)\) unexpanded letters, and each discarded term uses a suppressed mode at least once.

The difference after replacement belongs to the fixed field \(\mathbb Q(q,\lambda)\); it is a sum of products of \(O(B_*)\) factors from a fixed finite set (include \(\lambda^{-1}\) once per folded step). Multiply by a fixed nonzero integer polynomial in q to an integer power \(O(B_*)\) to clear denominators and make all terms integral over \(\mathbb Z[q]\). Its norm down to \(\mathbb Q(q)\) is an integer polynomial of degree \(O(B_*)\): after clearing each individual entry once, its conjugates have at most polynomial growth at infinity by their monic equations, with fixed exponents. On the real interval the norm is bounded by \(\exp(O(B_*))\eta^{D_0 B_*}\), including the clearing factors and all conjugates. The constants here do not depend on \(D_0\). A nonzero integer polynomial of degree m has supremum on this interval at least \(m!/(4m)^m\) for \(m>0\), by taking its m-th forward difference on a grid with step \(1/(2m)\); a nonzero constant has magnitude at least one. This contradicts the bound for \(D_0\) sufficiently large. Thus the identity holds, and by the quartic irreducibility of dual.md §1 it holds for every branch of \(\lambda\).

The rank-one formula identifies this normalized replacement with \(\mu\) times a product of cluster amplitudes, including end clusters. An internal cluster spanning D edges has nonzero marks at its two extremes (one mark if \(D=0\)) and transfer amplitude
\[
 \mu\lambda^{-D} v^\top G B^{e_0} T_0 B^{e_1} \cdots T_0 B^{e_D} v.     \tag{2}
\]
Indices in a cluster are local. A left-end cluster spans from the actual end to its last mark, and has the same formula with \(\mu v^\top G\) replaced by \(g^\top\). Right-end clusters are read backwards with this same convention by reversibility. An unmarked end has amplitude 1. Thus, canceling the common \(\mu\), the target product is \(H^r\), with \(H=\mu v^\top G B^{-1}v\), to be compared with the product (2) and its end versions on the rival.

## 3. Leading terms on two branches

Take \(q\downarrow0\) on the positive real axis. For a cluster with exponent sum E let \(o_+\) denote the Laurent order of its amplitude on the **positive** branch. We first describe that branch, then a smaller branch. With \(l_i=g_i/(\lambda+g_i)\), let \(u_a=(l_i B_i^a)_i\) for any mark exponent \(a\ne0\).

* Positive branch: \(\lambda_+\sim q,\ l\to(1/2,1/2,0,0),\ \mu\sim2q\). Indeed \(g\sim(q,q,q^2,q^3)\) entrywise; at \(\lambda=wq\) the secular equation tends to \(2/(1+w)=1\). The entries \(l_2,l_3\) have orders 1,2 respectively. All entries of \(u_a\) are positive. The zeroth has order a, the rest have orders \(0,1,2\). Thus \((K u_a)_0\) has order zero and \((K u_a)_1\) has order \(-1\) for \(a=-1\), order 1 for \(a>0\). In particular \(H\sim1/(2q)\).
* Small branch: \(\lambda_-\sim-\tfrac32 q^3,\ l\to(1,1,1,-2),\ \mu\sim q^3/4\), since at \(\lambda=wq^3\) the secular equation tends to \(3+1/(w+1)=1\). Both lifts are simple. The entry \(u_{a,0}\sim q^a\), and the other entries tend to \(1,1,-2\). Moreover
\[
       \sum_{i>0} u_{a,i}=-a q+O(q^2).
\]
Indeed \(\sum_{i>0} l_i=1-l_0=O(q^2)\); \(B_1=1+O(q^2)\) and \(B_2,B_3=1+q+O(q^2)\). Consequently
\[
\begin{array}{c|cccc}
     &(K u_a)_0 &(K u_a)_1 &(K u_a)_2 &(K u_a)_3\\\hline
 a=-1 & q&q^{-1}&q^{-1}&q^{-1}\\
 a>0  &-a q&-1&-1&2
\end{array}                                                          \tag{3}
\]
lists the leading monomials on this branch. Here \(H\to1\), as only color 3 contributes to the limit of \(\mu\sum g_i B_i^{-1}v_i^2\).

Set \(c=2/3\). Define the **adjusted magnitude** of a cluster to be
\[
       |\text{leading coefficient on the small branch}| \,c^{E-o_+}.
\]
The product identity on the positive branch gives \(\sum o_+=-r=\sum E\); on the small branch it gives
\[
     \text{total small-branch order }0,\qquad
     \text{product of adjusted magnitudes }1.                         \tag{4}
\]
The use of both branches in (4) is important.

* An internal singleton has leading constant 1 on the small branch for every a, as for H. We have \(o_+=-1\) for a bare site, 0 for a positive exponent (use color 1 in \(\mu\sum g_i B_i^a v_i^2\)). The adjusted magnitude is one for a bare site and strictly smaller for a positive exponent.
* A marked endpoint singleton has \(a>0\). Its amplitude \(\sum_i u_{a,i}\) has \(o_+=0\), and small-branch leading monomial \(-a q\) if \(a\ge2\). For \(a=1\), \(\sum_i u_{1,i}=\lambda\sum_i x_i v_i\sim-3q^2/2\) on the small branch, using \(l_i=1-\lambda v_i\) and \(\sum l_i=1\). These adjusted magnitudes are at most one since \(a c^a\le1\) for positive integers a. The small-branch order is one or two.
* An internal adjacent pair of exponents a,b has amplitude \((\mu/\lambda)u_a^\top K u_b\). The small-branch leading constants are \(2/3\) for two bare sites, 1 for two positive exponents, and \(1+a/6\) for a positive a and a bare site. Indeed the nonzero-color off-diagonal sum tends to \(-6\); the terms involving 0 contribute \(+2,0,-a\) respectively, and \(\mu/\lambda\to-1/6\). The respective positive-branch orders are \(-1,1,-1\), using distinct colors and the orders of \(u_a\). Therefore the adjusted magnitudes are \(1,c^{a+b-1},(1+a/6)c^a\), respectively, with the latter two strictly below one.

## 4. No compensated pole

An internal cluster of span \(D\ge2\), with extreme exponents a,b, has amplitude
\[
 \mu\lambda^{-D}\!
 \sum_{i_1\sim\cdots\sim i_{D-1}}
       (Ku_a)_{i_1}(Ku_b)_{i_{D-1}}
       \prod_{j=1}^{D-1} x_{i_j} B_{i_j}^{\ell_j},                   \tag{5}
\]
where the relation means adjacent colors are distinct and \(\ell_j=1+e_j\). For an end cluster with \(D\ge1\) and last exponent b use the same sum over \(i_0,\ldots,i_{D-1}\), starting the product at 0 and omitting \(\mu\) and \(K u_a\). Each vertex weight in the product has leading coefficient one and order \(\ell_j,1,2,3\) for colors \(0,1,2,3\) respectively. On the small branch a leading path never starts or ends at color 3: replacing that color by 1 or 2 avoiding its only neighbor strictly reduces the order by (3). This works also when the path has only one vertex. Thus for each endpoint multiplier the leading sign is fixed for all minimizing paths by (3), and there is no cancellation. Interior occurrences of color 3 do not affect the sign. On the positive branch all terms have the same sign.

Alternate colors 1,2 in (5), starting with 1. If m of a,b are bare, the small-branch order is at most
\[
       3-3D+\lfloor 3(D-1)/2\rfloor-m .
\]
Every such cluster therefore has a pole, of order at least five for \(D\ge4\) and at least \(3+m\) for \(D=3\). For an end cluster the analogous bound is \(-3D+\lfloor3D/2\rfloor-[b=-1]\); it has a pole of order at least three for \(D\ge2\). The only positive orders are from the at most two marked endpoint singletons, for total order at most four. For a nontrivial end cluster only the opposite end is available, giving at most two. Hence it remains to check just these possible poles:

1. For an end cluster \(D=1\), the first site has \(\ell_0\ge1\). Only color 1 minimizes on the small branch, giving order \(-2-[b=-1]\). Hence b must be positive. The leading magnitude is \(2/3\). On the positive branch color 0 shows \(o_+\le-1+\ell_0=e_0\le E\), so adjustment cannot increase it.
2. For an internal cluster \(D=2\), only color 1 minimizes on the small branch since \(\ell_1\ge0\) and color 0 would add two orders from (3). Its leading magnitude is \(1/9\). On the positive branch color 1 shows \(o_+\le2-2m\), whereas \(E\ge1-2m\). Hence the adjusted magnitude is at most \(1/6\).
3. For an internal cluster \(D=3\), write \(m_a=[a=-1],m_b=[b=-1],m=m_a+m_b\le1,\ A_0=\max(a,0)+\max(b,0)\). On the small branch only \(01,10,12,21\) can minimize: 3 is excluded at both ends and \(02,20\) are beaten by \(01,10\) respectively. The absolute prefactor from \(\mu\lambda^{-3}\) is \(2/27\). On the positive branch the paths \(01,10\) show
\[
        o_+\le\min(1+e_1-2m_b,\ 1+e_2-2m_a).
\]
Thus \(E-o_+\ge A_0-m+\max(e_2-1+2m_b,e_1-1+2m_a)\ge A_0-2\). At a positive extreme a the possible factor of a from (3) can be absorbed by \(a c^a\le1\). Hence the adjusted magnitude is at most \((2/27)\cdot4\cdot c^{-2}=2/3\).

By (4) no pole can occur, because every possible pole has adjusted magnitude strictly less than one and every other admissible magnitude is at most one. Thus there are no zeros either. We are left only with unmarked ends, internal bare singletons and adjacent bare pairs. Each bare pair contributes one to \(o_+-E\), and bare singletons contribute zero, so equality of total charges excludes all pairs as well.

Consequently **the rival is binary and no spacing was folded**, even at the ends. All rival spacings exceed \(D_0 B_*\ge C_*(r+1)\). Apply dec14-caterpillar-dual.md to obtain equality up to reversal. This closes the stated one-sided theorem.

The companion dec14-caterpillar-dark.py checks the branch calculations directly in truncated series for 768 interior and 767 endpoint motifs. It is supplementary, not a finite cutoff in the proof.
