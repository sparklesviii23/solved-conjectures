# Three results at the qutrit Hesse visibility

Put $t_H=(1+4\cos(\pi/9))/6$ and $T=3+6t_H$. The [general lower bound](../qutrit-beyond755/Result.md) is $19/25$. The unrestricted equality $v_3=t_H$ remains open.

The sharp polar and stability results concern unit rays $v_i$ in complex dimension three, with $P_i=v_iv_i^*$ and $\sum_i p_iP_i=I/3$ for at most nine positive weights. All comparisons with Hesse allow a common unitary and a permutation of labels. Vector phases are immaterial.

1. **[Sharp polar theorem](../qutrit-sharp-polar/Result.md).** For some independent triple with Gram matrix $G$, the squared trace $(\operatorname{tr}\sqrt G)^2$ is at least $T+\nu$, where $\nu=\sum_{ij}p_ip_j|\langle v_i,v_j\rangle|^4-1/6$. Hesse uniquely minimizes the maximum of $\sum_{a=1}^3 |\langle e_a,v_{i_a}\rangle|^2$ over all orthonormal bases and label assignments. The minimum is $1+2t_H$. This rules out strict separation by costs $A_i=a(I-P_i)$ with common $a$.
2. **[Local theorem](../qutrit-hesse-local/Result.md).** Let $H_i$ denote the nine Hesse projectors. For every nine-outcome POVM $E$ with $\sum_i\|E_i-H_i/3\|_F^2\le 1/270^2$, depolarization to $t_H$ admits a simulation by labelled projective measurements. The effects can have arbitrary ranks. A separate result excludes arbitrary separating costs on contact rays with $\max_i\|P_i-H_i\|_{\rm op}\le 1/50$.
3. **[Stability theorem](../qutrit-polar-stability/Result.md).** If every independent triple satisfies $(\operatorname{tr}\sqrt G)^2\le T+10^{-8}$, all nine contacts are present and they satisfy the $1/50$ bound. This connects near equality in the polar theorem to the dual part of the local theorem.

The outstanding case allows unequal traces and directional costs $A_i\succeq 0$ with $A_iP_i=0$ outside the certified neighborhood. The two distances above refer to different objects.

## Reproduce the arithmetic

From the repository root, run

```sh
python3 -IS research/hesse-n22/workspace/try/qutrit-hesse-checkpoint/replay.py
```

The [runner](replay.py) uses a fresh temporary directory for each check and compares the output with the archived log. See the [combined log](replay.log) and [checksums](SHA256SUMS). The polar script checks examples, moment identities on those examples and the Hesse enumeration. The local script certifies the finite frame calculation. The stability script checks rational bounds. The written arguments supply the deductions for general inputs.

[Research record on issue 43](https://github.com/sparklesviii23/solved-conjectures/issues/43)

For a small offline copy, extract [qutrit-hesse-checks.zip](qutrit-hesse-checks.zip) into an empty directory. From that directory run

```sh
cd qutrit-hesse-checkpoint
shasum -a 256 -c SHA256SUMS
python3 -IS replay.py
```

The archive includes the sibling Python modules imported by the polar examples. Links to other experiments and the research discussion require the repository or internet access.
