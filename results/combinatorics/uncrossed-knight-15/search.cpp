// Exhaustive search for open uncrossed knight paths on the 15 by 15 board.
// Build a graph of all quarter configurations once. The second pass at 158
// is a positive control for the same search that excludes 159.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <numeric>
#include <string>
#include <unordered_map>
#include <vector>
#ifdef NDEBUG
#error Compile with assertions enabled.
#endif
using namespace std;
int moves;
// Unit cell, corners in order (0,0), (1,0), (1,1), (0,1).
// Side fields mark the endpoint of a half-move on a side: zero if unused,
// otherwise one plus the parallel coordinate of its originating corner.
struct Cell {
    int a, b, c, d; // BL BR TR TL
    int l, r, t, h; // 0,1,2 at L R T B (number for projected origin). 1 left/bottom 2 right/top
    int sc() const { return a + b + c + d; }
};
Cell tiles[17] = {{},
                  {1, 0, 0, 0, 0, 1, 0, 0},
                  {1, 0, 0, 0, 0, 0, 1, 0},
                  {0, 1, 0, 0, 1, 0, 0, 0},
                  {0, 1, 0, 0, 0, 0, 2, 0},
                  {0, 0, 1, 0, 2, 0, 0, 0},
                  {0, 0, 1, 0, 0, 0, 0, 2},
                  {0, 0, 0, 1, 0, 2, 0, 0},
                  {0, 0, 0, 1, 0, 0, 0, 1},
                  {2, 0, 0, 0, 0, 1, 1, 0},
                  {1, 0, 1, 0, 2, 1, 0, 0},
                  {1, 0, 1, 0, 0, 0, 1, 2},
                  {0, 2, 0, 0, 1, 0, 2, 0},
                  {0, 1, 0, 1, 1, 2, 0, 0},
                  {0, 1, 0, 1, 0, 0, 2, 1},
                  {0, 0, 2, 0, 2, 0, 0, 2},
                  {0, 0, 0, 2, 0, 2, 0, 1}};
using T = unsigned long long;
static_assert(sizeof(T) == 8);

using I = uint32_t;
// Every incoming arc records (predecessor index, cell ID). No ties or
// lower-scoring predecessors are discarded when updating a maximum.
struct Link {
    I arc, back;
};
struct Node {
    I head;
    int val;
};
struct Layer {
    vector<Node> nodes;
    vector<Link> edges;
};
Layer graph[50];
// Linear probing stores full keys. State IDs remain stable across rehashes.
struct Map {
    vector<T> keys;
    vector<I> ids;
    T mask, sz;
    void init(int bits = 13) {
        sz = 0;
        mask = (1ull << bits) - 1;
        keys.assign(mask + 1, ~0ull);
        ids.resize(mask + 1);
    }
    inline T slot(T x) {
        T a = x;
        a ^= a >> 29;
        a *= 0x5c1198904583dbabULL;
        a ^= a >> 32;
        a &= mask;
        while (keys[a] != ~0ull && keys[a] != x)
            a = (a + 1) & mask;
        return a;
    }
    I get(T x) {
        T a = slot(x);
        if (keys[a] == x)
            return ids[a];
        assert(sz < (1u << 27));
        I id = sz;
        keys[a] = x;
        ids[a] = id;
        if (++sz * 10 > mask * 7) {
            Map fresh;
            fresh.init(__builtin_ctzll(mask + 1) + 1);
            for (T k = 0; k <= mask; k++)
                if (keys[k] != ~0ull)
                    fresh.ids[fresh.getpos(keys[k])] = ids[k];
            fresh.sz = sz;
            swap(fresh, *this);
        }
        return id;
    }
    T getpos(T x) {
        T p = slot(x);
        keys[p] = x;
        return p;
    }
    void clear() {
        sz = 0;
        fill(keys.begin(), keys.end(), ~0ull);
    }
} u, v;
vector<int> legal[3][3];
// Bits 0..29: alternating vertex degrees and midpoint symbols, two bits
// each. At column x the first x pairs are in the next row. Bits 30..33:
// left contributions to the upper-left vertex and the left edge midpoint.
// Bits 34..35: degree-one vertices already completed off the inner seams.
void setup() {
    int n = 7, H = 7;
    for (int i = 0; i < 17; i++) {
        auto c = tiles[i];
        legal[c.l ? 3 - c.l : 0][c.h ? 3 - c.h : 0].push_back(i);
    }
    int a = 4 * n + 2;
    u.init();
    v.init();
    u.get(0);
    graph[0].nodes.push_back({0, 0});
    for (int y = 0; y < H; y++)
        for (int x = 0; x < n; x++) {
            v.clear();
            int lev = y * n + x;
            auto &layer = graph[lev + 1];
            for (T i = 0; i <= u.mask; i++)
                if (u.keys[i] != ~0ull) {
                    T k = u.keys[i];
                    I id = u.ids[i];
                    int w = graph[lev].nodes[id].val;
                    int e = (k >> (a + 4)), l = (k >> (a + 2)) & 3, tl = (k >> a) & 3;
                    T row = k & ((1ull << a) - 1);
                    int b = (row >> (4 * x)) & 63, bl = b & 3, br = (b >> 4) & 3;
                    T clean = row & ~(63ull << (4 * x));
                    for (int j : legal[l][(b >> 2) & 3]) {
                        Cell c = tiles[j];
                        if (bl + c.a > 2 || br + c.b > 2 || tl + c.d > 2)
                            continue;
                        int ep = e + int(bl + c.a == 1);
                        if (ep > 2)
                            continue;
                        T tmp = clean | (T(tl + c.d + 4 * c.t + 16 * (br + c.b)) << (4 * x));
                        int aux = c.c + 4 * c.r + 16 * ep;
                        if (x == n - 1) {
                            tmp = (tmp & ((1ull << (4 * n)) - 1)) | (T(c.c) << (4 * n));
                            aux = 16 * ep;
                        }

                        I h = v.get(tmp | (T(aux) << a));
                        if (h == layer.nodes.size())
                            layer.nodes.push_back({0, 0});
                        Node &z = layer.nodes[h];
                        z.val = max(z.val, w + c.sc());
                        layer.edges.push_back({(id << 5) | I(j), z.head});
                        assert(layer.edges.size() < (1ull << 32));
                        z.head = layer.edges.size();
                    }
                }
            swap(u, v);
            if (lev % 7 == 6)
                printf("Row %d frontier states %zu\n", y + 1, layer.nodes.size());
        }
}
unsigned char word[49];
T all[3][100], ok[3][100];
int ep;
int leader[180];
int root(int x) {
    while (leader[x] != x)
        x = leader[x];
    return x;
}
// Separate the 64 vertices, 56 vertical side midpoints and 56 horizontal
// side midpoints. A cycle or a path joining two finished ends cannot extend.
bool valid() {
    for (int i = 0; i < 176; i++)
        leader[i] = i;
    int ends[64] = {};
    for (int i = 0; i < 49; i++) {
        auto c = tiles[word[i]];
        int x = i % 7, y = i / 7, v = y * 8 + x;
        int L = 64 + v, R = 65 + v, B = 120 + y * 7 + x, U = B + 7;
        auto arc = [&](int a, int b) {
            ends[a]++;
            int p = root(a), q = root(b);
            if (p == q)
                return false;
            leader[q] = p;
            return true;
        };
        if (c.l && !arc(v + 1 + (c.l - 1) * 8, L))
            return false;
        if (c.r && !arc(v + (c.r - 1) * 8, R))
            return false;
        if (c.t && !arc(v + c.t - 1, U))
            return false;
        if (c.h && !arc(v + 8 + c.h - 1, B))
            return false;
    }
    if (ep == 2) {
        int a = -1;
        for (int i = 0; i < 56; i++)
            if (i % 8 != 7 && ends[i] == 1) {
                if (a == root(i))
                    return false;
                a = root(i);
            }
    }
    return true;
}
struct Bound {
    signed char s[3];
};
const int size3 = 4782969;
Bound cap[3][size3];
int rankof(T z) {
    int k = 0;
    for (int i = 14; i-- > 0;)
        k = 3 * k + int((z >> (2 * i)) & 3);
    return k;
}
// For each incoming seam compute a bound on the opposite quarter score
// minus any endpoints created on the seam. Index by available central
// degree and exact number of endpoints spent, excluding the center.
// The digitwise transform uses max and subtraction only.
void filltable() {
    for (T i = 0; i <= u.mask; i++)
        if (u.keys[i] != ~0ull) {
            auto k = u.keys[i];
            int e = k >> 34, h = (k >> 28) & 3;
            auto &z = cap[h][rankof(k)].s[e];
            z = max<int>(z, graph[49].nodes[u.ids[i]].val - e);
        }
    for (int h = 0; h < 3; h++) {
        for (int i = 0, j = 1; i < 14; i++, j *= 3)
            for (int k = 0; k < size3; k += 3 * j)
                for (int a = k; a < k + j; a++) {
                    auto &l = cap[h][a];
                    auto &m = cap[h][a + j];
                    auto &r = cap[h][a + 2 * j];
                    if (i % 2 == 1)
                        swap(m, r);
                    else {
                        Bound A = l, B = m, C = r;
                        for (int e = 0; e <= 2; e++) {
                            l.s[e] = max<int>({A.s[e], C.s[e], e ? B.s[e - 1] - 1 : 0});
                            m.s[e] = max<int>(B.s[e], e ? A.s[e - 1] - 1 : 0);
                            r.s[e] = A.s[e];
                        }
                    }
                }
    }
    for (int h = 1; h <= 2; h++)
        for (int k = 0; k < size3; k++)
            for (int e = 0; e < 3; e++)
                cap[h][k].s[e] = max(cap[h][k].s[e], cap[h - 1][k].s[e]);
}

void storeQuarter(int score);
void collect(int score) {
    all[ep][score]++;
    if (!valid())
        return;
    ok[ep][score]++;
    storeQuarter(score);
}
void walk(int lev, I id, int w, int lim) {
    if (lev == 0) {
        collect(w);
        return;
    }
    auto &q = graph[lev];
    for (I i = q.nodes[id].head; i;) {
        auto link = q.edges[i - 1];
        i = link.back;
        int j = link.arc & 31;
        I prev = link.arc >> 5;
        int s = w + tiles[j].sc();
        if (s + graph[lev - 1].nodes[prev].val < lim)
            continue;
        word[lev - 1] = j;
        walk(lev - 1, prev, s, lim);
    }
}
// The normalized score is the number of half-moves less the number of
// endpoints strictly off both inner seams. One chosen half has score
// at least moves-1 after subtracting endpoints created on its join.
void run() {
    memset(all, 0, sizeof all);
    memset(ok, 0, sizeof ok);
    for (T i = 0; i <= u.mask; i++)
        if (u.keys[i] != ~0ull) {
            ep = u.keys[i] >> 34;
            int h = (u.keys[i] >> 28) & 3;
            auto &b = cap[2 - h][rankof(u.keys[i])].s;
            int lower = moves - 1 - *max_element(b, b + 3 - ep);
            if (graph[49].nodes[u.ids[i]].val >= lower + ep)
                walk(49, u.ids[i], -ep, lower);
        }
    for (int e = 0; e < 3; e++) {
        int top = 0;
        T a = 0, b = 0;
        for (int i = 0; i < 100; i++)
            if (all[e][i]) {
                top = i;
                a += all[e][i];
                b += ok[e][i];
            }
        printf("Internal endpoints %d, maximum raw score %d, candidates %llu, retained %llu\n",
               e, top + e, a, b);
    }
}
// x and y encode the sides x=7 and y=7, starting at the outer edge.
struct Q {
    int ep, s, c;
    I x, y;
    unsigned char rec[49];
    void init() {
        x = y = 0;
        c = tiles[rec[48]].c;
        for (int i = 0; i < 7; i++) {
            Cell u = tiles[rec[i * 7 + 6]], v = tiles[rec[42 + i]];
            int degx = u.b + (i ? tiles[rec[i * 7 - 1]].c : 0);
            int degy = v.d + (i ? tiles[rec[42 + i - 1]].c : 0);
            x |= (degx + 4 * u.r) << (4 * i);
            y |= (degy + 4 * v.t) << (4 * i);
        }
    }
};
vector<Q> qs;
void storeQuarter(int score) {
    Q q;
    q.ep = ep;
    q.s = score;
    copy(word, word + 49, q.rec);
    q.init();
    qs.push_back(q);
}
unordered_map<I, vector<int>> by;
const I ones = 0x1111111, mids = ones * 12, two = ones * 2;
I flip(I code) {
    return ((code & ones * 4) << 1) | ((code & ones * 8) >> 1);
}
int key(I s) {
    return (s & mids) | (s & ones);
}
struct Pick {
    int i, e;
};
// Match midpoint flags exactly. A mismatch in degree parity indicates
// an endpoint. Check overfull degree sums separately using the high bits.
void neighbors(I s, int rem, int c, int needed, vector<Pick> &result) {
    I base = flip(s) | (s & ones);
    auto get = [&](I change, int d) {
        auto p = by.find(base ^ change);
        if (p == by.end())
            return;
        for (int id : p->second) {
            auto &q = qs[id];
            if (q.s < needed + d)
                break;
            if (q.ep + d > rem || q.c + c > 2)
                continue;
            if (((s & two) & ((q.y & two) | ((q.y & ones) << 1))) ||
                ((q.y & two) & ((s & ones) << 1)))
                continue;
            result.push_back({id, q.ep + d});
        }
    };
    get(0, 0);
    for (I i = 1; i <= ones && rem; i <<= 4) {
        get(i, 1);
        for (I j = 1; j < i && rem == 2; j <<= 4)
            get(i + j, 2);
    }
}
int getbound(I side, int rem, int ctr) {
    auto &p = cap[ctr][rankof(side)];
    return *max_element(p.s, p.s + 1 + rem);
}
// Doubled global coordinates. 0=A, 1=B, 2=D (transposed), 3=C.
// Union-find rejects any joined configuration that closes a cycle.
struct Union {
    int f[29 * 29]{};
    int find(int a) {
        while (f[a] != a)
            a = f[a];
        return a;
    }
    Union() { iota(f, f + 29 * 29, 0); }
    bool put(const unsigned char *pat, int which) {
        auto id = [=](int x, int y) {
            if (which == 2)
                swap(x, y);
            if (which & 2)
                x = 28 - x;
            if (which & 1)
                y = 28 - y;
            return 29 * y + x;
        };
        for (int i = 0; i < 49; i++) {
            auto t = tiles[pat[i]];
            int x = i % 7 * 2, y = i / 7 * 2;
            auto link = [&](int a, int b) {
                a = find(a);
                b = find(b);
                if (a == b)
                    return false;
                f[b] = a;
                return true;
            };
            if (t.l && !link(id(x + 2, y + 2 * (t.l - 1)), id(x, y + 1)))
                return false;
            if (t.r && !link(id(x, y + 2 * (t.r - 1)), id(x + 2, y + 1)))
                return false;
            if (t.t && !link(id(x + 2 * (t.t - 1), y), id(x + 1, y + 2)))
                return false;
            if (t.h && !link(id(x + 2 * (t.h - 1), y + 2), id(x + 1, y)))
                return false;
        }
        return true;
    }
};
T tests, complete_count, solved, states;
vector<string> traces;
string prefix;
string encode(const unsigned char *pat) {
    string s;
    for (int i = 0; i < 49; i++)
        s += char('A' + pat[i]);
    return s;
}
Union partial;
void emit(const unsigned char *ptr) {
    complete_count++;
    Union total = partial;
    bool path = total.put(ptr, 3);
    if (path)
        solved++;
    if (moves == 159 || path)
        traces.push_back(to_string(moves) + " " + prefix + " " + encode(ptr));
}
// Read the graph backwards to fill C. At the end of each row the
// rightmost tile resolves the pending x=7 degree from the row above.
void filllast(int lev, I id, int w, I column, int extra, int right) {
    states++;
    if (lev == 0) {
        if (!w && !extra)
            emit(word);
        return;
    }
    auto &q = graph[lev];
    for (I i = q.nodes[id].head; i;) {
        auto link = q.edges[i - 1];
        i = link.back;
        int j = link.arc & 31;
        I prev = link.arc >> 5;
        auto &c = tiles[j];
        int s = w - c.sc();
        if (s < 0 || s > graph[lev - 1].nodes[prev].val)
            continue;
        int a = extra, b = right;
        if (lev % 7 == 0) {
            int h = (column >> (4 * (lev / 7 - 1))) & 15;
            int in = h >> 2;
            if (c.r != (in ? 3 - in : 0))
                continue;
            if (lev != 49) {
                if (b + c.c > 2)
                    continue;
                a -= (b + c.c == 1);
            }
            b = (h & 3) + c.b;
            if (b > 2 || a < 0)
                continue;
            if (lev == 7) {
                a -= b == 1;
                if (a)
                    continue;
            }
        }
        word[lev - 1] = j;
        filllast(lev - 1, prev, s, column, a, b);
    }
}
// Enumerate all terminal profiles consistent with the incoming y=7
// seam, including its endpoint cost and all possible center degrees.
void boundary(I col, I row, int center, int e, int target, int idx, T k) {
    if (idx == 7) {
        for (int c = 0; c + center <= 2; c++) {
            int r = e - int(c + center == 1);
            for (int z = 0; z <= r; z++) {
                T profile = k | (T(c) << 28) | (T(z) << 34);
                auto loc = u.slot(profile);
                if (u.keys[loc] != profile)
                    continue;
                I id = u.ids[loc];
                if (graph[49].nodes[id].val < target)
                    continue;
                filllast(49, id, target, col, r - z, 0);
            }
        }
        return;
    }
    int t = (row >> (4 * idx)) & 3;
    for (int z = 0; z + t <= 2; z++) {
        int cost = int(z + t == 1);
        if (cost <= e)
            boundary(col, row, center, e - cost, target, idx + 1, k | (T(z) << (4 * idx)));
    }
}
void complete(I col, I row, int center, int e, int target) {
    tests++;
    boundary(col, row, center, e, target, 0, flip(row));
}

void search(int m) {
    moves = m;
    printf("Target %d moves\n", moves);
    tests = complete_count = solved = states = 0;
    qs.clear();
    by.clear();
    run();
    sort(qs.begin(), qs.end(), [](auto &a, auto &b) { return a.s > b.s; });
    for (int i = 0; i < int(qs.size()); i++)
        by[key(qs[i].y)].push_back(i);
    T both = 0, pass = 0, possible = 0;

    vector<Pick> B, D;
    for (auto &a : qs) {
        // Transpose the board if needed. Equal words require no tie break.
        if (a.x > a.y)
            continue;
        if (a.s + getbound(a.x, 2 - a.ep, 2 - a.c) < moves - 1)
            continue;
        B.clear();
        D.clear();
        neighbors(a.y, 2 - a.ep, a.c, moves - 1 - a.s, B);
        if (B.empty())
            continue;
        neighbors(a.x, 2 - a.ep, a.c, moves - 1 - a.s, D);
        if (D.empty())
            continue;
        both++;
        for (auto p : B) {
            auto &b = qs[p.i];
            int left = 2 - a.ep - p.e;

            for (auto r : D) {
                auto &d = qs[r.i];
                int rem = left - r.e, ctr = 2 - a.c - b.c - d.c;
                if (rem < 0 || ctr < 0)
                    continue;
                pass++;
                int raw = 2 * moves - (a.s + b.s + d.s + a.ep + b.ep + d.ep);
                int ub = min(getbound(b.x, rem, ctr), getbound(d.x, rem, ctr));
                if (raw > ub + rem)
                    continue;
                possible++;
                partial = Union();
                if (!partial.put(a.rec, 0) || !partial.put(b.rec, 1) || !partial.put(d.rec, 2))
                    continue;
                prefix = encode(a.rec) + " " + encode(b.rec) + " " + encode(d.rec);
                complete(b.x, d.x, 2 - ctr, rem, raw);
            }
        }
    }
    printf("Quarters %zu, possible A %llu, triples within degree budgets %llu\n", qs.size(),
           both, pass);
    printf("Within score bounds %llu, acyclic triples %llu, reverse calls %llu\n", possible,
           tests, states);
    printf("Complete assemblies %llu, connected %llu\n", complete_count, solved);
    if (moves == 159)
        assert(solved == 0 && complete_count == 5);
    else
        assert(solved == 4 && complete_count == 127);
}
int main(int argc, char **argv) {
    if (argc != 3) {
        fprintf(stderr, "Supply output paths for the terminal records and the quarter catalogue.\n");
        return 2;
    }
    setup();
    filltable();
    search(159);
    FILE *catalogue = fopen(argv[2], "wb");
    if (!catalogue)
        return 1;
    for (const auto &q : qs) {
        if (fputc(q.ep, catalogue) == EOF || fputc(q.s, catalogue) == EOF ||
            fwrite(q.rec, 1, 49, catalogue) != 49)
            return 1;
    }
    if (fclose(catalogue))
        return 1;
    search(158);
    sort(traces.begin(), traces.end());
    FILE *out = fopen(argv[1], "w");
    if (!out)
        return 1;
    for (const auto &t : traces)
        if (fprintf(out, "%s\n", t.c_str()) < 0)
            return 1;
    return fclose(out) != 0;
}
