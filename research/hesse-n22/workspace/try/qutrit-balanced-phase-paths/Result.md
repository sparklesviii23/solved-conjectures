# Arbitrary balanced phase laws on two qutrit coordinate planes

**Exact theorem.** Fix finite probability vectors \(p,q\) and unit complex numbers \(z_i,w_j\) with \(\sum_i p_i z_i=\sum_j q_j w_j=0\). For \(0\le B,D\le1,\ T,U\ge0,\ T+U\le1\), consider the effects
\[
 G_i=p_i[\sqrt B\,e_0+\bar z_i\sqrt T\,e_1],\qquad
 H_j=q_j[\sqrt U\,e_1+\bar w_j\sqrt D\,e_2],
\]
together with \((1-B)[e_0],(1-T-U)[e_1],(1-D)[e_2]\). Here \([v]=vv^*\), without a normalization step. The effects sum to identity. Under \(D_v(E)=vE+(1-v)\operatorname{tr}(E)I/3\) this POVM is projective-simulable at
\[
                          v=797/1000>v_H .
\]
This theorem allows arbitrary numbers of phases, spacings and probabilities. Each group has a common latitude. The earlier [regular phase path theorem](../qutrit-path-measurements/Result.md) gives a higher visibility for its narrower domain. The unrestricted Hesse theorem remains open.

## Reduction and target

Treat the two groups and each nonzero axis remainder as separate groups. A dependence among their diagonal sums permits scaling whole groups in a real direction of zero total sum. The two endpoints with nonnegative scales each remove a group and interpolate to the initial POVM, since a dependence on nonzero positive sums has both signs. The form of each retained group is preserved. Thus at most three groups suffice. With no phase groups the claim is immediate. With just one phase group the isolated axis can be split into a zero-coherence second phase group, then merged after simulation.

If both phase groups are present, there is at most one axis. By reversing the path if necessary the parameters \((B,T,U,D)\) have one of the forms
\[
 \text{end}\ (x,y,1-y,1),\quad 0\le x,y\le1,\qquad
 \text{middle}\ (1,x,y,1),\quad 0\le x\le y,\ x+y\le1 .
\]
A zero remainder label may be added when needed. A template will give the same diagonal vector \(P\) times \(p_i\) for each \(G_i\), and \(Q\) times \(q_j\) for each \(H_j\). Its only upper off-diagonal entries are \(p_i z_i F\) in position 01 and \(q_j w_j J\) in position 12 respectively. The remaining label receives the residual diagonal. The nine real entries record mass one, \(P,Q,F,J\). The target has
\[
 \begin{aligned}
 P&=v(B,T,0)+(1-v)(B+T)\mathbf1/3,\quad F=v\sqrt{BT},\\
 Q&=v(0,U,D)+(1-v)(U+D)\mathbf1/3,\quad J=v\sqrt{DU}.
 \end{aligned}
\]
Excess coherence in either group may be discarded by independently replacing a reported label by a fresh draw from the appropriate probability vector. This keeps its diagonal entries and removes the off-diagonal by the zero phase mean.

## Basis templates

Suppose \(g,h\) columns go to the two groups, \(g+h\le3\), with summed diagonals \(P,Q\). Entries are nonnegative, \(P+Q\le\mathbf1\), with sums \(g,h\). We explain the rule for \(G\). For \(H\) reverse the coordinates and conjugate the phases.

1. With no column the coherence is zero. With one column it is \(\sqrt{P_0P_1}\). If each group gets one column, the orthogonality condition is that the three lengths \(\sqrt{P_i Q_i}\) form a triangle, possibly degenerate. The verifier checks the squared area criterion. Choose columns satisfying it and complete to a basis. Choose fixed row phases making the two desired coherences nonnegative. Draw the labels independently and multiply the endpoint rows by \(z_i,\bar w_j\). Each assigned label then has the asserted conditional entries by the zero mean of the other phase. A missing group can be replaced in the randomization by an independent fair sign. Unassigned columns go to the remaining label.

2. With two columns write \((a,b,c)=\mathbf1-P\), so \(a+b+c=1\). Write \(A=\sqrt{ab}, L=\sqrt c\). The third column is
\[
             (-\sqrt a\,\gamma,\sqrt b,\sqrt c\,\bar\eta)^t ,
\]
where \(\eta\) is the independent phase of the \(H\) label if \(h=1\), otherwise a fair sign. Before applying the diagonal phases, let \(n=(-\sqrt a,\sqrt b,\sqrt c)^t\), and let \(Kx=n\times x\). On the orthogonal plane the two rank-one orthogonal projectors are
\[
             (I-nn^t\mp i\sigma K)/2,\qquad \sigma\in\{-1,1\}.
\]
Indeed \(K^t=-K,\ K^2=nn^t-I\). After applying the phases, each has diagonal \(P/2\), with upper 01 entries \((A\pm i\sigma L)\gamma/2\). The other off-diagonals vanish upon averaging over \(\eta\). The [pair construction](../qutrit-circular-jung/Result.md) at tilt \(A/L\) gives the desired conditional 01 entries with coherence \(L\) times its certified factor. Its condition \(\mathbb E\gamma=0\) kills the unwanted entries on the third column, whose assigned 12 coherence is \(\sqrt{bc}\). A separate option is to assign both columns to the same random label \(i\) with law \(p\) and set \(\gamma=z_i\). This gives coherence \(A\), including when \(L=0\). Thus the available lower bound is
\[
 \max\left(\sqrt{ab},\sqrt{3c}/2,\ \{F_\ell\sqrt c:ab\ge c\tau_\ell^2\}\right).
\]

3. With three columns \(P=\mathbf1\). Use the two-column construction with \(a=b=0,c=1\), then give the third column an independent group label. This gives coherence \(\sqrt3/2\).

These statements specify actual basis distributions. All auxiliary phase laws can be taken finite.

## Exact verification

The certificate uses the piecewise affine upper bound \(\min_{k\in K}(kB+T/k)/2\) for \(\sqrt{BT}\) and the analogous bound for \(\sqrt{DU}\). All \(k\) are positive rational knots in [path.json.gz](path.json.gz). For ordered knots, only adjacent lines exchange activity, at \(T=k_i k_{i+1}B\) or \(U=k_i k_{i+1}D\). The parameter domains split into polygons on each of which the enlarged target at fixed visibility is affine. Interpolate mixtures at their vertices and discard excess coherence. At any vertex reaching a higher visibility for the enlarged target, interpolate with visibility zero using the trace proportions of the target as classical output probabilities.

[verify.py](verify.py) first verifies the tilted pairs. It then uses the earlier [rational linear solver](../qutrit-path-measurements/check.py) with the above coherence bounds and threshold. The [exact log](exact.log) records all 1,216 end vertices and 348 middle vertices. The [second check](audit.log) clips the polygons separately and builds integer solution vectors by exterior algebra. Neither check uses a floating point linear optimizer. The second check assumes the tilted pair file, checked separately.

~~~sh
python3 -IS ../qutrit-circular-jung/proof.py
python3 -IS ../qutrit-circular-jung/audit.py
python3 -IS verify.py
python3 -IS audit.py
~~~

**Floating point search.** The [initial estimates](probe.log), [coarse fit](draft.log) and [final fit](final.log) came from NumPy and SciPy linear programs. To repeat the search in a separate copy run

~~~sh
export PYTHONPATH=../qutrit-path-measurements
python fit.py
python fit.py .795 12 draft.gz
python final.py
~~~
