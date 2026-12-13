# Ceiling of the fixed pure-anchor score

**Status.** The exact all-label theorem remains \(V_0=79313/100000\) by [the original proof](../qutrit-pure-anchor-polynomials/Result.md). All new maximization and minimization runs here are floating point. They test the old score with its old angular correction. They do not determine the maximum visibility for pure anchors.

## Consequence for separators

Write \(v_H=(1+4\cos(\pi/9))/6,\ \alpha_v=(1-v)/3\). A cost with eigenvalues \(s(1-d),sd,0\) can be replaced by \(s(1-2d)[e]\), with \(e\) an upper eigenvector. The adjusted pure cost at visibility \(V\) dominates the original adjusted cost at \(v_H\) if
\[
 3(\alpha_{v_H}-\alpha_V)\ge (1+2V)d .
\]
This follows by subtracting the adjusted matrices on each of the three eigenspaces. For the other labels dominance follows from \(V\ge v_H\). Thus every strict separator satisfies
\[
 d>\frac{V_0-v_H}{1+2V_0}=6.13295928\ldots\,10^{-7}
\]
on every active cost. The inequality is exact. At the proposed test point .79330 the analogous threshold would be .0000663366, conditional on proving that visibility. The larger value is unproved.

## Numerical diagnostics

The parameterization and four correction regions are inherited from the archived proof. The overlap cap reaches the boundary .64 only near .79478377, above all relevant sign changes. The coefficient matrices of the local relaxation are evaluated at three visibilities, then quadratically interpolated in visibility with the geometric coordinates fixed. The direct original quadratic takes the visibility through the admissible set.

* [Pointwise scans](sweep.log) with multiplier cap 350 and six local refinements gave positive scores at .79313 and .79318. These are a finite set of neighborhoods. [Boundary search](edge.log) with cap 500 showed a sign change near .79336 at the outer edge. In the high band some negative results depend strongly on solver accuracy. [Repeated evaluations](recheck.log) exhibit positive certificates at the same points with different caps. Neither the edge numbers nor the sign of a single computed dual approximation give an upper bound.
* [Direct feasible search](loss.log) uses a convex quadratic upper approximation, relinearizing the concave part at each step. The search can miss minima. A returned score of 1 in the direct routine is a solver failure placeholder. It must not be interpreted as a positive margin.
* At .7935, [a saved row](witness.npz) with coordinates \((.455172069,.455624585,.318806824,.769740865)\) on the negative sign branch gives \(y^THy\simeq-1.07192\,10^{-5}\). The smallest binary and ternary slack eigenvalues are about \(10^{-7}\). [Recomputation](threshold.log) checks these inequalities in floating point. At this fixed point the relaxed sign switch was near .793476 and the feasible sign switch near .793495. These numbers concern the fixed quadratic and the specified local cones. No physical frame violating N22 is produced.

The finite scans support testing .79318 first for any future exact extension. Even a hypothetical extension all the way to .79350 would give a cutoff of only .000144. This falls far short of the floors tested in the symmetric three-draw approach.

## Replay

From this directory use Python with NumPy, SciPy and Clarabel. First inspect the saved witness. To regenerate all the scans, run the remaining commands in order. Numerical minima may vary with solver and hardware.

~~~sh
export PYTHONPATH=../qutrit-pure-anchor-polynomials:../qutrit-pure-anchor-trace-witness:../qutrit-pure-anchor-free-pair:../qutrit-pure-quadratic-envelope:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library:../qutrit-pure-symmetric-cone
python3 threshold.py
python3 sweep.py 3 65
python3 loss.py 2
python3 threshold.py
python3 edge.py 2
python3 recheck.py
~~~
