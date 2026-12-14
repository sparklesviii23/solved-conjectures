# Gordon's game: a linear number of White increments must receive varying replies

This is a strategy obstruction, not a solution to Isbell. The restriction here differs from a fixed matching, a fixed affine map, time-dependent affinities, or a static color–vertex reserve.

## Statement

Let G be the prime field of order p. At any point in Gordon's game, let T be the used increments together with zero, R the offsets of previously visited vertices (including the current one) **from the current vertex**. Then |T|=|R|=t≥2 and 0∈T∩R. The next player, called White for this lemma, may play d outside T∪R. A reply b is legal if b∉T∪{d} and q=d+b∉R. After this round replace T by T∪{d,b} and R by

    (R−q) ∪ {−b, 0}.

Fix any E⊆G∖(T∪R), g=p−|E|, h=g+t+2. Suppose

    p ≥ max{g+5t²+24t+30, (t+11)h+2t²+1}.                    (1)

**Theorem.** For any function f:E→G, White can play only letters in E and make the required replies b=f(d) illegal on or before round h, counting anew from this board. The counterplay may know f. All choices of d will be legal.

For the ordinary game from zero, fix any first White and Black moves. Then t=3 and at most five labels lie in T∪R. Given any integer L≥0 with p≥14L+159, even if L White labels admit arbitrary Black replies, a rule depending only on the current White increment on all other labels cannot last L+10 additional rounds. In fact the counterplay avoids all L labels.

Consequently among White increments occurring along continuations of **any** legal Black strategy through the next L+10 rounds, at least L+1 different increments each receive two or more different replies. Otherwise use E excluding those labels and T∪R; define f by the sole reply to each such letter (all E already available on the first continuation turn). This gives at least p/14−O(1) labels requiring variation over the strategy tree. The statement does not require these different responses to occur at the same depth, or along any one play. It does not bound the memory needed by an implementation.

## 1. Steering one unavailable reply

Suppose the required rule covers h rounds on all plays with White letters in E. Put q(d)=d+f(d); these sums are nonzero. A fiber f⁻¹(b) has size at most t+2. Indeed start with a letter a in that fiber. No other letter of the fiber can equal b, and each must be blocked by R−q(a) or −b after this reply.

We can delete at most t+1 letters from E to obtain E' with the property

    a,d∈E', d≠a, f(d)∈{a,f(a)}   ⇒   d=f(a).                (2)

First suppose there are some candidates a,d violating (2) in E. After the round a,b=f(a), d is unspent but its required reply has been used. Thus d lies in the new offset set R' of size t+2. If c∈E is playable now, c≠d, f(c)≠±d, then q(c)+d∈R', since otherwise d would be playable next and its response impossible. At most t+3 letters of E have just become illegal (two new colors and at most t+1 nonzero offsets), and at most 1+2(t+2) violate the extra exclusions. By (1),

    (|E|−3t−8)/(t+2) ≥ 5t+11.

Hence some nonzero Q occurs as q(c) for at least 5t+11 different c. Fix such a Q once, and form E' by removing the labels −iQ, 1≤i≤t+1. If there had been no violation, take E'=E.

If any violating a,d survived, again start with a,b. Among j=0,…,t+2 choose j with d+jQ∉R'; there is one by cardinality and it is not zero. Now use j rounds with sum Q. On step i=1,…,j, insist on c≠d, f(c)≠d and

    f(c) ≠ −d−(j−i)Q.

Each of these exclusions eliminates at most one of the 5t+11 choices, since on this fiber f(c)=Q−c. At this point i rounds have occurred counting a,b, so the total number of E letters unavailable is at most 2i+t+2i−1≤5t+7. The choices are possible. At the end d is unspent and avoids every type of visited offset: the original R'−jQ, all −f(c_i)−(j−i)Q, and the intermediate Black vertices −vQ with 0≤v<j. The last assertion uses the removed labels. Playing d now contradicts the rule within j+2≤t+4 rounds. This proves (2).

In particular on E' the function f is injective (a shared reply b cannot be an input to itself) and satisfies f(f(d))=d whenever f(d) belongs to E'. Write g'=p−|E'|≤h−1. Note g'≥t.

## 2. Repeated sums are scarce

For q∈G let m(q)=|{d∈E':q(d)=q}|. Set

    A_i={q:m(q)≥t+4i}        (i≥1).

For any j≤g' with A_j nonempty,

    −(A₁+⋯+A_j) ∩ f(E') = ∅.                                (3)

Indeed take q_i∈A_i, and suppose f(a)=−Σ q_i for a∈E'. Start with a,f(a) and then realize the j given sums in order. Before the i-th new round exactly i complete rounds have occurred; at most t+4i−1 of the E' letters can be illegal as above. So some E' letter with sum q_i is playable. But the final Black vertex coincides with the one White visited on a, impossible. This uses j+1≤h rounds.

A_{g'} must be empty: otherwise use the same q from it repeatedly in (3). Some −jq, 1≤j≤g', lies in f(E') since these g' distinct nonzero values avoid the missing label zero. Let J<g' be the number of nonempty A_i. In fact the negative of the sumset of all A_i∪{0}, 1≤i≤J, still misses f(E'): simply omit all chosen zero terms and move the others to the left, which respects the nested A_i. Zero itself is not an image. Thus by Cauchy–Davenport,

    Σ_i |A_i| ≤ g'−1

also clear if J=0. For completeness, for two nonempty sets B,C of sizes b,c, their sumset is all G if b+c>p. Otherwise if it lies in U of size b+c−2, the polynomial ∏_{u∈U}(X+Y−u) vanishes on B×C but has nonzero coefficient binom(b+c−2,b−1) at X^{b−1}Y^{c−1}. That coefficient must be zero: reduce modulo the monic vanishing polynomials of B in X and C in Y, which cannot change this coefficient of full total degree; the remainder of lower individual degrees vanishing on the grid is identically zero. This proves the estimate by iteration.

Since m(q)≤t+3+4·|{i:q∈A_i}|, on any set U of sums,

    Σ_{q∈U}m(q) ≤ (t+3)|U| + 4(g'−1).                       (4)

Thus there are more than 2t+6 distinct sums, using |E'|=p−g' and (1): indeed p>5g'+2(t+3)²−4, since (t+6)h>12t+13.

## 3. Ordinary sums force a special pair

Call a sum q ordinary if −q∈f(E'). Let a be its unique preimage there; put b=f(a)=−q. Let d∈E' satisfy q(d)=q. We claim d∈{a,b}. Otherwise d+b≠0 since d=q would give f(d)=0. Also d+a+b≠0, since otherwise f(d)=q−d=a would imply d=b by (2).

Choose first u∈E' with

    u∉{a,d},  f(u)∉{a,d,−a,−d−a−b},
    q(u)∉(R−a) ∪ (R−d−a−b).

At most six labels are excluded in the first line by injectivity and at most 2t sums in the second, so this is possible. Play u,f(u), then a,b. The choice of u ensures a is legal, and ensures d is an unused color avoiding every visited offset after these two rounds: the new offset set is

    (R−q(u)−a−b) ∪ {−f(u)−a−b, −a−b, −b, 0}.

But d+f(d)=q=−b, so its reply lands on the White vertex of the preceding round. This contradicts coverage and proves the claim.

For an ordinary q actually attained, therefore q=a+b, a=2q, b=−q, and any E' input of sum q is one of these two labels. If d=b then f(d)=a and (2) also gives f(a)=d. If b∈E', (2) always gives this pairing. Otherwise only a occurs. Distinct two-input ordinary pairs are disjoint.

## 4. Three-round collision

The nonordinary nonzero sums number at most g'−1, so by (4) they account for at most (t+7)(g'−1) inputs. At most g'−t more inputs belong to single-input ordinary sums, since their distinct images lie outside E' but not in T. Exclude also any pair with 3q∈R−R; at most t(t−1) pairs are thereby lost. The number of remaining two-input ordinary pairs is at least

    [p−g'−(t+7)(g'−1)−(g'−t)]/2 − t(t−1) > g'+4,

by (1). Take one such sum q and another r such that

    b=−q−r∈f(E'),   r∉{q,−3q,−q/3,−q/2}.

These exclusions take out at most g'+4 sums. Write b=f(a) with a∈E'. Neither b nor a belongs to either pair: the two exceptional equalities b=2q and b=2r were excluded, and b=−q or −r would force a zero sum. The assertion about a follows by the established pairing.

Play a,b. White can now play one of c=−q,2q: these two labels do not meet −b because r≠0,q and at most one can meet R−a−b since 3q∉R−R. After the response, the next W letter e is chosen from −r,2r. Again both are unspent and at most one belongs to R−a−b−q. Their other blockers are

    0, −f(c), −q, −b−q=r.

The first is impossible, the second is in the other pair, the third is avoided by the excluded r=q,−q/2 and the last is different from −r and 2r. Hence some e is legal. Its reply would finish at a+b+q+r=a, the first White vertex. This is impossible.

## Replay

The accompanying standard-library `dec14-gordon-dictionary.py` implements the counterplay directly. It takes T,R and a Python dictionary on E and returns the White letters, including the letter forcing an illegal reply. The `check` routine reconstructs legality independently of the abstract counting proof. With the fixed fixtures on primes 163, 167, 197, 251 and 503 the run exercised the contact, sumset and both collision constructions. These are examples, not an exhaustive enumeration or the source of the theorem.

The argument quantifies only over the replies present in a strategy tree. It is not a requirement to announce a dictionary publicly. It also does not rule out history-dependent dictionaries, except to demand many increments at which some variation occurs.
