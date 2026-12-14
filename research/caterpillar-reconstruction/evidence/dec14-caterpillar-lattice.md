# All sufficiently large inter-pendant spacings, without a common scale

For Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. Partial result; in the stated family even the specialization at \(t=1\) suffices. References are to the companion dec14-caterpillar-*.md notes.

Use the canonical word in A (advance on the nonleaf spine) and B (one pendant leaf). Any tree considered below has \(r+1\) leaves, \(r\ge1\), so its word is
\[
  B A^{d_1} B\cdots B A^{d_r}B,\qquad d_i\ge0.
\]
A zero spacing is permitted on the **rival**. For a star all spacings are zero. The ordinary four-color polynomial is \(F=x^{\mathsf T}(\mathrm{word})\mathbf1\), with
\[
 x_c=q^c,\quad c=0,1,2,3,\qquad D=\operatorname{diag}(x),\quad S=\sum x_c,\qquad
 A=\mathbf1 x^{\mathsf T}-D,\quad B=SI-D .
\]
Write \(M=\sum d_i\). Both r and M are determined by F (five §1).

**Theorem.** Put
\[
 N=2\cdot4^r,\qquad E=48N(50(r+1)+47N),\quad
 R_0=(2r+2)(2r)!\,E,\qquad C_r=R_0(E+1)^r.
\]
If every \(d_i>C_r\), then F distinguishes this tree from **every other caterpillar**, with no restrictions on the rival. Thus arbitrary independent spacings are allowed subject only to a lower bound \(\exp(O(r^2))\). Neither a common divisor nor any upper bound on the spacings is needed.

The central identifiability statement (§§2–6) has no large-parameter hypotheses: arbitrary positive integer directions and arbitrary integer offsets can be recovered up to simultaneous reversal from the spectral sums grouped by direction. Large spacings in §1 are used to obtain those grouped identities from the actual scalar.

## 1. Extracting positive directions

Use tail §1. Let \(\lambda_i\) denote the four roots of the characteristic polynomial of A, \(b_i=P'(\lambda_i)\) its spectral derivatives, and write
\[
 r_i=(1/(\lambda_i+x_c))_c,\quad
 \mu_i=(r_i^{\mathsf T}Dr_i)^{-1},\quad
 P_i=\mu_i r_i r_i^{\mathsf T}D .
\]
The secular equation is \(x^{\mathsf T}r_i=1\); the projector \(P_i\) is also \(\operatorname{adj}(\lambda_i I-A)/b_i\). For a word U put \(K_U(i)=r_i^{\mathsf T}D U\mathbf1\), \(H_U(i)=\mu_i r_i^{\mathsf T}D U r_i\). In particular
\[
 K_B(i)=\lambda_i,\qquad H_i:=H_B(i)=S+\lambda_i-\mu_i,\qquad
 r_i^{\mathsf T}D B r_j=-1\quad (i\ne j).
\]
These follow from \(B=SI+A-\mathbf1 x^{\mathsf T}\).

Given any rival with the same F, at least one rival gap is \(>C_r\) by equality of totals. Some interval \((R,(E+1)R]\), \(R=R_0(E+1)^j,\ 0\le j<r\), contains no rival spacing. Factor the rival as
\(V_0 A^{s_1} V_1\cdots A^{s_k} V_k\), \(k\ge1\), with each \(s_i>(E+1)R\), and all the intervening spacings \(\le R\) inside the V's. Each V starts and ends with B.

Spectrally expand each displayed A power as \(\sum_i\lambda_i^{s_j}P_i\), and do the same for all r gaps of the target. Multiply the difference by \((\prod b_i)^r\). In each of at most N terms the coefficient outside the eigenvalue monomial is polynomial in q and the roots, of weighted degree at most \(50(r+1)R\) (weights 1,3). Indeed the projectors with cleared denominators cost at most \(36r\), since each adjugate replaces its denominator of weight 9, and the other letters and initial vector cost at most \(3(rR+r+2)\). By the minimal dependence bound of tail §1 the exponents in a common minimal linear dependence differ coordinatewise by at most ER. Thus the terms on each support vanish separately. In particular at a given eigenvalue \(\lambda\) the one-mode identity, canceling a common \(\mu\), is
\[
 \lambda^M K_B^2 H_B^{r-1}
 =
 \lambda^{\sum s_i} K_{V_0^{\rm rev}}K_{V_k}
 \prod_{i=1}^{k-1}H_{V_i}.
\]
At \(q=1+3z\), using the root with constant term 3, each K or H has exact 3-adic content equal to its number of B's, as in tail §2: divided by the corresponding power of 3 it reduces to the nonzero normalized F of the same motif. The root has content 1. Thus \(\sum s_i=M\), and all the V's have the form \(B^e\).

In fact every e is 1. Take positive real q sufficiently near but not equal to 1 and the positive eigenvalue \(\lambda\). Put \(W_c=S-x_c\), \(r_c=1/(\lambda+x_c)\) here denoting entries. For the probability distribution \(\pi_c\propto x_c r_c^2\),
\(H_{B^e}=\mathbb E_\pi W^e\ge H_B^e\) with strict inequality for \(e>1\). At an endpoint,
\(K_{B^e}/K_B=\mathbb E_\tau W^{e-1}\), where \(\tau_c\propto x_c r_c W_c\). The density ratio \(\tau_c/\pi_c\) is proportional to \((S-x_c)(\lambda+x_c)\), strictly decreasing in \(x_c\) throughout the range in question since \(S-\lambda-2x\) is near \(-1\). Hence \(\mathbb E_\tau W>\mathbb E_\pi W\) by strict positive covariance, so \(K_{B^e}/K_B>H_B^{e-1}\) for \(e>1\). The one-mode identity precludes any strict inequality, since the B totals agree. All rival spacings are therefore \(>R_0\).

Now re-expand both sides at all r spacings. As above the coefficient bound holds with \(R=1\), so every two terms in the same minimal dependence have exponent vectors differing by at most E. Write each term with index word \(\xi=(\xi_1,\ldots,\xi_r)\in\{1,2,3,4\}^r\) as
\[
 C_\xi \prod_i\lambda_i^{m_i(\xi)},\qquad
 m_i(\xi)=\sum_{j:\xi_j=i}d_j ,
\]
with the rival using \(d'\) instead. The coefficients are independent of the spacings. Impose as linear conditions that all these exponent differences on every minimal dependence stay fixed, and also \(\sum d=\sum d'\). The rows of this system in the \(2r\) variables have entries \(0,\pm1\) and constants bounded by E.

There exists a strictly positive integral solution \((a,a')\) of the **homogeneous** system. Indeed intersect the original affine system with the nonnegative orthant. It is a pointed rational polyhedron whose vertices have every coordinate at most \((2r)!\,E\) by Cramer's rule. In its decomposition as the convex hull of vertices plus its recession cone, the point \((d,d')\) exceeds that bound in every coordinate. Therefore its cone part is strictly positive. The cone is rational, so we can choose such a part rational and scale it to integers. Alternatively one may decompose the homogenized orthant cone into its rays directly as in finite §5.

Set \(\delta=d,\ \delta'=d'\). Give a term the direction weight vector \(w_i=\sum_{j:\xi_j=i}a_j\), or similarly with \(a'\). Every minimal dependence has constant w, by construction. Since every linear relation is a sum of minimal ones, the original equality splits for each fixed w:
\[
 \sum_{\xi:\,w(\xi)=w} C_\xi\prod_j\lambda_{\xi_j}^{\delta_j}
 =
 \sum_{\xi:\,w'(\xi)=w} C_\xi\prod_j\lambda_{\xi_j}^{\delta'_j}.       \tag{1}
\]
The common projector denominator has been canceled. The rest of the proof uses **only** (1), the positivity of the integral a's, and equal totals \(A_*=\sum a_j=\sum a'_j,\ \Delta=\sum\delta_j=\sum\delta'_j\). Even signed integer offsets \(\delta,\delta'\) are allowed in this part.

## 2. A local expansion with three negative modes

The coefficient for a sequence \(\xi\) with t maximal constant runs is
\[
 C_\xi=\lambda_{\xi_1}\lambda_{\xi_r}(-1)^{t-1}
 \prod_{\text{runs}}\mu_{\rm color}
 \prod_{j:\xi_j=\xi_{j+1}} H_{\xi_j}.
\]
Near \(q=1+\epsilon\) the positive eigenvalue tends to 3 and its \(\mu\) tends to 4. The three negative eigenvalues satisfy
\[
 \lambda_i=-1-\alpha_i\epsilon+O(\epsilon^2),\qquad
 \mu_i=c_i\epsilon^2+O(\epsilon^3),\qquad
 \alpha_i\in\{3/2,3/2\pm\sqrt5/2\},\quad c_i\in\{9/80,1/10,1/10\}
\]
in corresponding order. Indeed in the secular equation, multiply by \(\epsilon\) and substitute \(\lambda=-1-\alpha\epsilon\). The three limiting roots are simple critical points of \(Q(x)=\prod_{c=0}^3(x-c)\). Also \(c_i=1/\sum_c(c-\alpha_i)^{-2}=-Q(\alpha_i)/Q''(\alpha_i)\). Thus all branches and the normalized factors are analytic.

For a negative mode write
\[
 \ell_i=\log(-\lambda_i),\qquad g_i=\log(H_i/3)+\ell_i/3 .
\]
Then
\[
 \ell_i'(0)=\alpha_i,\quad
 g_i'(0)=2,\quad
 g_i-g_j=B_{ij}\epsilon^2+O(\epsilon^3),\quad
 3B_{ij}=\theta(c_i-c_j),\qquad \theta=197/3.             \tag{2}
\]
To verify the last coefficient, \(3[\epsilon^2]g_i=4-c_i-(6-\alpha_i)^2/6-\alpha_i^2/2\); the unknown second coefficient of \(\lambda_i\) cancels. Up to an additive constant this is \(-c_i-\tfrac23(\alpha_i-3/2)^2\), giving the displayed ratio.

Write \(T_k=\sum_{j\le k}a_j,\ D_k=\sum_{j\le k}\delta_j,\ X_k=D_k-k/3\), including zero prefixes; use the same notation with primes on the rival. For \(0<u<A_*\) define the multiset of oriented cuts
\[
 \mathcal C_u=\{(k,X_k):T_k=u\}
 \ \uplus\ \{(r-k,X_r-X_k):T_k=A_*-u\}.
\]
There are at most two, including multiplicity at the midpoint. Define
\[
 s_u=|\mathcal C_u|,\quad L_u=\sum_{\mathcal C_u}X,\quad
 K_u=\sum_{\mathcal C_u} k,\quad Z_u=\sum_{\mathcal C_u} X^2,\quad W_u=\sum_{\mathcal C_u} kX.
\]
Here k inside a sum means the first coordinate, not necessarily the original prefix length. Let \(n_u\) count pairs of internal positions \(1\le l<k<r\) with \(T_k-T_l=u\), and \(Q_u\) the sum of \(X_k-X_l\) over these pairs. Write \(\partial\) for original minus rival.

In (1) specify two different negative modes i,j with weights \(u,A_*-u\). Divide by
\(-\lambda_i\lambda_j\mu_i\mu_j H_i^{-1}H_j^{r-1}\lambda_j^\Delta\).
Set \(l=\ell_i-\ell_j,\ g=g_i-g_j\). The two-run assignments contribute
\[
    \sum_{(k,X)\in\mathcal C_u} \exp(lX+gk).
\]
Three-run assignments of type j,i,j contribute
\[
 -\frac{\mu_j\lambda_j}{\lambda_i H_j}
 \sum_{T_k-T_b=u\atop 1\le b<k<r}
   \exp(l(X_k-X_b)+g(k-b)).
\]
Those of type i,j,i have factor \(-\mu_i\lambda_i/(\lambda_j H_i)\) and use the pairs of difference \(A_*-u\), with \(X_k-X_b,k-b\) in the exponent replaced by \(X_r-X_k+X_b,r-k+b\). All remaining terms are \(O(\epsilon^4)\). At orders zero and one this gives
\[
 \partial s_u=\partial L_u=0.
\]
At order two,
\[
 \tfrac12(\alpha_i-\alpha_j)^2\partial Z_u+B_{ij}\partial K_u
       = (c_j\partial n_u+c_i\partial n_{A_*-u})/3.          \tag{3}
\]
Add this equation to the one with i and j interchanged. Comparing the two extremes with a center-extreme pair gives \(\partial Z_u=0\) and \(\partial(n_u+n_{A_*-u})=0\): the squared differences are in ratio 4, while the sums of c's are not. Then (2) in (3) gives
\[
                 \partial n_{A_*-u}=\theta\,\partial K_u.    \tag{4}
\]

## 3. Recovering the direction support

Let \(P(t)=\sum_{1\le k<r}t^{T_k}\), \(P^*=t^{A_*}P(1/t)\), \(S_0=P+P^*\), \(D_0=P-P^*\), and similarly on the rival. The variable t here is a formal position marker, not color usage. Write \(P_u=[t^u]P\), and similarly for other polynomials. Since \(s_u=[t^u]S_0\), \(S_0\) is common. Also \([t^u](PP^*)=n_{A_*-u}\) for \(0<u<A_*\).

Set \(U=(D_0+D'_0)/2,\ V=(D_0-D'_0)/2\). Their coefficients lie in \(\{0,1,-1\}\): when \(s_u=1\) exactly one of U,V has a nonzero coefficient, otherwise both vanish. Both are antisymmetric under reflection. Now
\[
        PP^*-P'P'^*=-UV .
\]
If both U,V are nonzero, their first nonzero degrees \(a,b\) are each \(<A_*/2\), so at \(u=a+b<A_*\) the left coefficient is 1 or \(-1\). This contradicts (4), because \(\partial K_u\) is an integer and \(\theta>1\). Thus \(P=P'\) or \(P=P'^*\). Reverse the rival if necessary (the coefficient formula is reversal invariant), aligning P. This gives the directions in order; also \(K_u,n_u\) now coincide. Since \(s_u\le2\), equality of \(s_u,L_u,Z_u\) means the **unordered X coordinates** in each \(\mathcal C_u\) coincide. In particular their cubic sums coincide.

## 4. Label rigidity on asymmetric support

At order three in the normalized two-negative-mode identity from §2, the terms involving \(s,L,K,Z,\sum X^3\) and the counts n agree. The remaining terms are the cross product \(lg\,kX\) and the linear term inside the three-run sums. Divide by \((\alpha_i-\alpha_j)/3\) to obtain
\[
 3B_{ij}\partial W_u=c_j\partial Q_u-c_i\partial Q_{A_*-u}.
\]
Adding the swapped equation gives \(\partial Q_u=\partial Q_{A_*-u}\); taking distinct c values then gives
\[
                  \partial Q_{A_*-u}=-\theta\,\partial W_u.          \tag{5}
\]

Define \(h_{T_k}=X_k-X'_k=D_k-D'_k\) on internal positions and \(h_u=0\) elsewhere. Since \(L_u\) agrees, \(h_u=h_{A_*-u}\); nonzero h requires both reflected positions present. Let \(H(t)=\sum h_u t^u\), and \(d_u=[t^u]D_0\). By counting the internal cuts preceding a given position from each end,
\[
 \partial W_u=h_u\sum_{v<u} d_v,\qquad
 \partial Q_{A_*-u}=[t^u](H D_0).
\]
For the second formula pair a position v measured from the left with a position w measured from the right, \(v+w=u\): the change in the adjusted interval label is \(P_v h_w-h_v P^*_w\), including the membership indicators.

We also use (1) for all three negative modes with assigned positive weights \(u,v,w\) summing to \(A_*\). For each permutation of the three modes there is at most one three-run realization, by strict increase of the T positions. Its existence and all lengths are already determined by P. Each three-run term has the same nonzero leading coefficient at order six (even sign from two transitions; factors \((-1)^\Delta 3^{r-3}\prod c_i\)). Four or more runs have order at least eight. The order-seven difference is therefore a common factor times a linear combination of the three distinct slopes \(\alpha_i\), with coefficients given by the changes of the total offsets assigned to each mode, summed over the six run orders that are present. The sum of these changes is zero. Permuting the mode labels while keeping their assigned weights permutes the slopes arbitrarily. Hence all three changes are zero, by subtraction. This reasoning includes repeated weights, since the mode labels are still distinct.

For the mode assigned weight u the resulting equation is
\[
            -h_u(d_v+d_w)+h_v d_w+h_w d_v=0 .                 \tag{6}
\]
Indeed its first-run contributions total \(h_u(P^*_v+P^*_w)\), its last-run contributions \(-h_u(P_v+P_w)\), and the two middle-run contributions total \(h_v d_w+h_w d_v\).

Suppose \(D_0,H\) are both nonzero. Let a be the first nonzero position of \(D_0\) and b the first of H. We have \(a<A_*/2,\ b\le A_*/2,\ a+b<A_*\), and \(h_a=d_b=0\). At \(u=a+b\), (5) becomes
\[
       d_a h_b=-\theta h_{a+b}\sum_{v<a+b} d_v .
\]
In particular \(h_{a+b}\ne0\), so \(d_{A_*-a-b}=0\). In (6) take the three weights \(b,a,A_*-a-b\). This gives \(h_{a+b}=h_b\). Canceling that value in the previous equation equates \(d_a=\pm1\) to \(-\theta\) times an integer, impossible. Consequently when the support is not symmetric we have \(H=0\), and all labels agree in order.

## 5. Label rigidity on symmetric support

Now suppose \(P=P^*\). The two orientations at any occupied u have the same first coordinate k. The unordered pairs of X values recovered in §3 therefore give the unordered pairs of true labels \(D_k,\Delta-D_{r-k}\).

Take (1) with the positive mode p and one negative mode i of weight \(0<u<A_*\), the other two absent. Divide by the all-positive amplitude \(\lambda_p^2\mu_p H_p^{r-1}\lambda_p^\Delta\). The order-two coefficient comes only from a single contiguous run of i. Write \(T_0=0,T_r=A_*,\ \gamma_0=\gamma_r=1\), with internal weights \(\gamma_j=4\) for \(0<j<r\). The coefficient is
\[
 \frac{c_i}{36}
 \sum_{0\le l<k\le r\atop T_k-T_l=u}
     \gamma_l \gamma_k\,(-1/3)^{D_k-D_l}.                              \tag{7}
\]
Indeed an interior negative run incurs two transitions and one extra positive run, with factor \(\mu_p\mu_i/9\) to leading order, whereas a run touching a single end has factor \(\mu_i/9\) because \(\lambda_i/\lambda_p\to-1/3\). Negative powers of the nonzero eigenvalues cause no issue.

Form the two polynomials
\[
 L=1+\sum_{1\le k<r}4(-3)^{D_k} t^{T_k},\qquad
 R=1+\sum_{1\le k<r}4(-3)^{\Delta-D_k}t^{A_*-T_k}.
\]
Their sum is known by the unordered pairs. Their product modulo \(t^{A_*}\) is known by (7): at \(A_*-u\) its coefficient is \((-3)^\Delta\) times the sum in (7), and the constant coefficient is 1. Hence the square of \(L-R\) modulo \(t^{A_*}\) is known.

The coefficient of \(L-R\) is zero at u if and only if it is zero at \(A_*-u\), by injectivity of \(e\mapsto(-3)^e\). If the square vanishes modulo \(t^{A_*}\), the only possible unresolved index is \(A_*/2\); the unordered pair there differs at most by global reversal. Otherwise let h be the least nonzero degree of \(L-R\), so \(h<A_*/2\). Both differences have this order and equal leading coefficient up to sign. After a possible reversal choose the same sign. By factoring the difference of squares, \(L-R\) agrees with the rival modulo \(t^{A_*-h}\), recovering both L and R at every degree \(\le A_*/2\). Reflection and the total \(\Delta\) determine all remaining labels. Thus all offsets agree up to simultaneous reversal in this case too.

## 6. Scope and checks

Together §§2–5 prove the grouped identifiability claim, and §1 then gives the theorem. The method does not imply identifiability when the spacing directions cannot all be taken positive. The bound is extremely large. The companion lattice.py tests the local scalar equalities by truncated-series arithmetic, not by evaluating the original theorem's bound.

Expected output `[2910, 1581, 485]`: two-negative, three-negative and mixed grouped checks, respectively, via independent rank-one projectors over the truncated series ring modulo 1009 and eighth powers of the local parameter. These tests include signed offsets.
