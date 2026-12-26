# The wrapping property for all equal finite defect indices

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-18-benhida-2010/report) · Result from the literature

## Abstract

Let $T$ be a contraction whose two defect indices are equal and finite. The numerical ranges of its unitary dilations on the prescribed enlarged space form a compact family after closure. The wrapping theorem of Bercovici and Timotin permits separation by supporting half-planes. Compression gives the reverse inclusion. Together these steps identify the intersection with the closed numerical range of $T$.

## Introduction

### The problem

A contraction can be studied by placing it inside a larger unitary operator. The wrapping question asks how closely the numerical ranges of these larger operators surround the original range. A theorem of Bercovici and Timotin gives the answer when the two defect spaces have the same finite dimension.

### Method

Compression places the numerical range inside every larger range. For the reverse inclusion it suffices to exclude one exterior point at a time. A separating line specifies the dilation needed for that point.

## Statement of the problem

Benhida–Gorkin–Timotin Conjecture 6.1 asks whether for each open half-plane containing $C=\overline{W(T)}$ there is a unitary $N$-dilation with its whole closed numerical range in that half-plane, where both defect dimensions are $N<\infty$. [Bercovici–Timotin, Theorem 2.4(1)](https://arxiv.org/pdf/1205.2025#page=4) is the supporting-line result, stronger than the intersection equality in (2) that the earlier ledger cited. The argument below verifies the half-plane orientation directly, including degenerate numerical ranges.

## Direct proof

Rotate so the half-plane is $\Re z<b$ and set $s=\max_{z\in C}\Re z$. If $s=1$ any unitary dilation suffices. Otherwise choose $s<c<\min(1,b)$ and $\lambda$ on the unit circle with $\Re\lambda=c$. Let $J:H\to K=H\oplus\mathcal D_T$ be inclusion and $Vx=(Tx,D_Tx)$, where $D_T=(I-T^*T)^{1/2}$ and $\mathcal D_T=\overline{\mathrm{ran}\,D_T}$. This $V$ is isometric. The operator $\lambda I-T$ is invertible since it and its adjoint are bounded below by $c-s$ using their real parts. Thus $\mathrm{ran}(V-\lambda J)$ is the graph of a bounded map from $H$ to $\mathcal D_T$. Its orthogonal complement $M$ has dimension $N$ and the projection $M\to\mathcal D_T$ is bijective (the complement of the graph of $B$ consists of $(-B^*y,y)$).

Define $U(Jx+m)=Vx+\lambda m$ for $m\in M$. The domain sum is direct and all of $K$. Orthogonality to $(V-\lambda J)H$ ensures preservation of all mixed inner products, so $U$ is isometric. Its range contains $M$ and $(V-\lambda J)H$, hence $U$ is unitary. If the spectral projection for $\Re z>c$ were nonzero, a nonzero vector in its range together with $M$ would span an $(N+1)$-dimensional space on which $\Re\langle Uv,v\rangle\ge c\|v\|^2$. Its intersection with $JH$ would contradict $s<c$. Therefore $\overline{W(U)}\subset\{\Re z\le c\}$ as required.

The unitary dilations form a compact family since the off-diagonal column and row factor through the fixed finite defect spaces by the unitary identities, and the remaining corner acts on $\mathbb C^N$. This is a closed bounded subset of a finite-dimensional affine space. The closed numerical range varies continuously in Hausdorff distance by the norm bound. Compression and separation now give the stated intersection equality.

## Relation to earlier work

See [the source](https://arxiv.org/abs/1009.2249), [the prior entry](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-18-benhida-2010) and ledger row 408. Review the derivation against the indicated source statements. See [the source text](https://arxiv.org/pdf/1009.2249).

## References and supporting material

Chafiq Benhida, Pamela Gorkin, Dan Timotin, *Numerical ranges of C0(N) contractions* (2010), [arXiv:1009.2249](https://arxiv.org/abs/1009.2249).

[Problem statement](../problem.md) · [Earlier material](../README.md)
