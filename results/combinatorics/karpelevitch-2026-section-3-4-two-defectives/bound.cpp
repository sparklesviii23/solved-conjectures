// Necessary conditions for identifying two defectives in eleven tests.
// See paper.tex for the cost inequalities and the enumeration argument.
// A true return from possible() means only that this check did not refute the state.
#ifdef NDEBUG
#error Enable assertions to check the multipliers.
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>
using namespace std;
using i64 = int64_t;
constexpr int N = 192;
constexpr i64 Den = 100000000;
int tab[9][60] = {
    {0, 1},
    {0, 2},
    {0, 4, 3},
    {0, 8, 7, 5, 4},
    {0, 16, 15, 12, 10, 9, 7},
    {0, 32, 31, 27, 24, 22, 19, 17, 15, 14, 12, 11},
    {0, 64, 63, 58, 54, 50, 46, 42, 38, 36, 33, 31, 29, 27, 25, 24, 22, 21, 20, 19},
    {0,  128, 127, 121, 116, 109, 104, 97, 91, 87, 82, 77, 73, 69, 66, 63, 60,
     58, 55,  53,  51,  49,  47,  45,  43, 41, 40, 38, 37, 36, 35, 34, 33},
    {0,   256, 255, 248, 242, 231, 225, 214, 206, 198, 189, 182, 174, 168,
     161, 155, 150, 144, 139, 135, 130, 126, 122, 118, 115, 111, 108, 105,
     102, 100, 97,  94,  92,  89,  87,  85,  83,  81,  79,  77,  76,  74,
     72,  71,  69,  68,  66,  65,  64,  62,  61,  60,  59,  58,  57,  56}};
int mass[11] = {1, 3, 9, 27, 81, 243, 729, 2187, 6561, 19683, 59049};
struct layer {
    int id[N + 1][N + 1] = {};
    vector<pair<int, int>> pairs = {{0, 0}};
    vector<vector<int>> w;
    vector<vector<array<int, 4>>> tests = {{{0, 0, 0, 0}}};
    int get(int i, int j) const { return i * j ? id[i][j] - 1 : 0; }
    bool fits(int a, int b) const {
        for (auto &v : w)
            if (v[a] + v[b] > Den)
                return false;
        return true;
    }
};
layer L[11];
using Split = array<int, 4>;

struct criterion {
    vector<i64> P, M;
    int j;
    i64 pc, mc;
};
vector<criterion> price[11];
void advance(int k, istream &in) {
    auto &S = L[k], &R = L[max(0, k - 1)];
    for (int n = 1; n <= N; n++) {
        for (int m = 1; m <= n; m++) {
            if (k <= 8 && (m >= 60 || n > tab[k][m]))
                break;
            if (k == 9 && min(n, 112) + m > 192)
                break;

            vector<array<int, 4>> ti;
            if (k == 0)
                ti.push_back({0, 0, 0, 0});
            else
                for (int a = (n + 1) / 2; a <= n; a++)
                    for (int b = 0; b <= m; b++) {
                        int A = R.get(a, b), B = R.get(n - a, m - b);
                        int C = R.get(a, m - b), D = R.get(n - a, b);
                        if (min({A, B, C, D}) < 0 || !R.fits(C, D))
                            continue;
                        ti.push_back({A, B, C, D});
                    }
            if (ti.empty())
                break;
            S.id[n][m] = S.id[m][n] = int(S.pairs.size() + 1);
            S.pairs.push_back({n, m});
            S.tests.push_back(std::move(ti));
        }
    }
    int num = 1;
    if (k > 0) {
        int chk = 0;
        in >> chk >> num;
        assert(in && chk == k && 1 <= num && num <= 10000);
    }
    vector<int> stars = {1};
    for (int j = 1; j <= k; j++) {
        vector<int> a;
        for (int z : stars) {
            a.push_back(z);
            a.push_back(0);
        }
        for (int h = 0; h < (int)stars.size(); h++)
            a[h] += stars[h];
        for (int h = 0; h < (int)stars.size(); h++)
            a[2 * h + 1] += stars[h];
        stars = std::move(a);
    }
    for (int t = 0; t < num; t++) {
        int r = 0;
        if (k > 0)
            in >> r;
        assert(in && r <= 10000 && r >= -1024);
        vector<int> w(S.pairs.size());
        if (r == 0) {
            for (int i = 1; i < (int)w.size(); i++) {
                auto [a, b] = S.pairs[i];
                w[i] = Den * a * b / mass[k];
            }
        } else if (r < 0) {
            i64 cap = 0;
            for (int z : stars)
                cap += max(0, z + r);
            assert(cap > 0);
            for (int i = 1; i < (int)w.size(); i++) {
                auto [a, b] = S.pairs[i];
                w[i] = Den * max(0, a + r) * b / cap;
            }
        } else {
            assert(k > 0);
            vector<i64> P(R.pairs.size()), M(P.size());
            i64 total = 0, wp = 0;
            // Sparse list of nonzero multipliers on preceding cost rows.
            for (int h = 0; h < r; h++) {
                int row = -1;
                i64 x = -1, y = -1;
                in >> row >> x >> y;
                assert(in && row >= 0 && row < R.w.size() && x >= 0 && x <= Den && y >= 0 &&
                       y <= Den);
                total += x + y;
                wp += x;
                assert(total <= Den);
                for (int j = 1; j < R.pairs.size(); j++) {
                    P[j] += x * R.w[row][j];
                    M[j] += y * R.w[row][j];
                }
            }
            assert(total <= Den);
            if (k >= 4)
                price[k].push_back({P, M, t, wp * Den, (total - wp) * Den});
            for (int i = 1; i < (int)w.size(); i++) {
                i64 low = 2 * Den * (Den + 1);
                for (auto [a, b, c, d] : S.tests[i]) {
                    low = min(low, P[a] + P[b] + 2 * (M[c] + M[d]));
                }
                w[i] = low / (2 * Den);
            }
        }
        for (int cost : w)
            assert(0 <= cost && cost <= Den + 1);
        S.w.push_back(std::move(w));
    }
    int lost = 0;
    for (int i = 1; i < (int)S.pairs.size(); i++)
        if (!S.fits(i, 0)) {
            auto [a, b] = S.pairs[i];
            S.id[a][b] = S.id[b][a] = 0;
            lost++;
        }
    cout << "Level " << k << ": " << S.pairs.size() - 1 - lost << " rectangle types and "
         << num << " costs" << endl;
}

using Forest = vector<int>;

struct Hash {
    size_t operator()(Forest const &F) const {
        size_t z = 1;
        for (int q : F)
            z = (z ^ q) * 0x9E3779B185EBCA87ULL;
        return z;
    }
};
unordered_map<Forest, int, Hash> memo[11];
constexpr int minK = 5;
constexpr int maxdim = 24;
constexpr long long budget = 40000000;
bool deep = false;

vector<vector<int>> tr[11];
void transpose(int k) {
    auto &R = L[k].w;
    tr[k].assign(L[k].pairs.size(), vector<int>(R.size()));
    for (size_t j = 0; j < R.size(); j++)
        for (size_t q = 0; q < R[j].size(); q++)
            tr[k][q][j] = R[j][q];
}
template <int size> int hot(int k, Forest const &x) {
    int best = 0;
    auto &A = tr[k];
    const int *U[size];
    for (int h = 0; h < size; h++)
        U[h] = A[x[h]].data();
    const int len = A[0].size();
    for (int j = 0; j < len; j++) {
        int s = 0;
        for (int h = 0; h < size; h++)
            s += U[h][j];
        best = max(best, s);
    }
    return best;
}
i64 load(int k, Forest const &x) {
    switch (x.size()) {
    case 0:
        return 0;
    case 1:
        return hot<1>(k, x);
    case 2:
        return hot<2>(k, x);
    case 3:
        return hot<3>(k, x);
    case 4:
        return hot<4>(k, x);
    case 6:
        return hot<6>(k, x);
    case 8:
        return hot<8>(k, x);
    case 10:
        return hot<10>(k, x);
    case 12:
        return hot<12>(k, x);
    case 14:
        return hot<14>(k, x);
    case 16:
        return hot<16>(k, x);
    }
    i64 m = 0;
    for (auto &w : L[k].w) {
        i64 s = 0;
        for (int i : x)
            s += w[i];
        m = max(m, s);
    }
    return m;
}
bool possible(int, Forest);
struct Node {
    const int k;
    const Forest &F;
    layer &S;
    int size;
    vector<vector<Split>> options;
    vector<i64> rem;
    vector<int> tight;
    Forest x, y, z;
    long long attempts = 0;
    struct Cut {
        vector<i64> low, high, mlow, mhigh;
        i64 U, V, slack;
        criterion *f;
        i64 x = 0, y = 0, z = 0;
        bool ok(int i) {
            return x + low[i] <= U && x + high[i] + slack >= U && y + low[i] <= U &&
                   y + high[i] + slack >= U && z + mlow[i] <= V &&
                   2 * (z + mhigh[i]) + slack >= 2 * V;
        }
    };
    vector<Cut> cs;
    void addcuts() {
        if (size < 2)
            return;
        for (int p : tight) {
            auto &F0 = price[k][p];
            i64 s = rem[F0.j];
            if (s > Den / 8)
                break;
            Cut C;
            C.f = &F0;

            // P and M have capacities given by their multiplier sums times Den.
            C.U = F0.pc;
            C.V = F0.mc;
            C.slack = 2 * Den * s;
            bool same = false;
            for (auto &c : cs)
                if (abs(c.U - C.U) < Den * Den / 150) {
                    same = true;
                    break;
                }
            if (same)
                continue;
            C.low.resize(size + 1);
            C.high.resize(size + 1);
            C.mlow.resize(size + 1);
            C.mhigh.resize(size + 1);
            for (int i = size - 1; i >= 0; i--) {
                i64 mi = Den * Den * 3, ma = 0, mmi = mi, mma = 0;
                for (auto [a, b, c, d] : options[seq[i]]) {
                    mi = min(mi, min(F0.P[a], F0.P[b]));
                    ma = max(ma, max(F0.P[a], F0.P[b]));
                    mmi = min(mmi, F0.M[c] + F0.M[d]);
                    mma = max(mma, F0.M[c] + F0.M[d]);
                }
                C.low[i] = C.low[i + 1] + mi;
                C.high[i] = C.high[i + 1] + ma;
                C.mlow[i] = C.mlow[i + 1] + mmi;
                C.mhigh[i] = C.mhigh[i + 1] + mma;
            }
            cs.push_back(std::move(C));
            if (cs.size() >= 4)
                break;
        }
    }
    Node(int k, const Forest &F)
        : k(k), F(F), S(L[k]), size(F.size()), options(size), rem(S.w.size(), Den) {
        x.reserve(size);
        y.reserve(size);
        z.reserve(2 * size);
    }
    i64 excess(int w, int part, Split const &q) {
        auto &f = price[k][w];
        auto [a, b, c, d] = q;
        return f.P[a] + f.P[b] + 2 * (f.M[c] + f.M[d]) - 2 * Den * S.w[f.j][part];
    }
    // Reject individual splits using the full slack of the forest.
    bool make() {
        for (int j = 0; j < (int)S.w.size(); j++) {
            for (int w : F)
                rem[j] -= S.w[j][w];
            if (rem[j] < 0)
                return false;
        }
        for (int i = 0; i < price[k].size(); i++)
            tight.push_back(i);
        sort(tight.begin(), tight.end(), [&](int a, int b) {
            auto x = rem[price[k][a].j], y = rem[price[k][b].j];
            return x == y ? a < b : x < y;
        });
        int t = 0;
        for (int v : F) {
            for (auto &q : S.tests[v]) {
                bool ok = true;
                for (int w : tight)
                    if (excess(w, v, q) > 2 * Den * rem[price[k][w].j]) {
                        ok = false;
                        break;
                    }
                if (ok)
                    options[t].push_back(q);
            }
            if (options[t].empty()) {
                return false;
            }
            t++;
        }
        return true;
    }
    vector<int> seq;
    vector<i64> left;
    int dim = 0;
    // Exchange the two pure outcomes globally to fix the first orientation.
    bool rec(int i) {
        if (i == size) {

            i64 a = load(k - 1, x);
            if (a > Den)
                return false;
            i64 b = load(k - 1, y);
            if (b > Den)
                return false;
            i64 c = load(k - 1, z);
            if (c > Den)
                return false;
            if (k == minK)
                return true;
            array<pair<i64, Forest *>, 3> batch = {{{a, &x}, {b, &y}, {c, &z}}};
            sort(batch.begin(), batch.end(), [](auto p, auto q) {
                return (p.second->size() > 4) == (q.second->size() > 4)
                           ? p.first > q.first
                           : p.second->size() <= 4;
            });
            for (auto [u, v] : batch) {
                if (u < (k == 9 ? 80000000 : 89000000))
                    continue;
                if (v->size() > 4 && u < 98400000)
                    continue;
                if (!possible(k - 1, *v))
                    return false;
            }
            return true;
        }
        int p = seq[i], v = F[p];
        for (auto q : options[p]) {
            if (++attempts > (size > 4 ? 2000000 : (size < 3 ? budget * 3 : budget))) {
                return true;
            }
            int d = 0;
            for (; d < dim; d++)
                if (excess(tight[d], v, q) > left[d])
                    break;
            if (d < dim) {
                continue;
            }
            for (int j = 0; j < dim; j++)
                left[j] -= excess(tight[j], v, q);
            auto [a, b, c, e] = q;
            z.push_back(c);
            z.push_back(e);
            {
                for (int s = 0; s < (i == 0 || a == b ? 1 : 2); s++) {
                    if (s)
                        swap(a, b);
                    bool yes = true;
                    for (auto &P : cs) {
                        P.x += P.f->P[a];
                        P.y += P.f->P[b];
                        P.z += P.f->M[c] + P.f->M[e];
                        if (!P.ok(i + 1))
                            yes = false;
                    }
                    if (yes) {
                        x.push_back(a);
                        y.push_back(b);
                        if (rec(i + 1))
                            return true;
                        x.pop_back();
                        y.pop_back();
                    }
                    for (auto &P : cs) {
                        P.x -= P.f->P[a];
                        P.y -= P.f->P[b];
                        P.z -= P.f->M[c] + P.f->M[e];
                    }
                }
            }
            z.pop_back();
            z.pop_back();
            for (int j = 0; j < dim; j++)
                left[j] += excess(tight[j], v, q);
        }
        return false;
    }
    bool mitm() {
        // Only used for a four-component forest with a tight nonzero pure price.
        struct half {
            Split a, b;
            i64 x, y, z;
        };
        auto &C = cs[0];
        auto &g = *C.f;
        vector<half> H;
        int l0 = seq[0], l1 = seq[3], r0 = seq[1], r1 = seq[2];
        if (2 * options[l0].size() * options[l1].size() >
            4 * options[r0].size() * options[r1].size()) {
            swap(l0, r0);
            swap(l1, r1);
        }
        // Put the smaller product in sorted storage.
        swap(l0, r0);
        swap(l1, r1);
        int cn = min(6, dim);
        auto gen = [&](int i, int j, bool first, auto output) {
            for (auto p : options[i])
                for (auto t : options[j]) {
                    auto [a, b, c, d] = p;
                    auto [u, v, w, q] = t;
                    i64 z = g.M[c] + g.M[d] + g.M[w] + g.M[q];
                    if (z > C.V)
                        continue;
                    bool ok = true;
                    for (int l = 0; l < cn; l++) {
                        int e = tight[l];
                        if (excess(e, F[i], p) + excess(e, F[j], t) > left[l]) {
                            ok = false;
                            break;
                        }
                    }
                    if (!ok)
                        continue;
                    for (int s = 0; s < (first || p[0] == p[1] ? 1 : 2); s++) {
                        auto a1 = p;
                        if (s)
                            swap(a1[0], a1[1]);
                        for (int t0 = 0; t0 < (t[0] == t[1] ? 1 : 2); t0++) {
                            auto b1 = t;
                            if (t0)
                                swap(b1[0], b1[1]);
                            i64 xx = g.P[a1[0]] + g.P[b1[0]], yy = g.P[a1[1]] + g.P[b1[1]];
                            if (max(xx, yy) > C.U)
                                continue;
                            if (output(half{a1, b1, xx, yy, z}))
                                return true;
                        }
                    }
                }
            return false;
        };
        if (gen(r0, r1, true, [&](half const &p) {
                H.push_back(p);
                if (H.size() >= 3000000) {
                    return true;
                }
                return false;
            }))
            return true;
        if (!H.size())
            return false;
        auto order = [](half const &a, half const &b) { return a.x < b.x; };
        sort(H.begin(), H.end(), order);
        return gen(l0, l1, false, [&](half const &p) {
            half lo{}, hi{};
            lo.x = C.U - C.slack - p.x;
            hi.x = C.U - p.x;
            auto l = lower_bound(H.begin(), H.end(), lo, order);
            for (; l != H.end() && l->x <= hi.x; l++) {
                if (l->y + p.y > C.U || l->y + p.y + C.slack < C.U || l->z + p.z > C.V ||
                    2 * (l->z + p.z) + C.slack < 2 * C.V)
                    continue;
                if (++attempts > budget) {
                    return true;
                }
                bool ok = true;
                for (int i = 1; i < dim; i++) {
                    int e = tight[i];
                    if (excess(e, F[l0], p.a) + excess(e, F[l1], p.b) +
                            excess(e, F[r0], l->a) + excess(e, F[r1], l->b) >
                        left[i]) {
                        ok = false;
                        break;
                    }
                }
                if (!ok)
                    continue;
                x = {p.a[0], p.b[0], l->a[0], l->b[0]};
                y = {p.a[1], p.b[1], l->a[1], l->b[1]};
                z = {p.a[2], p.a[3], p.b[2], p.b[3], l->a[2], l->a[3], l->b[2], l->b[3]};
                if (rec(4))
                    return true;
            }
            return false;
        });
    }
    bool run() {
        if (!make())
            return false;
        for (int i = 0; i < size; i++)
            seq.push_back(i);
        sort(seq.begin(), seq.end(), [&](int a, int b) {
            return options[a].size() == options[b].size()
                       ? a < b
                       : options[a].size() < options[b].size();
        });
        dim = min((int)tight.size(), maxdim);
        for (int j = 0; j < dim; j++)
            left.push_back(2 * Den * rem[price[k][tight[j]].j]);
        addcuts();
        bool ok = (size == 4 && !cs.empty() && cs[0].U > 4 * cs[0].slack &&
                   options[seq[2]].size() * options[seq[3]].size() > 40)
                      ? mitm()
                      : rec(0);
        return ok;
    }
};
bool possible(int k, Forest F) {
    sort(F.begin(), F.end(), greater<int>());
    while (F.size() && !F.back())
        F.pop_back();

    if (F.empty() || k < minK || (F.size() > 4 && (!deep || k <= 6 || F.size() > 8)))
        return true;
    if (F.size() == 1 && k <= 8)
        return true;
    auto it = memo[k].find(F);
    if (it != memo[k].end())
        return it->second;

    bool x = Node(k, F).run();

    if (memo[k].size() < 1000000)
        memo[k].emplace(std::move(F), x);
    return x;
}

int main(int argc, char **argv) {
    if (argc != 2)
        return 2;
    ifstream in(argv[1]);
    for (int k = 0; k <= 9; k++) {
        advance(k, in);
        transpose(k);
    }
    string extra;
    assert(!(in >> extra));
    auto &S = L[9];
    vector<Split> todo;
    // The first test on K_331 must leave both sides of size at most 192.
    // The following nested loops are the next test on its mixed outcome.
    for (int n = 166; n <= 192; n++) {
        const int m = 331 - n;
        for (int i = (n + 1) / 2; i <= n; i++)
            for (int j = 0; j <= m; j++) {
                int a = S.get(i, j), b = S.get(n - i, m - j);
                int c = S.get(i, m - j), d = S.get(n - i, j);
                if (min({a, b, c, d}) < 0 || !S.fits(c, d))
                    continue;
                todo.push_back({a, b, c, d});
            }
    }
    cout << "Survivors of the cost bounds: " << todo.size() << endl;
    for (int stage = 0; stage < 2; stage++) {
        deep = stage == 1;
        for (auto &cache : memo)
            cache.clear();
        vector<Split> keep;
        for (auto [a, b, c, d] : todo)
            if (possible(9, {a}) && possible(9, {b}) && possible(9, {c, d}))
                keep.push_back({a, b, c, d});
        todo.swap(keep);
        cout << "Survivors of pass " << stage + 1 << ": " << todo.size() << endl;
    }
    if (!todo.empty()) {
        cerr << "Inconclusive. At least one case was not refuted." << endl;
        return 1;
    }
    cout << "All first tests on 331 items are excluded." << endl;
    return 0;
}
