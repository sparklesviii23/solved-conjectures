# Physics #8: run-and-tumble exit laws with one interface

On [0,L] take two fixed starts 0<x₁<x₂<L. In each layer the speeds are +p,−q and the switching rates are α for +→− and β for −→+, all strictly positive; the constants may differ by layer. At the interface the particle crosses continuously, retaining its direction until the next switch. Observe joint exit time and side for each separately prepared initial direction.

## An exact ambiguity for any pair of prescribed starts

Fix K>L, constant α,β, and base speeds p,q. For each b∈(x₂,L), set the speeds to +p,−q to the left and multiply both by (L−b)/(K−b) to the right. Use the increasing coordinate y=x up to b and y=b+(x−b)(K−b)/(L−b) afterwards. This fixes both start coordinates and changes every member of the family to the identical process on [0,K] with speeds +p,−q and rates α,β. Coupling by the same direction-switch clock proves identity of the full exit laws, not just selected moments. These interfaces are genuine and distinct, not related by reflection. For L=1, x₁=1/4, x₂=1/2, K=5/4, b=3/4 or 7/8, the right speed scales are respectively 1/2 and 1/3.

## Bracketing suffices for exact recovery

Suppose it is known that x₁<b<x₂. Let Fᵢᴱ(s;x) denote E[exp(−sτ) 1(exit E)] from direction i. The earliest right arrival time from x is T⁺(x)=∫ₓᴸ1/p, with weight exp(−H⁺(x)), H⁺(x)=∫ₓᴸ α/p, in the initially right-going data. Any path that spends positive time going left is strictly later because the derivative of the positive travel coordinate is 1 while going right and strictly negative while going left. By reflection, the left ballistic arrival time is ∫₀ˣ1/q with weight exp(−∫₀ˣ β/q). Thus the left atom at x₁ gives q and β in the left layer; the right atom at x₂ gives p and α in the right layer.

At any strict layer interior, the high-frequency transform ratios are
lim s F₋ᴿ/F₊ᴿ = βp/(p+q), and lim s F₊ᴸ/F₋ᴸ = αq/(p+q), as s→∞. To prove the first, condition on the first −→+ switch position y≤x. The exact integral is ∫₀ˣ (β(y)/q(y)) exp(−∫ᵧˣ(s+β)/q) F₊ᴿ(s;y)dy. The pathwise bound F₊ᴿ(s;y)≤exp(−sT⁺(y)) gives F₋ᴿ(s;x)≤(C/s)exp(−sT⁺(x)) uniformly, since both slownesses have a strictly positive minimum. In the first +→− switch formula for F₊ᴿ, the same bound for F₋ᴿ gives exp(sT⁺(x))F₊ᴿ(s;x)=exp(−H⁺(x))+O(1/s) uniformly: the discount for the initial positive segment and T⁺ at the switch point sum to T⁺(x). Insert this uniform expression into the first integral. The integral away from x is exponentially small; locally the coefficient tends to (β/q)exp(−H⁺(x)) and the endpoint exponential has slope s(1/p+1/q). Multiplying by s and dividing by the aligned transform gives βp/(p+q). The other ratio follows by reflecting coordinates and interchanging directions.

At x₁ the first ratio gives the missing p from known strictly positive β,q, then the second gives α. At x₂ the second ratio gives the missing q from known α,p, then the first gives β. Now all layer constants are known. A crossing ballistic arrival time is affine in b with nonzero slope if the corresponding speed changes. If neither speed changes but either rate changes, a crossing negative log ballistic weight is affine in b with nonzero slope. If all four constants agree there is no physical interface to reconstruct.

This is ideal exact identifiability, not a noisy-data claim. Forward background: https://arxiv.org/abs/1506.08046.
