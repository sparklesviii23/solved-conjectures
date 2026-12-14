# Unrestricted projective visibility in dimension three at 38151/50000

**Exact computer-assisted theorem.** Every finite qutrit POVM admits a projective simulation of its depolarization at $V=38151/50000=0.76302$. This improves the [0.763 certificate](../qutrit-residual-compression/Result.md) with its unmodified checker. The Hesse equality at $(1+4\cos(\pi/9))/6$ remains open.

## Proof and replay

Use the finite reduction, conditional harmonic sums, signed effect transfers and residual charge estimates of the [previous proof](../qutrit-residual-compression/Result.md) with
$$
 V=\frac{38151}{50000},\qquad \alpha=\frac{1-V}{3}=\frac{11849}{150000},
 \qquad R=1/\alpha-2=\frac{126302}{11849}.
$$
The distinct-label estimate there uses only the box $1\le s_i/\min_j s_j\le R$ and the weight constraints. The positive tests and balance equations have the same polynomial form with $\alpha$ and $R$ evaluated at these rational values.

A failing contact tuple with mean cost trace $M>0$ would imply
$84\delta M\le(D_3+D_4)M$. The [integer data](h76302_51.gz) checked by the [standalone program](../qutrit-residual-compression/replay.py) give
$$
\begin{aligned}
84\delta&=\frac{317054452785}{70368744177664},\\
D_3&=\frac{63227975678829260536797947}{21062102568666319447654400000},\\
D_4&=\frac{731888196933695585049}{1292758273036700876800000},\\
84\delta-D_3-D_4&=\frac{157964381448376212333914813}{168496820549330555581235200000}>0.
\end{aligned}
$$
This contradicts failure. All four quantities are in certificate units. Standard Python 3.10+ suffices. For the main proof use the first command. The second runs the proof with additional diagnostics including 5,195 positive blocks, negative controls, angular expansions, 582 signed transfers and a finite weight-grid check at the new $R$.

~~~sh
python3 -IS ../qutrit-residual-compression/replay.py h76302_51.gz 38151/50000
sh replay.sh
~~~

See the [main check](h76302_51-exact.log) and [full log](replay.log).

## Search history

- **Floating discovery, exact rejection.** Projecting the old .763 numerical seed onto the .76301 coefficient equations for 15 steps left a negative exact margin ([short run](warm01.log), [rejection](h76301_w0-exact.log)).
- **Exact intermediate result.** Longer projections kept a successful iterate at .76301 with the prior objective held fixed. The search saved the smallest coefficient error it encountered. Some paths subsequently diverged ([log](iterate01.log)). The saved [integer certificate](h76301_i0.gz) passed with exact margin $5688018012751839837395082729/1348020772677901154149990400000$ ([replay](h76301_i0-exact.log), [audit](h76301_i0-audit.log)). Run
  ~~~sh
  python3 -IS ../qutrit-residual-compression/replay.py h76301_i0.gz 76301/100000
  ~~~
- **Fresh floating search at .76302.** The solver [selected iteration 44](h76302.log). Exact packing rejected iterates [44](h76302_44-exact.log), [45](h76302_45-exact.log) and [48](h76302_48-exact.log), then accepted [51](h76302_51-exact.log) and [54](h76302_54-exact.log). This archive uses 51 for the theorem. A positive numerical objective alone does not control the final charges.

The [earlier negative searches](Result.md) at larger visibilities stand. No solver convergence assumption is used.

### Recreate floating candidates

Use a scratch copy and the numerical environment from [Result.md](Result.md). On macOS, from this directory run

~~~sh
. ./env.sh
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o scatter.dylib
SAVE=h76302 IT=56 TOL=1e-8 python -u search.py .76302
sh screen.sh h76302_44 h76302_45 h76302_48 h76302_51 h76302_54
~~~

For the intermediate result, regenerate the seed following the [.763 instructions](../qutrit-residual-compression/Result.md#floating-point-discovery), leaving the numerical seed in the conditional-harmonics folder. Then run

~~~sh
. ./env.sh
python -u warm.py .76301
python -u iterate.py .76301
sh screen.sh h76301_w0 h76301_i0 h76301_i1
~~~

Different floating libraries can change the iterates. The two archived positive certificates can be replayed independently of the numerical search.
