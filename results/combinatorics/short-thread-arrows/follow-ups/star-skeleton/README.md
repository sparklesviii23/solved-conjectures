# Short-Thread Arrow Game: the entire star-skeleton family

Reference: Question 11.4 of [Nim heaps in the Game of Cycles: the parity conjecture fails on trees](https://arxiv.org/html/2610.15145v1). This is a restricted-family result, **not** the full conjecture or a priority claim.

**Theorem.** Let T be an initially unmarked tree piece with free leaves and neutral internal vertices. Suppose each internal thread is at most 2 edges and each leaf thread is at most 3. If the branch-vertex skeleton (suppress the degree-two vertices and discard pendant threads; vertices remaining are the branch vertices) is a star, then the Sprague–Grundy value of T equals the number of markable edges modulo 2. There is no bound on the center degree, the satellite degrees, or the number of satellites. Paths with free ends have the same formula, including the zero-edge position.

**Reduction proof.** A pair of identical limbs rooted at one hub can be deleted while making that hub free: in the sum of original + reduced, mirror every exterior move and answer every interior move on the opposite twin with globally reversed orientation. At response times either both corresponding proximal edges are unmarked or they contribute opposite signs, so the hub cannot conflict with an exterior move. The same proof allows initially prescribed statuses on twins when they are related by reversal. A free node splits into independent components (duplicate the node as a free tip on each incident branch). All fresh split pieces formed in this argument still satisfy the thread restrictions: a cut connector becomes a leaf thread of length at most two. If the center is freed, its components are spiders or paths. If a satellite is freed, replacing it by a free endpoint on its connector leaves a smaller star piece. Thus one may induct on the number of edges in the presence of verified reductions. For the zero/single-hub cases, twin petals and the three-petal reduction below directly suffice; free–free paths have edge parity.

A bouquet consisting of fresh pendant paths of lengths 1,2,3 frees its hub. More generally, 16 particular decorations of even size do so, listed in cuts.txt. Provenance: the 123 result and 16-pattern catalogue from the arrow16 and arrow21 research passes. **All sixteen have been independently reverified** here by cert.cpp, using raw oriented edges instead of the earlier arm generator. For a decoration W temporarily regard h as free. A marking is safe if h has an unmarked proximal edge or sees both signs internally. A marking is protected if it is safe and every legal one-mark successor has a legal one-mark successor that is protected. This finite recurrence proves a second-player strategy in original + (exterior with free h): mirror exterior moves and use the certified reply for internal moves; a reply ending in a safe state is legal regardless of exterior. cert.log records a positive answer for every supplied decoration. No exterior assumptions enter this argument.

In an irreducible star, the free leaf-arms incident to any single hub are distinct and not all of lengths 1,2,3. Hence a satellite has exactly two, of sizes 12,13 or 23. Its connector is 1 or 2 edges. Duplicate satellites at the center would be twins. The center therefore has a subset of six satellite types and a proper subset of the three leaf-arm types, i.e. 448 masks. Bit order, from low to high, is 1,2,3,1[12],1[13],1[23],2[12],2[13],2[23], with d[ab] a connector d and petals a,b. Of these, 275 contain a protected decoration; 45 more do not have a branching center and are bookkeeping degeneracies (no claim needed for them). All 128 remaining genuine signatures were computed exactly. 97 have at most three satellites, and 31 have four or more. Maximum outstanding mass 33. In the 32-edge case, SG=0; the six-satellite 33-edge case has SG=1. All 128 match parity. In the finite irreducible masks a cut detaches the residue as an xor of free limbs, each with its parity. More generally, after making a hub free those branches can also be handled by the preceding decreasing-size induction.

**Independent checks and exact algorithm.** Deleting one marked edge on a tree separates the game into components. Only its endpoint statuses change (acquire incoming/outgoing bit); fully free vertices separate their incident branches. Each remaining branch incident to the central hub is encoded by its finite rooted tree and current nonroot statuses. A move in one such branch either removes its proximal edge (record the direction at center and the detached nimber), or leaves a smaller rooted branch and a detached nimber. table.py computes the resulting 75 types and 500 transitions. Its small detached games use literal edge marking. audit.py reconstructs every tagged option from the individual edges and checks its detached nimber and each arm's free-hub SG independently. The top-level state is a multiset of branch types and the central orientation mask in {0,1,2,3}. A first cut at the center is legal unless it is the last incident edge and no opposite orientation is present after it. Incoming and outgoing reversal is a relabeling, not a heuristic.

star.cpp's equality test g=k searches successively for options of values 0,...,k, returning at the first missing value (mex); each option's detached nimber is xored into its query. It checks full impartial arithmetic rather than assuming all subgames equal edge parity. A root already free splits immediately; the same holds if already prescribed and forced future orientations guarantee both signs at saturation. Identical/reversed twins or a certified fresh bouquet free the hub as proved above. Memo keys encode at most six small branch indices for residual cases and the central status, with exact integer equality. Another audit on 144 partial states uses the raw, uncompressed full-position game; 89 violate naive edge parity and 71 have nimber greater than one, with maximum 5. An optional independent preexisting whole-tree full-mex implementation also confirms the first 13 hard cases (up to 23 edges).

**Reproduce (Python 3 + GNU C++17; run from this directory).**
```sh
python3 -B table.py
g++ -O3 -std=c++17 cert.cpp -o cert
./cert < cuts.txt > cert.log
g++ -O3 -std=c++17 star.cpp -o star
./star small < cases.txt > small.log
./star < cases.txt > stars.log
python3 -B audit.py
python3 -B controls.py
```
For the optional comparator, compile independent-reference.cpp with the same compiler to independent-reference and run `python3 -B audit.py --ref`. No sampling is used for the 128-case ledger. The solver's memo-size/call-count columns are diagnostic only.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../../README.md#ledger)
