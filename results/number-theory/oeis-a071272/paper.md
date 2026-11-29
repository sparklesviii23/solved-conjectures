# Palindromes preserved by multiplication by 11

### A correction to the digit criterion in OEIS A071272

Pomirleanu Vlad-Andrei · 29 November 2026

## Abstract

A positive decimal palindrome belongs to OEIS A071272 exactly when it has odd length and every adjacent pair of digits sums to at most 9. Checking only the middle pair is insufficient: 19091 passes that test, but 11 × 19091 = 210001. More generally, in base b ≥ 3, multiplying a palindrome by bˢ + 1 preserves palindromicity exactly when digits s positions apart sum to less than b.

## Theorem

Let b ≥ 3 and s ≥ 1. Let m be a positive L-digit base-b palindrome, with digits dᵢ indexed from the units digit and extended by zero outside the digit range. Then (bˢ + 1)m is a palindrome if and only if dᵢ + dᵢ₋ₛ < b for every s ≤ i < L. Whenever this holds, the product has exactly L + s digits.

## Proof

Set M = L + s − 1 and write rᵢ for the raw sum dᵢ + dᵢ₋ₛ in column i. The input symmetry gives the raw sums in columns i and M − i agree.

If the product overflowed beyond the L + s columns, its leading digit would be 1, since (bˢ + 1)m < 2bᴸ⁺ˢ. Overflow forces m ≥ bᴸ⁺ˢ/(bˢ + 1) > (b − 1)bᴸ⁻¹, because bˢ > b − 1. Thus both end digits of m would be b − 1. The product would end in b − 1, not 1, so it would not be a palindrome. Without overflow, the shifted leading digit guarantees exactly L + s digits.

Let cᵢ ∈ {0, 1} be the carry into column i, and eᵢ the output digit. The column equation is eᵢ = rᵢ + cᵢ − b·cᵢ₊₁. We have c₀ = c₁ = 0 because the units column contains only the units digit of m. If the output is palindromic, compare columns i and M − i modulo b: their raw sums and output digits agree, so the incoming carry bits agree. Comparing their exact equations then gives the outgoing carries at columns i and M − i agree. Apply incoming-carry symmetry at i − 1 to get cᵢ₊₁ = cᵢ₋₁ for 1 ≤ i ≤ M. All carries therefore vanish. Conversely, when all overlapping raw sums are below b, no carry is generated, and the symmetric raw sums already give a palindrome.

## Decimal classification and counting

Set b = 10 and s = 1. A071272 requires even output length, so L + 1 must be even: L is odd. The theorem requires every adjacent pair, not just the middle pair, to have sum at most 9.

For input length 2k + 1, only the first k + 1 digits are free. Let A be the 10-by-10 matrix with Aᵢⱼ = 1 for i + j ≤ 9 and 0 otherwise, and let v = (0, 1, …, 1). The number of terms is vᵀ Aᵏ 1, where 1 is the all-ones column. The first counts are 9, 45, 330, 2145, 14487, 96624.

## Sources

[1] OEIS A071272, including Chai Wah Wu’s middle-pair conjecture (30 May 2026): https://oeis.org/A071272

[2] nkc-daiki, 196-carry-asymmetry, “Carry-Free Palindrome” theorem: https://github.com/nkc-daiki/196-carry-asymmetry/blob/main/paper.tex

The no-overflow carry lemma overlaps the reverse-and-add argument in [2]. The shifted-product argument explicitly rules out overflow. No priority is claimed. Computational checks are independent of the written proof.
