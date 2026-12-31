// Maze B3/S12345. Depth-first search with irreversible exclusions.
// Every translated strict target has a unique path from its earliest
// cell. Its island partition test uses dynamic programming.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <string>

#include <set>
using namespace std;
constexpr int MAX = 12, W = 64, N = W * W, O = N / 2 + W / 2;
// O is the first point in row-major order. Every insertion is within
// Chebyshev distance two of the current set, hence within distance 22
// of O. All neighbor and border accesses remain in the padded board.
int step[8] = {-W - 1, -W, -W + 1, -1, 1, W - 1, W, W + 1};
int state[N], cnt[N], pts[MAX];

long long calls[MAX + 1], stable[MAX + 1], strict[MAX + 1];
unsigned long long mark[N], stamp = 0;
int seen[N];
constexpr int limit = MAX;
long long histogram[MAX + 1][MAX + 1];
// Stability under the Maze rule is assumed. Find the islands and
// compute the live-cell mask of each island.
bool indecomposable(int n, int &k) {
    int labels[MAX], masks[MAX];
    for (int i = 0; i < n; ++i) {
        labels[i] = -1;
        masks[i] = 0;
    }
    k = 0;
    for (int i = 0; i < n; ++i)
        if (labels[i] < 0) {
            int pending = 1 << i;
            while (pending) {
                int u = __builtin_ctz(pending);
                pending &= pending - 1;
                labels[u] = k;
                masks[k] |= 1 << u;
                for (int j = 0; j < n; ++j)
                    if (labels[j] < 0) {
                        int d = abs(pts[u] - pts[j]);
                        if (d == 1 || (W - 1 <= d && d <= W + 1))
                            pending |= 1 << j;
                    }
            }
            ++k;
        }
    if (k == 1)
        return true;
    // Live cells keep all their neighbors when whole islands are selected.
    // A discarded island has no neighbors in a selected one. Thus only
    // dead cells with at least four neighbors can cause trouble.
    int bad[8 * MAX], nb = 0;
    ++stamp;
    for (int i = 0; i < n; ++i)
        for (int d : step) {
            int p = pts[i] + d;
            if (!state[p] && cnt[p] >= 4 && mark[p] != stamp) {
                mark[p] = stamp;
                int touched = 0;
                for (int j = 0; j < n; ++j) {
                    int t = abs(pts[j] - p);
                    if (t == 1 || (W - 1 <= t && t <= W + 1))
                        touched |= 1 << j;
                }
                bad[nb++] = touched;
            }
        }
    // Each island contains at least two cells, so k <= 6.
    int ns = 1 << k;
    bool ok[64] = {true};
    int mv[64] = {0};
    for (int i = 1; i < ns; ++i) {
        mv[i] = mv[i & (i - 1)] | masks[__builtin_ctz(i)];
        ok[i] = true;
        for (int j = 0; j < nb; ++j)
            if (__builtin_popcount(mv[i] & bad[j]) == 3) {
                ok[i] = false;
                break;
            }
    }
    // dp[i] records whether i is a union of stable blocks, each a
    // nonempty proper subset of the full island set.
    bool dp[64] = {true};
    for (int i = 1; i < ns; ++i) {
        for (int j = i; j; j = (j - 1) & i)
            if (ok[j] && dp[i ^ j] && j != ns - 1) {
                dp[i] = true;
                break;
            }
    }
    return !dp[ns - 1];
}
using Key = array<int, MAX>;
set<Key> catalog[MAX + 1];
// Encode each transform as the sorted offsets from its first live cell.
// This symmetry test differs from the bounding box key in layer.cpp.
void accept(int n) {
    ++stable[n];
    int k;
    if (!indecomposable(n, k))
        return;
    ++strict[n];
    ++histogram[n][k];
    Key key = {};
    for (int i = 0; i < n; ++i)
        key[i] = pts[i] - O;
    sort(key.begin(), key.begin() + n);
    for (int j = 1; j < 8; ++j) {
        Key t = {};
        for (int i = 0; i < n; ++i) {
            int x = pts[i] % W, y = pts[i] / W;
            if (j & 1)
                swap(x, y);
            if (j & 2)
                x = -x;
            if (j & 4)
                y = -y;
            t[i] = y * W + x;
        }
        sort(t.begin(), t.begin() + n);
        for (int i = 0, v = t[0]; i < n; ++i)
            t[i] -= v;
        if (t < key)
            return;
    }
    catalog[n].insert(key);
}
inline bool freep(int p) { return !state[p] && !seen[p]; }
void walk(int n);
// All currently overpopulated cells stay overpopulated in any extension.
void branch(int n, int p) {
    state[p] = 1;
    pts[n] = p;
    bool valid = true;
    for (int d : step) {
        int q = p + d;
        if (++cnt[q] > 5 && state[q])
            valid = false;
    }
    if (valid && cnt[p] <= 5)
        walk(n + 1);
    state[p] = 0;
    for (int d : step)
        --cnt[p + d];
}
void walk(int n) {
    ++calls[n];
    // The 5x5 neighborhoods contain at most 24n distinct empty sites.
    // Each violation has at most nine repairs. A list of length ten
    // is a sentinel for absence of violations.
    int cand[24 * MAX], nc = 10;
    auto flaw = [&](int p, bool dead) {
        int m = 0, b[9];
        if (dead && freep(p))
            b[m++] = p;
        for (int d : step)
            if (freep(p + d))
                b[m++] = p + d;
        if (m < nc) {
            nc = m;
            for (int j = 0; j < m; ++j)
                cand[j] = b[j];
        }
    };
    for (int i = 0; i < n; ++i) {
        int p = pts[i];
        if (!cnt[p]) {
            if (n == limit)
                return;
            flaw(p, false);
            if (!nc)
                return;
        }
        for (int d : step) {
            int q = p + d;
            if (cnt[q] == 3 && !state[q]) {
                if (n == limit)
                    return;
                flaw(q, true);
                if (!nc)
                    return;
            }
        }
    }
    // Any valid completion must contain at least one listed site.
    if (nc == 10) {
        accept(n);
        if (n == limit)
            return;
        // A stable prefix may grow further, whether or not it is strict.
        // List all available neighbors, then inspect each such border
        // location (even if forbidden) for a possible exterior triple.
        nc = 0;
        ++stamp;
        for (int i = 0; i < n; ++i)
            for (int d : step) {
                int q = pts[i] + d;
                if (!state[q] && mark[q] != stamp) {
                    mark[q] = stamp;
                    if (!seen[q])
                        cand[nc++] = q;
                }
            }
        if (n + 3 <= limit) {
            for (int i = 0; i < n; ++i)
                for (int d : step) {
                    int q = pts[i] + d;
                    if (state[q] || mark[q] != stamp)
                        continue;
                    mark[q] = stamp - 1;
                    int b[8], m = 0;
                    for (int e : step)
                        if (!cnt[q + e] && freep(q + e) && mark[q + e] != stamp + 1)
                            b[m++] = q + e;
                    // Triple sites are neither in the current set nor next to it.
                    // A triple hitting any earlier candidate is already covered.
                    // Of the m still unlisted sites, the first m-2 hit every triple.
                    if (m >= 3) {
                        for (int j = 0; j < m - 2; ++j) {
                            cand[nc++] = b[j];
                            mark[b[j]] = stamp + 1;
                        }
                    }
                }
            ++stamp;
        }
    }
    // Branch on the first candidate present in the completion.
    // Exclusions are local to this subtree and make branches disjoint.
    for (int i = 0; i < nc; ++i) {
        branch(n, cand[i]);
        seen[cand[i]] = 1;
    }
    for (int i = 0; i < nc; ++i)
        seen[cand[i]] = 0;
}
// Coordinates are recovered relative to the first point. Horizontal
// differences have magnitude at most 22, so rounding is unambiguous.
void dump(const Key &key, ostream &out) {
    int lo = 0, hi = 0, last = 0;
    for (int v : key) {
        int y = (v + W / 2) / W, x = v - W * y;
        lo = min(lo, x);
        hi = max(hi, x);
        last = max(last, y);
    }
    int pitch = hi - lo + 2;
    string s((last + 1) * pitch - 1, '.');
    for (int y = 1; y <= last; ++y)
        s[y * pitch - 1] = '/';
    for (int v : key) {
        int y = (v + W / 2) / W, x = v - W * y;
        s[y * pitch + x - lo] = 'O';
    }
    out << s << '\n';
}
int main(int argc, char **argv) {
    if (argc != 2) {
        fprintf(stderr, "usage: maze output.txt\n");
        return 2;
    }
    for (int p = 0; p < O; ++p)
        seen[p] = 1;
    branch(0, O);
    for (int i = 1; i <= limit; ++i) {
        printf("n=%d calls=%lld stable_visits=%lld translated=%lld orbits=%zu", i, calls[i],
               stable[i], strict[i], catalog[i].size());
        if (i >= 2)
            printf(" by_islands");
        for (int j = 1; 2 * j <= i; ++j)
            printf(" %lld", histogram[i][j]);
        puts("");
    }
    ofstream out(argv[1]);
    for (const Key &s : catalog[MAX])
        dump(s, out);
    out.close();
    return out.fail() ? 1 : 0;
}
