#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <cstdio>
#include <algorithm>
#include <vector>
#include <cstring>
#ifdef NDEBUG
#error "Use assertions for this computation."
#endif
using namespace std;
// Shapes occupy 32-bit sets. Orientations use two halves of a 64-bit set,
// with the long side horizontal in the low half.
using m = uint32_t;
using z = uint64_t;
struct Rect {
    int w, h;
    int a() const { return w * h; }
};
const int N = 67, A = N * N;
int lim = 15;
int n, L, K;
Rect s[64];
m all;
vector<m> recipes;
int lo(m x) { return __builtin_ctz(x); }
int pop(m x) { return __builtin_popcount(x); }

m bit(int i) { return m(1) << i; }
z dup(m x) { return z(x) << 32 | x; }
m join(z x) { return m(x) | (x >> 32); }
// Enumerate shape sets with exact minimum area L. Both inclusion and
// exclusion are visited in nondecreasing area order.
void enumerate(vector<Rect> &T, int i, int k, int r, m sel) {
    if (k == 0) {
        if (!r && sel && T[lo(sel)].a() == L)
            recipes.push_back(sel);
        return;
    }
    if ((int)T.size() - i < k || T[i].a() * k > r || T.back().a() * k < r)
        return;
    enumerate(T, i + 1, k - 1, r - T[i].a(), sel | bit(i));
    if (sel || T[i].a() == L)
        enumerate(T, i + 1, k, r, sel);
}
bool create(int l, int k) {
    K = k;
    L = l;
    vector<Rect> T;
    for (int h = 1; h <= N; h++)
        for (int w = h; w <= N; w++)
            if (h * w >= l && h * w <= l + lim)
                T.push_back({w, h});
    if (T.size() < k)
        return false;
    int b = T[0].h;
    // A positive margin narrower than the shortest available side is impossible.
    T.erase(remove_if(T.begin(), T.end(), [&](Rect t) { return t.w < N && t.w > N - b; }), T.end());
    if (T.size() < k)
        return false;
    sort(T.begin(), T.end(),
         [](Rect a, Rect b) { return a.a() < b.a() || (a.a() == b.a() && a.w > b.w); });
    if (T.front().a() != l)
        return false;
    recipes.clear();
    assert(T.size() < 32);
    enumerate(T, 0, k, A, 0);
    all = 0;
    for (m r : recipes)
        all |= r;
    n = T.size();
    for (int i = 0; i < n; ++i) {
        s[i] = T[i];
        s[i + 32] = {T[i].h, T[i].w};
    }
    return !recipes.empty();
}
int loSide = 1, hiSide = N;
bool control;
int expectW[68][68], expectH[68][68];
void search(bool tight);
void positive() {
    int x, y, w, h;
    n = 0;
    K = 20;
    L = 216;
    while (scanf("%dx%d;%dx%d", &x, &y, &w, &h) == 4) {
        assert(n < K && w > 0 && h > 0 && x >= 0 && y >= 0 && x + w <= N && y + h <= N);
        // Reflect in the vertical midline, putting the longest corner side first.
        expectW[x + w][N - y] = w;
        expectH[x + w][N - y] = h;
        s[n] = {max(w, h), min(w, h)};
        s[n + 32] = {min(w, h), max(w, h)};
        ++n;
    }
    assert(n == K);
    all = bit(n) - 1;
    recipes.push_back(all);
    control = true;
    search(true);
    fprintf(stderr, "Witness replay failed.\n");
    exit(2);
}
int main(int argc, char **argv) {
    if (argc == 2 && !strcmp(argv[1], "--control")) {
        positive();
        return 0;
    }
    assert(argc == 3 || argc == 5);
    int klo = atoi(argv[1]), khi = atoi(argv[2]), lmin = 1, lmax = 2250;
    assert(2 <= klo && klo <= khi && khi <= 26);
    if (argc == 5) {
        loSide = atoi(argv[3]);
        hiSide = atoi(argv[4]);
    }
    assert(1 <= loSide && loSide <= hiSide && hiSide <= N);
    for (int k = klo; k <= khi; ++k)
        for (int l = max(lmin, (A + k - 1) / k - lim); l <= min(lmax, A / k); l++) {
            if (!create(l, k))
                continue;
            fprintf(stderr, "K=%d L=%d n=%d r=%zu\n", k, l, pop(all), recipes.size());
            search(k >= 24);
        }
}

z W[68], H[68], corner[68];

long long nodes, visits[64];
// x and y measure free distances to the east and north edges.
// A ban records lower bounds on the selected width at a deferred corner.
struct Corner {
    int x, y;
    z ban;
};
Corner points[31][32];

z allow[30][64];
z families[32][64];
int nf;

int side;

z minC[68][68], minH[68][68];
m larger[68];

template <bool Tight> void rec(int depth, int cnt, m rem, z forbidden) {
    visits[depth]++;
    ++nodes;
    if (depth == K) {
        if (control && !cnt) {
            puts("Positive control passed: all 20 rectangles placed.");
            exit(0);
        }
        fprintf(stderr, "Complete tiling requires review.\n");
        exit(1);
    }
    if (!cnt || cnt + depth > K)
        return;
    auto p = points[depth];
    int w0 = p[0].x, h0 = p[cnt - 1].y;
    // A future tile must fit at the level of its bottom row and also at
    // its leftmost column. The two tests can have different witnesses.
    z left = 0, down = 0;
    for (int i = 0; i < cnt; i++) {
        int x = p[i].x, y = p[i].y;
        left |= minC[h0][x] & H[y];
        down |= minH[w0][y] & W[x];
    }
    z a = left & down & dup(rem) & ~forbidden;
    m bad = rem & ~join(a);
    rem = join(a);
    int free = pop(rem) + depth - K;
    if (free < 0)
        return;
    // Intersect the live family of shape sets with exclusions.
    if (bad) {
        bool ok = false;
        for (int i = 0; i < nf; ++i) {
            z r = allow[depth][i];
            for (m t = bad; t && r; t &= t - 1)
                r &= ~families[lo(t)][i];
            allow[depth][i] = r;
            ok |= !!r;
        }
        if (!ok)
            return;
    }
    if (depth) {
        // Normalize the largest corner side to the southwest, horizontally.
        z ca = a & corner[side];
        if (!ca || (Tight && !(ca & minH[w0][h0] & minC[h0][w0])))
            return;
        if (w0 == N && !(ca & minH[N][p[0].y]))
            return;
        if (h0 == N && !(ca & minC[N][p[cnt - 1].x]))
            return;
    }
    z can[32];
    for (int i = 0; i < cnt; i++) {
        int x = p[i].x, y = p[i].y;
        z r = minC[h0][x] & minH[w0][y] & a & ~p[i].ban;
        if (depth) {
            if (x == N)
                r &= corner[side] | (H[y - 1]);
            if (y == N)
                r &= corner[side] | (W[x - 1]);
        }
        can[i] = r;
        if (!r)
            return;
    }
    // Forced long horizontal tiles are pairwise disjoint in height.
    // The horizontal bound uses only their common minimum thickness 3.
    if (depth >= 2) {
        z forceH = a & 0xffffffffull & ~(a >> 32);
        z forceV = (a >> 32) & ~a;
        if (forceH || forceV)
            for (int i = 0; i < cnt; i++) {
                int ax = i + 1 < cnt ? p[i + 1].x : 0, by = i ? p[i - 1].y : 0;
                int cw = max(w0 / 2, ax), ch = max(h0 / 2, by);
                if (3 * (pop(forceH & larger[cw]) - free) > p[i].y ||
                    3 * (pop(forceV & larger[ch]) - free) > p[i].x)
                    return;
            }
    }
    // If the southeast neighbor must rise past the step, the northwest
    // corner must leave either zero or a fillable gap to that neighbor.
    for (int i = cnt - 1; i > 0; i--) {
        int d = p[i].y - p[i - 1].y;
        if (!(can[i] & (Tight ? minH[p[i].x][d] : H[d]))) {
            can[i - 1] &= minC[Tight ? p[i - 1].y : h0][p[i - 1].x - p[i].x];
            if (!can[i - 1])
                return;
        }
    }
    for (int i = 0; i < cnt; i++) {
        // Earlier corners extend across their east step. Try the first one
        // whose tile ends before or at the next step.
        int x = p[i].x, y = p[i].y, dx = x - (i + 1 < cnt ? p[i + 1].x : 0),
            dy = y - (i ? p[i - 1].y : 0);
        z heightMask = Tight ? minH[x][dy] : H[dy];
        z c = can[i] & W[dx] & heightMask;
        if (!depth)
            c &= 0xffffffffULL & W[hiSide] & ~W[loSide - 1];
        if (depth && x == N && y == N)
            c &= corner[side];
        for (; c; c &= c - 1) {
            int j = __builtin_ctzll(c), u = x - s[j].w, v = y - s[j].h;
            if (control && (s[j].w != expectW[x][y] || s[j].h != expectH[x][y]))
                continue;
            if constexpr (Tight) {
                z nxt = a & ~dup(bit(j & 31));
                if (s[j].h < dy && !(nxt & minH[w0][v] & minC[h0][x] & minH[x][dy - s[j].h]))
                    continue;
                if (s[j].w < dx && !(nxt & minH[w0][y] & minC[h0][u]))
                    continue;
            }
            bool ok = false;
            for (int f = 0; f < nf; ++f)
                ok |= !!(allow[depth + 1][f] = allow[depth][f] & families[j & 31][f]);
            if (!ok)
                continue;
            auto q = points[depth + 1];
            int t = 0;
            for (int k = 0; k < i; k++)
                q[t++] = {p[k].x, p[k].y, p[k].ban | W[p[k].x - p[k + 1].x]};
            if (s[j].h < dy)
                q[t++] = {x, v, 0};
            if (s[j].w < dx)
                q[t++] = {u, y, 0};
            for (int k = i + 1; k < cnt; k++)
                q[t++] = p[k];

            if (!depth) {
                side = s[j].w;
            }
            rec<Tight>(depth + 1, t, rem ^ bit(j & 31), ~a);
        }
        if (!(can[i] & heightMask & ~W[dx]))
            break;
    }
}
void search(bool tight) {
    int b = 100;
    for (m t = all; t; t &= t - 1)
        b = min(b, s[lo(t)].h);
    assert(b >= 3);
    for (int x = 0; x <= N; x++) {
        W[x] = H[x] = corner[x] = 0;
        for (z t = dup(all); t; t &= t - 1) {
            int j = __builtin_ctzll(t);
            if (j >= 32 && s[j].w == s[j].h)
                continue;
            z B = z(1) << j;
            if (s[j].w <= x)
                W[x] |= B;
            if (s[j].h <= x)
                H[x] |= B;

            if (s[j].w <= x && s[j].h <= x)
                corner[x] |= B;
        }
    }

    for (int x = 0; x <= N; x++) {
        larger[x] = join(~W[x] & dup(all) & 0xffffffff);
        // For maximum perpendicular reach x, a side must have length >= b0.
        int b0 = max(b, x ? (L + x - 1) / x : N);
        for (int y = 0; y <= N; y++) {
            minC[x][y] = (W[y] & ~(y ? W[y - 1] : 0)) | (y >= b0 ? W[y - b0] : 0);
            minH[x][y] = (H[y] & ~(y ? H[y - 1] : 0)) | (y >= b0 ? H[y - b0] : 0);
        }
    }
    nf = (recipes.size() + 63) / 64;
    assert(nf <= 64);
    for (int i = 0; i < n; ++i)
        for (int f = 0; f < nf; ++f)
            families[i][f] = 0;
    fill_n(allow[0], nf, 0);
    for (size_t j = 0; j < recipes.size(); ++j) {
        z b = z(1) << (j % 64);
        allow[0][j / 64] |= b;
        for (m t = recipes[j]; t; t &= t - 1)
            families[lo(t)][j / 64] |= b;
    }
    fill_n(visits, 64, 0);
    points[0][0] = {N, N, 0};
    nodes = 0;

    if (tight)
        rec<true>(0, 1, all, 0);
    else
        rec<false>(0, 1, all, 0);
    fprintf(stdout, "%d %d %zu %d %d %lld", K, L, recipes.size(), loSide, hiSide, nodes);
    for (int i = 0; i <= K; i++)
        fprintf(stdout, " %lld", visits[i]);
    fprintf(stdout, "\n");
    fflush(stdout);
}
