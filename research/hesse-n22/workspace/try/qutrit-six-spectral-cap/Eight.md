# Spectral bound for eight contacts

**Exact computer-assisted theorem.** For at most eight qutrit rank-one contacts resolving the identity, the contact inequality at $V=79313/100000>v_H$ holds whenever $A_i\succeq 0$, $A_iP_i=0$ and $\lambda_{\max}(A_i)\le(27/50)\operatorname{tr}A_i$. This allows arbitrary positive prices and arbitrary resolving weights. Equivalently for nonzero costs, the difference of the two eigenvalues on the plane is at most 8% of their sum.

Apply the [same spectral substitution proof](Result.md#proof) with $n=8$, $c=27/50$. After subtracting the triple and quartet error charges from the target $63\delta$, the exact net in units of $\sum_i u_i\operatorname{tr} A_i/9$ is
\[
           \frac{28496146773747174688576842897}{115299014508587154354995200000}>0.
\]
There are 4,757 positive definite Gram matrices. This gives another sufficient condition and leaves the fully biased case open.

[Data](n8p54.gz) · [exact log](n8p54-exact.log) · [audit](n8p54-audit.log) · [substitution](n8p54-verifycap.log) · [angles](n8p54-angles.log) · [weights](n8p54-masses.log) · [contractions](n8p54-contraction.log).

## Replay

The first command suffices. Use Python 3.10+ and the standard library from this directory.

~~~sh
python3 -IS replay.py n8p54.gz 79313/100000 8 27/50
python3 -IS audit.py n8p54.gz 79313/100000 8
for f in angles verifycap masses contraction
do
  python3 -IS "$f.py" n8p54.gz
done
~~~

**Floating only.** The [0.55 search](n8p55.log) missed and the [0.54 search](n8p54.log) gave the candidate. With the numerical environment from [the earlier proof](Result.md#discovery), run

~~~sh
CONTACTS=8 CAP=.54 IT=60 TOL=1e-7 SAVE=trial8 python fitcap.py 10 8 6
CONTACTS=8 python ../qutrit-support-descent/pack.py trial8.npz trial8.raw.gz 4 0 .79313 .4 10 8 6
python3 -IS ../qutrit-support-descent/export.py trial8.raw.gz trial8.expanded.gz
python3 -IS setcap.py trial8.expanded.gz trial8.gz .54
python3 -IS replay.py trial8.gz 79313/100000 8 27/50
~~~
