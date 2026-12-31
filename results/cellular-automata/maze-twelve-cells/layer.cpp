// Maze B3/S12345. Breadth-first search modulo translations and D4.
// Every stable extension is covered by at least one branch. Exact shape
// equality is checked on hash collisions. Terminal states are checked
// against all partitions of the eight-connected islands.
#include <algorithm>
#include <array>
#include <cstdio>
#include <fstream>
#include <string>
#include <unordered_set>

#include <set>

using namespace std;
// The live rectangle grows by at most two rows and two columns per
// added point. Its width and height stay at most 23. Canonicalizing
// keeps its top left corner at (8,8), well inside a padded 64x64 array.
constexpr int MAX = 12, W = 64, OFF = W * 8 + 8;
using Point = unsigned short;
using Shape = array<Point, MAX>;
struct Hash {
    size_t operator()(const Shape &x) const {
        size_t h = 1;
        for (auto p : x)
            h = (h ^ (p + 1)) * 0x100000001b3ULL;
        return h;
    }
};
unordered_set<Shape, Hash> next_layer[MAX + 1];
int n;
// Lexicographically smallest sorted list of (row,column) pairs after
// independent translation to the bounding box origin and the eight
// signed permutations of the axes. Zero padding is part of the key.
Shape form(const Shape &input, int m) {
    Shape best = {};
    for (int sym = 0; sym < 8; ++sym) {
        Shape v = {};
        int r = W, c = W;
        for (int i = 0; i < m; ++i) {
            int x = input[i] % W, y = input[i] / W;
            if (sym & 1)
                swap(x, y);
            if (sym & 2)
                x = W - 1 - x;
            if (sym & 4)
                y = W - 1 - y;
            c = min(c, x);
            r = min(r, y);
            v[i] = x + W * y;
        }
        sort(v.begin(), v.begin() + m);
        for (int i = 0; i < m; ++i)
            v[i] += OFF - r * W - c;
        if (!sym || v < best)
            best = v;
    }
    return best;
}
constexpr int dirs[8] = {1, -1, W, -W, W - 1, W + 1, 1 - W, -1 - W};
// For the current shape, grid[p] is a bit mask of its live neighbors.
// An island is a component under the eight-neighbor relation.
int pop[1 << MAX], grid[W * W], live[W * W];
set<Shape> result[MAX + 1];
long long generated[MAX + 1];
bool is_strict(const Shape &s) {
    int groups[MAX] = {}, k = 0;
    int mask = (1 << n) - 1;
    while (mask) {
        int near = mask & -mask;
        int island = 0;
        while (near) {
            int bit = near & -near;
            near ^= bit;
            island |= bit;
            near |= grid[s[__builtin_ctz(bit)]] & ~island;
        }
        groups[k++] = island;
        mask ^= island;
    }
    if (k == 1)
        return true;
    // Whole islands preserve the live neighbor counts in each part.
    // Cells in omitted islands have no neighbors in that part, so only
    // births on cells dead in the full shape need to be tested.
    int part[MAX] = {groups[0]};
    // Restricted growth strings enumerate all set partitions of islands.
    auto split = [&](auto &self, int i, int count) -> bool {
        if (i == k) {
            if (count == 1)
                return false;
            for (int j = 0; j < count; ++j) {
                for (int u = part[j]; u; u &= u - 1) {
                    int p = s[__builtin_ctz(u)];
                    for (int d : dirs) {
                        if (!live[p + d] && pop[part[j] & grid[p + d]] == 3)
                            return false;
                    }
                }
            }
            return true;
        }
        for (int j = 0; j <= count; ++j) {
            part[j] |= groups[i];
            bool b = self(self, i + 1, count + (j == count));
            part[j] ^= groups[i];
            if (b)
                return true;
        }
        return false;
    };
    return !split(split, 1, 1);
}
// At the last layer, discard unstable children before storing them.
// These scratch arrays are independent of grid and live in process().
int outer_check[W * W], outer_live[W * W];
void emit(const Shape &s, int m) {
    ++generated[m];
    if (m == MAX) {
        bool ok = true;
        for (int i = 0; i < m; ++i) {
            outer_live[s[i]] = 1;
            for (int d : dirs)
                ++outer_check[s[i] + d];
        }
        for (int i = 0; i < m && ok; ++i) {
            int p = s[i];
            if (!outer_check[p] || outer_check[p] > 5)
                ok = false;
            for (int d : dirs)
                if (!outer_live[p + d] && outer_check[p + d] == 3)
                    ok = false;
        }
        for (int i = 0; i < m; ++i) {
            outer_live[s[i]] = 0;
            for (int d : dirs)
                --outer_check[s[i] + d];
        }
        if (!ok)
            return;
    }
    next_layer[m].insert(form(s, m));
}
// The edge consists of all currently dead neighbors of live cells.
// Any stable extension must repair the one selected violation.
void process(const Shape &s) {
    int edge[8 * MAX], ne = 0;
    bool valid = true;
    for (int i = 0; i < n; ++i)
        live[s[i]] = 1;
    for (int i = 0; i < n; ++i)
        for (int d : dirs) {
            int p = s[i] + d;
            if (!grid[p] && !live[p])
                edge[ne++] = p;
            grid[p] |= 1 << i;
        }
    int flaw = 0;
    for (int i = 0; i < n; ++i) {
        if (!grid[s[i]])
            flaw = s[i];
        if (pop[grid[s[i]]] > 5)
            valid = false;
    }
    for (int i = 0; i < ne; ++i)
        if (pop[grid[edge[i]]] == 3) {
            flaw = edge[i];
            break;
        }
    if (valid) {
        Shape child = s;
        if (flaw && n < MAX) {
            if (!live[flaw]) {
                child[n] = flaw;
                emit(child, n + 1);
            }
            for (int d : dirs)
                if (!live[flaw + d]) {
                    child[n] = flaw + d;
                    emit(child, n + 1);
                }
        }
        if (!flaw) {
            if (is_strict(s))
                result[n].insert(s);
            // Even a decomposable stable shape can have a strict extension.
            // Either the extension touches the shape or the complement
            // has a forbidden three-neighbor birth on its edge. In the
            // second case add all three witnesses in a single step.
            if (n < MAX)
                for (int i = 0; i < ne; ++i) {
                    child[n] = edge[i];
                    emit(child, n + 1);
                    if (n + 3 > MAX)
                        continue;
                    int v[8], len = 0;
                    for (int d : dirs) {
                        int p = edge[i] + d;
                        if (!live[p] && !grid[p])
                            v[len++] = p;
                    }
                    for (int a = 0; a < len; ++a)
                        for (int b = 0; b < a; ++b)
                            for (int c = 0; c < b; ++c) {
                                child[n] = v[a];
                                child[n + 1] = v[b];
                                child[n + 2] = v[c];
                                emit(child, n + 3);
                            }
                }
        }
    }
    for (int i = 0; i < n; ++i) {
        live[s[i]] = 0;
        for (int d : dirs)
            grid[s[i] + d] = 0;
    }
}
// One minimal rectangle per line. A slash separates successive rows.
void dump(const Shape &s, ostream &out) {
    int w = 0, h = 0;
    for (int p : s) {
        w = max(w, (p - OFF) % W + 1);
        h = max(h, (p - OFF) / W + 1);
    }
    string picture((w + 1) * h - 1, '.');
    for (int r = 1; r < h; ++r)
        picture[r * (w + 1) - 1] = '/';
    for (int p : s)
        picture[((p - OFF) / W) * (w + 1) + (p - OFF) % W] = 'O';
    out << picture << '\n';
}
int main(int argc, char **argv) {
    if (argc != 2) {
        fprintf(stderr, "usage: layer output.txt\n");
        return 2;
    }
    for (int i = 0; i < (1 << MAX); ++i)
        pop[i] = __builtin_popcount(i);
    next_layer[1].insert(Shape{OFF});
    for (n = 1; n <= MAX; ++n) {
        for (const auto &s : next_layer[n])
            process(s);
        printf("n=%d generated=%lld visited=%zu strict=%zu\n", n, generated[n],
               next_layer[n].size(), result[n].size());
        fflush(stdout);
        next_layer[n].clear();
        next_layer[n].rehash(0);
    }
    ofstream out(argv[1]);
    for (const Shape &s : result[MAX])
        dump(s, out);
    out.close();
    return out.fail() ? 1 : 0;
}
