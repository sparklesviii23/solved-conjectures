# Arbitrary five-outcome qutrit measurements at 397/500

**Exact computer-assisted theorem.** Each finite qutrit POVM $E$ with at most five outcomes admits a simulation by a mixture of labelled orthonormal-basis measurements with effects
\[
                     \frac{397}{500}E_i+\frac{103}{1500}\operatorname{tr}(E_i)I .
\]
This covers arbitrary effect ranks. The last case beyond the [five-contact theorem](../qutrit-support-descent/Result.md) requires six spectral slots and one pure cost.

**Consequence for larger sets.** At $V=79313/100000>v_H$ the contact inequality holds for any finite system containing a subset of at most five labels with a positive definite reweighted sum $S=\sum d_iP_i$, $d_i\ge0$, of condition number at most $625/579$. Thus, in a resolution of the identity, one may discard effects with combined operator norm at most $46/625=0.0736$ if at most five remain. Any strict six-contact obstruction requires **every** $a_i>46/625$ where $\sum a_iP_i=I$.

## Proof

Use [the previous five-outcome separation and pure-cost argument](../qutrit-pure-cost-exclusion/Result.md) with $W=397/500,\ \alpha=(1-W)/3=103/1500$. A strict separator leads to costs $A_i\succeq 0$ killing the corresponding effects of an extreme maximizing POVM. Every labelled basis would have strictly positive total loss
$\sum_b(\operatorname{tr} A_{i_b}R_b-\alpha\operatorname{tr}A_{i_b})$.
A zero cost wins by constant assignment. No two effects of rank at least two can occur, because perturbations transferring a small projector on a common ray in both directions preserve the POVM. The cases of total rank at most five are excluded by the [exact five-contact replay](contact5.log). A rank-three effect is impossible.

For ranks $(2,1,1,1,1)$ normalize the cost of the rank-two effect $B$ to a pure projector $Z$. Use ordinary effects $u_iP_i$ for the four remaining contacts. Thus $B=I-\sum u_iP_i$ satisfies $0\preceq B\preceq I-Z$. Write $x_i=\operatorname{tr}ZP_i$. The binary assignment with two columns at $Z$ gives
\[
  x_i<1-\alpha(3-4\alpha)-2\alpha\sqrt{2(1-\alpha)(1-2\alpha)}
            <\xi=638774/10^6 .
\]
Since $\sum u_i x_i=1$ the ordinary sum $s=\sum u_i$ is in $[1.56,3]$.

Use exactly the [ordered pair calculation, Gram expansion and ternary correction](../qutrit-pure-cost-exclusion/Result.md#the-conditional-calculation) with the new $\alpha,\xi$ and trace ratio $R=1/\alpha-2$. In particular, conditional on one slot $X$ of weight $u$, the mean of $I-uX-3vY$ over the three choices of $Y$ of weight $v$ is $B$. In the band $l\le s\le b$ the eigenvalues on the plane perpendicular to $Z$ are in $[\max(0,2-b),\min(1,3-l)]$. The sign tests are thus unchanged in form. [replay.py](replay.py) checks the endpoints, verifies 41,048 positive Gram matrices by integer elimination, and verifies all nine corrected margins. In units of the stored integer scale, each satisfies
\[
 2\delta-R(\sigma_0+\sigma_1)-\sigma_2-2e(2R+1)
                  \ \ge\ 416310879/10^{12} >0 .
\]
This contradicts strict loss. See the [complete margins](exact.log) and [Gaussian rational and mutation checks](audit.log). Each interval is closed, starting at $39/25$, ending at $3$ and sharing its endpoints with adjacent intervals.

For the consequence apply the [filter argument](../qutrit-four-filter-primal/Result.md#3-a-condition-on-arbitrary-contact-sets) to the five normalized effects $d_i S^{-1/2}P_i S^{-1/2}$ at $W$. Their relative leakage is bounded above by $((\sqrt M-1)/(\sqrt M+1))^2$ for $M=\operatorname{cond}(S)$. The [rational check](extend.log) verifies this is at most $(W-V)/(3W)=29/79400$ when $M\le625/579$. If the discarded sum is at most $(46/625)I$, the retained sum has eigenvalues in $[579/625,1]$. This proves the claim without any trace or cost spectrum condition. The unrestricted six-contact problem remains open.

## Verification

Run the following with the standard library and assertions active in Python 3.10+.

~~~sh
python3 -IS replay.py
python3 -IS audit.py
python3 -IS extend.py
python3 -IS ../qutrit-support-descent/replay.py ../qutrit-support-descent/v5.gz 397/500 5
~~~

## Numerical discovery

**Floating only.** A first trial [at 0.796](t796.log) on $[2.8,2.9]$ missed. The [0.794 trial](t794.log) passed to integer verification. The remaining candidates were obtained at the latter visibility on [1.56–2.2](v22.log), [2.2–2.3](v23.log), [2.3–2.4](v24.log), [2.4–2.5](v25.log), [2.5–2.6](v26.log), [2.6–2.7](v27.log), [2.7–2.8](v28.log) and [2.9–3](v30.log). [Packing log](pack.log). The solver failure gives no upper bound.

Use Bash and the numerical environment from [the pure-cost model](../qutrit-pure-gram/Result.md#search-replay) through the inclusion of qutrit-six-orbit. Run the following in a scratch copy.

~~~sh
undefined
XI=.638774 VIS=.794 MD=min2 LO=2.8 S=2.9 IT=65 SAVE=t794  python capac.py 8
export VIS=.794 XI=.638774 IT=65 MD=min2
for args in '1.56 2.2 22' '2.2 2.3 23' '2.3 2.4 24' '2.4 2.5 25' '2.5 2.6 26' '2.6 2.7 27' '2.7 2.8 28' '2.9 3.0 30'
do
  set -- $args
  LO=$1 S=$2 SAVE=v$3 python capac.py 8 >v$3.log 2>&1
  tail -1 v$3.log
done
python pack.py
~~~
