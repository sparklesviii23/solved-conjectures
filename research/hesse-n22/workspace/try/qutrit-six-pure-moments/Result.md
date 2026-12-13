# Six outcomes with a rank-two contact of trace at least one half

**Exact computer-assisted theorem.** Suppose
$$
 B+\sum_{i=1}^{5} u_i P_i=I,\qquad \operatorname{tr} B\ge 1/2,
$$
where $B\succeq 0$ and each $P_i$ is a rank-one qutrit projector with nonnegative weight. Let $A_B,A_i$ be positive semidefinite, $A_B B=0$, $A_i P_i=0$. Suppose $B$ has rank two, or $A_B$ has rank at most one. Then some orthonormal basis of projectors $R_b$ and labeling $j(b)$, with repetitions allowed, satisfy
$$
 \sum_{b=1}^{3}\operatorname{tr}(A_{j(b)}R_b)
 \le \frac{20687}{300000}\sum_{b=1}^{3}\operatorname{tr}A_{j(b)} .
$$
The corresponding visibility is $0.79313>v_H$. The general six-contact and unrestricted qutrit problems remain open.

A zero cost wins by constant assignment. A zero ordinary weight can be discarded by the [five-outcome theorem](../qutrit-five-outcome-796/Result.md). Otherwise rescale to $A_B=Z$ with $Z$ a unit-trace rank-one projection. Put $s=3-\operatorname{tr}B$. The [earlier exact result](../qutrit-six-pure-extended/Result.md) covers $s\le2.40$. The new intervals extend the result continuously through $2.50$. The remaining rank-two case in the extreme input reduction requires $0.1295<\|B\|\le\operatorname{tr} B<0.50$. Six rank-one effects are a separate case.

## Exact verification

Use the [pair reduction](../qutrit-six-pure-support/Proof.md), [mixed cost proof](../qutrit-six-pure-extended/Proof.md) and [independent rational checker](../qutrit-six-pure-extended/replay.py) with the same conventions. The only changes needed for these intervals are the band endpoints and the integer Gram data. Each file has 8,106 local positive definite blocks and 8 additional harmonic or mixed blocks. The degree-twelve discovery uses weight features and the projected cost terms.

| Closed interval for $s$ | Data | Lower gap in units of $10^{-12}$ |
|---|---|---:|
| 2.40 to 2.45 | [d1245](d1245.json.gz) | 42772529 |
| 2.45 to 2.47 | [d1247](d1247.json.gz) | 37845501 |
| 2.47 to 2.49 | [d1249](d1249.json.gz) | 18028976 |
| 2.49 to 2.50 | [d12half](d12half.json.gz) | 6854583 |

These are margins after deducting both error bounds. They are in certificate units and give no automatic visibility increment. Run from this directory with standard Python and the sibling checker.

~~~sh
python3 -IS coverage.py
python3 -IS reject.py
~~~

[coverage.py](coverage.py) checks adjacency and replays all 32,456 positive blocks. See [coverage.log](coverage.log) and [five rejection tests](audit.log). A positive numerical objective in the third band initially produced a [negative verified gap](rejected1249.log). [Correcting the equality residual](fix1249.log) before packing gave the valid certificate. The last band also uses [a correction](fixhalf.log).

## Numerical discovery and failures

* The first two searches at [2.45](d1245.log) and [2.47](d1247.log) worked. The [wider interval from 2.45 to 2.50](d1250.log) missed. The [narrower search to 2.49](d1249.log) and [last step to 2.50](d12half.log) led to the checked data.
* [fixed.py](fixed.py) restricts the least price among all six labels, including the pure price 1. The binary ratio bound gives an upper bound on the other prices. On $s\in[2.48,2.50]$ degree ten gave a positive estimate at [minimum up to 0.32](m32.log), and missed [0.32 to 0.55](m55.log) and [0.55 to 1](m1.log). These runs do not establish coverage.
* [bridge.py](bridge.py) links the marked pairs to separate assignments on three ordinary labels, as in the [general marked experiment](../qutrit-six-linked-triples/Result.md). Use $B\in[l(I-Z),h(I-Z)]$ in Loewner order with $l=\max(0,2-s_{\max})$ and $h=\min(1,3-s_{\min})$. Thus the upper evaluation of a last-slot linear matrix is $M(I)-l(M(I)-M(Z))$ before subtracting $uM(X)+vM(Y)$, and the lower evaluation uses $h$. A [numeric check](trans.log) tested 660 substitutions. The [2.50](br25.log) and [2.70](br27.log) searches found no positive margin.

The optional numerical commands are in [search.sh](search.sh) for a macOS copy with the workspace modules, NumPy, SciPy and a C compiler. Run in a separate copy since the searches write files.

~~~sh
bash search.sh
~~~
