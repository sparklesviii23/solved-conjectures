# Signed digits and the multiplicity-two question

**Unfinished research notes.** The five linked drafts record work in progress when the proof search stopped. The combined argument has not been completed or verified. No theorem for every starting integer with multiplicity two is claimed here.

The auxiliary target was to represent $a/2^n$, with $1\le a\le n+1$, as a finite sum of $w_j=j/2^j$ with $j>n$ and coefficients in $\{-1,0,1\}$. A signed expansion for $a=2$ would give an expansion of $w_n$ with coefficients at most two. Indeed $\sum_{j>n}w_j=(n+2)2^{-n}$. Subtract the signed expansion from this sum. Beyond its support the remaining digits are all ones. Choose $K=2^m-m$ beyond that support, with $m\ge2$. The remaining infinite tail is exactly $2w_{K+1}+w_{2^m}$, so it can be made finite.

## Notes in reading order

1. [Signed prefixes](signed_prefix.md) studies the remainders attainable by changing a pair of digits from $(0,1)$ to $(1,-1)$. The change in the sum is exactly $-2^{-i}$ for a pair starting at $i$.
2. [Two-coordinate entropy](signed_projection.md) studies the information in a frequency and a multiple of that frequency when the multiplier may depend on the digits.
3. [Two entropy inequalities](signed_pressure.md) treats the frequency blocks for an auxiliary probability distribution on signed digits.
4. [Low activity and short intervals](signed_arcs.md) seeks to confine frequencies with few active positions to a union of small intervals.
5. [Terminal congruence](signed_terminal.md) estimates the mass in a final congruence class for the signed distribution.

## Unfinished step

For a fixed prefix level $K$ and a family of integer remainders $\Gamma$, let $\widehat\Gamma(\theta)$ be the mean of $\exp(2\pi i r\theta)$ over $r\in\Gamma$. For independent signed digits with the probabilities in the terminal note and parameters $d_j$, write $P_d(x)=\cos^2(\pi x)-d\sin^2(\pi x)$. The probability of an exact match to an independently uniform $r\in\Gamma$ is
$$
 2^{-t}\int_0^{2^t}\widehat\Gamma(-\theta)
 \prod_{j=1}^t P_{d_j}\big((K+j)\theta/2^j\big)\,d\theta.
$$
This follows by integrating each character over a period. The proposed approach was to choose two successive ranges of small positive parameters after an initial block with parameter zero, bound the absolute contribution outside the intervals in the fourth note, and show that the contribution inside them dominates. The choice of parameters and the uniform comparison for the same $K,\Gamma,t$ were still under review.

The original problem requires distinct indices. The prefix change above introduces a negative digit. Even a complete signed argument would need an additional step to give the required binary expansion.
