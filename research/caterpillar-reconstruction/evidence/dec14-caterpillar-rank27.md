# A modulo-27 ordinal signature and long runs with one singleton end

For Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. The signature here is for arbitrary binary caterpillars (zero or one pendant leaf at each nonleaf spine site); its derivation uses only \(F=P(q,1)\). The application in §4 uses the full invariant and gives a partial reconstruction theorem, not the full conjecture. The companion script rank27.py tests the formula using integer polynomial arithmetic, independently of the arguments.

Let L be the number of occupied sites, namely those bearing pendant leaves; the spine endpoints are occupied. The successive distances between them are \(d_i=1+U_i,\ 1\le i<L\). Write \(r_i=[U_i>0],\ z_i=[U_i=1]\); \(\mathcal B=\{i:r_i=1\}\) is the set of **ordinal** boundaries between occupied runs. For a second candidate with the same \(L,\sum d_i\) and \(r_i+r_{L-i}\), let \(\Delta\) denote first minus second. These data are forced by equality of F, by dec14-caterpillar-five.md §1 and dec14-caterpillar-binary.md §2.

## 1. Signature

Use the polynomials
\[
\begin{split}
 D(y)&=\sum_{i=1}^{L-1}D_i y^i,\qquad D_i=\Delta(U_i+U_{L-i}),\\
 M(y)&=\sum_{i=1}^{L-1}M_i y^i,\qquad
 M_i=\Delta\left(r_i\sum_{j<i}U_j+r_{L-i}\sum_{j>L-i}U_j\right).
\end{split}
\]
Define over \(\mathbf F_3(y)\)
\[
 \lambda=\frac{2}{1+y},\quad \theta=\frac{y-1}{1+y},\quad \zeta=-\theta^2,\qquad
 Y_1=\frac{\lambda}{\zeta},\quad Y_i=1+y^{i-2}\quad(i\ge2).
\]
Then equality of the four-color polynomial F forces
\[
\begin{split}
 0={}&-\lambda^2 D(y)/y+\sum_i\Delta z_i\,Y_iY_{L-i}\\
 &+2\theta y^{-2}\left(\frac{yD(y)}{1-y}-M(y)\right)\\
 &+\frac{\zeta}{\lambda^2}\sum_{i<j}\Delta(r_i r_j) Y_iY_{j-i}Y_{L-j}.       \tag{1}
\end{split}
\]
In particular, with
\(Z_1=1+y,\ Z_i=(1-y)^2(1+y^{i-2})\) for \(i\ge2\),
\[
\begin{split}
0={}&(1-y)^6\left(y^2D(y)+(y^2-1)M(y)\right)\\
&+ y^2(1-y^2)^2 \left(
        \sum_i\Delta z_i Z_i Z_{L-i}
        -\sum_{i<j}\Delta(r_i r_j)Z_i Z_{j-i} Z_{L-j}
                          \right).                                  \tag{2}
\end{split}
\]
Indeed multiply (1) by \(y^2(1-y)^6(1+y)^2\) and use \(3=0\).

## 2. Proof of the signature

We use the normalized transfer and projectors of dec14-caterpillar-spaced.md §1. Here are details to specify the conventions. Write \(q=1+3z,\ u_c=q^{c/2}\) for \(0\le c\le3\), \(D_x=\operatorname{diag}(q^c)\), \(S=\sum q^c,\ R=D_x-uu^\top,\ V=(SI-D_x)/3\). Thus
\[
 f_d=(-1)^{\sum d_i}3^{-L}F(1+3z)
      =u^\top V R^{d_1} V\cdots R^{d_{L-1}}V u .
\]
In the power-series ring over rationals with denominator prime to 3, let P project to the simple eigenvalue \(\xi\) of R lifting \(-3\) at \(z=0\), and \(N=I-P\). Then \(\xi\equiv-3\bmod9\); \(P\equiv\mathbf1\mathbf1^\top\bmod3\). On N let \(C=(R-I)/3,\ W=(SI-R)/3,\ v=Nu/3\). As shown in the referenced section, these are integral, \(W,R\) commute, \(NVN=W-3vv^\top,\ NVu=-Rv\), and \(C\equiv I-W\bmod3\). Put
\[
 H_i=v^\top W^i v\bmod3=z^2((1+t)^i+(1-t)^i),\quad t^2=-z^2 .
\]
For \(i\ge2\) let \(h_i=H_{i-2},\ a_i=H_{i-2}-H_{i-1}\); put \(h_1=1,\ a_1=0\).

Expand over P and N in each gap. An all-N product on m marks (\(m\ge2\)) with gaps of total distance x has, modulo nine, the form
\[
                  c_m+3(x-(m-1))a_m ,
\]
where \(c_m\equiv h_m\bmod3\) does not depend on the gaps. Indeed two insertions of \(-3vv^\top\) vanish, one insertion is independent of the gaps at this precision since \(R\equiv I\) on N, and with no insertion only \(R^{x+2}\) varies. The same difference formula holds when the boundary vector u on either side is replaced by a vector \(w\equiv\mathbf1\bmod3\): \(NVw\equiv NVu\bmod3\), enough for the varying contribution. For m=1 the difference is zero; the residue with either replacement is \(h_1\).

For the full all-N product, the difference modulo 27 divided by 9, read in \(\mathbf F_3[z]\), is
\[
                      -\sum_i\Delta U_i H_{i-1}H_{L-1-i}.               \tag{3}
\]
The zero-insertion term is independent of the word since total distance agrees. Two or more insertions contribute zero difference at this order. For one insertion at interior mark \(j+1\) the summand is
\[
 -\Delta\!\Big(\sum_{i\le j} U_i\Big)
      (H_{j-1}H_{L-1-j}-H_j H_{L-2-j});
\]
telescoping gives (3).

Now every P visit costs at least a factor 3. Use \(P=ww^\top/(w^\top w)\) with \(w\equiv\mathbf1\bmod3\), for instance \(w=P\mathbf1\). Single visits at gap i have coefficient \(\xi(1-r_i)+\xi^2 z_i\bmod27\). For the first term, contributions depending only on i and \(L-i\) cancel because the paired r counts agree. The varying part of each subproduct is as in the preceding mod-nine calculation. Thus, divided by 9, the single-visit difference is
\[
 \sum_i\Delta z_i h_i h_{L-i}-\sum_i T_i a_i h_{L-i},
 \quad
 T_i=\Delta\left((1-r_i)\sum_{j<i}U_j+(1-r_{L-i})\sum_{j>L-i}U_j\right).
\]
The two-visit difference, likewise divided by 9, is
\[
                  \sum_{i<j}\Delta(r_i r_j)h_i h_{j-i} h_{L-j}.
\]
Indeed only visits at two unit gaps contribute, and in \((1-r_i)(1-r_j)\) the single-r terms cancel in the total by reflection. Costs with more visits vanish.

Finally write \(y=(1-t)/(1+t)\), so \(1+t=\lambda,\ z^2=\zeta\). Divide the sum of the three displayed differences by \(\zeta^2\lambda^{L-4}\). Then \(h_i=\zeta\lambda^{i-2}Y_i\), and \(a_i=\theta\zeta\lambda^{i-2}(1-y^{i-2})\) for \(i\ge2\). The unpaired constants from (3) vanish by equality of the total distance. Also
\(T_1=T_{L-1}=0,\ T_i+T_{L-i}=0\);
this follows from \((1-r_i)U_i=0\) and the fixed paired counts. Hence the T term contributes \(2\theta y^{-2}\sum T_i y^i\). Since \(T_i=\sum_{j<i}D_j-M_i,\ \sum D_i=0\), this is exactly (1).

## 3. Local ordinal cuts

Take the set of centers
\[
 \mathcal C=\{0,L\}\cup\mathcal B\cup(L-\mathcal B)
   \ \cup\ \{j-i,L-j+i:\ i<j \text{ both in }\mathcal B
                                    \text{ or both in }\mathcal B'\}.
\]
The folded boundary set for the other candidate is the same. Split this ordered set at gaps greater than 16; write Q for any resulting component. Then, modulo three,
\[
 \boxed{\displaystyle
   \sum_{i\in Q}(-1)^iD_i=0,\qquad
   \sum_{i\in Q}(-1)^i(iD_i-M_i)=0 .}                                  \tag{4}
\]
In these sums take \(D_i=M_i=0\) at 0 and L.

Indeed the terms on the first line of (2) are supported between 0 and 8 above their own center i. Expand each Z on the second line into its low and high parts, keeping \(Z_1\) unsplit as a low part. Center each product at the sum of the indices whose high parts were used. The subset sums from \((i,L-i)\) or \((i,j-i,L-j)\) all lie in \(\mathcal C\) whenever their coefficients are nonzero. Each expanded term has support between 4 below and 12 above its center: the shift \(-2\) occurs at most three times, the prefactor contains \(y^2\) and has degree six, and there are at most three factors of degree at most two after shifts. Thus groups separated as stated give independent polynomial identities. The individual terms of the second line still contain \((1+y)^2\). Let \(D_Q,M_Q\) be the restrictions to Q. It follows that
\[
             y^2D_Q+(y^2-1)M_Q=0\bmod (1+y)^2 .
\]
Evaluating this and its derivative at \(y=-1\) gives (4). In particular **an isolated shift of distance by one cannot occur**.

## 4. An application: unequal endpoint runs including a singleton

**Theorem.** Suppose T is binary with \(r\ge2\) occupied runs, endpoint lengths \(u>1\) and 1, and every interior occupied run and every intervening gap of empty sites has length at least
\[
                         K=20u+200r+1 .
\]
Then equality of the full invariant with any other binary caterpillar forces isomorphism. By dec14-caterpillar-binary.md §1 the same holds against arbitrary subcubic rivals. These comparisons have no spacing requirement on the rival. The companion cut.md treats both endpoint lengths at least 2 using the simpler threshold \(20u+1\) independent of r.

Use §§1–2 of dec14-caterpillar-cut.md. We recall what they give, with \(J=16u+1\). A nonisomorphic rival agrees on the two endpoint lengths; the first occupancy disagreement on either wing is at \(k>K\) with \(k+1<M_{\rm spine}/2\), where the physical positions are \(0,\ldots,M_{\rm spine}\). The original has an extra site on one wing, the rival on the other. The proof there already rules out placing the original extra site on its longer-end wing, so orient with short end at the left, where T has this extra site. Put G equal to original minus rival left occupancy starting at k, F equal to rival minus original right occupancy starting there. The two sequences start with 1, and
\[
                (1+X-X^u)G=F\bmod X^J                                 \tag{5}
\]
over the integers. Moreover the argument there using a gap between the few occupancy transitions gives prefixes \(F_*,G_*\) of \((1-X)F,(1-X)G\), including their constants, with \(F_*=(1+X-X^u)G_*\) exactly. These observations use only the spacing of T and the folded boundary counts (the bound K here is even larger).

Consequently F has a negative digit in this window. Otherwise its digits are zero and one, starting with one, so any prefix of \((1-X)F\) is nonzero at the positive real root \(>1\) of \(1+X-X^u\), by the prefix calculation in cut.md §2. In particular the original right wing begins a run after k within this window, so was **vacant** at \(k-1\). The rival right wing starts a run at k and ends it within the window. Let p,q be counts of occupied sites before k from the right and left respectively, in either tree. On the right both boundary lists have p, the original has no further boundary before \(p+K\), and the rival has a new boundary at \(p+t\) with \(1\le t<J\).

The original left wing must have been vacant at \(k-1\) as well. Otherwise the rival would add a boundary q on the left, forcing \(q\ge p+K\) by the paired counts: through p the right lists agree, and the original right supplies no boundary in the next \(K-1\) ranks. But \(p+t<q\) is then impossible since the left lists still agree below q. Thus T begins an interior run at k on the left and it has length at least K. The two left lists have a common boundary q and agree through that rank. The extra right boundary \(p+t\) of the rival must use an original-only left boundary, so
\[
                       p+t\ge q+K,\qquad p-q>K-J.
\]
At offset 1 of (5), \(F_1=1+G_1\), and \(G_1\ge0\) because the original left run continues. Hence \(G_1=0\): the rival left run starts at \(k+1\).

The first spacing difference in ordinal coordinates from the left occurs at q, where it is \(-1\) (original minus rival). From the right all spacings strictly before p agree. Neither left list has a further boundary strictly between q and \(\min(q+K,p)\): this is true of T, and the right boundary lists still agree there. Consequently
\[
                D_q=-1,\qquad D_i=0\quad(1\le i<q+K-J,\ i\ne q).       \tag{6}
\]
In the interval \([q,q+K-J]\) of diameter less than K, there are at most two folded boundary ranks, counting multiplicity (each original interior length is at least K). The boundary sets of both candidates have size \(r-1\). For each fixed i in either set, at most two of its distances \(j-i\) belong to this interval, and at most two of their reflections, since j itself is restricted in each case to an interval of diameter less than K. So at most \(8(r-1)+4\) elements of \(\mathcal C\) occur there. As \(K-J>16(8(r-1)+4)\), the component containing q terminates strictly before \(q+K-J\). Now (6) contradicts (4). This proves the theorem.

## 5. Replay

The companion rank27.py, Python 3 with assertions enabled, computes the exact normalized transfer modulo 27 by multiplication over \((\mathbb Z/27)[z]\). It compares the divided differences to the untransformed H formula and, after clearing the denominator, to (2) for 20,793 pairs sharing the basic signatures, with \(4\le L\le8\) and arbitrary spacings chosen from 1,2,3,5. No inference from a tested cutoff is required.
