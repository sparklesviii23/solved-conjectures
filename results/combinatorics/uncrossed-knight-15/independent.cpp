// Sweep a 7 by 7 quadrant one strip at a time. Coordinates within the
// frontier are doubled, so the even slots are vertices and the odd slots
// are midpoints of moves that span two strips.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <tuple>
#include <unordered_map>
#ifdef NDEBUG
#error "Assertions are required."
#endif

#include <vector>
using namespace std;

using Bits = uint32_t;
using Wide = uint64_t;
// Exact trit ranks index all arrays. A signed sentinel below zero
// indicates an impossible score. -999 denotes an unvisited subproblem.
struct Score {
    short best[3] = {-999, -999, -999};
};
constexpr int base = 14348907; // 3^15
constexpr int delta[] = {-4, -1, 1, 4};
constexpr int masks[] = {0, 1, 2, 4, 8, 16, 32, 64, 128, 3, 17, 34, 12, 68, 136, 48, 192};

// These eight types join one corner of a single cell to a midpoint.
constexpr int corners[] = {0, 0, 2, 2, 32, 32, 30, 30};
constexpr int sides[] = {17, 31, 15, 31, 15, 1, 17, 1};
constexpr int combos = 1 << 16;
int lowrank[combos], highrank[combos];
int tile[256];
vector<Score> table[7], capacity;

unsigned char board[49];

static inline int rank_of(Bits b) { return lowrank[b & 65535] + highrank[b >> 16]; }

struct Forest {
    int p[225] = {};
    int deg[225] = {};
    int end[225] = {};

    int find(int x) {
        while (p[x])
            x = p[x] - 1;
        return x;
    }
    bool edge(int a, int b) {
        assert(deg[a] < 2 && deg[b] < 2);
        ++deg[a];
        ++deg[b];
        int i = find(a), j = find(b);
        if (i == j)
            return false;
        p[i] = j + 1;
        return true;
    }
    // Return 0 for cycles, 1 for an entirely sealed path, 2 otherwise.
    int status(int e) {
        int count = 0;
        for (int i = 0; i < 49; i++) {
            int m = masks[board[i]], o = (i / 7) * 30 + (i % 7) * 2;
            for (; m; m &= m - 1) {
                int k = __builtin_ctz(m);
                if (!edge(o + corners[k], o + sides[k]))
                    return 0;
            }
        }
        for (int y = 0; y < 14; y++)
            for (int x = 0; x < 14; x++) {
                int i = 15 * y + x;
                if (deg[i] != 1)
                    continue;
                assert(!(x & 1) && !(y & 1));
                if (++end[find(i)] == 2)
                    return 1;
                count++;
            }
        assert(count == e);
        return 2;
    }
};

inline Wide piece(int x, int code) { return Wide(1) << (8 * x + code); }

// i is the source slot and q the destination slot. -1 and +1 in
// doubled coordinates terminate at a midpoint or start at a midpoint.
// A four-unit displacement is a full move in one strip, unless clipped
// at the right boundary. Slots i=16 and q=16 denote such clipped moves.
inline Wide pieces(int i, int q) {
    if (i & 1)
        return piece(i / 2, q < i ? 7 : 5);
    if (q & 1)
        return piece(q / 2, q < i ? 3 : 1);
    if (i < q)
        return piece(i / 2, 0) | (q > 14 ? 0 : piece(i / 2 + 1, 4));
    return piece(q / 2, 6) | (i > 14 ? 0 : piece(q / 2 + 1, 2));
}

constexpr Bits one = 0x01111111;
inline Bits complement(Bits p) {
    // At a midpoint the two source corners have opposite offsets.
    return p ^ (3 * ((p | (p >> 1)) & (one << 2)));
}
inline Bits flip(Bits p) { return complement(p) & (one * 12); }
struct Record {
    unsigned char tiles[49];
    int e, score, c;
    Bits x, y;
};
vector<Record> catalogue;
void store(int used, int raw) {

    Forest f;
    int k = f.status(used);

    if (k != 2)
        return;

    auto side = [&](int origin, int step) {
        Bits profile = 0;
        for (int i = 0; i < 7; i++) {
            int v = origin + i * step;
            int m = v + step / 2;
            if (f.deg[m]) {
                // Find the originating corner within this quadrant.
                int mask = masks[board[step == 30 ? 7 * i + 6 : 42 + i]];
                int flag = step == 30 ? ((mask & 1) ? 1 : 2) : ((mask & 2) ? 1 : 2);
                profile |= Bits(flag) << (4 * i + 2);
            }
            profile |= Bits(f.deg[v]) << (4 * i);
        }
        return profile;
    };
    Record r;
    memcpy(r.tiles, board, 49);
    r.e = used;
    r.score = raw - used;
    r.c = f.deg[224];
    r.x = side(14, 30);
    r.y = side(210, 2);
    catalogue.push_back(r);
}

struct Prefix {
    signed char best[3] = {-99, -99, -99};
};
vector<Prefix> before, after;
vector<Bits> active, next_active;
// For each potential neighbor of an attained profile, update the best
// possible score including the exact number of resulting endpoints.
void neighbors(Bits q, Bits p, int i, int e, const Prefix &z) {
    if (i == 7) {
        int id = rank_of(p);
        for (int d = 0; d + int(q) <= 2; d++) {
            auto &t = capacity[id + d * (base / 3)];
            for (int j = 0; j + e <= 2; j++)
                if (z.best[j] >= 0)
                    t.best[e + j] = max<int>(t.best[e + j], z.best[j] - j - e);
        }
        return;
    }
    int d = q & 3;
    for (int a = 0; a + d <= 2; a++) {
        int y = e + (a + d == 1);
        if (y <= 2)
            neighbors(q >> 4, p | (Bits(a) << (4 * i)), i + 1, y, z);
    }
}
enum Stage { forward_sweep, backward_sweep, emit_tiles };
template <Stage stage> struct Row {
    int y, prefix = 0, spent = 0;
    Score result{};
    Prefix top{};
    inline void finish(Bits to, int e, int z, Wide cells) {
        int id = rank_of(to);
        if constexpr (stage == forward_sweep) {
            auto &t = after[id];
            if (t.best[0] == -99) {
                t.best[0] = -98;
                next_active.push_back(to);
            }
            for (int j = 0; j + e <= 2; j++)
                if (top.best[j] >= 0)
                    t.best[e + j] = max<int>(t.best[e + j], z + top.best[j]);
        }
        if constexpr (stage == backward_sweep) {
            const auto &d = y == 6 ? capacity[id] : solve(y + 1, to);
            for (int j = 0; j + e <= 2; j++)
                if (d.best[j] >= 0)
                    result.best[e + j] = max<int>(result.best[e + j], z - e + d.best[j]);
        }
        if constexpr (stage == emit_tiles) {
            int used = spent + e, w = prefix + z;
            const auto &d = y == 6 ? capacity[id] : table[y + 1][id];
            if (w - used + d.best[2 - used] < 158)
                return;
            for (int j = 0; j < 7; j++) {
                int n = tile[(cells >> (8 * j)) & 255];
                assert(n >= 0);
                board[7 * y + j] = n;
            }
            if (y == 6)
                store(used, w);
            else {
                Row<emit_tiles> r{y + 1, w, used};
                r.step(0, to, 0, 0, 0, 0, 0);
            }
        }
    }
    // The last strip consults the best admissible neighbor. Backward
    // recursion therefore gives the best pair score with this frontier,
    // before adding the score already earned on preceding strips.
    static const Score &solve(int y, Bits from) {
        auto &current = table[y][rank_of(from)];
        if (current.best[0] == -999) {

            Row<backward_sweep> r{y, 0, 0, {{-998, -998, -998}}};
            r.step(0, from, 0, 0, 0, 0, 0);
            current = r.result;
        }
        return current;
    }
    // n = 7 cells per strip. The moving frontier has sites numbered
    // 0 through 14. Even entries have degree 0, 1 or 2. Odd entries
    // mean absent, continuing left or continuing right. Adjacent strip
    // endpoints must be nondecreasing. Distinct sources can agree in
    // their destination only at a full vertex. A duplicate odd target
    // would already be marked 2 because the left source came first.
    void step(int i, Bits from, Bits to, int p, int e, int z, Wide cells) {
        if (i > 14) {
            finish(to, e, z, cells);
            // Optional east-seam half from the external slot 16.
            if (p <= 12 && (to >> (2 * 12) & 3) < 2)
                finish(to + (1u << (2 * 12)), e, z + 1,
                       stage == emit_tiles ? cells | pieces(16, 12) : 0);
            return;
        }
        int d = from & 3;
        if (i & 1) {
            if (!d)
                return step(i + 1, from >> 2, to, p, e, z, cells);
            int q = i + 2 * d - 3;
            if (q < p || (to >> (2 * q) & 3) == 2)
                return;
            return step(i + 1, from >> 2, to + (1u << (2 * q)), q, e, z + 1,
                        stage == emit_tiles ? cells | pieces(i, q) : 0);
        }
        // Endpoint charges on the east seam remain deferred. At
        // all other vertices, total degree one uses an endpoint.
        if (!d || d == 2 || i == 14)
            step(i + 1, from >> 2, to, p, e, z, cells);
        else if (e + spent < 2)
            step(i + 1, from >> 2, to, p, e + 1, z, cells);
        if (d == 2)
            return;
        for (int a = 0; a < 4; a++) {
            int q = i + delta[a];
            if (q < p || q > 16 || (i == 14 && q > 14) || (q <= 14 && (to >> (2 * q) & 3) == 2))
                continue;
            Bits t = q > 14 ? to : to + ((1u + int(a == 2)) << (2 * q));
            int s = z + 1 + (!(q & 1) && q <= 14);
            Wide h = stage == emit_tiles ? cells | pieces(i, q) : 0;
            if (d || e + spent < 2 || i == 14)
                step(i + 1, from >> 2, t, q, e + (!d && i < 14), s, h);
            if (!d)
                for (int b = a + 1; b < 4; b++) {
                    int r = i + delta[b];
                    if (r > 16 || (i == 14 && r > 14))
                        continue;
                    step(i + 1, from >> 2, r > 14 ? t : t + ((1u + int(b == 2)) << (2 * r)), r, e,
                         s + 1 + (!(r & 1) && r <= 14), stage == emit_tiles ? h | pieces(i, r) : 0);
                }
        }
    }
};

// First maximize an isolated quarter for each boundary and endpoint
// count. Then tabulate the score permitted by a partner on that side.
// Finally enumerate all individual patterns with pair score at least
// 158. This enumeration traverses all eligible branches, including
// suboptimal partial configurations that reach the same frontier.
void build() {
    for (int k = 0; k < 256; k++)
        tile[k] = -1;
    for (int k = 0; k < 17; k++)
        tile[masks[k]] = k;
    for (int n = 0; n < combos; n++) {
        int r = 0;
        for (int j = 7; j >= 0; j--)
            r = 3 * r + ((n >> (2 * j)) & 3);
        lowrank[n] = r;
        highrank[n] = r * 6561;
    }
    before.resize(base);
    after.resize(base);
    active.push_back(0);
    before[0].best[0] = 0;
    for (int y = 0; y < 7; y++) {
        for (auto from : active) {
            auto &b = before[rank_of(from)];
            Row<forward_sweep> r{y};
            r.top = b;
            r.step(0, from, 0, 0, 0, 0, 0);
            b = Prefix{};
        }
        printf("After strip %d, %zu frontiers\n", y + 1, next_active.size());
        fflush(stdout);
        after.swap(before);
        next_active.swap(active);
        next_active.clear();
    }
    capacity.resize(base);
    // p and q here both use destination flags in the ascending sweep.
    for (auto q : active)
        neighbors(q, flip(q), 0, 0, before[rank_of(q)]);
    for (auto &t : capacity)
        for (int e = 1; e <= 2; e++)
            t.best[e] = max(t.best[e], t.best[e - 1]);
    before.clear();
    before.shrink_to_fit();
    after.clear();
    after.shrink_to_fit();
    for (auto &t : table)
        t.resize(base);
    auto top = Row<backward_sweep>::solve(0, 0);
    assert(top.best[0] == 164 && top.best[1] == 168 && top.best[2] == 170);
    printf("Pair maxima %d %d %d\n", top.best[0], top.best[1], top.best[2]);
    fflush(stdout);
    Row<emit_tiles> row{0};
    row.step(0, 0, 0, 0, 0, 0, 0);
    for (auto &t : table) {
        t.clear();
        t.shrink_to_fit();
    }
    assert(catalogue.size() == 362267);
    printf("Surviving quarters %zu\n", catalogue.size());
    fflush(stdout);
}

struct Layout {
    static constexpr int N = 29 * 29;
    int adj[N][2] = {};
    int deg[N] = {};
    int edges = 0;
    void put(const unsigned char *cells, int q) {
        auto slot = [q](int k) {
            int x = k % 15, y = k / 15;
            switch (q) {
            case 0:
                return 29 * y + x;
            case 1:
                return 29 * (28 - y) + x;
            case 2:
                return 29 * x + 28 - y;
            default:
                return 29 * (28 - y) + 28 - x;
            }
        };
        for (int i = 0; i < 49; i++) {
            int m = masks[cells[i]], o = (i / 7) * 30 + (i % 7) * 2;
            for (; m; m &= m - 1) {
                int k = __builtin_ctz(m);
                int a = slot(o + corners[k]), b = slot(o + sides[k]);
                assert(deg[a] < 2 && deg[b] < 2);
                adj[a][deg[a]++] = b;
                adj[b][deg[b]++] = a;
                ++edges;
            }
        }
    }
    // Count edges in paths starting at degree-one vertices. Cycles
    // are exactly the components untouched by these traversals.
    bool acyclic(bool final) const {
        int endpoints = 0, steps = 0;
        for (int i = 0; i < N; i++)
            if (deg[i] == 1) {
                endpoints++;
                int prev = i, cur = adj[i][0];
                ++steps;
                while (deg[cur] == 2) {
                    int next = adj[cur][adj[cur][0] == prev];
                    prev = cur;
                    cur = next;
                    ++steps;
                }
            }
        if (final)
            assert(endpoints == 2 && edges == 318);
        return steps == 2 * edges;
    }
    // Return the open path length followed by all cycle lengths.
    // The doubled lattice puts one edge of this graph per half-move.
    vector<int> components() const {
        bool seen[N] = {};
        auto traverse = [&](int x) {
            int last = -1, length = 0;
            while (!seen[x]) {
                seen[x] = true;
                if (deg[x] == 1 && last >= 0)
                    break;
                int next = adj[x][adj[x][0] == last];
                last = x;
                x = next;
                length++;
            }
            assert(length % 2 == 0);
            return length / 2;
        };
        vector<int> result;
        for (int i = 0; i < N; i++)
            if (deg[i] == 1 && !seen[i])
                result.push_back(traverse(i));
        assert(result.size() == 1);
        for (int i = 0; i < N; i++)
            if (deg[i] && !seen[i])
                result.push_back(traverse(i));
        sort(result.begin() + 1, result.end());
        int total = 0;
        for (int length : result)
            total += length;
        assert(total == 159);
        return result;
    }
};
Layout partial;
vector<vector<int>> descriptions;
long long filled = 0, winners = 0;
void emit(const unsigned char *cells) {
    ++filled;
    Layout b = partial;
    b.put(cells, 3);
    descriptions.push_back(b.components());
    if (b.acyclic(true))
        ++winners;
}
// Given three quadrants, fill the last from the inner seam
// toward the outside. This sweep runs in the reverse direction.
namespace fourth {
using Bits = uint32_t;
using Wide = uint64_t;
struct Score {
    signed char best[3] = {-99, -99, -99};
};

constexpr int delta[] = {4, 1, -1, -4};

// A move inside a unit cell runs from a corner to the midpoint of
// the opposite side. These masks encode the same 17 cell types used
// in the quarter catalogue.

inline Wide piece(int x, int code) { return Wide(1) << (8 * x + code); }
// The strip runs from y=h down to h-1. Thus the source is on the
// upper edge of each affected cell. Potential x coordinates are
// doubled, with 16 standing for the portion outside the quadrant.
inline Wide pieces(int i, int q) {
    if (i & 1)
        return piece(i / 2, q < i ? 1 : 3);
    if (q & 1)
        return piece(q / 2, q < i ? 5 : 7);
    if (i < q)
        return piece(i / 2, 6) | (q > 14 ? 0 : piece(i / 2 + 1, 2));
    return piece(q / 2, 0) | (i > 14 ? 0 : piece(q / 2 + 1, 4));
}

struct Solver {
    std::vector<Score> table[7];
    int lowrank[65536], highrank[65536], tile[256];
    unsigned char board[49];
    Solver() {
        for (int i = 0; i < 256; i++)
            tile[i] = -1;
        for (int i = 0; i < 17; i++)
            tile[masks[i]] = i;
        for (int n = 0; n < 65536; n++) {
            int r = 0;
            for (int j = 7; j >= 0; j--)
                r = 3 * r + ((n >> (2 * j)) & 3);
            lowrank[n] = r;
            highrank[n] = r * 6561;
        }
        for (int h = 1; h <= 6; h++)
            table[h].resize(base);
    }
    inline int rank_of(Bits b) const { return lowrank[b & 65535] + highrank[b >> 16]; }
    // A row consists of eight vertex degrees and the seven flags of
    // moves crossing its intervening midpoints. Internally, 1 means
    // that the remaining half goes to the left, 2 to the right.
    static int singles(Bits row) { return __builtin_popcount(row & 0x11111111); }
    template <bool output> struct Strip {
        Solver &S;
        int h;            // Remaining number of strips
        Bits side;        // x=7 data still to be processed
        int left, target; // Desired endpoints, desired half-moves
        Score result{};
        int m = 0; // Neighbor flag at y=h-1/2
        void finish(Bits to, int e, int z, Wide cells) {
            if constexpr (!output) {
                if (h == 1) {
                    if (to & 0x0ccccccc)
                        return;
                    e += singles(to & 0x0fffffff);
                    if (e <= 2)
                        result.best[e] = std::max<int>(result.best[e], z);
                } else {
                    const Score &d = S.bound(h - 1, to);
                    for (int j = 0; j + e <= 2; j++)
                        if (d.best[j] >= 0)
                            result.best[e + j] = std::max<int>(result.best[e + j], z + d.best[j]);
                }
            } else {
                if (z > target)
                    return;
                if (h == 1) {
                    if ((to & 0x0ccccccc) || z != target || singles(to) + e != left)
                        return;
                } else {
                    if (S.bound(h - 1, to).best[left - e] < target - z)
                        return;
                }
                for (int j = 0; j < 7; j++) {
                    int n = S.tile[(cells >> (8 * j)) & 255];
                    assert(n >= 0);
                    S.board[(h - 1) * 7 + j] = n;
                }
                if (h == 1) {
                    emit(S.board);
                } else {
                    Strip<true> r{S, h - 1, side & ((1u << (4 * h - 4)) - 1), left - e, target - z};
                    r.run(to);
                }
            }
        }
        void run(Bits from) {
            // At the right seam a half-move goes from slot 16 to 12
            // when the outside midpoint flag is 2. When it is 1, the
            // half-move from 12 to 16 is compulsory.
            if constexpr (output) {
                int seam = side >> (4 * h - 4);
                m = seam >> 2;
                Bits start = Bits(seam & 3) << 28;
                if (m == 2)
                    step(14, from, start | (1u << 24), 12, 0, 1, pieces(16, 12));
                else
                    step(14, from, start, 16, 0, 0, 0);
            } else {
                step(14, from, 0, 16, 0, 0, 0);
                step(14, from, 1u << 24, 12, 0, 1, 0);
            }
        }
        // Visit source coordinates from right to left. The next
        // destination cannot exceed p, the last destination chosen.
        void step(int i, Bits from, Bits to, int p, int e, int z, Wide cells) {
            if (i < 0) {
                finish(to, e, z, cells);
                return;
            }
            int d = (from >> (2 * i)) & 3;
            if (i & 1) {
                if (!d)
                    return step(i - 1, from, to, p, e, z, cells);
                int q = i + 2 * d - 3;
                if (q > p || ((to >> (2 * q)) & 3) == 2)
                    return;
                return step(i - 1, from, to + (1u << (2 * q)), q, e, z + 1,
                            output ? cells | pieces(i, q) : 0);
            }
            const bool free = !output && i == 14;
            const bool force = output && i == 12 && m == 1;
            if (!force) {
                if (!d || d == 2 || free)
                    step(i - 1, from, to, p, e, z, cells);
                else if (e < left)
                    step(i - 1, from, to, p, e + 1, z, cells);
            }
            if (d == 2)
                return;
            for (int a = 0; a < 4; a++) {
                int q = i + delta[a];
                if (q > p || q < 0 || (q > 14 && (q != 16 || (output && !force))) ||
                    (q <= 14 && ((to >> (2 * q)) & 3) >= ((q & 1) ? 1u : 2u)))
                    continue;
                if (force && q != 16)
                    continue;
                Bits t = q > 14 ? to : to + ((1u + int(a == 1)) << (2 * q));
                int s = z + 1 + (!(q & 1) && q <= 14);
                Wide h0 = output ? cells | pieces(i, q) : 0;
                if (d || e < left || free)
                    step(i - 1, from, t, q, e + (!d && !free), s, h0);
                if (!d)
                    for (int b = a + 1; b < 4; b++) {
                        int r = i + delta[b];
                        if (r < 0)
                            continue;
                        step(i - 1, from, t + ((1u + int(b == 1)) << (2 * r)), r, e,
                             s + 1 + !(r & 1), output ? h0 | pieces(i, r) : 0);
                    }
            }
        }
    };
    // Relax the constraints on the unprocessed part of the east seam.
    // Endpoints there are free. The argument e counts the other
    // endpoints exactly, so the bound for a budget uses a prefix max.
    const Score &bound(int h, Bits from) {
        Score &v = table[h][rank_of(from)];
        if (v.best[0] == -99) {
            Strip<false> r{*this, h, 0, 2, 0, {{-98, -98, -98}}, 0};
            r.run(from);
            v = r.result;
            for (int e = 1; e <= 2; e++)
                v.best[e] = std::max(v.best[e], v.best[e - 1]);
        }
        return v;
    }
    void query(Bits east, Bits north, int center, int e, int score) {
        Bits m = ((north | (north >> 1)) & 0x04444444);
        Bits row = (north ^ (3 * m)) | (Bits(center) << 28);
        Strip<true> r{*this, 7, east, e, score};
        r.run(row);
    }
};
} // namespace fourth

// Midpoint parity controls the parity of the number of half-moves.
// The sum of seam degrees and all remaining endpoints gives it too.
void complete(uint32_t x7, uint32_t y7, int centerUsed, int endpointsLeft, int targetHalfMoves) {
    assert(centerUsed >= 0 && centerUsed <= 2 && endpointsLeft >= 0 && endpointsLeft <= 2);
    if (targetHalfMoves < 0 || targetHalfMoves > 98)
        return;
    if ((__builtin_popcount(x7 & 0x0ccccccc) + __builtin_popcount(y7 & 0x0ccccccc) +
         targetHalfMoves) &
        1)
        return;
    if ((__builtin_popcount(x7 & 0x01111111) + __builtin_popcount(y7 & 0x01111111) +
         targetHalfMoves + centerUsed + endpointsLeft) &
        1)
        return;
    static fourth::Solver s;
    s.query(x7, y7, centerUsed, endpointsLeft, targetHalfMoves);
}

struct Option {
    const Record *p;
    int cost;
};
using Query = tuple<Bits, Bits, int, int, int>;
using Triple = array<const Record *, 3>;
map<Query, vector<Triple>> pending;
unordered_map<Bits, vector<const Record *>> by_midpoints;

int cap(Bits side, int e, int center) {
    return capacity[rank_of(complement(side) | (Bits(center) << 28))].best[e];
}
// Group by midpoint data alone. Check all seven degrees against each
// matching partner. Charge endpoints on each shared seam exactly once.
void candidates(Bits side, const Record &a, vector<Option> &result) {
    result.clear();
    auto it = by_midpoints.find(flip(side));
    if (it == by_midpoints.end())
        return;
    for (const Record *r : it->second) {
        if (a.score + r->score < 158)
            break;
        if (a.c + r->c > 2)
            continue;
        int cost = r->e;
        for (int i = 0; i < 7; i++) {
            int d = ((side >> (4 * i)) & 3) + ((r->y >> (4 * i)) & 3);
            if (d > 2) {
                cost = 3;
                break;
            }
            cost += (d == 1);
        }
        if (a.e + cost > 2 || a.score + r->score - (cost - r->e) < 158)
            continue;
        result.push_back({r, cost});
    }
}
void join() {
    sort(catalogue.begin(), catalogue.end(),
         [](const Record &a, const Record &b) { return a.score > b.score; });
    for (const Record &r : catalogue)
        by_midpoints[r.y & (one * 12)].push_back(&r);
    vector<Option> vertical, horizontal;
    long long joined = 0, survive = 0, checked = 0;
    // The pivots of two perpendicular half-boards can be reflected
    // into the first quadrant. Transposition permits x <= y here.
    for (const Record &a : catalogue) {
        if (a.x > a.y)
            continue;
        if (a.score + cap(a.x, 2 - a.e, a.c) < 158)
            continue;
        candidates(a.y, a, vertical);
        if (vertical.empty())
            continue;
        candidates(a.x, a, horizontal);
        if (horizontal.empty())
            continue;
        for (auto [b, u] : vertical)
            for (auto [d, v] : horizontal) {
                int e = 2 - a.e - u - v, center = a.c + b->c + d->c;
                if (e < 0 || center > 2)
                    continue;
                ++joined;
                int need = 318 - a.e - a.score - b->e - b->score - d->e - d->score;
                if (cap(b->x, e, center) + e < need || cap(d->x, e, center) + e < need)
                    continue;
                ++survive;
                pending[{b->x, d->x, center, e, need}].push_back({&a, b, d});
            }
    }
    assert(survive == 6410 && pending.size() == 1495);
    printf("Triples respecting degree and endpoint budgets %lld\n", joined);
    printf("After both adjacent bounds %lld, unique requests %zu\n", survive, pending.size());
    fflush(stdout);
    for (const auto &[q, triples] : pending) {
        for (auto t : triples) {
            partial = Layout{};
            for (int i = 0; i < 3; i++)
                partial.put(t[i]->tiles, i);
            if (!partial.acyclic(false))
                continue;
            ++checked;
            std::apply(complete, q);
        }
    }
    sort(descriptions.begin(), descriptions.end());
    for (const auto &part : descriptions) {
        assert(part.size() >= 2);
        printf("Open path %d, cycles", part[0]);
        for (size_t i = 1; i < part.size(); i++)
            printf(" %d", part[i]);
        puts("");
    }
    assert(checked == 3526 && filled == 5 && winners == 0);
    printf("Acyclic triples %lld, completions %lld, paths %lld\n", checked, filled, winners);
}

int main(int argc, char **argv) {
    if (argc > 2)
        return 2;
    build();
    if (argc == 2) {
        using Packed = array<unsigned char, 51>;
        vector<Packed> records;
        records.reserve(catalogue.size());
        for (const auto &r : catalogue) {
            Packed p{};
            p[0] = r.e;
            p[1] = r.score;
            memcpy(p.data() + 2, r.tiles, 49);
            records.push_back(p);
        }
        sort(records.begin(), records.end());
        assert(adjacent_find(records.begin(), records.end()) == records.end());
        FILE *file = fopen(argv[1], "wb");
        if (!file)
            return 1;
        for (const auto &r : records)
            if (fwrite(r.data(), 1, 51, file) != 51)
                return 1;
        if (fclose(file))
            return 1;
    }
    join();
}
