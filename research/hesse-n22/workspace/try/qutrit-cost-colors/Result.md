# Trace classes and additional moments at 3/4

**Floating-point experiment, 2026-12-12.** The two-class candidate fails on a finer grid. The unconditional certificate stays at [29/40](../qutrit-joint-envelope/Result.md). None of these searches gives a counterexample to 3/4.

## Model

Use the contact reduction from the linked proof with normalized mean trace 1. In an ordered triple replace L by Z−I/3, halve the two symmetrized products, and permit separate coefficients indexed by the two **ordered** trace classes of X,Y. Add two terms contracting the third cost with I times powers 2 and 3 of r=2 tr(XY)−1. For fixed first two distinct indices the sum over distinct thirds replaces L by (p+q)I/3−pX−qY, the constant by 1−p−q, and the third trace by 1−ps−qt. See [moment smoke test](moment.log). This works because the coefficients are independent of the third class. The local LP enforces that the sum of the six ordered contractions is nonpositive on sampled losing cost triples. In the separation SDP, class intervals imply all ordered trace-ratio bounds. The measured loss of a two-column basis uses a tilted affine estimate. The pair relaxation also tests the normal component of the binary difference, and uses the off-diagonal row sum of 1/(9q)−1 with nine labels.

For a fixed pivot X the expected normal projector is (I−X)/2. Assigning the normal to label j gives a gain of at least [tr(A_j X)−(1−2α)(s_j−m)]/2 over the crude default estimate −(1/2−α)m. We also tried the positive part with probability 3q tr(XY), which sums to at most one. This hinge was sampled at polygon vertices only. Any proof using it would need to treat the breakpoints as well.

## Diagnostics

* The [single-class scan](scan.log) and [conditional normal variant](testnormal.log) both lost their margin at minimum traces .33, .44, .5 and .6. Endpoints in this short run were still being separated. [Equal traces](eqfine.log) gave +0.02187767 on a 36-weight grid.
* [Extra scalar moments](sc4.log) at m=.4 lost their margin. [Positive kernel cuts](p6.log) also failed to recover a positive margin in 120 iterations. The last dual still violated kernel inequalities.
* With m=.4 and a split at .85 the [120-geometry test](split.log) improved to roughly +.00683. The [418-geometry test](smooth.log) finished at +.00336423 with triple violation around 4.46e−6. Freezing these [coefficients](smooth.npz) at their first 148 entries and reoptimizing the pair LP gave −.00569 at 9 subdivisions, −.01045 at 12 and −.03818 already at 6 when both sides of the .85 boundary were represented. See [refinement](refine.log), whose columns are grid size, boundary flag, node and pair counts, margin, dual evaluation, maximum residual, iteration and seconds.
* A sampled negative result excludes using this particular candidate with this LP in the tested run. Solver tolerances, unseparated points, finite grids and the freedom to change the tests all prevent a conclusion about the unrestricted theorem.

## Replay

Use NumPy, SciPy, highspy and Clarabel. From this directory run

~~~sh
export PYTHONPATH=../qutrit-distinct-triples
python kernel.py
sh scan.sh
sh normal.sh
IDENT=1 SAVE=eqfine python master.py 2 2 1 36 15 0
SAVE=sc4 python scalar.py .4 6 15
FREQ=5 python psd.py .4 6 120
SAVE=s2 python split.py .85 .4 6 120 12
SAVE=trial python splitlp.py .85 .4 6 418 12
python refine.py 6 9 12
~~~

The last command uses the archived smooth.npz to avoid sensitivity to solver trajectories.
