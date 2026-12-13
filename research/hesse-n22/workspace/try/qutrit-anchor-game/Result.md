# A unique heaviest label need not occur in a winning assignment

**Exact counterexample to a restricted strategy.** On an extreme six-ray qutrit resolution, every assignment using the largest weight loses by more than $10^{-5}$ at $v_H=(1+4\cos(\pi/9))/6$. Every binary assignment also loses by more than $10^{-5}$, even without that label. The largest weight is $613/1000$. An explicit Fourier basis omitting it has loss below $-3/25$. This is an obstruction to a shortcut in a proof of N22. It is consistent with the Hesse conjecture.

## Replay

Use standard Python 3.10+ without optimization.

~~~sh
python3 -IS verify.py
python3 -IS audit.py
~~~

[Exact log](exact.log) · [integer data](proof.json) · [Schur-complement checks and mutations](audit.log). The audit accepts one perturbed certificate that retains a positive lower bound and rejects six that fail.

## Construction

Write $P(v)=vv^*$ and $E_i=P(e_i)$ in the standard basis indexed from zero. Let
$$
 a=0.613,\quad u=0.4612,\quad v=(3-a-2u)/3=0.4882,\quad
 x=(1-a)/(2u),\qquad y=1-1/(3v).
$$
All finite decimal inputs are rational. Use the rays
$$
 r_0=e_0,\qquad
 r_\pm=\sqrt{x}\, e_0\pm\sqrt{1-x}\,e_1,\qquad
 h_j=\sqrt{y}\,e_1+\omega^j\sqrt{1-y}\,e_2\quad (j=0,1,2),\qquad \omega=e^{2\pi i/3}.
$$
Their weights are $a,u,u,v,v,v$. The off-diagonals sum to zero. The diagonals sum to $(a+2ux,2u(1-x)+3vy,3v(1-y))=(1,1,1)$. The six projectors are real-linearly independent. In a zero relation the $12$ entry forces three equal coefficients on the last group, and the $22$ entry forces them to vanish. The $01$ entry then makes the two sign coefficients equal, and the $11$ entry makes them zero. The remaining coefficient is zero too. Any decomposition into two measurements would give supported perturbations, hence such a linear relation. This proves extremality.

Use
$$
 A_0=mE_1+nE_2,\qquad
 A_\pm=t(E_0+E_1-P(r_\pm))+wE_2,\qquad
 A_{h_j}=cE_0+b(E_1+E_2-P(h_j)),
$$
where $(m,n,t,w,c,b)=10^{-6}(354189,416112,243251,859552,16223,991808)$. These positive costs have their assigned rays as kernels. Set $\alpha_H=(1-v_H)/3$. Loss is the sum of the assigned column expectations of $A_i-\alpha_H\operatorname{tr}(A_i)I$.

## Lower bounds for the restricted assignments

Write $\alpha_-=0.06895719$ and $\alpha_+=0.06895720$. The relation $T(T-6)^2=24$ for $T=9-18\alpha_H>6$ and rational comparisons give $\alpha_-<\alpha_H<\alpha_+$. Use $C_i=A_i-\alpha_+\operatorname{tr}(A_i)I$ for lower bounds. Put $\varepsilon=10^{-5}$. Constant assignments have $\operatorname{tr}C_i>\varepsilon$. For every ordered pair of distinct labels the verifier checks
$$
  C_i-C_j+(\operatorname{tr}C_j-\varepsilon)I\succ0 .
$$
This suffices when one column is assigned to $i$ and two to $j$.

For each triple of distinct labels containing zero the file gives a Hermitian $Y$ and three real numbers $\lambda_i$ satisfying
$$
  C_i-Y-\lambda_i I\succ0,\qquad
  \operatorname{tr}Y+\sum_i\lambda_i>\varepsilon .
$$
Sum the three inequalities against any three positive trace-one effects summing to identity. This proves the claimed bound for those effects, in particular for every assigned basis.

Changing the sign of $e_0$ exchanges the two sign labels. A phase on $e_2$ puts any one trine label at phase zero, or any two at phases $\pm\pi/3$. Thus there are five unordered pair types, tested in both orders, and three required triple types. Indices 0,1,2 in the code are the marked and two sign labels. Index 3 denotes a trine singleton at phase zero. The pair 4,5 denotes two trine labels in the rotated coordinates. These are representatives for different tests.

Let $D=\operatorname{diag}(\sqrt{x/(1-x)},1,\sqrt{(1-y)/y})$. Each proof record contains $10^8 DYD$ and $10^8\lambda$. Congruence by $D$ gives rational entries except for a rational multiple of $i\sqrt3$ in the $12$ entry and its conjugate. For example the $01$ entries of the sign costs become $\mp tx$, and the $12$ entry of a trine cost becomes $-b(1-y)$ times the conjugate phase. Leading principal minors suffice. The trace of $Y$ is recovered using $D^{-2}$.

## Assignment without the heaviest label

Give the three orthonormal columns $(e_0+\omega^j e_1+\omega^{2j}e_2)/\sqrt3$ their respective trine labels. Their total loss is
$$
 (1-3\alpha_H)(c+b)-2b\sqrt{y(1-y)}<-3/25 .
$$
The last comparison uses $\alpha_-$ and one squaring.

## Floating-point discovery

A [finite stress test](base.log) on 25 structured and 180 random frames missed the obstruction. The [SDP](game.py) optimizes complementary costs and the above triple witnesses simultaneously. [Gradient searches](hunt.py) at a [fixed weight 0.5](fixed.log), [0.6](max60.log) and [0.75](max75.log) varied the resolution. Only the latter two included a penalty on other weights above the marked one. A positive iterate at 0.6 suggested the two groups in the construction. [Finite-difference diagnostics](grad.log) use several step sizes because individual differences are sensitive to solver tolerances. The [family scan](family.log) and [one-variable searches](curve.log) gave a change of sign near 0.613. No optimal cutoff is asserted. The [final fit](fitted.log) gives the rounded witnesses used above.

For numerical reproduction in a separate workspace copy with NumPy, SciPy and Clarabel use

~~~sh
export PYTHONPATH=../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python game.py 180
python hunt.py
python hunt.py .5 6 137 16 75 0 0 1 fixed
python hunt.py .60 6 138 12 70 2 0 1 max60
python hunt.py .75 6 139 10 75 2 0 1 max75
python family.py
python threshold.py
python fit.py
python3 -IS verify.py
~~~
