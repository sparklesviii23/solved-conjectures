# Fischer's Conjecture 2: strengthened counting bounds

For distinct unrooted binary trees T,U on the same n labelled leaves, let A_k(T) contain the binary characters of parsimony score k on T. Let Δ_k be the sum of rival score minus k over A_k(T), counting complements separately. The conjecture asks for Δ_k>0 at n≥3k+3, for all positive k. Source: https://doi.org/10.1007/s00026-024-00725-y.

## Deficit propagation

Fix an optimal vertex assignment of score s. Let C be its s change edges. These form a matching, since flipping an internal vertex with two incident changes improves the assignment. Assign weight -1 to C and +1 to the other edges. Flipping a vertex set changes the cost by the sum of boundary weights.

For an oriented edge uv, let h(u,v) minimize the internal boundary weight on the u-side over all connected internal-vertex sets containing u, omitting uv. If u is a leaf, h is infinity. At an internal vertex, h(u,v) is the sum over the two other neighbors x of min(w(ux),h(x,u)). Optimality implies h(u,v)+w(uv)≥0. It also implies the sum of the three incoming min terms is nonnegative (minimize the boundary of a connected set containing u).

Write b(u,v)=1-min(w(uv),h(u,v)). Cut edges send 2 both ways. Across uncut edges, the output from an internal vertex is max(0,b1+b2-1) using the other two inputs. The three inputs sum to at most 3. At an unmarked (no cut) vertex, the possible triples, up to permutation, are 000, 100, 200, 110, 210, and 111. The total output never exceeds the total input. At a marked vertex one input is 2. The other pair is 00 or 10, and the output into uncut edges exceeds their input by exactly 2.

The message received by an uncut leaf is 1 minus the score change when that leaf flips. This follows by optimizing the component of flipped vertices containing that leaf (all other components have nonnegative cost change). A cut leaf's flip lowers the score by one, so its received 2 also gives the correct change. If q leaves are cut, the local balance summed over all uncut edges gives
```
number of neutral flips + 2 * number of decreasing flips ≤ 4s
number of nonincreasing flips ≤ 4s - q.
```
If s≥1 and n>4s, some flip increases the score. At a lossless vertex an incident edge with both directions zero forces all incident edges to have both directions zero. This follows from the list of triples above and also holds at marked vertices, where there are no such edges. The path from an increasing leaf to the nearest cut must therefore encounter a loss. Both bounds improve by one. If the weighted deficit is exactly 4s-1, the loss occurs at a unique vertex. Every increasing leaf lies in its uncut component, by the same path argument. We also use the bound of 2s on decreasing flips, since flipping a leaf outside the endpoints of a fixed packing of s edge-disjoint opposite-state paths preserves the packing.

## All k far from the cutoff

Put r=k-1 and let d>0 count missing internal splits in either direction. A character of rival score s<k has an optimal cut set containing a missing U split. Otherwise the same splits would realize it on T. Its two orientations are determined by its cut set, giving total negative weight at most
```
2d * sum_{j=0}^{r-1} (r-j) binom(2n-4,j).
```
For each oriented missing T split, add r pendant flips with distinct cut edges whose endpoints on different cuts are at distance at least three. The T optimum is unique: a connected flipped set of t internal vertices has t+2 boundary edges, and for t≥2 each boundary cut endpoint can be matched to a distinct neighboring internal vertex of the set that is not another cut endpoint. Hence at most floor(t/2) cuts occur on its boundary. For t=1 there is at most one. This proves strict increase for every nonempty internal flip set and ensures the constructed characters from different oriented missing splits are distinct.

On U the split starts at score at least two. With j flips used, stop imposing increases if the score reaches 2k-j, as the remaining r-j flips cannot bring it below k+1. Otherwise require an increase at scores up to 2r. The exceptional initial score 2r+1 only requires a nondecreasing first flip. At most 8r leaves are excluded by the U conditions. Each previous cut on T excludes at most 16 leaves (those within distance three of one of its endpoints). Thus the positive weight is at least 2d(n-24r)^r/r!. For n≥48r² the numerator (n-24r)^r is at least n^r/2 by Bernoulli. The negative sum without 2d is strictly below 2(2n)^(r-1)/(r-1)!, by comparison with sum_{h≥0}(h+1)4^(-h)=16/9. Consequently n≥max(48r²,2^(r+1)r) suffices for every k≥2.

## Counting the two leaf flips at k=3

For n≥22 the negative charge per oriented missing split is at most 2n-8. With rival score two the second cut cannot be the missing split or one of its four adjacent edges, so it has at most 2n-8 choices. Rival score one adds a charge of two only if the split has score three on T. Then at least n-11 pendant flips increase its score in T. At most four of these are already excluded by adjacency in U, so at least n-15 choices are saved from the score-two charge. This covers the extra two.

Fix an oriented missing split e of T. Exclude first or second tips whose parent equals or neighbors an endpoint of e. The four side directions at the endpoints contribute values 0,1,2 to this exclusion, where a leaf neighbor contributes 1 and an internal neighbor contributes its number of leaf children. Let f be their sum, t the number of twos, and z the number of zeros. Thus z=4+t-f and f≤7. Reject pairs with coinciding or adjacent parents. The only remaining nonpositive change from a connected set of internal vertices would require three boundary cuts and up to four vertices. With the three cut parents distinct and pairwise nonadjacent, this must be a four-vertex star with one cut endpoint from e. Its center lies in a zero side direction, which determines the two tip parents. At most 4z unordered pairs are star conflicts, and at most two second tips are star conflicts for any first tip. Per first tip there are at most B=f+4+2[z>0]≤12 total second exclusions. The term 4 is the maximum for tips whose parent equals or neighbors the first tip's parent, since both neighboring branches cannot be rooted cherries at n≥22. This gives unique optima with one nonpendant cut (e) and two pendant cuts, allowing the contributions to be summed over distinct oriented missing splits.

Among g eligible first tips the number of parent conflicts is at most g. Their supported parents form paths, with double-tip parents only at ends. A path with two double ends would span the entire internal tree, impossible after the exclusions near e. A path with m parents and no double gives m-1 conflicting pairs, one with a double and m≥2 gives m+1, and an isolated double gives one.

If initial U score s=2, write w for the old number of nonincreases and q for its cut leaves. Then w≤7-q and g≥n-f-w tips gain. After such a tip flips, the optimum adds its cut pendant, and all old nonincreases remain nonincreases by the one-flip bound and commutation. Counting the inverse flip too, the score-three nonincrease bound gives at most 9-q-w additional conflicts per selected tip with another selected tip. The conflict is symmetric. Consequently positive margin per oriented e is at least
```
ceil(g(g-12+q+w)/2) - 4z.
```
Substituting the two lower estimates g≥n-f-w and w≤7-q in that order gives
```
P2=(n-f-7+q)(n-f-12+q)/2 - 4z.
```
For a broken cherry split, s=2 and q=2 can be chosen by cutting the two minority pendant edges. Otherwise q=0 gives a generally valid conservative bound.

The other cases use the weighted deficit and the per-first T bound B:
| Initial rival score | Lower bound |
|---|---:|
| 3 | ceil((n-f-11)(2(n-B)-13)/2) |
| 4 | (n-f-8)(n-B-7) |
| 5 | ceil((n-f)(2(n-B)-15)/2) |
| at least 6 | ceil((n-f)(n-B)/2) |

For s=3, take at least n-f-11 first gains. From score four the second-step margin is 2-b, and the weighted deficit is ≤15, including two at the forbidden inverse first flip. For s=4 take ≥n-f-8 nondecreasing first flips, then the second-step margin sum is ≥2(n-B)-14, since the inverse has deficit 1 or 2 and the first-step score is 4 or 5. For s=5 take any eligible first flip. From intermediate score four the second sum is ≥2(n-B)-15. From five or six the latter also holds using deficits at most 19 or 24. For s≥6 even two decreases yield a positive margin. Dividing by two accounts for the two orderings.

At n≥27 all the general bounds beat 2n-8 (check n=27 and expand all products to see they grow by at least two at each increment). At n=26 the only remaining row is s=2 and f=7,z=0. If w≤6, the lower bound retaining w is at least ceil(13*7/2)>44. If w=7, the increasing leaves have the same state by the equality case. At least three of the f=7 forbidden leaves lie on either side of e, so at least three T exclusions are also U exclusions. This gives g≥15 and again the bound is >44. Thus k=3 holds for all rivals at n≥26.

The companion No_Common_Cherries.md proves the no-common-cherry cutoff n≥22. If x,y is a shared cherry, direct partition into equal and opposite states at x,y gives
```
Delta_k(T,U) = Delta_k(T-y,U-y) + 2 Delta_(k-1)(T-xy,U-xy).
```
The first reduced pair remains distinct. At k=3 and n≥13 the second term is nonnegative by Fischer's k=2 result (https://arxiv.org/abs/1808.07098). Combining this reduction and the n=12 through 15 exhaustive results, it suffices to check the six no-common-cherry sizes n=16 through 21.
