/* hd_chain2.c -- exact Hilbert depths of I_n, J_n (mode "high") or S/I_n, S/J_n (mode "low"),
 * path P_n and cycle C_n, for 5 <= n <= NMAX.  Same mathematics as hd_chain.c (see its header):
 *
 *   V_{n,q}(t) := (1-t)^{q-n} P_n(t),  P_n = B-polynomial of S/I_n,  beta^q_k(S/I_n) = [t^k] V_{n,q}  (k <= q)
 *   (R)  V_{n,q} = V_{n-1,q} + t V_{n-2,q-1}
 *   (C)  beta^q_k(S/J_n) = V_{n,q}[k] - V_{n-4,q-2}[k-2]
 *   (Id) beta^q_k(I_n) = E^{(n-q)}_k - V_{n,q}[k],  beta^q_k(J_n) = E^{(n-q)}_k - V_{n,q}[k] + V_{n-4,q-2}[k-2],
 *        E^{(m)}_k = C(m+k-1,k) = [t^k](1-t)^{-m}
 *   (L)  V_{n,q+j} = (1-t)^j V_{n,q}, i.e. V_{n,q+j}[k] = sum_i (-1)^i C(j,i) V_{n,q}[k-i]; same for E^{(m-j)}.
 *
 * Difference from hd_chain.c (speed only): each stored vector keeps one level; values at higher levels are
 * formed on the fly by (L).  The sign of each needed quantity T (a signed integer combination of a few stored
 * integers) is decided in double precision when that is safe, and exactly (GMP) otherwise:
 *   each integer X is read as X = d 2^e (mpz_get_d_2exp: |d| in [1/2,1), truncated, so the relative error of d
 *   is < 2^-52); with emax the largest exponent, S = sum c_i d_i 2^{e_i - emax} is formed in double.
 *   With A = sum |c_i d_i| 2^{e_i-emax}, the total error of S is < A*(2^-52 + 16*2^-53) + (underflow terms,
 *   each < |c_i| 2^-1000) <= A*2^-47 + U.  If |S| > A*2^-46 + U the sign of T is the sign of S; else T is
 *   computed exactly.  (At most 16 terms occur; coefficients |c_i| <= 8.)
 * Levels below a vector's stored level (needed rarely) are produced exactly on a scratch copy.
 * Usage: hd_chain2 high|low NMAX OUT.jsonl
 * Build: cc -O2 -o hd_chain2 hd_chain2.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <gmp.h>

static long KG;
typedef struct { long n, lev; mpz_t *v; } vec_t;
static long nexact = 0, ndecided = 0;

static void vec_alloc(vec_t *a) { a->v = malloc(sizeof(mpz_t) * (KG + 1)); for (long k = 0; k <= KG; k++) mpz_init(a->v[k]); }
static void lev_up(vec_t *a)   { for (long k = KG; k >= 1; k--) mpz_sub(a->v[k], a->v[k], a->v[k-1]); a->lev++; }
static void lev_down(vec_t *a) { for (long k = 1; k <= KG; k++) mpz_add(a->v[k], a->v[k], a->v[k-1]); a->lev--; }
static void set_lev(vec_t *a, long q) { while (a->lev < q) lev_up(a); while (a->lev > q) lev_down(a); }
static void vec_copy(vec_t *d, vec_t *s) { for (long k = 0; k <= KG; k++) mpz_set(d->v[k], s->v[k]); d->lev = s->lev; d->n = s->n; }

static void direct(vec_t *a, long n, long q) {   /* [t^k] sum_j C(n+1-j,j) t^j (1-t)^{q-j} */
  mpz_t c, b, x; mpz_init(c); mpz_init(b); mpz_init(x);
  a->n = n; a->lev = q;
  for (long k = 0; k <= KG; k++) {
    mpz_set_ui(a->v[k], 0);
    for (long j = 0; j <= k && 2*j <= n + 1; j++) {
      mpz_bin_uiui(c, n + 1 - j, j);
      long r = k - j; mpz_set_si(x, r - (q - j) - 1);   /* [t^r](1-t)^e = C(r-e-1, r) */
      mpz_bin_ui(b, x, r);
      mpz_addmul(a->v[k], c, b);
    }
  }
  mpz_clear(c); mpz_clear(b); mpz_clear(x);
}

static void step(vec_t *out, vec_t *a1, vec_t *a2, long n, long L) {
  set_lev(a1, L); set_lev(a2, L - 1);
  mpz_set(out->v[0], a1->v[0]);
  for (long k = 1; k <= KG; k++) mpz_add(out->v[k], a1->v[k], a2->v[k-1]);
  out->n = n; out->lev = L;
}

static vec_t E; static long Em = -1;     /* E^{(Em)} */
static void E_set(long m) {
  if (Em < 0) {
    mpz_set_ui(E.v[0], 1);
    for (long k = 1; k <= KG; k++) { mpz_mul_ui(E.v[k], E.v[k-1], (unsigned long)(m + k - 1)); mpz_divexact_ui(E.v[k], E.v[k], (unsigned long)k); }
    Em = m; return;
  }
  while (Em > m) { for (long k = KG; k >= 1; k--) mpz_sub(E.v[k], E.v[k], E.v[k-1]); Em--; }
  while (Em < m) { for (long k = 1; k <= KG; k++) mpz_add(E.v[k], E.v[k], E.v[k-1]); Em++; }
}

/* term list */
#define MAXT 16
static mpz_ptr tx[MAXT]; static long tc[MAXT]; static int nt;
static void add_terms(vec_t *a, long j, long k, long sign) {   /* sign * Delta^j a[k] */
  long c = 1;  /* C(j,i) */
  for (long i = 0; i <= j; i++) {
    if (k - i >= 0) { tx[nt] = a->v[k-i]; tc[nt] = sign * ((i & 1) ? -c : c); nt++; }
    c = c * (j - i) / (i + 1);
  }
}
static mpz_t acc, tmpz;
static int decide(void) {   /* sign of sum tc[i]*tx[i] */
  double d[MAXT]; long e[MAXT]; long emax = -(1L << 60); int any = 0;
  for (int i = 0; i < nt; i++) {
    if (mpz_sgn(tx[i]) == 0) { d[i] = 0; e[i] = 0; continue; }
    long ee; d[i] = mpz_get_d_2exp(&ee, tx[i]); e[i] = ee; if (ee > emax) emax = ee; any = 1;
  }
  if (!any) return 0;
  double S = 0, A = 0, U = 0;
  for (int i = 0; i < nt; i++) {
    if (d[i] == 0) continue;
    long sh = e[i] - emax;
    if (sh < -1000) { U += fabs((double)tc[i]) * 0x1p-1000; continue; }
    double y = ldexp(d[i], (int)sh) * (double)tc[i];
    S += y; A += fabs(y);
  }
  double B = A * 0x1p-46 + U;
  if (S > B) { ndecided++; return 1; }
  if (S < -B) { ndecided++; return -1; }
  nexact++;
  mpz_set_ui(acc, 0);
  for (int i = 0; i < nt; i++) { mpz_mul_si(tmpz, tx[i], tc[i]); mpz_add(acc, acc, tmpz); }
  return mpz_sgn(acc);
}

static vec_t SCR, SCR4;   /* scratch for levels below stored level */

/* test level q of module kind (0 S/I, 1 S/J, 2 I, 3 J); return first k with T_k < 0, or -1 */
static long test(int kind, vec_t *a, vec_t *b, long n, long q) {
  vec_t *aa = a, *bb = b;
  long j = q - a->lev, jb = b ? (q - 2 - b->lev) : 0;
  if (j < 0 || j > 4) { vec_copy(&SCR, a); set_lev(&SCR, q); aa = &SCR; j = 0; }
  if (b && (jb < 0 || jb > 4)) { vec_copy(&SCR4, b); set_lev(&SCR4, q - 2); bb = &SCR4; jb = 0; }
  long jE = 0;
  if (kind >= 2) {          /* E^{(n-q)} = Delta^{jE} E^{(Em)} with jE = Em - (n-q) >= 0 */
    jE = Em - (n - q);
    if (jE < 0 || jE > 4) E_set(n - q), jE = 0;
  }
  for (long k = 0; k <= q; k++) {
    if (kind >= 2) {
      /* quick limb-count test (ideals): if E^{(Em)}[k] has >= 2 more limbs than every V-term, then
         E^{(n-q)}[k] >= E^{(Em)}[k] (m/(m+k))^{jE} > 2^{64(LE-1)-8} > 2^{jE+jb+2} 2^{64 LV} >= |V-part|, so T > 0.
         (Here (m/(m+k))^{jE} >= 2^{-8} since jE <= 4 and m/(m+k) >= 1/4 for the high chain.) */
      size_t LE = mpz_size(E.v[k]), LV = 0;
      for (long i = 0; i <= j && i <= k; i++) { size_t s = mpz_size(aa->v[k-i]); if (s > LV) LV = s; }
      if ((kind == 3) && k >= 2) for (long i = 0; i <= jb && i <= k - 2; i++) { size_t s = mpz_size(bb->v[k-2-i]); if (s > LV) LV = s; }
      if (LE >= LV + 2 && 4 * (Em - jE) >= Em + k) { ndecided++; continue; }
    }
    nt = 0;
    if (kind <= 1) add_terms(aa, j, k, 1); else add_terms(aa, j, k, -1);
    if (kind >= 2) add_terms(&E, jE, k, 1);
    if ((kind == 1 || kind == 3) && k >= 2) add_terms(bb, jb, k - 2, kind == 1 ? -1 : 1);
    if (decide() < 0) return k;
  }
  return -1;
}

static long hsearch(int kind, vec_t *a, vec_t *b, long n, long q0, long *fn) {
  long q = q0, f;
  while ((f = test(kind, a, b, n, q)) >= 0) { q--; if (q < 0) { *fn = -2; return -1; } }
  for (;;) {
    if (q + 1 > n) { *fn = -1; return q; }
    if (q + 1 > KG) { fprintf(stderr, "KG too small at n=%ld\n", n); exit(2); }
    f = test(kind, a, b, n, q + 1);
    if (f >= 0) { *fn = f; return q; }
    q++;
  }
}

int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: %s high|low NMAX OUT\n", argv[0]); return 1; }
  int high = !strcmp(argv[1], "high");
  long NMAX = atol(argv[2]);
  double c0 = high ? 0.78424081782171761 : 0.43819867610170906;
  KG = (long)(c0 * NMAX) + 16;
  FILE *fo = fopen(argv[3], "w");
  mpz_init(acc); mpz_init(tmpz);
  vec_t R[6]; for (int i = 0; i < 6; i++) vec_alloc(&R[i]);
  vec_alloc(&SCR); vec_alloc(&SCR4);
  if (high) vec_alloc(&E);
  long prevh = -1;
  for (long n = 0; n <= 3; n++) direct(&R[n % 6], n, (long)(c0 * n));
  clock_t t0 = clock();
  for (long n = 4; n <= NMAX; n++) {
    vec_t *cur = &R[n % 6], *a1 = &R[(n-1) % 6], *a2 = &R[(n-2) % 6], *a4 = &R[(n-4) % 6];
    long L = (prevh >= 0) ? prevh : (long)(c0 * n);
    if (L < 1) L = 1;
    step(cur, a1, a2, n, L);
    if (high) E_set(n - L);       /* keep E at the anchor m = n - L (at most one pass per step) */
    if (n < 5) continue;
    long fp, fc, hp, hc;
    if (high) {
      hp = hsearch(2, cur, NULL, n, L, &fp);
      hc = hsearch(3, cur, a4, n, hp, &fc);
      fprintf(fo, "{\"n\": %ld, \"hI\": %ld, \"hJ\": %ld, \"fnI\": %ld, \"fnJ\": %ld}\n", n, hp, hc, fp, fc);
    } else {
      hp = hsearch(0, cur, NULL, n, L, &fp);
      hc = hsearch(1, cur, a4, n, hp, &fc);
      fprintf(fo, "{\"n\": %ld, \"hSI\": %ld, \"hSJ\": %ld, \"fnSI\": %ld, \"fnSJ\": %ld}\n", n, hp, hc, fp, fc);
    }
    if (hp - hc < 0 || hp - hc > 1) fprintf(stderr, "CLAIM FAILS at n=%ld: %ld %ld\n", n, hp, hc);
    prevh = hp;
    if (n % 1000 == 0) { fflush(fo); fprintf(stderr, "n=%ld h=%ld,%ld  %.1fs exact=%ld decided=%ld\n", n, hp, hc,
                                            (double)(clock() - t0) / CLOCKS_PER_SEC, nexact, ndecided); }
  }
  fclose(fo);
  fprintf(stderr, "done n=%ld %.1fs exact=%ld decided=%ld\n", NMAX, (double)(clock() - t0) / CLOCKS_PER_SEC, nexact, ndecided);
  return 0;
}
