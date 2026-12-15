#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using Mask = uint64_t;
Mask bit(int i) { return Mask(1) << i; }
int size_of(Mask s) { return __builtin_popcountll(s); }
int take(Mask &s) {
    int i = __builtin_ctzll(s);
    s &= s - 1;
    return i;
}
struct Graph {
    int n;
    Mask adj[48] = {};
    Graph(int k) : n(k) {
        assert(k < 48);
        for (int i = 0; i < k; i++)
            adj[i] = bit(i);
    }
    int append(int count) {
        int v = n;
        n += count;
        assert(n < 48);
        for (int i = v; i < n; i++)
            adj[i] = bit(i);
        return v;
    }
    void link(int a, int b) {
        assert(a >= 0 && b >= 0 && a < n && b < n && a != b && !(adj[a] & bit(b)));
        adj[a] |= bit(b);
        adj[b] |= bit(a);
    }
    bool legal() const {
        for (int i = 0; i < n; ++i)
            if (size_of(adj[i]) > 4)
                return false;
        return true;
    }
    void path(int k, bool cycle = false) {
        int v = append(k);
        for (int i = 1; i < k; i++)
            link(v + i - 1, v + i);
        if (cycle)
            link(v, v + k - 1);
    }
    bool connected() const {
        Mask seen = 0, todo = 1;
        while (todo) {
            int x = take(todo);
            seen |= bit(x);
            todo |= adj[x] & ~seen;
        }
        return seen == bit(n) - 1;
    }
};
// Gas immediately before a move, with a bound on the number of moves left.
bool win(const Graph &g, int p, int q, Mask gas, int left) {
    Mask first = g.adj[p];
    while (first) {
        int u = take(first);
        Mask second = g.adj[q];
        while (second) {
            int v = take(second);
            Mask visible = g.adj[u] | g.adj[v];
            Mask remain = gas & ~visible;
            if (g.n - size_of(remain) >= 10)
                return true;
            if (left == 1)
                continue;
            Mask spread = 0;
            while (remain)
                spread |= g.adj[take(remain)];
            if (win(g, u, v, spread & ~visible, left - 1))
                return true;
        }
    }
    return false;
}
int search(const Graph &g) {
    for (int moves = 2; moves <= 3; moves++)
        for (int p = 0; p < g.n; p++)
            for (int q = p; q < g.n; q++)
                if (win(g, p, q, (bit(g.n) - 1) & ~(g.adj[p] | g.adj[q]), moves))
                    return moves;
    return -1;
}
struct Record {
    long long built = 0, one = 0;
    array<long long, 4> longer = {};
};
Record records[4];
void examine(const Graph &g, int family) {
    if (g.n < 10 || !g.legal() || !g.connected())
        return;
    Mask covers[80];
    int count = 0;
    for (int i = 0; i < g.n; i++) {
        Mask next = g.adj[i] & ~(bit(i + 1) - 1);
        while (next) {
            int j = take(next);
            Mask cover = g.adj[i] | g.adj[j];
            if (family != 0 && size_of(cover) > 5)
                return;
            covers[count++] = cover;
        }
    }
    auto &rec = records[family];
    rec.built++;
    for (int i = 0; i < count; i++)
        for (int j = 0; j < i; j++)
            if (size_of(covers[i] | covers[j]) >= 10) {
                rec.one++;
                return;
            }
    int m = search(g);
    if (m < 2 || m >= 4) {
        cerr << "failure in family " << family << ", n=" << g.n << ", moves=" << m << "\n";
        for (int i = 0; i < g.n; i++)
            cerr << g.adj[i] << " ";
        cerr << "\n";
        exit(1);
    }
    rec.longer[m]++;
}
// Six vertices in the closed neighborhood of one edge.
// The other components are singletons, edges, 3-paths or triangles.
struct Block {
    int k;
    bool cycle;
    array<int, 3> incidence;
    int side;
};
vector<Block> blocks;
void make_blocks() {
    for (int k = 1; k <= 3; k++)
        for (int triangle = 0; triangle <= (k == 3); triangle++) {
            for (int code = 1; code < (1 << (4 * k)); code++) {
                Block b{k, triangle != 0, {0, 0, 0}, 0};
                bool ok = true;
                for (int i = 0; i < k; i++) {
                    int m = b.incidence[i] = (code >> (4 * i)) & 15;
                    int deg = (i > 0) + (i + 1 < k) + (triangle && i != 1);
                    if (size_of(m) + deg > 3)
                        ok = false;
                    if (m & 3)
                        b.side |= 1;
                    if (m & 12)
                        b.side |= 2;
                }
                if (!ok)
                    continue;
                if (k > 1 && b.incidence[0] > b.incidence[k - 1])
                    continue;
                if (triangle && !is_sorted(b.incidence.begin(), b.incidence.end()))
                    continue;
                if (b.side != 3 && k > 1)
                    continue;
                blocks.push_back(b);
            }
        }
}
void grow(const Graph &g, size_t start, int private_sides) {
    examine(g, 0);
    int left = 0, right = 0;
    for (int a = 2; a <= 5; a++)
        (a < 4 ? left : right) += 4 - size_of(g.adj[a]);
    if (!left && !right)
        return;
    for (size_t h = start; h < blocks.size(); h++) {
        const Block &b = blocks[h];
        if (b.side != 3 && (b.side & private_sides))
            continue;
        if (((b.side & 1) && !left) || ((b.side & 2) && !right))
            continue;
        Graph t = g;
        int first = g.n;
        t.path(b.k, b.cycle);
        for (int i = 0; i < b.k; i++)
            for (int a = 0; a < 4; a++)
                if ((b.incidence[i] >> a) & 1)
                    t.link(first + i, 2 + a);
        if (t.legal())
            grow(t, h, private_sides | (b.side == 3 ? 0 : b.side));
    }
}
void six() {
    make_blocks();
    for (int mask = 0; mask < 64; mask++) {
        Graph g(6);
        g.link(0, 1);
        g.link(0, 2);
        g.link(0, 3);
        g.link(1, 4);
        g.link(1, 5);
        int h = 0;
        for (int i = 2; i < 6; i++)
            for (int j = i + 1; j < 6; j++)
                if ((mask >> h++) & 1)
                    g.link(i, j);
        if (g.legal())
            grow(g, 0, 0);
    }
}
// No closed edge neighborhood has six vertices. 0 is the guard,
// 1,2,3 its neighbors. Vertex 1 is joined to z=4.
void complete(const Graph &base, int family) {
    for (int mask = 0; mask < 8; mask++) {
        Graph h = base;
        if (mask & 1)
            h.link(1, 2);
        if (mask & 2)
            h.link(1, 3);
        if (mask & 4)
            h.link(2, 3);
        if (!h.legal())
            continue;
        for (int x = 3; x < h.n; x++)
            for (int y = 3; y < h.n; y++) {
                Graph g = h;
                if (x != 3)
                    g.link(2, x);
                if (y != 3)
                    g.link(3, y);
                examine(g, family);
            }
    }
}
Graph frame() {
    Graph g(5);
    g.link(0, 1);
    g.link(0, 2);
    g.link(0, 3);
    g.link(1, 4);
    return g;
}
void five() {
    // H consists of one cycle, possibly with an isolated vertex.
    for (int t = 5; t <= 30; t++)
        for (int extra = 0; extra <= 1; extra++) {
            Graph g = frame();
            for (int i = 1; i < t; i++) {
                int j = g.append(1);
                g.link(j - 1, j);
            }
            g.link(4, 4 + t - 1);
            g.append(extra);
            complete(g, 1);
        }
    // H-z has one component, a path or a cycle.
    for (int t = 5; t <= 6; t++) {
        Graph h = frame();
        h.path(t);
        for (int i = 0; i < t; i++)
            for (int j = i; j < t; j++) {
                Graph g = h;
                g.link(4, 5 + i);
                if (i != j)
                    g.link(4, 5 + j);
                complete(g, 2);
            }
    }
    for (int t = 5; t <= 40; t++) {
        Graph g = frame();
        g.path(t, true);
        g.link(4, 5);
        complete(g, 2);
        g.link(4, 6);
        complete(g, 2);
    }
    // Two components of H-z. The first vertex of each is joined to z.
    // Generate every connected labelled graph through order four and
    // all order-five paths rooted at an end.
    vector<Graph> list;
    for (int k = 1; k <= 4; k++)
        for (int mask = 0; mask < (1 << (k * (k - 1) / 2)); mask++) {
            Graph g(k);
            int h = 0;
            for (int i = 0; i < k; i++)
                for (int j = i + 1; j < k; j++)
                    if ((mask >> h++) & 1)
                        g.link(i, j);
            if (size_of(g.adj[0]) <= 2 && g.connected())
                list.push_back(g);
        }
    Graph p(0);
    p.path(5);
    list.push_back(p);
    for (const auto &a : list)
        for (const auto &b : list) {
            Graph g = frame();
            for (auto block : {a, b}) {
                int v = g.append(block.n);
                g.link(4, v);
                for (int i = 0; i < block.n; i++)
                    for (int j = i + 1; j < block.n; j++)
                        if (block.adj[i] & bit(j))
                            g.link(v + i, v + j);
            }
            complete(g, 3);
        }
}
int main() {
    six();
    five();
    for (int f = 0; f < 4; f++) {
        auto r = records[f];
        cout << "family " << f << ": " << r.built << " graphs (with repetitions), " << r.one
             << " one-move";
        for (int m = 2; m < 4; m++)
            if (r.longer[m])
                cout << ", " << r.longer[m] << " in " << m << " moves";
        cout << "\n";
    }
    cout << "All generated cases passed.\n";
}
