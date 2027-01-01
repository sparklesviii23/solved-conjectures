# 584 · OEIS A225366 - The Grundy value of 15 × 15 Chomp

**Status** · Proved by exact game evaluation

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Computation record](table.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The Sprague–Grundy value of the 15 × 15 square in Chomp is 18. The first-move table recovers the classical unique winning opening at (2,2), with rows and columns numbered from the poisoned corner.

The poisoned square is $(1,1)$. Choosing a square $(i,j)$ removes all squares $(r,c)$ with $r\ge i$ and $c\ge j$. Eating the poison loses immediately. Omit that choice when defining the impartial normal-play game. The singleton containing the poison is then terminal. Every nonempty position is a Ferrers diagram with nonincreasing row lengths.

## Prior data

[Patrick Devlin's OEIS A225366](https://github.com/oeis/oeisdata/blob/77073cc8105b8042be07ec0d885da5ea5960ff3c/seq/A225/A225366.seq) gives the definition. The [earlier table](https://oeis.org/A225366/b225366.txt) includes the values at sides 13 and 14 supplied by Andrew Howroyd. [Brouwer's account](https://aeb.win.tue.nl/games/chomp.html) records the unique winning opening on a square. The value 18 gives the full nimber.

## Two recurrences on diagrams

### Legal options

Write a diagram as $\lambda_1\ge\cdots\ge\lambda_n$ with $0\le\lambda_i\le n$ and $n=15$. Choosing an occupied square $(i,j)$ replaces every $\lambda_r$ for $r\ge i$ by $\min(\lambda_r,j-1)$. Exactly one choice, $(1,1)$, gives the empty diagram. For a nonempty diagram define $g(\lambda)$ as the least nonnegative integer absent from the values of its nonempty children. The recursion terminates since every choice decreases the area.

### Sorting a boundary interval

Encode $\lambda$ by a word with $n$ zeros and $n$ ones. Reading from the most significant end, the $i$th one has $\lambda_i$ zeros to its right. This specifies the word uniquely, since the total number of zeros is fixed. Conversely any such word yields a diagram. The number of diagrams is $\binom{30}{15}=155117520$.

A cell $(i,j)$ corresponds to the $i$th one from the left and the $j$th zero from the right, in that order. Sort the closed interval between these bits so that its zeros precede its ones. For every one inside the interval, exactly $j-1$ zeros now remain to its right. Ones outside keep their lengths. This realizes precisely the move described above.

The [boundary program](chomp.cpp) visits words of weight 15 in increasing numerical order. To advance, move the least significant movable one up one position and pack all less significant ones into the lowest available positions. This is the least larger word of the same weight. Sorting a move interval decreases the word, so all children have been evaluated. The lowest word represents the empty diagram and is skipped as a child.

### Ranking by row lengths

The [second program](rows.cpp) recursively lists all row lengths in increasing lexicographic order. Put $A_0=0$ and

$$A_k=\sum_{r=1}^k\binom{\lambda_r+n-r}{n-r+1}.$$

At a fixed prefix, the possibilities preceding the choice of $\lambda_r$ have a weakly decreasing suffix of length $n-r+1$ taking values below $\lambda_r$. Counting these multisets gives the displayed summand. Thus $A_n$ is the zero-based rank. The program checks it against the running index.

Let $h$ be the last row of length at least $j$. Replacing rows $i$ through $h$ by $j-1$ gives the child rank

$$A_{i-1}+\binom{j+n-i}{n-i+1}-\binom{j-1+n-h}{n-h}+A_n-A_h.$$

The two binomial terms sum the contributions from the replaced interval by Pascal's identity. This rank is smaller than the parent rank. The program discards rank zero and computes the minimum excluded value using a Boolean table.

## First moves and verification

The [complete record](table.txt) gives the values of the diagrams left by each first move. Rows and columns start at one. The poisoned move is omitted.

| $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|:---|
| 1 | - | 14 | 22 | 32 | 34 | 20 | 57 | 68 | 76 | 59 | 69 | 35 | 111 | 120 | 127 |
| 2 | 14 | 0 | 20 | 26 | 42 | 47 | 56 | 65 | 29 | 89 | 81 | 101 | 92 | 87 | 124 |
| 3 | 22 | 20 | 1 | 43 | 27 | 59 | 64 | 75 | 71 | 86 | 95 | 105 | 107 | 115 | 128 |
| 4 | 32 | 26 | 43 | 2 | 25 | 62 | 48 | 66 | 49 | 82 | 96 | 107 | 78 | 90 | 125 |
| 5 | 34 | 42 | 27 | 25 | 3 | 15 | 46 | 69 | 40 | 70 | 63 | 88 | 104 | 114 | 118 |
| 6 | 20 | 47 | 59 | 62 | 15 | 4 | 12 | 44 | 79 | 85 | 84 | 98 | 30 | 116 | 112 |
| 7 | 57 | 56 | 64 | 48 | 46 | 12 | 5 | 30 | 89 | 60 | 98 | 51 | 87 | 109 | 53 |
| 8 | 68 | 65 | 75 | 66 | 69 | 44 | 30 | 6 | 50 | 7 | 35 | 33 | 90 | 112 | 61 |
| 9 | 76 | 29 | 71 | 49 | 40 | 79 | 89 | 50 | 7 | 24 | 67 | 73 | 13 | 93 | 106 |
| 10 | 59 | 89 | 86 | 82 | 70 | 85 | 60 | 7 | 24 | 28 | 58 | 31 | 99 | 72 | 103 |
| 11 | 69 | 81 | 95 | 96 | 63 | 84 | 98 | 35 | 67 | 58 | 11 | 9 | 41 | 74 | 91 |
| 12 | 35 | 101 | 105 | 107 | 88 | 98 | 51 | 33 | 73 | 31 | 9 | 8 | 36 | 38 | 17 |
| 13 | 111 | 92 | 107 | 78 | 104 | 30 | 87 | 90 | 13 | 99 | 41 | 36 | 17 | 21 | 37 |
| 14 | 120 | 87 | 115 | 90 | 114 | 116 | 109 | 112 | 93 | 72 | 74 | 38 | 21 | 10 | 19 |
| 15 | 127 | 124 | 128 | 125 | 118 | 112 | 53 | 61 | 106 | 103 | 91 | 17 | 37 | 19 | 16 |

The matrix contains every integer from 0 to 17 and omits 18. Its only zero is at $(2,2)$. Choosing that cell leaves two equal arms joined at the poison, where transposition pairs the subsequent moves. The table therefore gives both the minimum excluded value and the unique winning opening.

The [Python checker](verify.py) independently represents a position as a set of cells and evaluates the game recursively through side six. It checks the matrix symmetry and compares the values through side 14 with the [earlier terms](previous.txt). Both C++ programs must reproduce all entries byte for byte.

Every nonempty position has at most 224 legal options, so its value is at most 224 and fits in a byte. The boundary program uses four 64-bit masks for option values. The row program stores the binomial coefficients through row 30 and the ranks in signed 32-bit integers. Even three times the largest coefficient fits in this range.

The [Lean proof](Proof.lean) checks that the 224 recorded values have minimum excluded value 18 and that any integer satisfying the same defining conditions equals 18. The two computations supply the option values.

Run [bash verify.sh](verify.sh) with Elan, Python 3.9 or later and a C++17 compiler such as GCC or Clang. The larger table uses one byte per 30-bit word, or 1,073,741,824 bytes. The two computations run consecutively. CXX selects the compiler.

For a quick check, run `python3 -I verify.py` to verify the supplied records and smaller examples. Run `python3 -I verify.py --full` for the complete computation without Lean.
