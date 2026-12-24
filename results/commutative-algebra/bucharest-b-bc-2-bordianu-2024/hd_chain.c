/* hd_chain.c -- exact Hilbert depths of I_n, J_n (mode "high") or S/I_n, S/J_n (mode "low")
 * for the path P_n and the cycle C_n, n <= NMAX, by exact integer propagation in n (GMP).
 *
 * Notation (B-BC-1/numerics.md, B-BC-2/proof.md).  P_n(t) = sum_j i_j(P_n) t^j (1-t)^{n-j}, the
 * B-polynomial of S/I_n.  For any integers n, q put V_{n,q}(t) = (1-t)^{q-n} P_n(t) (formal power
 * series); then beta^q_k(S/I_n) = [t^k] V_{n,q} for k <= q.  Exact identities used:
 *   (R)  P_n = (1-t)P_{n-1} + t(1-t)P_{n-2}           =>  V_{n,q} = V_{n-1,q} + t V_{n-2,q-1}
 *   (C)  Q_n = P_n - t^2 (1-t)^2 P_{n-4}  (Q_n = B-poly of S/J_n, n >= 4)
 *                                                    =>  beta^q_k(S/J_n) = V_{n,q}[k] - V_{n-4,q-2}[k-2]
 *   (Id) B-poly of an ideal = 1 - B-poly of its quotient
 *        =>  beta^q_k(I_n) = E^{(m)}_k - V_{n,q}[k],  beta^q_k(J_n) = E^{(m)}_k - V_{n,q}[k] + V_{n-4,q-2}[k-2]
 *        where m = n - q and E^{(m)}_k = [t^k](1-t)^{-m} = C(m+k-1,k).
 *   (L)  V_{n,q+1} = (1-t) V_{n,q} (differences),  V_{n,q-1} = V_{n,q}/(1-t) (partial sums).
 * All coefficients are kept for 0 <= k <= KG (a global bound), so no truncation error occurs:
 * coefficient k at step n depends only on coefficients <= k at steps n-1, n-2.
 * hdepth(M) = max{q <= n : beta^q_k(M) >= 0 for all 0 <= k <= q}; by (L) the feasible q form an
 * initial segment, so hdepth = q iff level q passes and level q+1 fails.
 *
 * Usage: hd_chain high|low NMAX OUT.jsonl     (writes one JSON line per n >= 5)
 * Build: cc -O2 -o hd_chain hd_chain.c -I/opt/homebrew/include -L/opt/homebrew/lib -lgmp
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <gmp.h>

static long KG;           /* coefficients 0..KG are stored */
typedef struct { long n, lev; mpz_t *v; } vec_t;

static void vec_alloc(vec_t *a) { a->v = malloc(sizeof(mpz_t) * (KG + 1)); for (long k = 0; k <= KG; k++) mpz_init(a->v[k]); }
static void lev_up(vec_t *a)   { for (long k = KG; k >= 1; k--) mpz_sub(a->v[k], a->v[k], a->v[k-1]); a->lev++; }
static void lev_down(vec_t *a) { for (long k = 1; k <= KG; k++) mpz_add(a->v[k], a->v[k], a->v[k-1]); a->lev--; }
static void set_lev(vec_t *a, long q) { while (a->lev < q) lev_up(a); while (a->lev > q) lev_down(a); }

/* direct formula: [t^k](1-t)^{q-n} P_n = sum_j C(n+1-j, j) * [t^{k-j}](1-t)^{q-j}  (small n only) */
static void direct(vec_t *a, long n, long q) {
  mpz_t c, b, x; mpz_init(c); mpz_init(b); mpz_init(x);
  a->n = n; a->lev = q;
  for (long k = 0; k <= KG; k++) {
    mpz_set_ui(a->v[k], 0);
    for (long j = 0; j <= k && 2*j <= n + 1; j++) {
      mpz_bin_uiui(c, n + 1 - j, j);                 /* i_j(P_n) */
      /* (1-t)^{q-j}: coefficient (-1)^r C(q-j, r) */
      /* [t^r](1-t)^e = (-1)^r C(e, r) = C(r-e-1, r) */
      long r = k - j; mpz_set_si(x, r - (q - j) - 1);
      mpz_bin_ui(b, x, r);
      mpz_addmul(a->v[k], c, b);
    }
  }
  mpz_clear(c); mpz_clear(b); mpz_clear(x);
}

static void step(vec_t *out, vec_t *a1, vec_t *a2, long n, long L) {   /* V_{n,L} = V_{n-1,L} + t V_{n-2,L-1} */
  set_lev(a1, L); set_lev(a2, L - 1);
  mpz_set(out->v[0], a1->v[0]);
  for (long k = 1; k <= KG; k++) mpz_add(out->v[k], a1->v[k], a2->v[k-1]);
  out->n = n; out->lev = L;
}

/* E^{(m)} vector, m tracked */
static vec_t E; static long Em;
static void E_set(long m) {
  if (Em < 0) {            /* initialise directly */
    mpz_set_ui(E.v[0], 1);
    for (long k = 1; k <= KG; k++) { mpz_mul_ui(E.v[k], E.v[k-1], (unsigned long)(m + k - 1)); mpz_divexact_ui(E.v[k], E.v[k], (unsigned long)k); }
    Em = m; return;
  }
  while (Em > m) { for (long k = KG; k >= 1; k--) mpz_sub(E.v[k], E.v[k], E.v[k-1]); Em--; }
  while (Em < m) { for (long k = 1; k <= KG; k++) mpz_add(E.v[k], E.v[k], E.v[k-1]); Em++; }
}

static mpz_t tmp;
/* tests at level q (vectors already at the right levels); return first failing k or -1 */
static long test_SI(vec_t *a, long q) { for (long k = 0; k <= q; k++) if (mpz_sgn(a->v[k]) < 0) return k; return -1; }
static long test_SJ(vec_t *a, vec_t *b, long q) {
  for (long k = 0; k <= q; k++) {
    if (k >= 2) { mpz_sub(tmp, a->v[k], b->v[k-2]); if (mpz_sgn(tmp) < 0) return k; }
    else if (mpz_sgn(a->v[k]) < 0) return k;
  }
  return -1;
}
static long test_I(vec_t *a, long q) { for (long k = 0; k <= q; k++) if (mpz_cmp(a->v[k], E.v[k]) > 0) return k; return -1; }
static long test_J(vec_t *a, vec_t *b, long q) {
  for (long k = 0; k <= q; k++) {
    if (k >= 2) { mpz_sub(tmp, a->v[k], b->v[k-2]); if (mpz_cmp(tmp, E.v[k]) > 0) return k; }
    else if (mpz_cmp(a->v[k], E.v[k]) > 0) return k;
  }
  return -1;
}

/* hdepth search for a module; kind 0 = S/I, 1 = S/J, 2 = I, 3 = J.  start at level q0. */
static long hsearch(int kind, vec_t *a, vec_t *b, long n, long q0, long *fn) {
  long q = q0, f;
  for (;;) {
    if (q < 0) { *fn = -2; return -1; }
    set_lev(a, q); if (b) set_lev(b, q - 2); if (kind >= 2) E_set(n - q);
    f = (kind == 0) ? test_SI(a, q) : (kind == 1) ? test_SJ(a, b, q) : (kind == 2) ? test_I(a, q) : test_J(a, b, q);
    if (f >= 0) { q--; continue; }             /* level q fails: go down */
    break;
  }
  /* q passes; find first failing level above */
  long h = q;
  for (;;) {
    if (h + 1 > n) { *fn = -1; return h; }      /* hdepth <= n */
    long qq = h + 1;
    if (qq > KG) { fprintf(stderr, "KG too small at n=%ld\n", n); exit(2); }
    set_lev(a, qq); if (b) set_lev(b, qq - 2); if (kind >= 2) E_set(n - qq);
    f = (kind == 0) ? test_SI(a, qq) : (kind == 1) ? test_SJ(a, b, qq) : (kind == 2) ? test_I(a, qq) : test_J(a, b, qq);
    if (f >= 0) { *fn = f; return h; }
    h = qq;
  }
}

int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: %s high|low NMAX OUT\n", argv[0]); return 1; }
  int high = !strcmp(argv[1], "high");
  long NMAX = atol(argv[2]);
  double c0 = high ? 0.78424081782171761 : 0.43819867610170906;
  KG = (long)(c0 * NMAX) + 16;
  FILE *fo = fopen(argv[3], "w");
  mpz_init(tmp);
  vec_t R[6]; for (int i = 0; i < 6; i++) vec_alloc(&R[i]);
  vec_alloc(&E); Em = -1;
  /* initial anchors */
  long prevh1 = -1, prevh2 = -1;      /* hdepth of path module at n-1 (I or S/I) */
  for (long n = 0; n <= 3; n++) direct(&R[n % 6], n, (long)(c0 * n));
  clock_t t0 = clock();
  for (long n = 4; n <= NMAX; n++) {
    vec_t *cur = &R[n % 6], *a1 = &R[(n-1) % 6], *a2 = &R[(n-2) % 6], *a4 = &R[(n-4) % 6];
    long L = (prevh1 >= 0) ? prevh1 - 1 : (long)(c0 * n) - 1;
    if (L < 1) L = 1;
    step(cur, a1, a2, n, L);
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
    if (hp - hc < 0 || hp - hc > 1) { fprintf(stderr, "CLAIM FAILS at n=%ld: %ld %ld\n", n, hp, hc); }
    prevh2 = prevh1; prevh1 = hp;
    if (n % 1000 == 0) { fflush(fo); fprintf(stderr, "n=%ld h=%ld,%ld  %.1fs\n", n, hp, hc, (double)(clock() - t0) / CLOCKS_PER_SEC); }
  }
  fclose(fo);
  return 0;
}
