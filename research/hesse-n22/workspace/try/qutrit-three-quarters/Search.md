# Independent replay and search history for three quarters

## Exact

The stand-alone proof uses only [replay.py](replay.py) and [three-quarters.gz](three-quarters.gz). The generator lists and signed identities are explicit. The [translator](export.py) is only needed to reconstruct this representation from the [first coefficient file](../qutrit-four-kernels/k750.gz).

The first checker uses lower triangles for the four-contact blocks, packed exponents on triples and a separate collection of the repeated-completion terms. The stand-alone implementation uses both directed triangles, lists of edges throughout, and reconstructs the target from centered words. Both give the same positive rational margin. The two formats come from the same candidate.

* [Stand-alone exact replay](standalone750.log) and [negative controls](audit750.log).
* [First exact replay](../qutrit-four-kernels/replay750.log) and [additional checks](../qutrit-four-kernels/audit750.log). They include direct matrix squares over Gaussian rationals, 102 diagonal orbit tests, 469 matrix and determinant identities, 23 ordinary orbit tests, 786 transfers, frame cancellations and eight rejected mutations.
* [Translation counts](export750.log). The SHA-256 digest of the stand-alone certificate is recorded in [SHA256SUMS](SHA256SUMS).

The optional negative test holds all other coefficients fixed and omits the 51 conditional blocks. It gives the negative net \(-1153985191348616965773/1125899906842624\). This only rejects that particular truncated vector. It gives no upper bound on the visibility.

Use Python 3.13 or a compatible interpreter. Keep sibling experiments in place for the first implementation and the translation. No third-party libraries are used here.

~~~sh
D="$PWD"
K="$D/../qutrit-four-kernels"
cd "$(mktemp -d)"
python3 -IS "$D/replay.py" "$D/three-quarters.gz" 3/4
python3 -IS "$D/audit.py" "$D/three-quarters.gz" 3/4
python3 -IS "$K/verifyk.py" "$K/k750.gz"
python3 -IS "$K/auditk.py" "$K/k750.gz"
python3 -IS "$D/export.py" "$K/k750.gz" local.gz
python3 -IS "$D/replay.py" local.gz 3/4
~~~

## Floating point

The [fit](../qutrit-four-kernels/k750.log) used the same families as the [149/200 construction](../qutrit-four-kernels/Result.md), changing only the visibility. The [block traces](../qutrit-four-kernels/sizes750.log) are descriptive. The solver selected an earlier iterate and the packer reconstructed integer Gram matrices. The candidate only counts after exact replay. See the [earlier unsuccessful trials](../qutrit-adaptive-gram/Search.md).

Use a scratch copy with NumPy, SciPy, highspy and Clarabel. Omit the compiler command and DYLIB assignment away from macOS.

~~~sh
cd ../qutrit-four-kernels
export PYTHONPATH=../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
UNIT=2 MINORS=1 SAVE=k750 IT=60 python kernels.py 4 0 .75 .4 12 10 6
python packk.py k750.npz gen750.gz 4 0 .75 .4 12 10 6
python sizes.py k750.gz
~~~
