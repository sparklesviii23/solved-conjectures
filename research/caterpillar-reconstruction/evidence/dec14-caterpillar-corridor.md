# A diagonal-gauge inverse for arbitrary binary corridors

A transfer theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. This strengthens the anchor method with arbitrary intervening **binary** clusters. It also provides a conditional injectivity result for every binary word, without a spacing assumption. Only the four-color palette at \(t=1\) is used.

## 1. Statement and application

Use the notation of duophase.md: \(T_e=K\operatorname{diag}(x_c B_c^e)\), \(K=J-I,\ x_c=q^c,\ B_c=\sum x_j-x_c,\ c=0,1,2,3\). For a folded word W of nonnegative pendant counts and adjacent long phases \(h,t\in\{0,1\}\), take the spectral matrix
\[
                 M_{ij}(W)=\langle\psi_{h,i},T_W\psi_{t,j}\rangle,
                 \quad\langle f,g\rangle=f^\top K^{-1}g .
\]
As usual W must begin with a letter other than h and end with a letter other than t; it may be empty only between unlike phases. The rows and columns use the same label choices on both candidates; any normalizations by nonzero scalars are permitted.

**Corridor theorem.** If W consists of zeroes and ones and \(M(W')\) is obtained from \(M(W)\) by invertible diagonal scalings of rows and columns, then \(W'=W\). The rival W' need not be binary. There are no restrictions on length, number of occupied sites, or spacings.

**Anchor consequence.** In anchor.md §1 the two distinguished runs may now be of **any** phases and separated by **any** binary folded word W (the two runs are still consecutive amongst the selected runs). The same arithmetic hypothesis applies to each distinguished run within its phase; when the two phases differ and only those two runs are selected it is automatic. Here the parameter k is computed as in duobudget.md, thus including the nonneutral cost of W. Both exterior wings are still arbitrary, and the comparison is against unrestricted caterpillars. Indeed in anchor §§2–3 the two designated directions are independent by the same hypothesis, whether or not their phases coincide; orient the rival with the ordered first group before the second. The joining matrix is invertible with no zero entries by anchor §2. Use the present theorem in place of anchor §4 and then cancel that whole joining matrix entrywise in §5. Thus a special case is
\[
                     U\, 0^a\,W\,1^b V
\]
for any binary W admissible as a folded word and arbitrary exterior words U,V, when the distinguished lengths a,b are each sufficiently large relative to the total size of the fixed parts. Another example has two arithmetically independent long bare stretches with an **arbitrary** subcubic caterpillar between them and unbounded degrees elsewhere.

## 2. The 3-adic chart

If either folded word is empty use anchor §4 and interchange the order of the phases if necessary. Assume both are nonempty. Substitute \(q=1+3z\), with z transcendental. Work in the completion for the Gauss 3-adic valuation on \(\mathbb Q_3(z)\) (minimum coefficient valuation on polynomials), extending the residue constants finitely as needed. Write \(\equiv\) for reduction modulo 3 except where a modulus is specified. Thus z and every rational function of z with nonzero reduction are units. Put
\[
 x_c=q^c,\qquad u_c=q^{c/2}\equiv1,\quad S=\sum x_c,\qquad
 R=\operatorname{diag}x-uu^\top,\qquad B=(SI-\operatorname{diag}x)/3 .
\]
Here B has been divided by three relative to the unscaled leaf matrix. Conjugating the transfers by \(\operatorname{diag}u\), each letter becomes \(-R B^e\) up to a scalar; the bilinear form becomes \(-R^{-1}\). Thus for W of length m the matrix to be compared, up to an immaterial common scalar and row/column scalings, is
\[
      Z=P_h^\top B^{e_1} R B^{e_2}\cdots R B^{e_m}P_t,            \tag{1}
\]
where \(P_h\) is a matrix of right eigenvectors of \(R B^h\).

First choose an orthonormal eigenbasis of R. Write \(*\) for its small eigenvalue \(\xi\) and \(I=\{0,+,-\}\) for the other three eigenvalues \(r_i\). These names apply only in this note. In this basis
\[
 \xi\equiv-3\bmod9,\quad r_i\equiv1,\quad
 W_i=(S-r_i)/3\equiv w_i,\qquad
 (w_0,w_+,w_-)=(1,1+\mathrm i z,1-\mathrm i z)
\]
with \(\mathrm i^2=-1\). Write the coordinates of u as \(u_*\equiv1,\ u_i=3v_i\). All \(v_i\) are integral and nonzero, \(v_0\equiv0,\ v_+^2\equiv v_-^2\equiv z^2\). In this basis \(P_0=I_4\) and
\[
 B_{**}\equiv1,\qquad B_{*i}=B_{i*}=-u_* v_i,\quad
 B_{ij}=W_i[i=j]-3v_i v_j.                                     \tag{2}
\]

Here are checks. Modulo 3 the small eigenvector is \({\bf1}\), the other space is the image of \(N=I-{\bf1}{\bf1}^\top\), and B reduces in the original basis to \(\operatorname{diag}(1,1-z,1+z,1)\). The simple small eigenvalue lifts; \(Ru=-3Bu\) gives \(\xi/3\equiv-1\). On the lifted orthogonal complement, \((SI-R)/3\) is integral and reduces to \(N B N\) since the projected u is a multiple of 3. On \((1,0,0,-1)\) the reduction acts as identity. On vectors \((p+q',p,q',p+q')\) its action on the two coordinates \(p,q'\) is \(\left(\begin{smallmatrix}1&-z\\z&1\end{smallmatrix}\right)\), giving the stated remaining simple roots and their lifts. Eigenvectors in this plane can be normalized with \(pq'=1,\ q'=\pm\mathrm i p\) modulo 3. Applying \(Ru=-3Bu\) in each eigendirection gives the displayed residues of \(v_i^2\); none vanishes identically because the four distinct diagonal entries of \(\operatorname{diag}x\) preclude an eigenvector of R orthogonal to u. Formula (2) is exact off the small diagonal. The label 0 is important: its coupling vanishes **only after reduction**, and we will divide by it before reducing.

Normalize the diagonal entries of \(P_1\) to one. Directly from the eigenvector equations of \(RB\),
\[
 \frac{(P_1)_{i*}}{v_i}\equiv\frac1{w_i},\qquad
 \frac{(P_1)_{*i}}{3v_i}\equiv\frac1{w_i},\qquad
 (P_1)_{ij}\in 3v_i v_j\,\mathcal O\quad(i\ne j\in I),           \tag{3}
\]
where \(\mathcal O\) is the valuation ring. Indeed modulo 3 the matrix is lower triangular with distinct diagonal entries \(0,w_i\), so the normalized lifts exist. For the small column, each lower equation gives the asserted divisible coordinate and its leading term. For column j, put \(s=\sum_{i\in I}v_i(P_1)_{ij}\). The upper equation expresses \((P_1)_{*j}=3\beta s\) with \(\beta\equiv1/w_j\); the remaining equations for \(i\ne j\) express \((P_1)_{ij}\) as \(3v_i s\) times integral elements. Thus \(s/v_j\equiv1\), proving (3) even for the label 0.

## 3. The length and the high-letter test

Two invariants of independent row and column scalings are
\[
 Z_{**}(Z^{-1})_{**},\qquad
                  \frac{Z_{ij} Z_{**}}{ Z_{i*} Z_{*j}} .
\]
All entries of Z are nonzero by anchor §2. One has
\[
     v_3(Z_{**})=0,\qquad v_3((Z^{-1})_{**})=-(m-1).             \tag{4}
\]
For the first assertion in the original color basis the two limiting small columns are proportional to \(B^{-h}{\bf1}, B^{-t}{\bf1}\) with proportionality units. For \(m=1\), \(Z_{**}\) modulo 3 is therefore a unit multiple of \(\sum_c B_c^{e_1-h-t}\), nonzero by setting z to zero. For \(m\ge2\), use \(R\equiv N\). Both exterior effective exponents \(e_1-h,e_m-t\) are nonzero. For any nonzero integer e the lowest z power in \(NB^e{\bf1}\bmod3\) is \(3^{v_3(e)}\) with nonzero coefficient proportional to \((0,-1,1,0)\), by Frobenius, also for negative e. Internal \(NB^{e_j}N\) begin with identity on the complement, and the squared norm of this vector is 2. This proves nonvanishing. In the inverse, every \(R^{-1}\) contributes order \(-1\) on the small mode only. The extreme small row of \(P_t^{-1}\) reduces to the small coordinate row and likewise for \(P_h^{-1}\). Each \(B^{-e_j}_{**}\) is a unit as its reduction is nonzero at z=0. This proves (4), including \(m=1\). Thus m agrees.

Write the inner matrix of (1) as
\[
             R^{d_0}B^{f_1}R^{d_1}\cdots B^{f_L}R^{d_L},       \tag{5}
\]
where \(f_j>0\) are the positive letters, \(d_0,d_L\) are the numbers of leading and trailing zeroes, and \(d_j\ge1\) for \(0<j<L\) are successive positive-site distances. Then \(\sum d_j=m-1\); when \(L=0\) there is just \(R^{m-1}\). All \(Z_{i*}/v_i, Z_{*j}/v_j, Z_{ij}/(v_i v_j)\) for distinct \(i,j\in I\) are integral, by (2),(3) and expansion into paths.

On the binary target
\[
                         Z_{ij}/(v_i v_j)\equiv0\quad(i\ne j\in I).
\]
Indeed a direct label change in I costs 3 and any visit to the small label must cross a positive-length gap or an exterior factor of order at least one. This latter assertion includes the case of a boundary letter B: a small label between that letter and the boundary eigenvector incurs the factor \((P_1)_{*i}\) or is forbidden by \(P_0\). Further, \(Z_{i*}/v_i\) and \(Z_{*j}/v_j\) are units on the target: for \(L\ge1\) their reductions are
\[
      (2t-1) w_i^{L-1},\qquad (2h-1) w_j^{L-1}
\]
respectively, by (2),(3) and the positive spacing at an end of type 1. With no positive letter use (3) directly; both neighboring phases must be 1. The second invariant in (4)'s preceding display and the proved integrality give the same zero reductions of the normalized off-diagonals on the rival.

We show that a high letter in (5) makes this impossible using the row \(i=0\) and the two columns \(j=+,-\). Set \(C=B-I\). Modulo 3 one has \(C^3=z^2 C\) in every integral basis, by the original diagonal entries. With the division by \(v_0\) made first,
\[
 \frac{(C^k)_{0j}}{v_0 v_j}\equiv
 \begin{cases}
       0&k=1,\\
       z^{k-2}&k\ge2\text{ even},\\
       z^{k-3}(w_j-1)&k\ge3\text{ odd}.
 \end{cases}                                                    \tag{6}
\]
Indeed split off the first C: the only surviving intermediate label is \(*\), with factor \(-1\) after dividing by \(v_0\); the 0 diagonal is zero modulo 3 and the other labels cost 3. The remaining powers of C can now be reduced before division by the unit \(v_j\), giving (6).

Consequently the row vector \(\theta_f=((B^f)_{0j}/v_0)_{j=+,-}\bmod3\) vanishes for \(f=1\), and for \(f\ge2\) is polynomial of degree exactly \(f-1\) in z, with nonzero leading vector. Here \(v_\pm\bmod3\) are nonzero constant multiples of z. The active two-by-two block \(M_f=((B^f)_{ij})_{i,j=+,-}\bmod3\) has degree f with invertible leading coefficient. Indeed it is the compression of the diagonal matrix with extreme leading entries \(0,(-1)^f,1,0\) to the plane in §2, whose two-coordinate action is \(\left(\begin{smallmatrix}0&-1\\-(-1)^f&0\end{smallmatrix}\right)\). The zero-label diagonal of \(B^f\) is 1 modulo 3.

In (5), all internal visits to \(*\) cost at least one factor 3; the same holds for the exterior column corrections in (3). A second crossing to or from 0 incurs another \(v_0\). Thus the normalized row reduced modulo 3 is exactly
\[
               \sum_{j=1}^L \theta_{f_j} M_{f_{j+1}}\cdots M_{f_L}.
\]
If any \(f_j\ge2\), the earliest such j contributes strictly highest degree, \(\sum_{k\ge j}f_k-1\), with nonzero leading coefficient. This contradicts the two required zeros. Therefore the rival is binary.

## 4. Counting the ones

If \(m=1\), the neighboring phases and the binary boundary restrictions now specify the letter. Assume \(m>1\). For either binary word,
\[
 Z_{ii}\equiv w_i^L,\qquad
 Z_{**}\equiv (2h-1)(2t-1)
                   \sum_{j=+,-}v_j^2 w_j^{L-2}.
\]
For the second identity both ends contribute a factor \(-v_j\) at an initial or final B, and \(v_j/w_j\) instead at a phase-1 boundary with a nonzero gap; the intervening factors are unswitched. With \(L=0\) both ends are of the latter kind and the positive total gap kills the all-small path. Thus for \(i,j=+,-\) in either order, including the analogous exterior entry formulas in §3,
\[
               \frac{Z_{ii}Z_{**}}{Z_{i*}Z_{*i}}
                       \equiv 1+(w_j/w_i)^{L-2}.
\]
The ratio \(w_j/w_i\) is nonconstant. This determines L exactly. The case \(L=0\) is finished.

## 5. All gap digits from three mode ratios

Now \(L\ge1,\ D=\sum d_k=m-1\) agree. The two exterior gaps are positive exactly when their corresponding phase is 1; otherwise they are fixed at zero. Give gaps the effective indices
\[
              b_k=d_k+[k=0\text{ or }k=L].
\]
For every distinct ordered pair \(i,j\in I\) compare the invariant
\[
   \mathcal R_{ij}=\frac{Z_{ij}Z_{*i}}{Z_{ii}Z_{*j}v_i^2}
      =\frac{Z_{ij}}{v_i v_j}
           \frac{Z_{*i}/v_i}{Z_{ii}(Z_{*j}/v_j)} .              \tag{7}
\]
In particular we are not discarding the pairs with \(i=0\). For \(m_0\ge1\) suppose the two candidates agree on all indicators \([b_k<m_0]\) and their values whenever smaller, and
\(d_k\equiv d'_k\bmod3^{m_0-2}\) for \(m_0\ge2\). The hypotheses hold initially for \(m_0=1\). Set
\[
 z_k=\Delta[b_k=m_0],\quad Z_0(y)=\sum_{k=0}^L z_k y^{k-1}.
\]
For \(m_0\ge2\) let
\[
       S_k=3^{2-m_0}\sum_{l=0}^k\Delta d_l,\quad
       A(y)=\sum_{k=0}^{L-1}S_k y^k,\qquad
       U(y)=\sum_{k=1,\ d_k=1}^{L-1}S_{k-1} y^{k-1};
\]
for \(m_0=1\) put \(A=U=0\). Use \(\Delta\) for target minus rival throughout. All these polynomials (one Laurent) are reduced modulo three. With \(y=w_i/w_j\), we claim the next comparison is
\[
 \frac{\Delta\mathcal R_{ij}}{3^{m_0}}
 \equiv-\frac{1}{w_i w_j}
   \left((1-y)w_j^2 A(y)+(1-y)w_j U(y)
                           +(-1)^{m_0+1}Z_0(y)\right).          \tag{8}
\]

Here are details. Put \(n=m_0\) temporarily. The exposure in \(Z_{ij}/(v_i v_j)\) starts at order one. For a fixed path on the nonsmall labels, changing the gaps in its factors \(r_l^{d_k}\) changes the product by a multiple of \(3^{n-1}\) if \(n\ge2\). More precisely, on a path using i on a prefix and j thereafter, with prefix length difference \(3^{n-2}S_k\), the difference divided by \(3^{n-1}\) reduces to
\[
              S_k(w_j-w_i)
\]
by the binomial theorem, \(r_i-r_j=3(W_j-W_i)\), and the fixed total. This also holds if both paths omit the same unchanged gap.

Expand each interior B via (2) into diagonal W and the correction \(-3v v^\top\) on I, and include its two small entries. In (3) the off-diagonal corrections among I have order at least one after removing the couplings. All contributions to the normalized off-diagonal difference through order n are as follows.

* A single correction \(-3v_i v_j\) at slot \(k+1\) gives after division by \(3^n\)
\[
         -(w_j-w_i)S_k w_i^k w_j^{L-1-k},\quad 0\le k<L .
\]
A single boundary change among I has no difference, since the remaining powers use one label and fixed total.
* A visit to the small mode at an internal gap k of fixed length one gives
\[
         -(w_j-w_i) S_{k-1} w_i^{k-1}w_j^{L-k-1}.
\]
This uses \(\xi/3\equiv-1\). Both this and the preceding item are omitted at \(n=1\).
* A changing small gap with effective index n gives
\[
                      (-1)^n z_k w_i^{k-1}w_j^{L-k-1}.
\]
For an internal gap this uses \(\xi^n\). At a boundary of type 1, a single extra factor \(3v_l/w_l\) arises from the small row in (3), and one factor \(-v_{l'}\) from the end B. This accounts exactly for the extra effective step and the exponents \(k-1=-1\) or \(L-k-1=-1\) there. At a type 0 boundary the gap is fixed.

All other terms have either at least two order-one costs together with variation of order \(n-1\), or a changing small gap of cost at least n plus an additional cost. For example a consecutive string of small internal gaps adds all their lengths, since the intervening B diagonal is integral. Every crossing supplies the couplings required for the normalization, even for label 0.

Finally \(Z_{ii}\) has difference of order at least n by the same counting, since the no-cost term uses only the fixed total. The ratio of \(Z_{*i}/v_i\) to \(Z_{*j}/v_j\) also has difference of order at least n. For a type 0 initial boundary the no-cost term passes immediately through the first B, then remains on the indicated label. For type 1 it starts at the nonsmall coordinate of the initial small column in (3). In each case that term again uses fixed total. The only possible extra effect of order \(n-1\) occurs for type 1 when the **initial** small gap changes at length \(n-1\), since the row is already small. The resulting difference divided by \(3^{n-1}\) is
\((-1)^n z_0 w_i^{L-1}\) for \(Z_{*i}/v_i\), by switching at the first B. Relative to its unit reduction \(w_i^{L-1}\) this is independent of i and cancels from the ratio. For \(n=1\) the residue formula alone suffices. These estimates justify replacing the last factor of (7) by its reduction \(1/(w_i w_j^{L-1})\) in the difference. Adding the three contributions proves (8).

Now (8) vanishes by hypothesis. Each of the three pairs below gives a nonconstant y, so the identity can be read over the **same rational-function field** in an indeterminate y:
\[
 \begin{array}{c|c}
 (i,j)& w_j\ \text{expressed in }y\\\hline
 (+,0)&1\\
 (0,+)&1/y\\
 (+,-)&2/(1+y).
 \end{array}
\]
Thus the polynomial of degree at most two in \(w_j\) in (8) vanishes at three distinct arguments. We obtain \(Z_0=A=U=0\). Each indicator difference is in \(\{-1,0,1\}\), hence vanishes exactly. For \(n\ge2\), all prefix differences \(S_k\) vanish modulo three, including \(S_L=0\) by total length, proving \(d_k\equiv d'_k\bmod3^{n-1}\) at every gap. This advances both induction hypotheses. Continuing gives all the actual gaps, hence the entire ordered binary corridor. This proves the theorem.

**Replay.** corridor.py evaluates the two physical endpoint eigenbases and complete intervening word directly modulo \(3^{32}\) over the Gaussian integers, at \(z=1+\mathrm i\). It checks (8) for 1,536 ordered mode comparisons, all four endpoint combinations, and digit levels one through eight. The proof uses the rational-function identities, not an extrapolation from these tests.
