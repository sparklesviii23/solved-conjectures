# Quadratic moment test on selected six-contact rows

This is a floating-point relaxation at \(v=0.79313\). The archived iter.npz is an intermediate checkpoint of the [larger fit](../qutrit-triple-cost-pairs/Result.md), taken during iteration 76. It differs from the final coefficients.

The quadratic moment matrix has size 22 and represents the twelve real entries of three plane costs together with eight real entries of a traceless Hermitian matrix and two scalar offsets. It is positive semidefinite and the square of the sum of the three prices is normalized to one. The tests include plane determinants, tensor products between costs with either complex orientation, exterior squares of binary and ternary slack matrices, and products with prices or cost blocks. The sh option includes further products of slacks. Every exact feasible cost gives a rank-one feasible moment matrix. A negative value in the relaxation alone does not give a feasible cost.

Among 45 distinctly selected rows the solver returned 35 accepted values. Fourteen were negative, with minimum about \(-0.008429\). Ten rows were skipped. See [the numerical log](pilot.log).

With NumPy, SciPy and Clarabel run

~~~sh
export PYTHONPATH=../qutrit-triple-cost-pairs:../qutrit-pure-quadratic-envelope:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python lifted.py pilot iter sh 45
~~~
