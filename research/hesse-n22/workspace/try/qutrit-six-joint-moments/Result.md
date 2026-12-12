# Joint weight and weighted-cost moments

[joint.py](joint.py) conditions on $h=\sum_i u_i^2/9$ and $J=\sum_i u_i^2s_i/\sum_i u_i s_i$, $s_i=\operatorname{tr}A_i$, retaining the mean $M=\sum_i u_i s_i/9$ as a separate scalar channel. For example, the sum of $w^2s_k$ over the remaining four choices equals $9JM-u^2s_i-v^2s_j$. The mean term for the six slots is centered by $9/6$. An input zero for a moment disables that condition. The environment variable M is a solver parameter, independent of the mathematical mean.

At 0.79313 the tests with $J=1.8$ or $1.95$ gave positive estimates. At fixed $h=1.8$ lowering $J$ to $1.65$ lost the margin in this search. Only the equal-weight endpoint was positive in the eight additional runs with $J\le1.6$. A test with $h=J=1.8$ at 0.85 gave no positive objective. None of these trials proves a moment band. See the separate [exact result for $J\ge1.65$](../qutrit-six-cost-moment/Result.md).

**Scope.** These are floating-point discovery runs. Nonpositive solver estimates give no infeasibility certificate.

[am.log](am.log) · [bm.log](bm.log) · [cm.log](cm.log) · [dm.log](dm.log) · [em.log](em.log) · [equal.log](equal.log) · [exacthj.log](exacthj.log) · [fm.log](fm.log) · [gm.log](gm.log) · [high.log](high.log) · [hm.log](hm.log) · [onlyh.log](onlyh.log) · [onlyj.log](onlyj.log) · [other.log](other.log) · [plain.log](plain.log) · [plain4.log](plain4.log) · [tilt.log](tilt.log) · [vhigh.log](vhigh.log)

## Replay

From this directory use the numerical environment of the [six-contact relaxation](../qutrit-support-descent/Six-seven.md) and its sibling modules. The compilation command is for macOS. Run each note in a fresh shell with the numerical environment active.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
while read h j m t name it v
do
  H=$h J=$j M=$m TOP=$t SAVE=$name IT=$it TOL=2e-8 python joint.py "$v" 3 8 6 4
done <<'INPUT'
1.8 1.8 .4 1 equal 41 .79313
1.8 1.8 .8 .15 high 41 .79313
1.8 1.65 .4 1 tilt 41 .79313
1.8 1.95 .4 1 other 41 .79313
0 0 .08 1 plain 44 .79313
1.8 0 .08 1 onlyh 44 .79313
0 1.8 .08 1 onlyj 44 .79313
1.8 1.8 .08 1 exacthj 44 .79313
0 0 .4 1 plain4 44 .79313
1.8 1.8 .08 1 vhigh 44 .85
1.8 1.5 .08 1 am 48 .79313
1.65 1.5 .08 1 bm 48 .79313
1.5 1.5 .08 1 cm 48 .79313
2.0 1.5 .08 1 dm 48 .79313
1.65 1.6 .08 1 em 48 .79313
1.65 1.3 .08 1 fm 48 .79313
1.8 1.35 .08 1 gm 48 .79313
1.55 1.45 .08 1 hm 48 .79313
INPUT
~~~
