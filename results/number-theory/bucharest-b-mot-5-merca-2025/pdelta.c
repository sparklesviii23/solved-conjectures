/* pdelta.c -- exact partition numbers p(n), n <= N, and distances to k-th powers.
 *
 * Definitions (Merca-Ono-Tsai, arXiv:2501.03754):
 *   Delta_k(n) = min{ |p(n) - m^k| : m in Z },   M_k(d) = max{ n : Delta_k(n) <= d }.
 *   L(d) = max{ n : p(n) - 1 <= d }.
 * Everything here is restricted to 0 <= n <= N (the computed range).
 *
 * Build:  cc -O2 -I/opt/homebrew/include -o pdelta pdelta.c -L/opt/homebrew/lib -lgmp -lm
 * Usage:  pdelta N OUTDIR KLIST_MAX KUNION_MAX JMAX [UCAP]
 *   writes OUTDIR/logp.txt      ln p(n) for n = 0..N (for the heuristic sums)
 *          OUTDIR/mk.txt        for k = 2..KLIST_MAX and k in {12,15,20,30,50,100}:
 *                               M_k(10^j) (j = 0..JMAX), M_k(d) (d = 0..100),
 *                               C_k(10^j) = #{n <= N : Delta_k(n) <= 10^j}
 *          OUTDIR/union.txt     for k = 2..KUNION_MAX: components of
 *                               U_k = { d >= 0 : exists n <= N, p(n) > d+1, Delta_k(n) <= d }
 *                               (components printed only if their left end is < 10^UCAP, default 80;
 *                               mpz_sizeinbase may overcount by one digit, so the cap is approximate)
 *          OUTDIR/powers.txt    every (n, q, m) with n >= 2, q prime, p(n) = m^q  (Sun's conjecture check)
 *          OUTDIR/checks.txt    integrity checks
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <gmp.h>

static mpz_t *P;
static long N;

static double log10_mpz(const mpz_t x) {
    if (mpz_sgn(x) <= 0) return -1e300;
    long e; double m = mpz_get_d_2exp(&e, x);
    return log10(m) + e * log10(2.0);
}

/* Delta = min(|p - r^k|, |(r+1)^k - p|) with r = floor(p^(1/k)); p >= 1. Also returns nearest base. */
static void delta_k(mpz_t D, mpz_t base, const mpz_t p, unsigned long k, mpz_t r, mpz_t rem, mpz_t up) {
    mpz_rootrem(r, rem, p, k);          /* r^k <= p < (r+1)^k, rem = p - r^k */
    mpz_add_ui(up, r, 1);
    mpz_pow_ui(up, up, k);
    mpz_sub(up, up, p);                 /* (r+1)^k - p > 0 */
    if (mpz_cmp(rem, up) <= 0) { mpz_set(D, rem); mpz_set(base, r); }
    else { mpz_set(D, up); mpz_add_ui(base, r, 1); }
}

static int UCAP = 80;   /* union components printed only when lo < 10^UCAP */
static void print_num(FILE *f, const mpz_t x) {
    if (mpz_sizeinbase(x, 10) <= 90) { mpz_out_str(f, 10, x); }
    else fprintf(f, "~1e%.6f", log10_mpz(x));
}

static int is_prime_ul(unsigned long q) {
    if (q < 2) return 0;
    for (unsigned long i = 2; i * i <= q; i++) if (q % i == 0) return 0;
    return 1;
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: pdelta N OUTDIR KLIST_MAX KUNION_MAX JMAX\n"); return 1; }
    N = atol(argv[1]);
    const char *out = argv[2];
    int klist_max = atoi(argv[3]);
    int kunion_max = atoi(argv[4]);
    int jmax = atoi(argv[5]);
    if (argc > 6) UCAP = atoi(argv[6]);
    char fn[4096];

    /* ---- partition numbers by Euler's pentagonal recurrence ---- */
    P = malloc((N + 1) * sizeof(mpz_t));
    for (long n = 0; n <= N; n++) mpz_init(P[n]);
    mpz_set_ui(P[0], 1);
    for (long n = 1; n <= N; n++) {
        mpz_t s; mpz_init(s);
        for (long j = 1;; j++) {
            long g1 = j * (3 * j - 1) / 2, g2 = j * (3 * j + 1) / 2;
            if (g1 > n) break;
            if (j & 1) mpz_add(s, s, P[n - g1]); else mpz_sub(s, s, P[n - g1]);
            if (g2 <= n) { if (j & 1) mpz_add(s, s, P[n - g2]); else mpz_sub(s, s, P[n - g2]); }
        }
        mpz_swap(P[n], s); mpz_clear(s);
    }

    /* ---- integrity checks ---- */
    snprintf(fn, sizeof fn, "%s/checks.txt", out);
    FILE *fc = fopen(fn, "w");
    long bad5 = 0, bad7 = 0, bad11 = 0, nonmono = 0;
    for (long n = 0; n <= N; n++) {
        if (n % 5 == 4 && !mpz_divisible_ui_p(P[n], 5)) bad5++;
        if (n % 7 == 5 && !mpz_divisible_ui_p(P[n], 7)) bad7++;
        if (n % 11 == 6 && !mpz_divisible_ui_p(P[n], 11)) bad11++;
        if (n >= 2 && mpz_cmp(P[n], P[n - 1]) <= 0) nonmono++;
    }
    fprintf(fc, "N=%ld\nRamanujan congruence failures mod 5/7/11: %ld %ld %ld\nnon-increasing steps n>=2: %ld\n",
            N, bad5, bad7, bad11, nonmono);
    long probes[] = {10, 20, 30, 40, 50, 100, 200, 1000};
    for (int i = 0; i < 8; i++) if (probes[i] <= N) {
        fprintf(fc, "p(%ld)=", probes[i]); print_num(fc, P[probes[i]]); fprintf(fc, "\n");
    }
    fprintf(fc, "log10 p(N)=%.9f\n", log10_mpz(P[N]));
    fprintf(fc, "mod 10^20 of p(N): "); { mpz_t t; mpz_init(t); mpz_ui_pow_ui(t, 10, 20); mpz_mod(t, P[N], t); mpz_out_str(fc, 10, t); mpz_clear(t); }
    fprintf(fc, "\n");
    fclose(fc);

    /* ---- ln p(n) ---- */
    snprintf(fn, sizeof fn, "%s/logp.txt", out);
    FILE *fl = fopen(fn, "w");
    for (long n = 0; n <= N; n++) {
        long e; double m = mpz_get_d_2exp(&e, P[n]);
        fprintf(fl, "%.15g\n", log(m) + e * log(2.0));
    }
    fclose(fl);

    mpz_t D, base, r, rem, up, t;
    mpz_inits(D, base, r, rem, up, t, NULL);

    /* ---- Sun's conjecture check: p(n) = m^q, q prime, n >= 2 ---- */
    snprintf(fn, sizeof fn, "%s/powers.txt", out);
    FILE *fp = fopen(fn, "w");
    unsigned long qmax = (unsigned long)(mpz_sizeinbase(P[N], 2) + 1);
    long nhits = 0, nq = 0;
    for (unsigned long q = 2; q <= qmax; q++) {
        if (!is_prime_ul(q)) continue;
        nq++;
        for (long n = 2; n <= N; n++) {
            if (mpz_root(r, P[n], q)) { nhits++; fprintf(fp, "HIT n=%ld q=%lu\n", n, q); }
        }
    }
    fprintf(fp, "checked n=2..%ld, all primes q<=%lu (%ld primes); exact power hits: %ld\n", N, qmax, nq, nhits);
    fclose(fp);

    /* ---- M_k(d) on grids and counts ---- */
    snprintf(fn, sizeof fn, "%s/mk.txt", out);
    FILE *fm = fopen(fn, "w");
    int extra[] = {12, 15, 20, 30, 50, 100};
    int nk = 0, klist[64];
    for (int k = 2; k <= klist_max; k++) klist[nk++] = k;
    for (int i = 0; i < 6; i++) if (extra[i] > klist_max) klist[nk++] = extra[i];
    long *Mj = malloc((jmax + 1) * sizeof(long));
    long *Cj = malloc((jmax + 1) * sizeof(long));
    long Ms[101];
    mpz_t *pw10 = malloc((jmax + 1) * sizeof(mpz_t));
    for (int j = 0; j <= jmax; j++) { mpz_init(pw10[j]); mpz_ui_pow_ui(pw10[j], 10, j); }
    for (int ik = 0; ik < nk; ik++) {
        unsigned long k = klist[ik];
        for (int j = 0; j <= jmax; j++) { Mj[j] = -1; Cj[j] = 0; }
        for (int s = 0; s <= 100; s++) Ms[s] = -1;
        double maxlogD_top = 0;  /* log10 Delta at n = N, for range diagnostics */
        /* per dyadic block [2^i, 2^(i+1)) of n >= 2: largest t = (1-1/k) ln p(n) - ln Delta_k(n)
           (how far below the trivial size p(n)^(1-1/k) the distance falls; Delta = 0 reported separately) */
        double tblk[64]; long nblk[64], cnt0 = 0;
        for (int i = 0; i < 64; i++) { tblk[i] = -1e300; nblk[i] = -1; }
        for (long n = N; n >= 0; n--) {
            delta_k(D, base, P[n], k, r, rem, up);
            if (n == N) maxlogD_top = log10_mpz(D);
            if (n >= 2) {
                if (mpz_sgn(D) == 0) cnt0++;
                else {
                    int i = 63 - __builtin_clzll((unsigned long long)n);
                    double tt = (1.0 - 1.0 / k) * log10_mpz(P[n]) * log(10.0) - log10_mpz(D) * log(10.0);
                    if (tt > tblk[i]) { tblk[i] = tt; nblk[i] = n; }
                }
            }
            /* smallest j with D <= 10^j */
            int j0;
            if (mpz_sgn(D) == 0) j0 = 0;
            else {
                double l = log10_mpz(D);
                j0 = (int)floor(l) - 1; if (j0 < 0) j0 = 0;
                while (j0 <= jmax && mpz_cmp(D, pw10[j0]) > 0) j0++;
            }
            for (int j = j0; j <= jmax; j++) { Cj[j]++; if (Mj[j] < 0) Mj[j] = n; }
            if (mpz_cmp_ui(D, 100) <= 0) {
                unsigned long dv = mpz_get_ui(D);
                for (unsigned long s = dv; s <= 100; s++) if (Ms[s] < 0) Ms[s] = n;
            }
        }
        fprintf(fm, "k %lu log10Delta_at_N %.4f zeros_n>=2 %ld\n", k, maxlogD_top, cnt0);
        fprintf(fm, "Tblk k=%lu:", k);
        for (int i = 1; i < 64; i++) if (nblk[i] >= 0) fprintf(fm, " %d,%ld,%.3f", i, nblk[i], tblk[i]);
        fprintf(fm, "\n");
        fprintf(fm, "Mpow k=%lu:", k); for (int j = 0; j <= jmax; j++) fprintf(fm, " %ld", Mj[j]); fprintf(fm, "\n");
        fprintf(fm, "Cpow k=%lu:", k); for (int j = 0; j <= jmax; j++) fprintf(fm, " %ld", Cj[j]); fprintf(fm, "\n");
        fprintf(fm, "Msmall k=%lu:", k); for (int s = 0; s <= 100; s++) fprintf(fm, " %ld", Ms[s]); fprintf(fm, "\n");
        fflush(fm);
    }
    fclose(fm);

    /* ---- U_k components ---- */
    snprintf(fn, sizeof fn, "%s/union.txt", out);
    FILE *fu = fopen(fn, "w");
    mpz_t *A = malloc((N + 1) * sizeof(mpz_t));
    char *ne = malloc(N + 1);
    for (long n = 0; n <= N; n++) mpz_init(A[n]);
    mpz_t S, lo, hi, b, bprev;
    mpz_inits(S, lo, hi, b, bprev, NULL);
    for (unsigned long k = 2; k <= (unsigned long)kunion_max; k++) {
        for (long n = 0; n <= N; n++) {
            delta_k(D, base, P[n], k, r, rem, up);
            mpz_sub_ui(t, P[n], 2);              /* b_n = p(n) - 2 */
            ne[n] = (mpz_cmp(D, t) <= 0 && mpz_cmp_ui(P[n], 2) >= 0);
            mpz_set(A[n], D);
        }
        /* suffix minimum of a_n over nonempty intervals, stored back into A */
        int haveS = 0;
        for (long n = N; n >= 0; n--) {
            if (ne[n]) { if (!haveS || mpz_cmp(A[n], S) < 0) { mpz_set(S, A[n]); } haveS = 1; }
            if (haveS) { mpz_set(A[n], S); ne[n] = 1; } else ne[n] = 0;  /* ne now: S_n defined */
        }
        fprintf(fu, "k %lu:", k);
        int open = 0; long ncomp = 0;
        for (long j = 1; j <= N; j++) {
            mpz_sub_ui(b, P[j], 2);
            mpz_sub_ui(bprev, P[j - 1], 2);
            if (!ne[j] || mpz_cmp(A[j], b) > 0) {   /* empty segment */
                if (open) { if (mpz_sizeinbase(lo,10) <= (size_t)UCAP) { fprintf(fu, " ["); print_num(fu, lo); fprintf(fu, ","); print_num(fu, hi); fprintf(fu, "]"); } open = 0; ncomp++; }
                continue;
            }
            /* segment = [max(S_j, b_{j-1}+1), b_j] */
            mpz_add_ui(t, bprev, 1);
            if (mpz_sgn(t) < 0) mpz_set_ui(t, 0);
            if (mpz_cmp(A[j], t) > 0) mpz_set(t, A[j]);
            if (open && mpz_cmp(t, hi) <= 0) mpz_add_ui(t, hi, 1);
            if (open) {
                mpz_add_ui(rem, hi, 1);
                if (mpz_cmp(t, rem) == 0) { mpz_set(hi, b); continue; }
                if (mpz_sizeinbase(lo,10) <= (size_t)UCAP) { fprintf(fu, " ["); print_num(fu, lo); fprintf(fu, ","); print_num(fu, hi); fprintf(fu, "]"); } ncomp++;
            }
            mpz_set(lo, t); mpz_set(hi, b); open = 1;
        }
        if (open) { if (mpz_sizeinbase(lo,10) <= (size_t)UCAP) { fprintf(fu, " ["); print_num(fu, lo); fprintf(fu, ",TOP]"); } ncomp++; }
        fprintf(fu, " ncomp=%ld\n", ncomp);
        fflush(fu);
    }
    fclose(fu);
    return 0;
}
