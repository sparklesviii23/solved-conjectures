# Search notes for the three-weight construction

## Method and diagnostics

The [earlier weight experiment](../qutrit-weighted-triples/Result.md) supplied the idea of centering the last contact on the other seven. The [new search](sdp.py) uses the algebra of the [two-stage method](../qutrit-anchor-lift/Result.md) with no marked contact. It symmetrizes over all six orders with three separate weight variables. The six types of probability monomials separate when selecting independent coefficient rows. Keeping these variables in the local polynomial eliminates the need for a subsequent fit of pair scores. The fitted coefficients, condition numbers, solver stopping decisions and sampling do not enter [exact verification](Result.md).

**Floating point.** [Smoke tests](verify.log) check cancellation on numerically generated frames. The [418-geometry exchange](all.log) and [finer probability grid on a subset](other.log) had positive objectives at 3/4 with unresolved violations. In the numerical exchange only points passing an initial feasibility check are used, and only some of the weight triples are separated at each round. The [degree-ten scans](s.log) and [nearby targets](target.log) include positive runs at .725 and .73. At .735 and .74 unrestricted searches lost their margins. The [12/10/6 scan](high.log) lost its margin at .75 for minimum .4. The [degree-twelve search](deep.log) gave a very small positive objective at .7325. [Extra steps](long.73225.log) brought the .73225 candidate close enough to yield the exact certificate. The [rounded .7325 candidate](long.7325.gz) fails the [exact error check](failed.log) despite its positive numerical objective. Replay this rejection with python3 -IS failed.py. It excludes only this candidate and error estimate. Short iterations can miss solutions. The [wide trace run](wide.log) uses lower trace fraction l and upper fraction 1 for the minimum. Its subcase at .8 produced a valid restricted certificate.

**Residual planes.** The [auxiliary search](../qutrit-residual-plane/trials.log) incorporates tests on the six contacts omitted from each triple. For one of those contacts plant its own ray P, then use an effect in its plane given by
[
 R(P,B)=I(operatorname{tr}B-operatorname{tr}PB)-Poperatorname{tr}B-B+PB+BP
]
where (Bsucceq0, operatorname{tr}B=1). This is the adjugate on the plane of the compression of B. It lies between 0 and (I-P), so assigning it and the remainder to two labels is simulable by diagonalization. Sum over omitted labels with weights (u_i=9p_i). Replace the ray sum by (3I-sum_{
m triple} u_i P_i), the mass by its trace, and the sum of omitted traces by (9M-sum_{
m triple}u_i s_i). The [implementation](../qutrit-residual-plane/plane.py) homogenizes in B and adds scalar bounds for the omitted trace sum. It lost the margin at .75 with minimum .4, .55 and .65. A separate [marked cost](../qutrit-marked-cost/mark.py) gives an additional label of known trace, using centered moments for that cost matrix and ternary tests on a pair with that label. Its [initial run](../qutrit-marked-cost/m4.log) also lost its margin at .4. These exploratory runs supply no obstruction to other approaches.

## Replay of the floating searches

From this directory use NumPy, SciPy, highspy and Clarabel. Use a scratch copy to preserve the logged files and any checkpoints. The compiler command is for macOS. Without the optional shared library omit DYLIB in the commands and scripts.

~~~sh
export PYTHONPATH=../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
python probe.py
INITIAL=5 CYCLE=1 SAVE=all python probe.py 418 .4 .75 2 1 1 35
sh other.sh
sh s.sh
sh target.sh
sh high.sh
sh deep.sh
sh wide.sh
IT=120 TOL=1e-10 SAVE=rep python sdp.py 2 0 .73225 .4 12 8 6 2
python pack3.py rep.npz rep.gz
python pack3.py t.73-0.npz gen73.gz
TOP=1 python pack3.py w.8.npz gen80.gz
(cd ../qutrit-residual-plane && sh trials.sh)
(cd ../qutrit-marked-cost && TOP=.4 SAVE=m4 python mark.py 2 1 .75 .4 10 8 6 2)
~~~
