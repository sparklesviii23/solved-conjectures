# Exact projective simulation visibility for four-outcome qutrit measurements

[Paper](paper.pdf) · [LaTeX source](paper.tex) · [Run the checks](verify.sh) · [Verification record](verification.txt)

**Status.** Computer-assisted proof draft with an equality classification. The argument combines mathematical proofs with replayable arithmetic certificates. It has not been formalized in a proof assistant.

## Question and result

A qutrit measurement is a list of positive semidefinite matrices $E_i$ on $\mathbb C^3$ summing to the identity. Its visibility $v(E)$ is the largest $V\in[0,1]$ for which the effects
$$
D_V(E_i)=V E_i+\frac{1-V}{3}\operatorname{tr}(E_i)I
$$
can be simulated by randomly choosing an orthonormal basis and assigning each basis column an outcome label. Several columns may have the same label. How small can $v(E)$ be with at most four outcomes?

The [universal bound](angular.md) and [matching example](four.md) give
$$
\min_{E:\,\#\mathrm{outcomes}\le4} v(E)
=V_*=0.8307959729190013731504343690053\ldots .
$$
The [isolating system](four.md) specifies $V_*$ and $b_*$ exactly. Up to unitary conjugation and outcome relabelling, the [only minimizer](equality.md) has one rank-two effect and three rank-one effects. With $P(x)=xx^*$, $\omega=e^{2\pi i/3}$ and standard coordinate vectors $e_1,e_2,e_3$, these are
$$
E_f=P(e_3)+(1-b_*)P(e_2),\qquad
E_j=\tfrac13 P(e_1+\sqrt{b_*}\,\omega^j e_2),\qquad j=0,1,2.
$$

## Proof guide

1. The [merged-flag family](four.md) supplies the algebraic value, a simulation and a matching upper bound. The [cyclic extension](cyclic.md) includes the lemma realizing balanced triples of matrices by mixtures of bases.
2. [Separation](separation.md) converts a failure of simulation into a test on costs and optimizing effects. The [four-ray interpolation](rays.md) and [common invariant line](planar.md) arguments cover two cases.
3. The [rank reduction](reduction.md) isolates the remaining configurations. The [angular proof](angular.md) covers them and the [equality argument](equality.md) identifies every minimizer.
4. A separate [direct simulation theorem](direct_rays.md) gives the sharper minimum $(16+18\sqrt2)/49$ when every nonzero effect has rank one.

## Replay

Use 64-bit Linux, Bash, Python 3.10 or later, a C++17 compiler available as `g++`, and the GMP C++ development library. From this directory run

~~~sh
./verify.sh
~~~

The [script](verify.sh) runs the Python certificate checks and builds both angular checkers in a temporary directory. Keep the data files beside the source files, including `cells.bin` and `bands.txt`. A successful run checks the computational steps. The separation, reduction and equality arguments also require the proofs in the linked chapters.

## Context

The [Open Quantum Problems N22 catalogue](https://openquantumproblems.com/p/N22) describes the broader simulation problem. The [original article](https://doi.org/10.1103/slt1-gfv6) and [research discussion](https://github.com/sparklesviii23/solved-conjectures/issues/43) provide background.
