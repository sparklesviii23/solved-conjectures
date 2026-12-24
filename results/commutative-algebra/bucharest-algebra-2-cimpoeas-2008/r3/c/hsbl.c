// hsbl d j a mode [lg] : Bracket-Lemma rule (ALGEBRA-3 r2, Theorem BL) applied to the HS family.
// HS family: subsets of Z_r, r = (j+1)(d-1)+1, meeting every d-1 cyclically consecutive points.
// Weights: a on X, -1 off X (cyclic, same cycle Z_r). U(X): points p all of whose cyclic intervals ending at p
// (lengths 1..r) have negative weight. T(X): the i = d-|X| largest elements of U(X) (linear order 0<...<r-1).
// Interval I(X) = [X, X u T(X)]. Bottoms are decided level by level, from size s = j+2 (the smallest HS size) to d-1:
// X is a bottom iff no bottom X' (smaller) has X in I(X').
// The theorem needs a = j and d-(j+2) <= j. For other a or larger level ranges the program is an experiment only.
// mode 0: literal test over all proper subsets X' of X with |X'| >= s (exact definition, slow).
// mode 1: candidates X' reached from X by repeatedly removing v with v in T(Y-v) (exact when Lemma 5 holds).
// Output: lines "F G" (hex) for the bottoms. stderr: counts.
// Note: U(X) is defined only when the total weight is negative, i.e. (a+1)|X| < r; the program aborts otherwise.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
int r, d, w, j, a, s, mode;
u64 *H; size_t HS_; size_t hn = 0;
static inline size_t hf(u64 x){ x += 0x9e3779b97f4a7c15ULL; x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
  x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL; x ^= x >> 31; return x & (HS_ - 1); }
int hget(u64 x){ size_t i = hf(x); while (H[i]) { if (H[i] == x + 1) return 1; i = (i + 1) & (HS_ - 1); } return 0; }
void hput(u64 x){ size_t i = hf(x); while (H[i]) { if (H[i] == x + 1) return; i = (i + 1) & (HS_ - 1); } H[i] = x + 1; hn++;
  if (hn * 10 > HS_ * 7) { fprintf(stderr, "hash full\n"); exit(2); } }
int inS(u64 X){ int p[70], n = 0; for (int i = 0; i < r; i++) if (X >> i & 1) p[n++] = i; if (!n) return 0;
  for (int i = 0; i + 1 < n; i++) if (p[i+1] - p[i] > w) return 0; return p[0] + r - p[n-1] <= w; }
// T(X): i largest elements of U(X)
u64 Tset(u64 X){
  int sz = __builtin_popcountll(X); int i = d - sz;
  long tau = (long)(a + 1) * sz - r; if (tau >= 0) { fprintf(stderr, "U undefined: tau=%ld\n", tau); exit(3); }
  long W = 0, mn = 0; u64 U = 0; // W(0)=0, running min over t<=P of W(t)
  for (int P = 0; P < 2 * r; P++) {
    long Wn = W + ((X >> (P % r) & 1) ? a : -1); // W(P+1)
    if (P >= r && Wn < mn) U |= 1ULL << (P - r);
    if (Wn < mn) mn = Wn; W = Wn; }
  int cU = __builtin_popcountll(U); if (cU != -tau) { fprintf(stderr, "count lemma fails X=%llx\n", X); exit(4); }
  if (cU < i) { fprintf(stderr, "U too small\n"); exit(5); }
  u64 T = 0; for (int p = r - 1; p >= 0 && i > 0; p--) if (U >> p & 1) { T |= 1ULL << p; i--; }
  return T; }
long multi = 0;
int isbottom_known(u64 X){ return hget(X); }
// is X covered by some bottom X' strictly below?
int covered(u64 X){
  int t = __builtin_popcountll(X);
  if (mode == 0) {
    // enumerate proper subsets of X with size >= s
    u64 sub = (X - 1) & X;
    while (1) { int c = __builtin_popcountll(sub);
      if (c >= s && c < t && hget(sub)) { if ((X & ~sub & ~Tset(sub)) == 0) return 1; }
      if (!sub) break; sub = (sub - 1) & X; }
    return 0; }
  // mode 1: DFS over removals of v with v in T(Y - v)
  u64 stack[4096]; int sp = 0; stack[sp++] = X;
  u64 seen[4096]; int ns = 0;
  while (sp) { u64 Y = stack[--sp]; int c = __builtin_popcountll(Y); if (c <= s) continue;
    int np = 0;
    for (int v = 0; v < r; v++) if (Y >> v & 1) { u64 Z = Y & ~(1ULL << v);
      if (!inS(Z)) continue; if (!(Tset(Z) >> v & 1)) continue; np++;
      int dup = 0; for (int q = 0; q < ns; q++) if (seen[q] == Z) { dup = 1; break; } if (dup) continue;
      seen[ns++] = Z;
      if (hget(Z) && (X & ~Z & ~Tset(Z)) == 0) return 1;
      stack[sp++] = Z; }
    if (np > 1) multi++; }
  return 0; }
long nb[70], nl[70];
int cur[70];
void emit(u64 X){ nl[__builtin_popcountll(X)]++; if (!covered(X)) { hput(X); nb[__builtin_popcountll(X)]++;
    printf("%llx %llx\n", X, X | Tset(X)); } }
// enumerate members of the HS family of size t: elements p0<p1<..<p_{t-1}, p0<=w-1, gaps<=w, wrap gap<=w
void rec(int k, int t, u64 X, int first, int last){
  if (k == t) { if (first + r - last <= w) emit(X); return; }
  int rem = t - k; // need to reach wrap within w: last + gaps..., prune: remaining distance
  for (int p = last + 1; p <= last + w && p < r; p++) {
    // after placing p, remaining rem-1 elements can cover at most (rem-1)*w + w distance to first+r
    if (first + r - p > rem * w) continue;
    rec(k + 1, t, X | 1ULL << p, first, p); } }
int main(int argc, char **argv){
  d = atoi(argv[1]); j = atoi(argv[2]); a = atoi(argv[3]); mode = atoi(argv[4]); int lg = argc > 5 ? atoi(argv[5]) : 24;
  w = d - 1; r = (j + 1) * w + 1; s = j + 2; if (r > 64) { fprintf(stderr, "r>64\n"); return 1; }
  HS_ = 1ULL << lg; H = calloc(HS_, 8);
  for (int t = s; t < d; t++) {
    for (int p0 = 0; p0 < w; p0++) rec(1, t, 1ULL << p0, p0, p0);
    fprintf(stderr, "level %d: members %ld bottoms %ld\n", t, nl[t], nb[t]); fflush(stdout); }
  fprintf(stderr, "d=%d j=%d a=%d mode=%d r=%d: multi-parent events %ld, bottoms %zu\n", d, j, a, mode, r, multi, hn);
  return 0; }
