# An all-weight theorem for separated qutrit cost traces

At \(v=143/200\), suppose the positive contact traces can be partitioned into nonempty low and high groups \(A,B\), with
\[
 r=41/5,\qquad \min_{j\in B}s_j\ge r\max_{i\in A}s_i .
\]
Then the tuple passes at this visibility, for all its weights and rays. Equivalently, any factor of at least \(8.2\) between consecutive sorted positive traces suffices. Under binary failure, the following explicit projective strategy achieves a surplus greater than \((19/5000)\max s_i\) throughout the remaining trace interval. The unrestricted tails in the main archive cover every other value of \(m\).

Put \(\alpha=(1-v)/3\), \(q=81649/100000<\sqrt{2/3}\), \(\beta=(1-q)/2\), and \(R=3/(1-v)-2\). Write \(a,b\) for the total normalized weights of \(A,B\), \(h=\max s_i\), and \(m=\min s_i\). Binary failure gives \(h\le Rm\) and, for low \(i\) and high \(j\), \(p_{ij}\le 1-2\alpha-\alpha s_j/s_i\le\gamma=1-2\alpha-\alpha r\). Let \(S=\sum_{B}w_jP_j\), \(\lambda=\lambda_{\max}(S)\), \(u\) be a top eigenvector, and \(\delta=b-\lambda\). The cross-group concentration proof gives
\[
 \delta/b\le D=\gamma\max\{2,a/(1/3-b\gamma)\}.
\]
Also \(\lambda\le1/3\) by Parseval. For low \(i\), set \(x_i=\langle u,P_i u\rangle\), \(z_i=\langle u,A_i u\rangle\). Since \(S\succeq\lambda uu^\dagger\), one has \(z_i\le s_i b\gamma/\lambda\). Moreover \(\sum_A w_ix_i=1/3-\lambda\).

Plant \(u\) as one basis column. Give it to a high label \(j\) with \(1-x_j\le\delta/b\), which exists by averaging. Because \(A_j\le s_j(I-P_j)\), its normal surplus divided by \(h\) is at least \((r/R)(\alpha-D)\) if \(D\le\alpha\), and at least \(\alpha-D\) otherwise.

On the perpendicular plane, write \(Q=I-uu^\dagger\) and simulate the qubit POVM with effects \(3w_iQP_iQ\) at the certified qubit visibility \(q\). Their sum is \(Q\). The simulated effects are \(3w_i[q QP_iQ+\beta(1-x_i)Q]\). Keeping a low label \(i\) gives score
\[
 3w_i[(\alpha-\beta)(1-x_i)s_i+(\beta-(1-\beta)x_i)z_i].
\]
This follows from \(A_iP_i=0\). As \(\beta-(1-\beta)x_i\ge-q x_i\), the sum of all low scores divided by \(h\) is at least
\[
 3(\alpha-\beta)(2/3-\delta)/R
 -3q(1/3-\lambda)\gamma/[r(1-D)] .
\]
Here \(\sum_A w_i(1-x_i)=2/3-\delta\), \(m/h\ge1/R\), and the largest low trace is at most \(h/r\).

Relabel every high *plane* report to a minimum-trace label. The sum of those plane effects is \(T=3[q QSQ+\beta\delta Q]\), with \(\operatorname{tr}T=3\delta\) and \(\|T\|_{\rm op}\le3(q+\beta)\delta\) because the two lower eigenvalues of \(S\) sum to \(\delta\). The resulting score is at least \(-3m(q+\beta-\alpha)\delta\). Relabeling affects only the plane outputs. Joining each qubit basis to the fixed normal yields a projective qutrit strategy.

The scalar checker partitions \(b\) into 1,000 closed rational intervals. The normalization gives \((1+(r-1)b)m\le1\le Rm[b+(1-b)/r]\). These inequalities and \(\lambda\le1/3\) permit exact pruning on the middle interval \([801/2500,317/500]\). Each remaining box uses its upper bound on \(D\), its upper bound on \(bD\), and its lower bound on \(b(1-D)\). The guaranteed surplus from the three assignments exceeds \(19h/5000\) on every remaining box.

[Standalone rational scalar check](spectral_plant.py) · [Concentration proof](Obstruction.md) · [Inherited qubit simulator and plane projection](../../qutrit-075/independent/Independent.md)
