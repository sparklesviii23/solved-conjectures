# Qutrit moment-profile results

**The unrestricted qutrit lower bound certified by this replay is \(177/250=0.708\).** At \(143/200=0.715\) the remaining minimum-trace interval has narrowed to \((8/25,33/50)\). The computation also establishes all-trace theorems for bands of contact weights and frame moments. The unrestricted \(0.715\) milestone and a certified counterexample remain open.

Let \(m=\min_i\operatorname{tr}A_i\) for a Helstrom contact tuple normalized by \(\sum_i c_i\operatorname{tr}A_i=3\), with \(\sum_i c_iP_i=I_3\). The excess is \(E=\sum_{ij}c_ic_j\operatorname{tr}(P_iP_j)^2-3/2\), where the square is the square of the scalar overlap. The contact reduction uses at most nine labels.

| Visibility | Certified for every tuple at the indicated \(m\) | Remaining in the trace-only cover |
|---|---|---|
| \(177/250\) | \([0,1]\) | Empty |
| \(143/200\) | \([0,8/25]\cup[33/50,1]\) | \((8/25,33/50)\) |
| \(29/40\) | \([0,27301/100000]\cup[233/250,1]\) | \((27301/100000,233/250)\) |
| \(147/200\) | \([0,23859/100000]\) | \((23859/100000,1]\) |
| \(3/4\) | \([0,19539/100000]\) | \((19539/100000,1]\) |

Three new Bernstein tables join the archived ranges. Together they certify 377 interpolation cells and 406,853 pair vertices. A failed sampled table in the low \(0.715\) band had missed an interior violation. The replacement reaches the previous exact endpoint \(3887/12500\). [Pair proof and repair](coupling/Pair-moments.md)

## What passes inside the remaining intervals

* **Near-equal contact weights, arbitrary geometry.** With nine positive contacts, \(143/200\) holds whenever every \(c_i\in[437/1500,563/1500]\). At \(29/40\) the interval is \([991/3000,1009/3000]\). These results allow every \(m\), all frame excesses and independently oriented costs. Twenty exact profiles cover weight ranges for support sizes four through nine. [Weight-profile proof](bands/Weight-profile.md)
* **Small frame excess, arbitrary traces.** All \(m\) pass at \(143/200,29/40,147/200\), respectively, for \(E\le184113143/10^{12},52016103/10^{12},286997/(5\cdot10^{11})\). These inequalities follow directly from a rational lower bound for the distinct STAR surplus.
* **Intermediate excess at \(143/200\).** Every tuple with \(m\le2/5\) and \(E\le3937/100000\) passes. Other certified rectangles include \(m\le7/20,E\le7609/100000\) and \(m\le9/20,E\le699/50000\). The proof subtracts the row's fixed one-body marginal before bounding its moment error. [Exact moment checks](moments/rows.py)
* **Large frame excess.** At \(143/200\) all \(m\) pass for \(E\ge15839/10800\). The sharper trace-dependent condition is \(R_vm(3/2-E)\le1-v\), where \(R_v=3/(1-v)-2\). The global bounded polar envelope also passes both Hesse fixtures at \(3/4\) and gives zero leakage on a coordinate basis. Its upper bound alone remains too loose on the four archived off-Hesse test fixtures. On all four, exact conditional-pair scores pass at \(143/200\). [Polar proof](majorant/Global-majorant.md)

## An exact worked obstruction to combining only the scalar branch tests

There is a physical tuple at \(m=63/100\) with \(E=49852933390921/1459037016000000\). Three equally spaced phases in each of the three coordinate planes give group contact weights \(6/25,23/60,113/300\), repeated three times each. For plane \(g\), prescribe squared coordinate amplitudes proportional to \(u_{g+1}\) and \(1-u_{g+2}\) in those coordinates, cyclically, where \(u=(48,35,63)/100\). Give every cost in the three groups eigenvalue \(1-e_g\) on the missing coordinate, with \(e=(48,50,49)/100\). The remaining eigenvalue \(e_g\) is on the other complementary axis. The first label has trace \(63/100\), and all others have the common trace required by normalization. The phase sums vanish and each coordinate receives total mass one.

All 72 oriented binary assignments fail on this same tuple at \(143/200\). The new checker reconstructs every joint cost trace from the projector Gram matrix. All pivots of the optimized conditional pair with the best fixed normal report have surplus at most \(-1097/100000\). All pivots of the switched planted-qubit test in the profile have surplus at most \(-37/2500\). The bounded polar upper estimate exceeds its budget on this tuple. The actual distinct ternary STAR surplus is at least \(201/10000>0\). Thus this tuple identifies information lost when compressing to the branch bounds. It supplies a passing ternary strategy and cannot serve as a counterexample. A separate Hesse family shows that raising \(Q_i\) can leave the entire reciprocal pair gain identically zero. [Tuple construction and checks](moments/shared_tuple.py)

The outstanding \(0.715\) implication concerns physical tuples in the open middle trace interval outside the certified weight and moment regions. For nine independent contacts, the full binary constraints are now exactly evaluable from the shared pair data. A joint certificate can use the signed, row-dependent STAR recovery terms and the full binary determinant with the same \(Q_i\) and \(E\). The separate bounds and rejected fitting runs give no proof that such tuples fail simulation. No physical tuple defeating all projective assignments was identified.

## Standalone replay

Run the following from an empty directory, with the absolute path to this folder substituted for PROJECT. Standard Python 3 with assertions enabled suffices. The full run includes the prior unrestricted proof, the new rational tables, the local outward-rounded polar enclosures and the exact physical fixtures.

~~~sh
python3 -IS "PROJECT/verify_moment_profile.pyz"
~~~

[Standalone verifier](verify_moment_profile.pyz) · [Full replay transcript](full-replay.txt) · [Certified weight data](bands/weights.json)
