# Four outcomes with a Schur residual constraint

Use $B+\sum_{j=1}^3 u_jP_j=I$, where the rank-two effect $B$ has kernel
projector $Z$ of rank one. Write $s=\sum_j u_j$, $W=I-uX-vY$ after choosing
two ordinary labels, and $\kappa=\operatorname{tr}(WZ)$. Then $W-B$ is a
rank-one effect of trace $s-u-v$. As $BZ=0$,
$$
0=\kappa(s-u-v)-\operatorname{tr}(W Z W)
=s-1-u-v+(2-s)(ux+vy)+uv(x+y-\operatorname{tr}[(XY+YX)Z])
$$
where $x=\operatorname{tr}(XZ)$ and $y=\operatorname{tr}(YZ)$.
Since $\kappa\ge0$, substituting the upper endpoint for $s$ gives a
nonnegative multiplier. The lower endpoint gives a nonpositive one.
For more ordinary labels only the upper bound follows directly from
$(W-B)^2\preceq\operatorname{tr}(W-B)(W-B)$.

**Floating search only.** Adding both multipliers gave no positive margin
at $V=0.833334$ on [1.425 to 1.55](b155.log) or [1.6 to 1.65](b165.log).
The [separation proof](../qutrit-merged-flag-witness/Result.md) excludes
$5/6$ in the first interval. The solver outputs alone imply no obstruction.

## Discovery replay

Use Bash on macOS with the same dependencies as the four-outcome scan.

~~~bash
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
export VIS=.833334 XI=.701706 IT=65 MD=min2
for args in '1.425 1.55 b155' '1.6 1.65 b165'
do
  set -- $args
  LO=$1 S=$2 SAVE=$3 python capac.py 8 >$3.log 2>&1
  tail -1 $3.log
done
~~~
