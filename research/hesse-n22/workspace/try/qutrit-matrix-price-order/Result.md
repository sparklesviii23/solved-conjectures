# Pair-conditioned tests for six arbitrary costs

**Numerical results at 0.79313.** The most promising linear fit using pairwise price order had a positive finite margin, but missed 31 of 3,582 retained triples in a new sample. The experiments do not establish a visibility bound or a counterexample. Every failed cut concerns an enlarged local model.

## Method and results

Use the [local SDP](../qutrit-matrix-game-six/Result.md) to minimize a linear form over three complementary costs for which no labelled basis on those three has negative shifted loss. Normalize their traces to sum to one. For each shape, the exact local game includes the continuum of bases via traceless matrix inequalities. All computations here use floating point. The SDP solver can skip rows, including rows reported infeasible or numerically unresolved. The linear program maximizes a lower margin on the retained rows, with free coefficients in $[-1,1]$ and coefficients of nonpositive-average terms in $[0,1]$. A small penalty on the latter discourages large coefficients. A continuum lower bound strictly above zero with the prescribed global signs would rule out a strict separator.

1. The [independent-draw test](../qutrit-matrix-game-six/first.log) lost its margin after two cut rounds.
2. On [uniform distinct triples](../qutrit-matrix-distinct-six/Result.md), the first fits gave the following finite margins. The fresh misses are values below $-10^{-8}$.

| Model | Training margin | Fresh misses among retained | Minimum |
| --- | ---: | ---: | ---: |
| [Equal, physical](../qutrit-matrix-distinct-six/fphysical.log) | 0.007863 | 6 / 2044 | −0.020808 |
| [Equal, unfiltered](../qutrit-matrix-distinct-six/funfiltered.log) | 0.002086 | 14 / 3621 | −0.007132 |
| [Unequal, physical](../qutrit-matrix-distinct-six/fw.log) | 0.002764 | 137 / 7527 | −0.073124 |

3. Adding fresh triples caused [collapse at round two](../qutrit-matrix-distinct-six/adapt.log). Allowing the two conditioning weights to degree two gave [a positive fit](../qutrit-matrix-distinct-six/square.log), then [collapse at round 44](../qutrit-matrix-distinct-six/deepen.log). Only about 0.20316 of its dual mass touches an outlier. The [counting argument](../qutrit-matrix-outliers/Result.md) requires at least 0.4 in an unresolved frame. Adding these restrictions gave a [new collapse at round 63](../qutrit-matrix-outliers/out.log).
4. [ordered.py](ordered.py) fixes a consistent total order on labels by price, breaking ties by index. The normalized price order is inherited by every triple. An indicator of the order of the two conditioning prices can multiply the centered pair matrices freely, since the assumed order is independent of the completion. For each local order impose the two non-strict inequalities in the local oracle. [Degree-one weights](asc.log) lost the margin after six cut rounds. [Higher degree](ordered.log) retained 0.00015607 at round 89, with 328 active rows. The [independent probe](probe.log) found 31 misses in 3582 retained cases, with minimum −0.011648. Of these, 29 pass the necessary lower bounds on individual weights and pair sums alone. They have not been tested for extension to complete frames. This last model starts from costs in the outlier fit and uses the order constraints in place of its outlier columns.

[Inspection](inspection.log) recomputes all saved finite margins from the actual costs. For each dual distribution it gives the box upper bound obtained by adding the absolute free residuals and the positive signed residuals. The regularizer makes this upper bound differ from the displayed margin in some fits. [Moment checks](audit.log) use five complete frames. These are diagnostics. There is no exact infeasibility claim.

## Replay

Run from this directory. The discovery environment used Python 3.13.5, NumPy 2.5.5, SciPy 1.18.1 and Clarabel 0.11.1. All required project imports are in the adjacent directories. Recheck the archived fits with the following commands.

~~~sh
export PYTHONPATH=../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python inspect_fit.py
python ordered.py
python ../qutrit-matrix-distinct-six/terms.py
python ../qutrit-matrix-game-six/audit.py
~~~

For the longer search use a separate checkout. The commands overwrite the generated arrays and logs. Solver choices can change subsequent cuts.

~~~sh
export PYTHONPATH=../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
cd ../qutrit-matrix-game-six
python triples.py >triples.log
python audit.py >audit.log
python design.py first .79313 6 5 4 1 1 8 24 739 >first.log 2>&1;tail -3 first.log
cd ../qutrit-matrix-distinct-six
python terms.py >test.log
for g in physical unfiltered;do python run.py eq$g .79313 6 4 3 1 0 8 20 821 $g >eq$g.log 2>&1;tail -3 eq$g.log;done;python run.py weighted .79313 6 4 3 1 2 7 15 823 physical >weighted.log 2>&1;tail -3 weighted.log
for g in physical unfiltered;do python fresh.py eq$g f$g 12 92 $g > f$g.log 2>&1;head -1 f$g.log;done;python fresh.py weighted fw 13 7207 physical >fw.log 2>&1;head -1 fw.log
python adaptive.py weighted fw adapt 9 21 867 physical 0.000002 >adapt.log 2>&1;tail -3 adapt.log
python retry.py adapt square 3 3 2 14 3301 >square.log 2>&1;tail -3 square.log
python adaptive.py square square-extra deepen 9 100 11832 physical .0000002 >deepen.log 2>&1;tail -3 deepen.log
cd ../qutrit-matrix-outliers
python out.py ../qutrit-matrix-distinct-six/deepen out 0 90 9202 >out.log 2>&1;tail -3 out.log
cd ../qutrit-matrix-price-order
python ordered.py >audit.log
python refit.py ../qutrit-matrix-distinct-six/deepen asc 3 2 2 9 75 8724 >asc.log 2>&1;tail -3 asc.log
python refit.py ../qutrit-matrix-outliers/out ordered 3 3 3 9 90 4178 >ordered.log 2>&1;tail -3 ordered.log
python inspect_fit.py >inspection.log
python probe.py ordered 12 18439 >probe.log
~~~
