# Three isolated heads with independent direct leaves at their supports

**Statement.** Begin with the five-site path X–U–Y–V–Z. At X,Y,Z attach one extra neighbor each, called A,B,D respectively. The three heads A,B,D have a,b,c new leaf neighbors, each count a positive integer. Independently attach x,y,z direct leaves to X,Y,Z, each count any nonnegative integer. U,V are bare. Then this tree is graceful. This is not the arbitrary lobster theorem. No priority claim is made.

The companion file bermond_full_04_triple.py is a standalone finite checker for the cases and the small permutation lemma below. Use Python 3.9 or later, assertions enabled. The first two output lines are exhaustive in the finite parameters; the final line is only a sample of an explicit identity.

## 1. If xz=0

By reflection assume z=0. Write a child of A as α, one of B as β and one of D as γ. Use the following color rank orders, from rank zero:

    α^a  X  Y  β^b  γ  Z  γ^(c−1)
    A  (x direct leaves at X)  U  (y direct leaves at Y)  V  B  D

Every edge has as score the sum of the two ranks. The α edges give 0 through a−1; the edges at X give a through a+x+1; those at Y give a+x+2 through a+x+y+4. The β edges then give the next b scores. With t=a+b+x+y+5, Z gives t and t+2, the first γ gives t+1, and the remaining γ's supply the next c−1. These are precisely the required scores. Give the first color labels K−1−rank and the second color K+rank, where K is the first color size. This gives differences one plus score.

## 2. A five-rank permutation lemma

On integers 0≤s<C use F_{2j}(s)=s+j and F_{2j−1}(s)=C−1−s+j. For any prescribed counts w_i totaling C, the output sum condition modulo two is
    ∑ w_i (ceil(i/2)+(C−1)[i odd]) = 0 mod 2.                        (1)

For **positive counts at all ranks −3,−2,−1,0,1 and no others**, condition (1) suffices for assigning one rule to each input such that the outputs are a permutation. Denote the counts, in that order, by (a,d,b,c,e) locally.

Here is a six-state proof. Process inputs in pairs i,C−1−i from the outside in. For outputs write L_j=j, H_j=C−1−j. At frontier i all lower levels than i−1 on both sides are occupied. Of the four positions

    a=L_{i−1}, A=L_i, b=H_{i−1}, B=H_i

exactly two are occupied, and none at later levels. Here letters are position symbols, not counts. The six states in order from zero are aA,bB,aB,Ab,AB,ab. Start in ab: positions −1 and C are already forbidden. For the next pair of inputs the two lists of possible outputs, in order of ranks −3 through 1, are respectively

    D a B A b           a D A B c

where D=H_{i+1} and c=L_{i+1}. Select one from each, both free and distinct, ensuring a,b have both been paid. Delete a,b and rename A,B,c,D as a,b,A,B. This is precisely step in the checker.

When C is even accept states 0,1,4,5 after the last pair: each represents the two actual middle points once, because a=B and A=b there. When C is odd the two symbols A,B coincide at the center. Accept ab if a final rank −1 or 0 is left, states aA,aB if rank 1 is left, and bB,Ab if rank −3 or −2 is left. The final input pays exactly the missing point. These checks suffice: before the last pair no outputs on opposite sides overlap; any overlap first possible on the last pair concerns only the retained middle symbols just tested. No interior assignment can hit the already discarded outer levels.

The following insertions increase counts independently. At the start one may always add pairs of either rank −1 or rank 0. State 1 allows a pair −3,−3 or −2,−2 returning to state 1. State 0 similarly allows a pair 1,1. At state 2 use ranks 1,1 to reach state 3 then −3,−3 to return, paying two extra copies at **both** extremes. The checker verifies all these latter transitions. A loop can be inserted even at a terminal state, before stopping: the new pair count grows with C, so that the old stop test is now made at the new center.

Reduce b,c each to 1 or 2 of its parity. Reduce d to 1 if it is 1, otherwise to 2 or 3 of its parity, requiring a visit to state 1 in the latter case. Write a=a₀+2i and e=e₀+2j with a₀,e₀ in {1,2}. Remove min(i,j) common pairs, requiring a visit to state 2. Of the remaining i or j above the common minimum, keep at most two; if two are retained, require state 1 for the a excess or state 0 for the e excess to permit further growth. These changes preserve (1). The five choices of clipped excess are (0,0),(1,0),(2,0),(0,1),(0,2). The function five exhausts these times the small counts. In the 120 scalar-compatible cases, visit finds paths meeting every requested visit. The recursion strictly decreases the number of remaining inputs by two and checks all allowed pair moves; the bit for a required state is removed only on visiting that state. The loops restore the exact original counts. This proves the lemma with no bound on C.

## 3. Two special positive-rank cases

For f=0,1 suppose the ranks are −1,0,1,2,3 with counts respectively

    0 if f=0 or positive odd if f=1; positive odd; positive odd;
    1+f+2v; positive odd.

As before remove outer pairs at −1,0 to reduce their multiplicities to f,1. Write the remaining counts at 1,3 as 1+2u,1+2w. In paired input order the following sequence of **rank indices**, with superscripts meaning repetition, works:

    0, 1^(1+2u), 2^(1+2v), 3^(2w), then 3 if f=0, or 2,−1,3 if f=1.

Indeed C=2k, say. The first pair gives outputs 0,1. At i=1 through u+v each pair gives i+1,C−i. Write r=1+u+v. Outstanding outputs are r+1 through C−r. If f=0 the next pair gives r+1,r+2; for i=r+1 through k−1 the outputs are i+2,C+1−i, as needed. For f=1 and w=0 the next pair gives r+1,C−r and the final pair gives k,k+1. For f=1 and w>0 the pair at r gives r+1,r+2, and i=r+1 through k−3 give i+2,C+1−i. The last two pairs give k+3,k+2 and k,k+1. Empty ranges are harmless.

## 4. Core placements when x,z≥1

Omit all y direct leaves at Y until the end. Order the vertices of the initial core as X,U,Y,V,Z,A,B,D. In the last three rows of the table one child of A is also a core vertex, at the ninth position. Each vector is a placement of these vertices into slots 0 through n−1, n=8 or 9. The first h slots constitute one bank with ranks equal to the slots, the others the second bank with h subtracted. The first bank is high if flag g=0 and low if g=1, the other bank opposite.

    row  h g   vector
    0    4 0   0 6 3 7 1 5 4 2
    1    4 0   1 7 3 6 0 2 4 5
    2    3 1   0 7 2 6 5 4 3 1
    3    3 1   5 6 2 7 0 1 3 4
    4    4 0   2 8 3 6 0 1 4 5 7
    5    4 1   1 8 3 4 2 0 7 6 5
    6    4 1   5 0 8 3 7 2 1 6 4

With C as the number of remaining leaves, assign low rank r the label −1−r, high rank r the label C+r, and use the labels 0,…,C−1 for those leaves. Each row has one same-bank edge of difference 1. The crossing rank sums are exactly 1,…,n−2, so the crossing differences are C+2,…,C+n−1. The remaining differences 2,…,C+1 are exactly two plus the required values of F_i(s) where i=2(r−1) for a low parent of rank r and i=2(r−1)−1 for a high one. This follows by subtracting the new leaf label s from the high label or subtracting the low label from s. Thus §§2–3 apply.

The parent counts, in order X,Z,A,B,D, are x,z,a,b,c with a reduced by one in rows 4–6. Rows 0–4 have precisely the rank support −3,…,1. Code the parities of the **original** counts as decimal d, x the least significant bit and c the highest. Rows 0–3 supply a scalar-compatible choice except at d=3,8,31. At 3 and 8, a is even so the promotion in row 4 leaves it positive, and (1) holds. At 31 use row 5 when a=1, leaving A with no remaining demand, and row 6 when a≥3. Their positive counts have the two profiles in §3 with f=0 and f=1 respectively. The routine allcores verifies every statement of this paragraph by the seven rows and all 32 parity vectors. Only positivity, parity and the distinction between a=1 and larger odd a matter, so these are exhaustive.

In each row Y has the outermost rank in its bank and hence an extreme label. Add y leaves at successive opposite extremes, paying successive new largest differences, and translate to start the label interval at zero. This completes the construction.

Replay:

    five-rank cones 120
    cores 7 parity vectors 32 needed promotion [3, 8, 31]
    separate high-rank formula samples 16000
