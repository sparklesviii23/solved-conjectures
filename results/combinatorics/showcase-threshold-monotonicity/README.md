# Showcase Showdown: the rising thresholds

**Proved.** In the asymmetric no-information Game II.3, the ordinary and privileged cutoffs in the Nash equilibrium of Proposition 7 both strictly increase with the number of players. Both tend to 1. This resolves the numbered [Conjecture 1 in Bayón et al., §6.3](https://arxiv.org/html/2504.08822v1#S6.SS3), [journal DOI](https://doi.org/10.1016/j.amc.2025.129368). It is distinct from [the disproof of the strong-Nash prediction in Remark 9](../showcase-showdown/README.md).

## 1. Normalize the two indifference conditions

For a player using cutoff z, the bust probability and score CDF at positive t are

    P(z) = 1 − exp(z)(1−z),
    F_z(t) = 1 − exp(z)(1−max(z,t)).

This is the score distribution used in the paper. Write x=x_n and y=y_n for the selected pair of thresholds from Lemma 9 and Proposition 7, with x<y. Put H_x(t)=1−exp(x)(1−t) for t≥x. The two indifference identities in Proposition 7 are

    P(x)^(n−2) P(y) = ∫[x,1] F_x(t)^(n−2) F_y(t) dt,                (O)
    H_x(y)^(n−1) = y P(x)^(n−1) + ∫[y,1] H_x(t)^(n−1) dt.        (P)

These are the threshold equations in integral form. For example, with a=exp(x), b=exp(y), A=H_x(y), and Q=P(y), the right side of (O) is

    −Q P(x)^(n−1)/[a(n−1)] + [na+b(A^n−1)]/[n(n−1)a²].

This follows by splitting at y and using F_y(t)=1−b/a+(b/a)H_x(t) above y. Moving the first term to the left gives (18a); evaluating the last integral in (P) gives (18b).

The cutoffs are interior. If y=1, (P) would give 1=P(x)^(n−1), impossible for x<1. If x=0 and n≥3, (O) has zero left side and strictly positive right side. For n=2 the ordinary rival factor is absent, and the integral of F_y strictly exceeds P(y) because y<1. Thus 0<x<y<1.

## 2. The ordinary threshold strictly increases

For 0<z<1 write the normalized CDF

    R_z(t) = F_z(t)/P(z) = 1 + (t−z)_+ /(exp(−z)−1+z).

The denominator is positive and strictly increasing in z. Hence R_z(t) is nonincreasing in z, and strictly larger at a smaller z whenever t exceeds that smaller z. In particular R_x(t)>R_y(t) for t>x. Dividing (O) gives

    1 = ∫[x,1] R_x(t)^(n−2) R_y(t) dt.

Let x′,y′ be the thresholds at n+1 players. If x′≤x, the new interval [x′,1] contains [x,1]; on (x,1) its integrand is at least R_x(t)^(n−1), strictly larger than the old integrand. This uses R_x′≥R_x and R_y′≥1. The new integral would strictly exceed 1, a contradiction. So x′>x.

## 3. The privileged threshold strictly increases

For positive integer k define

    V_k(x,y) = [y P(x)^k + ∫[y,1] H_x(t)^k dt]/H_x(y)^k.

On the unit interval with uniform measure this is the kth moment of the positive function Z equal to P(x)/H_x(y) on [0,y) and H_x(t)/H_x(y) above y. At the old pair V_k=1 for k=n−1 by (P). The function Z is not almost everywhere constant: it increases strictly on (y,1). Strict Jensen applied to Z^k with the power (k+1)/k gives V_(k+1)(x,y)>1.

For fixed y, V_k is nondecreasing in x on 0<x<y. In the first ratio above, P(x) increases while H_x(y) decreases; in the second use H_x(t)/H_x(y)=1+exp(x)(t−y)/H_x(y), also nondecreasing in x. For fixed x, V_k strictly decreases in y on x<y<1: the numerator has derivative P(x)^k−H_x(y)^k<0, while the positive denominator increases.

Were y′≤y, we could first increase x to x′ with y fixed, then decrease y to y′. Both comparisons stay in the domain since x′<y′≤y. They give V_(k+1)(x′,y′)≥V_(k+1)(x,y)>1, contradicting (P) at the new pair. Thus y′>y.

## 4. Both converge to 1

If the increasing ordinary thresholds had limit L<1, choose a fixed t₀ with L<t₀<1. For all t≥t₀, R_(x_n)(t) is bounded below by 1 plus a positive constant independent of n, using exp(−x_n)−1+x_n≤exp(−1). The ordinary normalized integral would diverge as n increases. Hence x_n tends to 1, and x_n<y_n<1 gives the same limit for y_n.

## Replay and scope

- `python3 verify.py` reproduces the threshold sequence for n=2,…,30 by bisection and closed-form integration. It is an illustrative numerical check, not a proof or interval certificate.
- `lean Proof.lean` checks two division-free ratio comparisons on common integer scalings, without additional axioms. The real-analysis argument including strict Jensen is the proof above, not an end-to-end Lean formalization.
- The result is about the specific Nash profile in Proposition 7; it makes no claim about uniqueness among arbitrary strategies. No publication priority is claimed.

## Large-game limit: threshold gap and tie-break advantage

Let x=x_n be the ordinary threshold, y=y_n the privileged threshold, and W_n the privileged player's winning probability in the Proposition 7 profile. All logarithms are natural. As n tends to infinity,

    e n (1−x) = log n + 1 + o(1),
    e n (1−y) = log n + 1 − log 2 + o(1),
    e n (y−x) → log 2,
    n W_n → 1 + 1/e.

Each ordinary player wins with probability asymptotic to 1/n. Thus the designated tie-break winner is about 36.8% more likely to win than any one ordinary player, even though their absolute probability gap vanishes.

**Proof.** Write d=1−x, s=1−y, k=n−1, b=exp(x), c=exp(y), p=1−bd, q=1−cs and h=1−bs. Then 0<s<d→0 by Sections 1 and 4, so b,c→e and p,q→1.

1. In the normalized ordinary identity, the privileged CDF ratio is between 1 and 1/q. Hence the ordinary-only integral J=∫[x,1] (H_x(t)/p)^(n−2) dt satisfies q≤J≤1. Direct integration gives J=(p^(−k)−1)p/(bk). Thus J→1 and p^k∼1/(en), which implies −k log p=log n+1+o(1). Since −log p≥bd, we first get d=O(log n/n). Now −log p=ed+O(d²), and nd²→0, giving the first threshold expansion.
2. The privileged condition (P) gives h^k=y p^k+(1−h^n)/(bn). The right side is O(1/n), so 0≤h^n≤h^k→0. Substitution gives h^k∼2/(en), hence −k log h=log n+1−log 2+o(1). Because s≤d, we have −log h=es+O(d²); multiplication by k again makes the error vanish. This gives the second threshold expansion and their gap.
3. By [Eq. (19)](https://arxiv.org/html/2504.08822v1#S6.SS3), the win probability splits into the all-bust outcome q p^k∼1/(en) and the probability c(1−h^n)/(bn)∼1/n of winning with a positive score. All ordinary probabilities are equal and sum to 1−W_n, hence each is asymptotic to 1/n. The all-bust term accounts for the leading excess of the privileged player's probability over that of any one ordinary player.

**Replay.** Run `node check_asymptotics.js`. Nested bisection and closed-form integrals illustrate the limits through n=1,000,000. The calculation is floating point; the proof above does not use it. The existing Lean file still checks only the ratio comparisons for the monotonicity result, not these asymptotic estimates.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
