# Exact six- and seven-contact bounds

**Exact computer-assisted theorem.** Every qutrit POVM with at most five outcomes is projective-simulable at $39/50=0.78$. Every qutrit POVM with at most seven outcomes is projective-simulable at $77/100=0.77$. Both assertions allow arbitrary ranks. More generally the contact inequality of the [five-contact theorem](Result.md) holds on at most six and at most seven contacts at those respective visibilities.

## 1. Certificates

For each row, use the [counting proof](Result.md#counting-proof) with the specified slot count $n$, $V$ and $\alpha=(1-V)/3$. This proof applies for $4\le n\le9$. Duplicate a positive contact at zero weight to fill the slots when necessary. In the contact inequality the right hand coefficient is $\alpha$.

| $n$ | $V$ | $\alpha$ | Signed target | Exact net after both charges |
|---:|---:|---:|---:|---|
| 6 | $39/50$ | $11/150$ | $30\delta$ | $136721941555520007561/15481123719086080000$ |
| 7 | $77/100$ | $23/300$ | $45\delta$ | $209217701420260831103/20554710174295654400$ |

For six slots see the [certificate](v6.gz), [integer replay](exact6.log), [block audit](audit6.log), [signed contractions](contraction6.log), [angular expansions](angles6.log) and [3,486 weight checks](masses6.log). For seven slots see the [certificate](v7.gz), [integer replay](exact7.log), [block audit](audit7.log), [signed contractions](contraction7.log), [angular expansions](angles7.log) and [9,898 weight checks](masses7.log). Each file has 5,195 positive definite blocks. Dropping all harmonics or dropping all conditional pair kernels, keeping the other coefficients fixed, makes the corresponding net negative in both files.

## 2. From contacts to outcomes

Take an extreme maximizing input of the [separation program](../qutrit-three-quarters/Result.md#1-reduction-to-nine-slots). It exists because the maximizing face is nonempty and compact. For each of its positive effects of rank $r_i$, the Hermitian perturbations supported in its range form a real space of dimension $r_i^2$. The sum map from the direct sum of these spaces to the Hermitian three-by-three matrices is injective. Otherwise a nonzero kernel tuple, multiplied by a sufficiently small positive or negative number, would preserve positivity of all effects and their sum. Thus $\sum_i r_i^2\le9$. In addition, two ranks at least two are impossible because the associated supports share a ray.

A rank-three effect can occur only alone. A rank-two effect leaves room for at most five positive rank-one effects, so at most seven spectral contacts in total. With five labels the total rank is at most six. With seven labels all rank-one effects also give at most seven contacts. Split the maximizing input spectrally and attach the original label costs. The contact inequalities exclude strict separation at the respective visibilities.

**Consequence for the unrestricted problem.** A failure at $0.77$ would have an extreme maximizing input with exactly eight or nine positive effects, all rank one. The seven-contact proof also covers every extreme input containing a rank-two effect, at $0.77$. This argument does not restrict a hypothetical failure at the higher Hesse visibility to the same rank patterns.

## 3. Replay

Use Python 3.10 or later with the standard library, from this directory. The first pair of commands verifies the certificates, and the next pair also reruns the diagnostics.

~~~sh
python3 -IS replay.py v6.gz 39/50 6
python3 -IS replay.py v7.gz 77/100 7
sh check.sh 6 39/50
sh check.sh 7 77/100
shasum -a 256 -c SHA256-67
~~~

## 4. Numerical discovery

The [six-slot trial at 0.79313](a6.log) returned no positive candidate. This supplies no upper bound. The [six-slot fit](c6.log) and [seven-slot fit](c7.log) at the smaller values yielded the candidates in [pack6.log](pack6.log) and [pack7.log](pack7.log). In the [numerical environment](Result.md#floating-point-discovery) use

~~~sh
CONTACTS=6 SAVE=a6 IT=75 TOL=2e-7 python spherical.py .79313
CONTACTS=6 SAVE=c6 IT=66 TOL=2e-7 python spherical.py .780
CONTACTS=7 SAVE=c7 IT=58 TOL=2e-7 python spherical.py .770
CONTACTS=6 python pack.py c6.npz k6.gz 4 0 .78 .4 12 10 6
CONTACTS=7 python pack.py c7.npz k7.gz 4 0 .77 .4 12 10 6
python3 -IS export.py k6.gz v6.gz
python3 -IS export.py k7.gz v7.gz
~~~
