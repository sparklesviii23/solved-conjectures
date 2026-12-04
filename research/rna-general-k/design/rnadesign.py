#!/usr/bin/env python3
"""rnadesign -- target dot-bracket -> uniquely designing RNA sequence.

Model (exact, fixed):
  * alphabet A, C, G, U; permitted pairs exactly A-U, U-A, C-G, G-C (no G-U);
  * secondary structures are noncrossing; theta = 0 (adjacent positions may pair);
  * energy E(w, S) = -|S|.
  w DESIGNS T  iff  T is compatible with w and every compatible noncrossing
  S != T satisfies |S| < |T|   (T is the unique maximum-cardinality structure).

Construction (Hales et al., arXiv:1603.03577; Lean-formalised by Jogalekar as
RNA.uniqueDesigns_sequenceOfProperSeparatedColoring):
  a proper *separated* B/W/G colouring of the target tree yields an explicit
  design: unpaired -> A; B -> (G,C); W -> (C,G); gray -> (A,U)/(U,A) with the
  orientation rule in `sequence_from_colouring`.

Search: for a labelling of levels [-D, D] (D = max nesting depth) a bitset tree
DP decides EXACTLY whether a proper colouring exists with grays only on
gray-allowed levels and leaf loops only on leaf-allowed levels.  Branching on a
level that a relaxed solution uses for both a gray node and a leaf loop is a
complete search, so `find_separated` either returns a separated colouring or
PROVES that none exists.

Verification is independent of the construction: the colouring is re-checked
from the raw dot-bracket, and the sequence is checked by exact optimum counting
(two different Nussinov decompositions: a Python left-anchored one and a C
right-anchored one), whenever n is within the counting limits.

Standard library only.  The optional C counter is compiled on first use with
the system C compiler (cc); without it the Python counter is used.
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import time

COMP = {'A': 'U', 'U': 'A', 'C': 'G', 'G': 'C'}
PAIRS = frozenset({('A', 'U'), ('U', 'A'), ('C', 'G'), ('G', 'C')})

B, W, G = 0, 1, 2
CNAME = 'BWG'
DELTA = (1, -1, 0)
INV = (W, B, G)


class InputError(ValueError):
    pass


# --------------------------------------------------------------------------
# Input validation and the Hales tree
# --------------------------------------------------------------------------
def parse_dotbracket(db: str):
    """Return partner array (partner[i] = j or -1).  Strict validation."""
    if not isinstance(db, str):
        raise InputError('target must be a string')
    db = db.strip()
    if not db:
        raise InputError('empty target')
    bad = sorted({ch for ch in db if ch not in '().'})
    if bad:
        raise InputError('illegal character(s) %r; only "(", ")" and "." are '
                         'allowed (pseudoknot brackets are not supported)' % ''.join(bad))
    partner = [-1] * len(db)
    stack = []
    for i, ch in enumerate(db):
        if ch == '(':
            stack.append(i)
        elif ch == ')':
            if not stack:
                raise InputError('unbalanced ")" at position %d (1-based)' % (i + 1))
            j = stack.pop()
            partner[i], partner[j] = j, i
    if stack:
        raise InputError('unbalanced "(" at position %d (1-based)' % (stack[-1] + 1))
    return partner


class Target:
    """Interval tree: virtual root -1; paired node = left index of its pair."""

    def __init__(self, db: str):
        self.db = db.strip()
        self.partner = parse_dotbracket(self.db)
        self.n = len(self.db)
        self.pairs = [(i, j) for i, j in enumerate(self.partner) if j > i]
        self.children = {-1: []}
        self.nleaf = {-1: 0}
        self.parent = {}
        self.depth = {-1: 0}
        self.preorder = []          # nonroot paired nodes, parents first
        stack = [-1]
        for i, ch in enumerate(self.db):
            if ch == '(':
                p = stack[-1]
                self.children[p].append(i)
                self.children[i] = []
                self.nleaf[i] = 0
                self.parent[i] = p
                self.depth[i] = self.depth[p] + 1
                self.preorder.append(i)
                stack.append(i)
            elif ch == ')':
                stack.pop()
            else:
                self.nleaf[stack[-1]] += 1
        self.D = max(self.depth.values())

    # helices --------------------------------------------------------------
    def _continues(self, v):
        """pair v stacks directly on its unique child (helix continues)."""
        return len(self.children[v]) == 1 and self.nleaf[v] == 0

    def helices(self):
        """List of (first_node, length)."""
        out = []
        for v in self.preorder:
            p = self.parent[v]
            if p != -1 and self._continues(p):
                continue
            h, u = 1, v
            while self._continues(u):
                u = self.children[u][0]
                h += 1
            out.append((v, h))
        return out

    def classify(self, k=3):
        """Report K_k membership with reasons."""
        m5, m3 = [], []
        for v, kids in self.children.items():
            d = len(kids)
            deg = d if v == -1 else d + 1
            if deg > 4:
                m5.append(v)
            if self.nleaf[v] and deg > 2:
                m3.append(v)
        hl = self.helices()
        len1 = [v for v, h in hl if h == 1]
        len2 = [v for v, h in hl if h == 2]
        hist = {}
        for _, h in hl:
            hist[h] = hist.get(h, 0) + 1
        reasons = []
        if m5:
            reasons.append('motif m5 (paired degree > 4) at %s' % _pos(m5, self))
        if m3:
            reasons.append('motif m3* (unpaired child and paired degree > 2) at %s' % _pos(m3, self))
        if len1:
            reasons.append('%d length-1 helix(es) (isolated pairs) at %s' % (len(len1), _pos(len1, self)))
        if len(len2) > k:
            reasons.append('%d length-2 helices (> %d)' % (len(len2), k))
        return {
            'n': self.n, 'pairs': len(self.pairs), 'max_depth': self.D,
            'helix_length_histogram': dict(sorted(hist.items())),
            'length2_helices': len(len2),
            'in_class': not reasons, 'class': 'K_%d' % k, 'reasons': reasons,
        }


def _pos(nodes, t):
    s = ['root' if v == -1 else '(%d,%d)' % (v + 1, t.partner[v] + 1) for v in nodes[:5]]
    return ', '.join(s) + (' ...' if len(nodes) > 5 else '')


# --------------------------------------------------------------------------
# Exact colouring DP for a fixed level labelling
# --------------------------------------------------------------------------
def _proper(ms):
    return ms.count(B) <= 1 and ms.count(W) <= 1 and ms.count(G) <= 2


_TUPLES = {}


def proper_tuples(d, inv):
    """Proper child-colour tuples (fewest grays first); inv=None at the root."""
    key = (d, inv)
    if key not in _TUPLES:
        if d > 4:
            res = []
        else:
            base = [] if inv is None else [inv]
            res = [tup for tup in itertools.product((B, W, G), repeat=d)
                   if _proper(base + list(tup))]
            res.sort(key=lambda tup: tup.count(G))
        _TUPLES[key] = res
    return _TUPLES[key]


def solve_labelled(t: Target, gray_ok: int, leaf_ok: int):
    """Exact: proper colouring with gray levels in gray_ok and leaf-loop levels
    in leaf_ok (bit l+D <-> level l)?  Returns {node: colour} or None."""
    D = t.D
    full = (1 << (2 * D + 1)) - 1
    F = {}   # node -> [mask_B, mask_W, mask_G] of feasible own levels
    A = {}   # node -> [mask per colour] of feasible PARENT levels
    for v in reversed(t.preorder):
        kids = t.children[v]
        res = [0, 0, 0]
        for c in (B, W, G):
            m = full
            if c == G:
                m &= gray_ok
            if t.nleaf[v]:
                m &= leaf_ok
            if m and kids:
                acc = 0
                for tup in proper_tuples(len(kids), INV[c]):
                    x = m
                    for u, cu in zip(kids, tup):
                        x &= A[u][cu]
                        if not x:
                            break
                    acc |= x
                    if acc == m:
                        break
                m = acc
            res[c] = m
        F[v] = res
        A[v] = [res[B] >> 1, (res[W] << 1) & full, res[G]]
    root_bit = 1 << D
    if t.nleaf[-1] and not (leaf_ok & root_bit):
        return None
    col = {}
    # top-down reconstruction: (node, its level bit index)
    work = [(-1, D)]
    while work:
        v, lb = work.pop()
        kids = t.children[v]
        if not kids:
            continue
        inv = None if v == -1 else INV[col[v]]
        bit = 1 << lb
        for tup in proper_tuples(len(kids), inv):
            if all(A[u][cu] & bit for u, cu in zip(kids, tup)):
                break
        else:
            assert v == -1, 'reconstruction failed below a feasible node'
            return None
        for u, cu in zip(kids, tup):
            col[u] = cu
            work.append((u, lb + DELTA[cu]))
    return col


def levels_of(t: Target, col):
    lev = {-1: 0}
    for v in t.preorder:
        lev[v] = lev[t.parent[v]] + DELTA[col[v]]
    return lev


def find_separated(t: Target, node_limit=200000, time_limit=None, log=None):
    """Complete search for a proper separated colouring.
    Returns (colouring or None, info).  colouring None with info['proved'] True
    means: no proper separated colouring exists (exact)."""
    D = t.D
    nlev = 2 * D + 1
    full = (1 << nlev) - 1
    t0 = time.time()
    info = {'method': None, 'dp_calls': 0, 'bb_nodes': 0, 'proved': False}

    def relaxed(gray_forced, leaf_forced):
        info['dp_calls'] += 1
        return solve_labelled(t, full & ~leaf_forced, full & ~gray_forced)

    def conflicts(col):
        lev = levels_of(t, col)
        gm = 0
        for v, c in col.items():
            if c == G:
                gm |= 1 << (lev[v] + D)
        lm = 0
        for v, k in t.nleaf.items():
            if k:
                lm |= 1 << (lev[v] + D)
        return gm & lm, lev

    def respects(col, gray_only):
        """colouring puts grays only on gray_only levels, leaf loops off them."""
        lev = levels_of(t, col)
        return (all(gray_only >> (lev[v] + D) & 1 for v, c in col.items() if c == G) and
                all(not gray_only >> (lev[v] + D) & 1 for v, k in t.nleaf.items() if k))

    # 1. uniform mod-2 schemes (Jogalekar / Boury), both phases
    for phase in (0, 1):
        gm = 0
        for b in range(nlev):
            if (b - D) % 2 == phase:
                gm |= 1 << b
        col = relaxed(gm, full & ~gm)  # gm: gray-only levels; rest leaf-only
        if col is not None:
            cf, _ = conflicts(col)
            assert cf == 0 and respects(col, gm)
            info['method'] = 'uniform mod-2 (gray parity %d)' % phase
            return col, info
    # 1b. GLG window labellings Lambda_{pi,a} (CANDIDATE_BW3.md): O(D) exact DPs
    for phase in (0, 1):
        for a in range(-D - 2, D + 1):
            if (a - (1 - phase)) % 2:
                continue
            gm = 0
            for b in range(nlev):
                l = b - D
                if l in (a, a + 2) or (l % 2 == phase and l != a + 1):
                    gm |= 1 << b
            col = relaxed(gm, full & ~gm)
            if col is not None:
                cf, _ = conflicts(col)
                assert cf == 0 and respects(col, gm)
                info['method'] = 'GLG window (gray parity %d, a=%d)' % (phase, a)
                return col, info
    # 2. complete branch and bound over level labellings
    stack = [(0, 0)]   # (levels where only grays allowed, levels where only leaves allowed)
    while stack:
        if info['bb_nodes'] >= node_limit or (time_limit and time.time() - t0 > time_limit):
            info['method'] = 'branch-and-bound (limit reached, undecided)'
            return None, info
        gf, lf = stack.pop()
        info['bb_nodes'] += 1
        col = relaxed(gf, lf)
        if col is None:
            continue
        cf, lev = conflicts(col)
        if cf == 0:
            info['method'] = 'branch-and-bound (%d nodes)' % info['bb_nodes']
            return col, info
        # branch on the conflicting level closest to 0
        b = min((b for b in range(nlev) if cf >> b & 1), key=lambda b: (abs(b - D), b))
        ngray = sum(1 for v, c in col.items() if c == G and lev[v] + D == b)
        nleafloops = sum(1 for v, k in t.nleaf.items() if k and lev[v] + D == b)
        gray_child = (gf | (1 << b), lf)     # level b: grays only
        leaf_child = (gf, lf | (1 << b))     # level b: leaves only
        # explore first the branch that evicts fewer objects (pushed last)
        if ngray <= nleafloops:
            stack.extend([gray_child, leaf_child])
        else:
            stack.extend([leaf_child, gray_child])
    info['method'] = 'branch-and-bound (exhausted)'
    info['proved'] = True
    return None, info


# --------------------------------------------------------------------------
# Colouring -> sequence (Hales et al.; Jogalekar section 8 orientation rule)
# --------------------------------------------------------------------------
def sequence_from_colouring(t: Target, col):
    """Unpaired -> A; B -> (G,C); W -> (C,G); gray -> (A,U) or (U,A):
    at the root or below a non-gray parent the gray children get left letters
    A then U in backbone order; below a gray parent the (unique) gray child
    copies the parent's left letter."""
    w = ['A'] * t.n
    work = [-1]
    while work:
        v = work.pop()
        kids = t.children[v]
        grays = [u for u in kids if col[u] == G]
        if v != -1 and col[v] == G:
            if len(grays) > 1:
                raise AssertionError('improper colouring: gray node with 2 gray children')
            lefts = [w[v]] * len(grays)
        else:
            if len(grays) > 2:
                raise AssertionError('improper colouring: 3 gray children')
            lefts = ['A', 'U'][:len(grays)]
        gl = dict(zip(grays, lefts))
        for u in kids:
            j = t.partner[u]
            if col[u] == B:
                w[u], w[j] = 'G', 'C'
            elif col[u] == W:
                w[u], w[j] = 'C', 'G'
            else:
                w[u] = gl[u]
                w[j] = COMP[w[u]]
            work.append(u)
    return ''.join(w)


# --------------------------------------------------------------------------
# Independent verification
# --------------------------------------------------------------------------
def check_colouring_raw(db: str, colour_by_left):
    """Re-check properness and separation from the raw dot-bracket only.
    colour_by_left: {left index: 'B'|'W'|'G'}.  Returns (ok, message)."""
    dmap = {'B': 1, 'W': -1, 'G': 0}
    inv = {'B': 'W', 'W': 'B', 'G': 'G'}
    # frame = [colour or None(root), level, list of child colours, has_leaf]
    stack = [[None, 0, [], False]]
    gray_levels, leaf_levels = set(), set()
    for i, ch in enumerate(db):
        if ch == '(':
            c = colour_by_left.get(i)
            if c not in dmap:
                return False, 'pair at %d has no colour' % (i + 1)
            stack[-1][2].append(c)
            lev = stack[-1][1] + dmap[c]
            if c == 'G':
                gray_levels.add(lev)
            stack.append([c, lev, [], False])
        elif ch == ')':
            c, lev, kids, leaf = stack.pop()
            exp = kids + [inv[c]]
            if exp.count('B') > 1 or exp.count('W') > 1 or exp.count('G') > 2:
                return False, 'improper exposure at the pair closing at %d' % (i + 1)
            if leaf:
                leaf_levels.add(lev)
        else:
            stack[-1][3] = True
    c, lev, kids, leaf = stack.pop()
    if kids.count('B') > 1 or kids.count('W') > 1 or kids.count('G') > 2:
        return False, 'improper exposure at the root'
    if leaf:
        leaf_levels.add(0)
    clash = gray_levels & leaf_levels
    if clash:
        return False, 'not separated: levels %s carry grays and leaves' % sorted(clash)[:5]
    return True, 'proper and separated'


def compatible(w: str, partner):
    return all(j < 0 or (w[i], w[j]) in PAIRS for i, j in enumerate(partner))


PAIRS_GU = PAIRS | {('G', 'U'), ('U', 'G')}


def fold_count_py(w: str, cap=2, pairs=PAIRS, min_loop=0):
    """(max pairs, number of maximum structures saturated at cap).
    Unambiguous left-anchored recursion: position i unpaired, or i pairs k.
    pairs/min_loop are only changed by the (non-certified) biology screen."""
    n = len(w)
    N = [[0] * (n + 1) for _ in range(n + 1)]
    C = [[1] * (n + 1) for _ in range(n + 1)]
    partners_of = [[k for k in range(i + 1 + min_loop, n) if (w[i], w[k]) in pairs]
                   for i in range(n)]
    for i in range(n - 1, -1, -1):
        Ni, Ci, Ni1, Ci1 = N[i], C[i], N[i + 1], C[i + 1]
        cand = partners_of[i]
        for j in range(i + 1, n + 1):
            best, cnt = Ni1[j], Ci1[j]
            for k in cand:
                if k <= i:
                    continue
                if k >= j:
                    break
                v = 1 + Ni1[k] + N[k + 1][j]
                if v > best:
                    best, cnt = v, Ci1[k] * C[k + 1][j]
                    if cnt > cap:
                        cnt = cap
                elif v == best:
                    cnt += Ci1[k] * C[k + 1][j]
                    if cnt > cap:
                        cnt = cap
            Ni[j], Ci[j] = best, cnt
    return N[0][n], C[0][n]


C_SOURCE = r'''
/* Right-anchored saturating Nussinov counter (independent of the Python one).
   stdin: sequence over ACGU.  stdout: "<max pairs> <#max structures capped at 2>" */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int comp(char a, char b){
  return (a=='A'&&b=='U')||(a=='U'&&b=='A')||(a=='C'&&b=='G')||(a=='G'&&b=='C');
}
int main(void){
  size_t cap = 1<<20, n = 0; char *w = malloc(cap); int ch;
  while((ch = getchar()) != EOF){ if(ch=='A'||ch=='C'||ch=='G'||ch=='U'){ if(n+1>=cap){cap*=2;w=realloc(w,cap);} w[n++]=(char)ch; } }
  if(n==0){ printf("0 1\n"); return 0; }
  /* N[i][j], C[i][j] for closed interval i..j, stored for j>=i-1 via offset */
  size_t m = n + 1;
  int *N = calloc(m*m, sizeof(int)); unsigned char *C = malloc(m*m);
  if(!N||!C){ fprintf(stderr,"out of memory\n"); return 2; }
  memset(C, 1, m*m);
  /* index (i, j+1) for interval i..j; empty interval i..i-1 -> (i, i) */
  #define IX(i,jp) ((size_t)(i)*m + (size_t)(jp))
  for(size_t len = 1; len <= n; len++){
    for(size_t i = 0; i + len <= n; i++){
      size_t j = i + len - 1;
      int best = N[IX(i, j)];           /* j unpaired: interval i..j-1 */
      unsigned cnt = C[IX(i, j)];
      for(size_t k = i; k < j; k++){
        if(!comp(w[k], w[j])) continue;
        int v = 1 + N[IX(i, k)] + N[IX(k+1, j)];   /* i..k-1 and k+1..j-1 */
        unsigned c = (unsigned)C[IX(i, k)] * C[IX(k+1, j)];
        if(v > best){ best = v; cnt = c; }
        else if(v == best){ cnt += c; }
        if(cnt > 2) cnt = 2;
      }
      N[IX(i, j+1)] = best; C[IX(i, j+1)] = (unsigned char)cnt;
    }
  }
  printf("%d %u\n", N[IX(0, n)], (unsigned)C[IX(0, n)]);
  return 0;
}
'''


def _c_counter_path():
    here = os.path.dirname(os.path.abspath(__file__))
    for d in (os.path.join(here, 'build'), os.path.join(tempfile.gettempdir(), 'rnadesign-build')):
        exe = os.path.join(d, 'foldcount_r')
        src = os.path.join(d, 'foldcount_r.c')
        try:
            os.makedirs(d, exist_ok=True)
            if os.path.exists(exe) and os.path.exists(src) and open(src).read() == C_SOURCE:
                return exe
            cc = shutil.which('cc') or shutil.which('gcc') or shutil.which('clang')
            if not cc:
                return None
            with open(src, 'w') as f:
                f.write(C_SOURCE)
            r = subprocess.run([cc, '-O2', '-o', exe, src], capture_output=True, text=True)
            if r.returncode == 0:
                return exe
        except OSError:
            continue
    return None


def fold_count_c(w: str):
    exe = _c_counter_path()
    if exe is None:
        return None
    r = subprocess.run([exe], input=w, capture_output=True, text=True)
    if r.returncode != 0:
        return None
    a, b = r.stdout.split()
    return int(a), int(b)


def all_structures(w: str):
    """Brute-force enumeration of every compatible noncrossing structure
    (tests only; exponential)."""
    from functools import lru_cache
    n = len(w)

    @lru_cache(None)
    def rec(i):
        # structures on suffix i..n-1 given as tuples of pairs; recursion on i
        return tuple(_gen(i, n))

    @lru_cache(None)
    def _seg(i, j):
        if i >= j:
            return ((),)
        out = list(_seg(i + 1, j))
        for k in range(i + 1, j):
            if (w[i], w[k]) in PAIRS:
                for a in _seg(i + 1, k):
                    for b in _seg(k + 1, j):
                        out.append(((i, k),) + a + b)
        return tuple(out)

    def _gen(i, j):
        return _seg(i, j)
    return rec(0)


def verify_design(w: str, db: str, py_limit=400, c_limit=3000):
    """Exact verification by optimum counting.  Returns a report dict."""
    partner = parse_dotbracket(db)
    if len(w) != len(partner):
        return {'verified': False, 'reason': 'length mismatch'}
    if set(w) - set('ACGU'):
        return {'verified': False, 'reason': 'sequence has letters outside ACGU'}
    npairs = sum(1 for i, j in enumerate(partner) if j > i)
    rep = {'n': len(w), 'target_pairs': npairs, 'compatible': compatible(w, partner),
           'counters': {}}
    if not rep['compatible']:
        rep['verified'] = False
        rep['reason'] = 'target not compatible with sequence'
        return rep
    if len(w) <= py_limit:
        rep['counters']['python_left'] = fold_count_py(w)
    if len(w) <= c_limit:
        rc = fold_count_c(w)
        if rc is not None:
            rep['counters']['c_right'] = rc
    vals = set(rep['counters'].values())
    if not vals:
        rep['verified'] = None
        rep['reason'] = 'too long for exact counting (limits py=%d, c=%d)' % (py_limit, c_limit)
        return rep
    if len(vals) > 1:
        rep['verified'] = False
        rep['reason'] = 'COUNTER DISAGREEMENT %r (bug)' % rep['counters']
        return rep
    mx, cnt = vals.pop()
    rep['max_pairs'] = mx
    rep['num_max_structures_capped2'] = cnt
    rep['verified'] = (mx == npairs and cnt == 1)
    rep['reason'] = ('target is the unique maximum structure' if rep['verified'] else
                     'max pairs %d vs target %d, #max structures %s' % (mx, npairs, cnt if cnt < 2 else '>=2'))
    return rep


def biology_screen(w: str, db: str, limit=400):
    """NOT part of the guarantee.  Flags properties that matter in real RNA
    (Turner nearest-neighbour model), which the max-pair model ignores."""
    partner = parse_dotbracket(db)
    rep = {}
    short = [(i + 1, j + 1) for i, j in enumerate(partner)
             if j > i and all(partner[k] < 0 for k in range(i + 1, j)) and j - i - 1 < 3]
    rep['hairpins_shorter_than_3nt'] = len(short)
    gc = sum(ch in 'GC' for ch in w) / max(1, len(w))
    rep['gc_fraction'] = round(gc, 3)
    longest = 1 if w else 0
    cur = 0
    for a, b in zip(w, w[1:]):
        cur = cur + 1 if a == b else 0
        longest = max(longest, cur + 1)
    rep['longest_homopolymer_run'] = longest if w else 0
    if len(w) <= limit:
        npairs = sum(1 for i, j in enumerate(partner) if j > i)
        mx, cnt = fold_count_py(w, pairs=PAIRS_GU)
        rep['unique_max_with_GU_wobble'] = (mx == npairs and cnt == 1)
        mx3, cnt3 = fold_count_py(w, min_loop=3)
        rep['unique_max_with_min_hairpin_3'] = (not short) and mx3 == npairs and cnt3 == 1
    return rep


# --------------------------------------------------------------------------
# Heuristic fallback (no guarantee) for targets without separated colourings
# --------------------------------------------------------------------------
def local_search(db: str, iters=2000, seed=0, cap=1 << 30):
    t = Target(db)
    rng = random.Random(seed)
    if t.n > 300:
        return None
    w = ['A'] * t.n
    for i, j in t.pairs:
        w[i], w[j] = rng.choice(('GC', 'CG', 'AU', 'UA'))

    def score(s):
        mx, cnt = fold_count_py(''.join(s), cap=cap)
        return (mx - len(t.pairs), cnt)
    cur = score(w)
    for _ in range(iters):
        if cur == (0, 1):
            return ''.join(w)
        x = list(w)
        if t.pairs and rng.random() < 0.7:
            i, j = rng.choice(t.pairs)
            x[i], x[j] = rng.choice(('GC', 'CG', 'AU', 'UA'))
        else:
            k = rng.randrange(t.n)
            if t.partner[k] >= 0:
                continue
            x[k] = rng.choice('ACGU')
        s = score(x)
        if s <= cur:
            w, cur = x, s
    return ''.join(w) if cur == (0, 1) else None


# --------------------------------------------------------------------------
# Driver
# --------------------------------------------------------------------------
def design(db: str, k=3, allow_outside=False, node_limit=200000, time_limit=None,
           py_limit=400, c_limit=3000, fallback_iters=0, bio=False):
    t = Target(db)
    cls = t.classify(k)
    out = {'target': t.db, 'classification': cls}
    if not cls['in_class'] and not allow_outside:
        out['status'] = 'rejected'
        out['message'] = ('target is outside %s (%s); rerun with --allow-outside-class '
                          'to attempt it without a completeness expectation'
                          % (cls['class'], '; '.join(cls['reasons'])))
        return out
    t0 = time.time()
    col, info = find_separated(t, node_limit=node_limit, time_limit=time_limit)
    out['search'] = info
    out['search_seconds'] = round(time.time() - t0, 3)
    if col is None:
        if info['proved']:
            out['status'] = 'no-separated-colouring'
            out['message'] = ('PROVED: no proper separated colouring exists. '
                              + ('This target is in %s; this result does not imply non-designability.'
                                 % cls['class'] if cls['in_class'] else
                                 'Outside the class this is expected for some targets.'))
        else:
            out['status'] = 'undecided'
            out['message'] = 'search limit reached; raise --node-limit/--time-limit'
        if fallback_iters:
            w = local_search(t.db, iters=fallback_iters)
            if w is not None:
                out['sequence'] = w
                out['sequence_source'] = 'heuristic local search (no colouring certificate)'
                out['verification'] = verify_design(w, t.db, py_limit, c_limit)
                if out['verification'].get('verified'):
                    out['status'] = 'designed-heuristic'
        return out
    named = {v: CNAME[c] for v, c in col.items()}
    ok, msg = check_colouring_raw(t.db, named)
    out['colouring_check'] = msg
    if not ok:
        out['status'] = 'internal-error'
        out['message'] = 'colouring failed the independent check: ' + msg
        return out
    w = sequence_from_colouring(t, col)
    out['sequence'] = w
    out['sequence_source'] = 'Hales construction from a verified proper separated colouring'
    out['verification'] = verify_design(w, t.db, py_limit, c_limit)
    v = out['verification'].get('verified')
    if v is False:
        out['status'] = 'internal-error'
        out['message'] = 'exact counting contradicts the colouring theorem: ' + out['verification']['reason']
    else:
        out['status'] = 'designed'
        out['message'] = ('unique design: certified by the Hales/Jogalekar theorem (colouring '
                          'independently checked)' + ('; confirmed by exact optimum counting'
                                                       if v else '; exact counting skipped (too long)'))
    if bio:
        out['biology_screen'] = biology_screen(w, t.db)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    d = sub.add_parser('design', help='design a sequence for target(s)')
    d.add_argument('targets', nargs='*', help='dot-bracket strings')
    d.add_argument('-f', '--file', help='file with one dot-bracket per line (# comments ok)')
    d.add_argument('-k', type=int, default=3, help='class K_k to validate against (default 3)')
    d.add_argument('--allow-outside-class', action='store_true')
    d.add_argument('--node-limit', type=int, default=200000)
    d.add_argument('--time-limit', type=float, default=None)
    d.add_argument('--py-limit', type=int, default=400, help='max n for the Python counter')
    d.add_argument('--c-limit', type=int, default=3000, help='max n for the C counter')
    d.add_argument('--fallback-iters', type=int, default=0,
                   help='heuristic local search iterations if no colouring exists (n<=300)')
    d.add_argument('--bio', action='store_true',
                   help='add a non-certified realism screen (GU wobble, hairpin >= 3)')
    d.add_argument('--json', action='store_true')
    c = sub.add_parser('check', help='exactly verify a given sequence against a target')
    c.add_argument('sequence')
    c.add_argument('target')
    c.add_argument('--py-limit', type=int, default=400)
    c.add_argument('--c-limit', type=int, default=3000)
    s = sub.add_parser('classify', help='report K_k membership')
    s.add_argument('target')
    s.add_argument('-k', type=int, default=3)
    a = ap.parse_args(argv)
    try:
        if a.cmd == 'classify':
            print(json.dumps(Target(a.target).classify(a.k), indent=2))
            return 0
        if a.cmd == 'check':
            r = verify_design(a.sequence.strip().upper().replace('T', 'U'), a.target, a.py_limit, a.c_limit)
            print(json.dumps(r, indent=2))
            return 0 if r.get('verified') else 1
        targets = list(a.targets)
        if a.file:
            with open(a.file) as f:
                targets += [ln.strip() for ln in f if ln.strip() and not ln.startswith('#')]
        if not targets:
            ap.error('no targets given')
        rc = 0
        for db in targets:
            r = design(db, a.k, a.allow_outside_class, a.node_limit, a.time_limit,
                       a.py_limit, a.c_limit, a.fallback_iters, a.bio)
            if a.json:
                print(json.dumps(r))
            else:
                print('target   ', r['target'] if len(r['target']) <= 200 else r['target'][:200] + '...')
                print('status   ', r['status'])
                if 'sequence' in r:
                    print('sequence ', r['sequence'] if len(r['sequence']) <= 200 else r['sequence'][:200] + '...')
                print('message  ', r['message'])
                if 'search' in r:
                    print('search   ', r['search']['method'], '(%.2fs)' % r['search_seconds'])
                if 'biology_screen' in r:
                    print('bio (not certified)', json.dumps(r['biology_screen']))
                print()
            if r['status'] not in ('designed', 'designed-heuristic'):
                rc = 1
        return rc
    except InputError as e:
        print('input error:', e, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
