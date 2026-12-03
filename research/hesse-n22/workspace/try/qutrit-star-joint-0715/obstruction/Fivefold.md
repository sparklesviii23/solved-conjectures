# Every fivefold gap between successive qutrit cost traces passes at 0.715

Let a physical contact tuple have positive traces sorted increasingly. If some successive pair has trace ratio at least five, the tuple admits a projective strategy of nonnegative surplus at \(v=143/200\). All contact weights, geometries, individual cost ranks and numbers of labels on each side of the split are allowed. For \(8/25\le m\le33/50\), the strategy below, under binary failure, has surplus at least \((28015350199/3006592000000)m>0.009m\). The inherited unrestricted tails finish the other values of \(m\). This is a sufficient condition on a dual contact tuple.

Let \(A\) and \(B\) be the nonempty groups below and above the trace gap, let \(L=\max_{i\in A}s_i\), and let \(b=\sum_{B}w_j\). Thus \(s_j\ge5L\) on \(B\). Put \(\alpha=19/200\), \(q=81649/100000<\sqrt{2/3}\), \(\beta=(1-q)/2\), and \(\gamma=1-2\alpha-5\alpha\). If a binary strategy passes, the proof is complete. Otherwise assigning the high ray \(P_j\) to its own label and its orthogonal plane to a low label \(i\) implies
\[
 z_{ij}=\operatorname{tr}(A_iP_j)\le(1-2\alpha)s_i-\alpha s_j\le\gamma L.
\]
Draw the planted normal \(P_j\) with probabilities \(w_j/b\) on \(B\), and assign it to \(j\). Write \(Q_j=I-P_j\). In its orthogonal plane simulate the qubit POVM \(3w_i Q_jP_iQ_j\) at visibility \(q\), preserving every low label. Relabel **every high plane output** to a minimum-trace label. The resulting measurement is a mixture of qutrit projective strategies. The qubit simulator is the same one used in the main archive.

Set \(S=\sum_Bw_jP_j=b\rho\), \(e=\operatorname{tr}\rho^2\), \(x=\lambda_{\max}(\rho)\), and \(k=\max_{z\in\mathrm{spec}(\rho)} z(1+x-2z)\). Define \(d_j=\operatorname{tr}(Q_j S)\); then \(\mathbb E d_j=b(1-e)\). The positive matrix bounding the cost from the high plane satisfies
\[
 \mathbb E[Q_j S Q_j]=b(\rho-2\rho^2+\mathbb E[P_j\rho P_j])
 \preceq b[(1+x)\rho-2\rho^2]\preceq b k I .
\]
The first inequality uses \(P_j\rho P_j\preceq xP_j\).

The normal score is at least \(5\alpha L\), since \(A_jP_j=0\). To compute the low plane score, let \(x_{ij}=\operatorname{tr}(P_iP_j)\). Its exact contribution for label \(i\) is
\[
 3w_i[(\alpha-\beta)(1-x_{ij})s_i+
             (\beta-(1-\beta)x_{ij})z_{ij}].
\]
The complement cost formula follows by expanding \(Q_jP_iQ_j\) and using \(A_iP_i=0\). Its second coefficient is at least \(-q x_{ij}\). Parseval gives \(\sum_Aw_i(1-x_{ij})=2/3-d_j\) and \(\mathbb E\sum_A w_ix_{ij}=1/3-be\).

The total simulated effect of the high reports in the qubit plane is \(3[q Q_jSQ_j+\beta d_j Q_j]\), of trace \(3d_j\). Scoring this effect at the single minimum label gives an average contribution at least \(3m[(\alpha-\beta)\mathbb E d_j-qbk]\). Indeed the expectation of the first matrix is bounded above by \(bkI\), and \(Q_j\preceq I\) in the second. Adding the three contributions cancels the two terms in \(\mathbb E d_j\), leaving
\[
 S_{\rm strategy}\ge
 L[5\alpha-3q\gamma(1/3-be)]+m[2(\alpha-\beta)-3qbk].
\]
The first bracket is positive since \(5\alpha>q\gamma\); replace \(L\) by \(m\). Normalization gives \(1=\sum_iw_i s_i\ge m(1+4b)\). For \(m\ge8/25\) this implies \(b\le17/32\).

It remains to bound \(k-\gamma e\). If its maximizing eigenvalue is \(z=x\), use \(e\ge x^2+(1-x)^2/2\) and complete the square in the resulting quadratic. For a different eigenvalue \(z\), maximize
\[
 z(1+x-2z)-\gamma[x^2+z^2+(1-x-z)^2]
\]
over all real \(x,z\) by completing the two squares. The rational checker proves the quadratic is strictly concave and evaluates both maxima. Substituting their larger value and \(b\le17/32\) proves the stated positive margin. No geometry discretization or fit enters the proof.

[Exact scalar verifier](fivefold.py) · [Projection and inherited qubit visibility](../../qutrit-075/independent/Independent.md)
