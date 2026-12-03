# Exact minimum-trace sweep

Write the normalized contact weights as \(p_i=c_i/3\) and the minimum normalized cost trace as \(m=\min_i s_i\). The table lists closed intervals proved for every admissible tuple at that \(m\). The exact intervals are the union of the archived and new certificates replayed here.

| Visibility | Covered minimum traces | Remaining minimum traces in the trace-only sweep |
| --- | --- | --- |
| \(3/4\) | \([0,19539/100000]\) | \((19539/100000,1]\) |
| \(147/200\) | \([0,23859/100000]\) | \((23859/100000,1]\) |
| \(29/40\) | \([0,27301/100000]\cup[189/200,1]\) | \((27301/100000,189/200)\) |
| \(143/200\) | \([0,3887/12500]\cup[69/100,1]\) | \((3887/12500,69/100)\) |
| \(177/250\) | \([0,1]\) | None |

The axial, spectral, and volume-polar sufficient conditions can also exclude tuples in the remaining intervals. Those conditions use measurements of the tuple beyond \(m\). The new spectrum-aware volume-polar contraction requires each row’s directed second cost moment and the frame’s squared-overlap moment. The existing conditional-pair and planted-qubit tables interpolate probability and trace, and a profile using both new moments is still needed to close a whole minimum-trace band with the contraction. The best gap-free bound in the replay remains \(177/250\).

## Low-trace additions

The unconditional pair strategy with a least-cost default has surplus at least
\[
\frac{2(1-v)-vm}{3}-B-C+3B\sum_i p_i^2s_i
\]
under the binary-failure constraints, using the two scalar cubic inequalities in the [archived derivation](../../qutrit-075/tails/Trace-dependent.md). The low-trace verifier checks both cubic inequalities using rational Bernstein subdivision.

For each new band \([\ell,h]\), use
\[
p^2s\ge\lambda ps+\mu p+c_{\rm type},\qquad c_{\rm type}\le0 .
\]
One contact has minimum trace and eight others suffice by the support bound. The verifier encloses the traces allowed by binary failure on each probability interval, then minimizes the quadratic in \(p\) at both trace endpoints. The sum of these inequalities gives \(\sum_i p_i^2s_i\ge\lambda+\mu+c_{\rm min}+8c_{\rm other}\). Substituting \(h\) and this bound proves strict surplus across every band. The numerical proposal script is independent of exact acceptance. [Verifier](collision.py) · [Rational band data](collision.json)

## Conditional-pair additions

At \(143/200\), two new bands join \([69/100,3/4]\) to the old high tail. At \(29/40\), two new overlapping bands join \([189/200,1]\). They use the archived all-distinct ternary strategy coupled to polar pair planes, with the archived trace-slope correction on \([7/10,3/4]\). The archived checker validates the full continuous domains. A trial at \(143/200\) on \([311/1000,8/25]\) returned a positive numerical fit, but the rounded inequalities failed the exact replay. Trials near \(m=1\) at \(147/200\) produced no accepted profile. [Rounding and acceptance](accept_high.py) · [Sweep verifier](audit.py)

The [sweep verifier](audit.py) executes the archived qutrit replay in an empty temporary directory under Python with the flags -IS. The option --skip-archived checks the exact partial intervals above \(177/250\).
