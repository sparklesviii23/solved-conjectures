# The normalized switch expansion and asymmetric return words

This extends dec14-caterpillar-returns.md. Here and below the endpoints have the **same** type H,H or V,V. The hypotheses on internal motifs, growth of long lengths, and the unrestricted rival remain exactly as in returns.md. Use the scalar direction grouping and its total direction T, with all long-run directions positive integers. The theorem here is that if the unit direction step path is **not palindromic**, the grouped identity already implies equality of the entire words up to reversal. The switch expansion also gives the necessary laws for the palindromic case.

## 1. Normal form

Use superscripts \(+,-\) for the two readings, primes for the rival. All mode labels i,j,k here are negative, with \(\alpha_i,C_i,d_{ij},h_{ij}\) from duoinverse §1. Endpoint projections are \(E_i\) on both ends, each order one, with leading coefficients proportional to \(\sqrt{C_i}\). For a direct join in either orientation write W for the local transition H or its transpose; for a return write W for J in returns.md. Put
\[
 G_i=\prod_{\rm runs}\lambda_{h,i}^{D}
               \prod_{\rm cuts}W_{ii},
\]
D denoting the true run length. These products are identical for the two words and both readings: phases have equal total true lengths separately and all join counts agree, with equal diagonals on opposite direct turns.

For an oriented cut u put
\[
 L_{ij}(u)=\prod_{\rm earlier\ runs}(\lambda_{h,i}/\lambda_{h,j})^D
       \prod_{v<u}W_{ii}(v)/W_{jj}(v)
             \sqrt{W_{ii}(u)/W_{jj}(u)},\qquad
 F_{ij}(u)=\frac{W_{ij}(u)L_{ij}(u)}
 {z h_{ij}\sqrt{W_{ii}(u)W_{jj}(u)}}.
\]
All square roots of series here start at 1. Extend F by zero on noncuts. Reversal gives exactly
\[
 F^-_{ij}(T-u)=-(G_i/G_j)F^+_{ji}(u).
\]
An assignment starting at i and ending at l has amplitude
\[
 E_iE_l G_l\prod_{(u,j,k)} z h_{jk}F_{jk}(u),                 \tag{1}
\]
where the product is over its switches from mode j to k at u. This is just telescoping; the definition uses half the current diagonal to make reversal simple. Zero values on noncuts allow the sums to run over arbitrary integral mass compositions. The three-run assignment \(i,j,k\) of positive masses \(u,v,w\) has amplitude
\[
 E_i E_k G_j z^2 h_{ij}h_{kj} F^+_{ij}(u)F^-_{kj}(w).
\]

Write \(S=(F^++F^-)/2,\ D=(F^+-F^-)/2\) for arrays (D here no longer denotes a length). Set
\[
 A=\operatorname{ord}(F^+-F'^{-}),\qquad
 B=\operatorname{ord}(F^+-F'^{+}),
\]
where order is the minimum over all entries. If either order is infinite the oriented words coincide, as proved by the local expansion below. Otherwise put \(U=[z^A](F^+-F'^{-}),\ V=[z^B](F^+-F'^{+})\). Then
\[
 \operatorname{ord}(S-S')\ge A+B+1,\quad
 \sum_{\mathrm{orders}\ i,j,k}
   \frac{U_{ij}(u)V_{kj}(w)+V_{ij}(u)U_{kj}(w)}
        {d_{ij}d_{kj}}=0,\qquad u+v+w=T.                       \tag{2}
\]
The masses in this sum travel with their three distinct labels, and all six orders occur even with repeated masses. Indeed \(D+D'=O(z^A),D-D'=O(z^B)\) by the reversal rule. Differences of any products with even numbers of D factors have order at least \(\min(A+B,\operatorname{ord}(S-S'))\), by pairing D factors and polarizing. Average (1) over both readings, so only even numbers of D occur. In the two-label comparison of masses \(u,T-u\), dividing by \(E_i E_j G_j z h_{ij}\), the one-switch terms sum to \(2 S_{ij}(u)\). All longer terms have at least one further power of z; taking the minimum over entries proves the bound. Now U,V are also the corresponding leading coefficients of \(D+D',D-D'\). In the three-label comparison at order \(4+A+B\) only two switches can contribute a difference. Pair the two opposite orders using the displayed three-run amplitude. The factors after removing the two denominators have common leading multiplier proportional to \(C_i C_j C_k\); this proves (2).

## 2. Local jets and direction recovery

As in returns.md, X and Z are the true cumulative slope and site count through a cut, counting one of a return's two sites. The slope of letter h is \(a_h=1-h/3\). Define Y so that
\[
 \log L_{ij}(u)=d_{ij}X_u z+c_{ij} Y_u z^2+O(z^3),
 \qquad c_{ij}=C_i-C_j .
\]
Here Y has site contributions \(b^*_h=-1,188/9,383/9\) for \(h=0,1,2\), with an additional \(-2/3\) per return. A cut return contributes half. There is also a fixed direct-diagonal correction per earlier direct join and half at the current direct join. Equivalently write that correction outside \(c_{ij}Y\); it cancels from all comparisons below with fixed direction steps.

The local expansions needed are
\[
\begin{array}{ll}
\text{direct:}& F_{ij}=s(1+t_{s,ij} z+\cdots)L_{ij},\\
\text{return:}& F_{ij}=(d_{ij}\rho z+c_{ij}\kappa z^2+\cdots)L_{ij},
\end{array}
\quad
\begin{array}{c|rr}
 (h,c)&\rho&\kappa\\\hline
 (0,1)&-2&1016/9\\
 (1,0)&4/3&-1888/9\\
 (1,2)&-28/9&6016/27
\end{array}                                                     \tag{3}
\]
For \(\alpha_i=0\), \(d_{ij}t_{s,ij}/c_{ij}=-293/3,-102\) respectively for \(s=+1,-1\). One has \(t_{s,ji}=t_{-s,ij}\). These are low-degree algebraic computations; for a short exact replay run returnasym.py over \(\mathbb Q(\sqrt5)\). More explicitly, lift \(w=-\frac{1+\lambda}{z}\) by
\[
 v_c=z/(g_c-1-zw),\qquad
 \sum v_c+3z/(1+zw)=0,\qquad
 w(0)=a_h\alpha_i .
\]
For degrees 1 through 3 subtract the residual coefficient times \(a_h^2 C_i\) from the corresponding coefficient of w. The vector divided by \(\mathrm i\sqrt{C_i}\) is
\(v\sqrt{(1+zw)/(C_i\sum g_c v_c^2)}\) with square root starting at \(a_h\). Substitute in W, then in \(W_{ij}/\sqrt{W_{ii}W_{jj}}\); the displayed coefficients use this normalization, not the unnormalized J. All \(a_h\) used here are positive.

Thus the first three oriented coefficients of F determine the oriented word. They give all direct turns, their X values and every return type, then every return X. From successive X values (including zero and the common total) subtract the known half-returns and divide by the phase slope, giving each true run length. Hence only \(0\le A,B\le2\) need be considered in a nonisomorphic pair.

The leading direction test of duoinverse §2 is unchanged by (3): \(s_u^++s_u^-\) is determined, and the three-run leading comparison gives duoinverse (5). Thus orient the rival so that \(s=s'\) identically, starting with the common endpoint phase, horizontal or vertical. Put \(x_u=s_u^+-s_u^-=x_{T-u}\). In the rest of this note assume \(x\not\equiv0\); then \(A=0,B\ge1\).

## 3. The first derivative

Suppose \(B=1\), put \(\delta_u=\Delta(s_u X_u+\rho_u)\), with \(\Delta\) denoting original minus rival, and use zero for \(\rho\) off returns. Thus \(U_{ij}=x,\ V_{ij}=d_{ij}\delta\). As in returns.md §2 one obtains
\[
 \delta_{T-u}=-\delta_u,\qquad
 \delta_u\ne0\ \Longrightarrow\ x_{u+j}=x_j\quad(0<j<T-u).
                                                               \tag{4}
\]
Also the full relative order-two equation at two labels, with
\(N_v=\sum_{l-k=v}(s_k\delta_l-\delta_k s_l)\), is
\[
 [z^2]\Delta(F_{ij}^+(u)+F_{ij}^-(u))-C_j N_u+C_i N_{T-u}=0,
 \quad N_{T-u}=-x_u\sum_{k<u}\delta_k,\quad
       N_u=-x_u\sum_{k\le u}\delta_k.                          \tag{5}
\]
Indeed the two-switch interference is computed in returns.md §2; the normalization in (1) gives the same leading difference and the terms with more switches use only known turns. The two sums follow by (4) and reflection.

Choose n minimal with nonzero \(\delta_n\). Then \(n<T/2\). Let \(f(j)\) be the difference of the two horizontal indicators at step j. Thus \(f(1)=0,\ x_j=f(j)-f(j+1)\), and (4) gives \(f(n+j)=f(n+1)+f(j)\) for \(1\le j\le T-n\). Taking \(j=n+1\) yields \(f(n+1)=0\), since values have absolute value at most one.

First suppose \(x_n\ne0\). Exactly one orientation turns, the other is already in the resulting phase. Name the turning orientation first. All earlier return types are fixed in each orientation because the corresponding \(\delta\)'s vanish, and all earlier direct X's agree in order. Return positions within the same-phase portions may vary but have no effect on later cumulative turn slopes or curvatures. At n the change in X on the turning side is therefore an integral multiple of the incoming slope. It must compensate the change in \(\rho\) on the other side by (4). A horizontal-to-vertical turn is impossible as the three nonzero absolute changes of a vertical marker are \(4/3,28/9,40/9\), none integral. Thus \(s_n=x_n=-1\) and the other side adds or removes a horizontal return; write p for the change in its indicator. Then
\[
 \Delta X_n=-2p,\quad\delta_n=2p,\quad
 \Delta Y_n=(94/3)\Delta X_n,\quad N_n=2p,\quad N_{T-n}=0.
\]
Take \(\alpha_i=0\), antisymmetrize (5) in i,j and divide by \(2c_{ij}\). The terms with \(d_{ij}^2\) cancel. By (3) the result is
\[
 \left[2(94/3-599/6)+1016/9+1\right]p=0,
\]
impossible. Thus \(x_n=0\).

Now let h be the first nonzero x. Necessarily \(h<n\), since if \(h>n\) then \(x_h=x_{h-n}=0\). Set \(v=n+h\). By (4), \(x_v=x_h=\pm1\). No \(\delta_j\) can be nonzero for \(n<j<v\), since then \(x_v=x_{v-j}=0\). Also \(\delta_v=0\): if \(v<T/2\), nonvanishing would imply \(f(v+1)=0\) as before, whereas \(f(v)=f(h)=0\) and \(x_v\ne0\); for \(v\ge T/2\) use reflection and the previous exclusions (including \(x_n=0\)). Thus precisely one orientation turns at v, and \(N_v=N_{T-v}=-x_v\delta_n\). Antisymmetrizing (5) at v now gives
\[
                     |\Delta Y_v|=|\delta_n|                   \tag{6}
\]
on the turning orientation; any fixed-type return on the other side contributes only a term symmetric in i,j.

Consider this orientation. At n the two phases agree between the readings before and after the cut, so either both turn in the same way or neither turns. In the first case the change of X at n has magnitude \(|\delta_n|\); it is canceled on the next segment of opposite phase, since all later direct X's through v agree. Every return type is unchanged through v. Therefore at v the curvature change has magnitude
\((94/3+1)|\delta_n|\), contradicting (6). In the second case the return type changes at n, with all other types fixed through v. Its extra slope must be canceled by changing the integral count of ordinary sites in that phase before the next direct turn. In the horizontal phase the slope change is \(4/3\) in magnitude and cannot be so canceled. In the vertical phase the curvature changes after cancellation are
\[
  2b_c^*-2/3-2a_c(94/3)
         =-196/3,\ 572/9 \quad(c=0,2)
\]
or their difference, up to sign. All are too large for (6). This finishes exclusion of \(B=1\).

## 4. The second derivative

For \(B=2\) all ordered turn X's and return types agree. Thus the only changes can occur at returns and \(V_{ij}(u)=d_{ij}^2\zeta_u\), where \(\zeta_u=\rho_u\Delta X_u\) there and zero elsewhere. The bound on \(S-S'\) in (2) gives \(\zeta_{T-u}=\zeta_u\) and both orientations must be returns at any nonzero \(\zeta_u\); hence \(\zeta_u x_u=0\).

At masses u,v,w, the three-label equation in (2) is, up to a common factor,
\[
 \sum_{\rm cyc}\zeta_u\left(
     \frac{\alpha_i-\alpha_j}{\alpha_k-\alpha_j}x_w+
     \frac{\alpha_i-\alpha_k}{\alpha_j-\alpha_k}x_v\right)=0 .
\]
The two fractions add to 1. Averaging over label permutations, then subtracting the average, gives respectively
\[
 \sum_{\rm cyc}\zeta_u(x_v+x_w)=0,\qquad
 \zeta_u(x_w-x_v)=\zeta_v(x_u-x_w)=\zeta_w(x_v-x_u):
\]
the centered first fractions form cyclic permutations of \((3/2,0,-3/2)\) up to overall sign. Choose nonzero \(\zeta_u,x_v\) with both indices at most \(T/2\) by symmetry. They are distinct, hence \(u+v<T\). The second relation implies \(x_w=x_v\ne0\) since \(\zeta_v=0\), and hence \(\zeta_w=0\). This contradicts the first relation. Consequently all true lengths agree in order. This proves the asymmetric-direction theorem.
