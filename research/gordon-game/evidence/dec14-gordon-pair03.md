# Targeting colors in the Gordon game

This is a one-pair achievement theorem, not a solution of Isbell's winner conjecture. Work in signed vertices: at k a color d takes one to k−d. T,V are spent colors and visited signed vertices, both including zero. D,Y are their complements. Fix a nonzero color b.

## 1. Exact earliest forcing times from the initial board

For every prime p≥11 the second player can force both b and −b to be spent by the sixth move, and this time cannot be reduced. For p=7 the same strategy either has both spent by then or has already won. For p≥5 a single specified oriented color can be forced by the fourth move (or the other player has already lost).

For the oriented claim scale b=1. Except if the first move is −1 the target is already spent or immediately legal. If the first move is −1, play −1/2 to reach 3/2. The only possible obstructions on the next turn are if the opponent lands at 2 or 5/2: these are the only fresh vertices with a predecessor in {0,1,3/2} a unit lower. But their costs from 3/2 are −1/2 and −1, both spent. Unless the opponent spends 1 or has no move, 1 is legal next. Opening −1 proves the matching lower bound for p≥7, since 1 would return to zero and the third move can avoid 1 (for p=7 that move exists since at t=|T|=3 the legal count p−2t+|T∩(k−V)| is at least two, using 0∈T and k∈V). 

For the pair, if the opponent opens either target color, apply the oriented proof to the other. Otherwise choose the sign of the scaling such that the target pair is {−1,1} and the opponent's first color r avoids 2 and 1/2. This is possible because p≥7, so this two-element set cannot contain a pair of opposite nonzero residues. Answer −1, legally reaching 1−r.

On the opponent's second turn a denial of color 1 on our next turn, without spending 1, must be a move to 1 or 2−r: these are the only possible new vertices whose unit predecessor is in {0,−r,1−r}. The latter costs −1, impossible. Thus the only denial uses −r and arrives at 1.

We now have
\[
 k=1,\qquad V=\{0,1,-r,1-r\},\qquad T=\{0,-1,r,-r\}.
\]
Play r−1 to 2−r. This is legal by the exclusions r≠0,±1,2,1/2. The only possible new vertices whose predecessor is now visited belong to {2,2−r,3−r}. Their costs from 2−r are −r,0,−1, all unavailable. So if the opponent has a move, 1 is legal next. If p≥11 the fifth move always exists: both D and Y have size p−5 and their relevant intersection has size at least p−10.

For sharpness, at p≥11 the first player opens outside the target pair. If the response misses the target pair, the first player can again avoid both (at least p−6 available moves); one move then cannot spend both. If the response uses a target sign, the first player uses the opposite of their own opening. This is legal, and the opposite target sign would now return to zero, so both cannot have been spent by move four. The fifth move likewise cannot be forced to complete the pair. If both are still unspent it cannot do so alone; if only one remains, the first player has at least two choices, since the legal count at t=5 is at least p−10+1, using 0∈T and k∈V.

## 2. Exact one-reply criterion on a general prefix

Suppose b is active, meaning b is unspent and −b is spent. Denote by E=(V+b)∖V the forward b-borders of the visited set. It consists of one point per b-interval of the cyclic order. If b is not directly legal at k, a candidate color d=k−y (legal) forces b spent within two more moves, or the opponent loses immediately, exactly when
\[
       y-E\subseteq T\cup\{d,b\}.
\]
Indeed the only new potential denial not already in E is y+b, but its cost −b is spent. An old border e can be used for denial exactly when its cost y−e is unspent after the present move and differs from b. Zero in T automatically handles e=y.

In particular if V is one b-interval of size at most (p+1)/2, k is its last point, and −b/2 is available with k+b/2 unvisited, that midpoint reply works. More generally if the last opposing color was d₀ and the only borders are among k+b and k+d₀+b, then playing −d₀−b if legal works: the second border is consumed and the first now costs d₀.

## 3. Why this falls short

The criterion on a general prefix is not automatic. Away from the opening, the opponent can shift the live borders among several components. Forcing even a large prescribed set of colors would not by itself decide the terminal mover. The application is to relative targeting, in particular pre-empting any chosen single pair of hazardous increment labels.

See dec14-gordon-pair03.py for a direct all-branch replay through p=293.
