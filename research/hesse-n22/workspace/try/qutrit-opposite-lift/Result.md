# Unrestricted qutrit searches above .763

**Update.** [The exact 0.76302 certificate](Visibility.md) supersedes the old floor. The higher-visibility rejections below remain unchanged.

**Negative results.** The baseline fit at .764 and the coupled symmetric tensor fit at .764 retained negative numerical objectives. The .7635 run had a small positive floating estimate at iteration 51. A larger late objective at iteration 60 still failed exact verification after packing. The target was about .000066 and the two charges together about .08869. A weighted least-squares projection reduced some coefficient errors but left substantial residuals. Changing the visibility in the existing .763 data alone also fails at .7630001. None of these rejections bounds the actual visibility from above.

## New positive test

Fix a pivot with orthogonal plane $Q$, let $w_j=Qv_j$ in an orthonormal plane chart, and write $J(x,y)=(-\bar y,\bar x)$. For $m=1,2$ and $n=0,1$, take the unnormalized sum $T_{jt}$ of all distinct placements of $m-t$ copies of $w_j$ and $n+t$ copies of $Jw_j$ in a tensor of degree $m+n$, $t=0,1$. Pair this with the row $(J^t w_j)^*$ to obtain a map from the plane. Multiply by a scalar phase factor $[v_j^*v_0]_{m-n-1}$, where negative powers denote powers of the conjugate. Sum the maps with the two sets of polynomial weights in [spin.py](spin.py). The adjoint times the map is positive on the plane, so it has nonnegative pairing with the pivot cost. Positive Gram mixing and nonnegative pivot weight powers preserve this sign. The diagonal terms use the same seven-completion rule as [the uncoupled construction](../qutrit-conditional-harmonics/Result.md).

The new part is the inner product between the two types. Write $g=w_j^*w_k$, $d=\det(w_j,w_k)$, $D=|d|^2$. The four elementary tensor pairings are $g,-\bar d,d,\bar g$. In a type-zero to type-one contraction, choose $i$ of the first $m$ slots to pair with a flipped vector. Then $i-1$ of the last $n$ slots must flip back. After taking out $-\bar d$, the factor is
$$
 {m+n\choose m}\sum_{i=1}^{\min(m,n+1)}
 {m\choose i}{n\choose i-1}g^{m-i}\bar g^{n+1-i}(-D)^{i-1}.
$$
The remaining operator is $-\bar d\,w_j(Jw_k)^*=\|w_k\|^2w_jw_j^*-g w_j w_k^*$. For type one on both sides use $(Jw_j)(Jw_k)^*=gI-w_kw_j^*$. The expansion is tested against explicit tensors on 160 cases modulo 65537. This is a finite diagnostic. The new twelve PSD blocks did not give a positive .764 certificate.

## Replay

From this directory with NumPy, SciPy, highspy and Clarabel, using the sibling paths in [env.sh](env.sh). Rebuild the scatter library on macOS. Run all floating searches in a scratch copy. Numerical iterates depend on the platform.

~~~sh
. ./env.sh
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o scatter.dylib
python checkspin.py
SAVE=h764 IT=72 TOL=6e-8 python -u ../qutrit-conditional-harmonics/spherical.py .764
SAVE=spin764 IT=57 TOL=2e-7 python -u spin.py .764
SAVE=h7635 IT=64 TOL=1e-8 python -u search.py .7635
sh screen.sh h7635_60
python -u polish.py .7635 h7635_60 h7635_51
~~~

[Baseline](h764.log) · [Tensor checks](spincheck.log) · [Coupled search](spin764.log) · [Late iterates](h7635.log) · [Packing](h7635_60-pack.log) · [Projection](polish5.log).

Both following **exact rejections** are intentional. The expected failing assertion is the final positive-margin check. Run from here with the standard library only.

~~~sh
python3 -IS ../qutrit-residual-compression/replay.py h7635_60.gz 1527/2000
python3 -IS reuse.py .7630001
~~~

[Late certificate rejection](h7635_60-exact.log) · [Old data rejection](rescale.log).

## Lower steps

The .7632 search gave a small positive floating estimate. The refined iterate 48 has an exact target of about 0.0001063. The triple and quartet charges total about 0.004332. Its [exact replay](h7632_48p-exact.log) fails with a net of about −0.004226. The .7631 and .76305 floating runs stopped at iteration 51 without positive objectives. These fits are numerically sensitive. They give no mathematical upper bounds.

~~~sh
. ./env.sh
SAVE=h7632 IT=53 TOL=2e-8 python -u search.py .7632
python -u batch.py .7632
sh screen.sh h7632_48p
SAVE=h7631 python -u joint.py .7631
SAVE=h76305 python -u joint.py .76305
~~~

To reproduce the exact rejection without the numerical packages, run the following in a clean checkout. The expected outcome is a negative net followed by an assertion failure.

~~~sh
python3 -IS ../qutrit-residual-compression/replay.py h7632_48p.gz 477/625
~~~
