// Exhaustive binary length-eleven, radius-three covering search, C++20.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

#ifdef NDEBUG
#error Enable assertions
#endif

using namespace std;
using Mask = uint32_t;
using Cube = uint64_t;
constexpr int N = 11, rows = 15;
constexpr Mask all = (1u << rows) - 1;
constexpr int limit = 1 << rows;

// Exact mixed covering tests on small cubes.
// First place the large balls, then enumerate at most limit1 radius-one balls.
// The objective is the number of vertices left for singleton balls.
struct SmallCube {
    int w, limit1;
    Cube balls[4][64]{};
    Cube domain;
    array<int, 16> best;
    explicit SmallCube(int m) : w(1 << m), limit1(m == 6 ? 6 : 7) {
        domain = ~Cube(0) >> (64 - w);
        for (int r = 1; r <= 3; r++)
            for (int i = 0; i < w; i++)
                for (int j = 0; j < w; j++)
                    if (popcount(unsigned(i ^ j)) <= r)
                        balls[r][i] |= Cube(1) << j;
    }
    void visit(int used, Cube left, Cube choices) {
        int n = popcount(left);
        for (int t = used; t <= limit1; t++)
            best[t] = min(best[t], n);
        if (!left || !choices || used == limit1)
            return;
        int gain = 0;
        for (Cube c = choices; c; c &= c - 1)
            gain = max(gain, popcount(left & balls[1][countr_zero(c)]));
        bool can_improve = false;
        for (int t = used + 1; t <= limit1; t++)
            if (n - (t - used) * gain < best[t])
                can_improve = true;
        if (!can_improve)
            return;
        for (Cube c = choices; c; c &= c - 1) {
            Cube hit = balls[1][countr_zero(c)] & left;
            if (hit)
                visit(used + 1, left ^ hit, c & (c - 1));
        }
    }
    array<int, 16> solve(int a, int b) {
        best.fill(0);
        fill_n(best.begin(), limit1 + 1, w);
        if (a + b == 0)
            visit(0, domain, domain);
        else if (a == 1 && b == 0)
            visit(0, domain ^ balls[3][0], domain);
        else if (a == 0 && b == 1)
            visit(0, domain ^ balls[2][0], domain);
        else {
            assert(a == 0 && (b == 2 || b == 3));
            // An optimum can use distinct radius-two centers. Move the
            // first to zero, then permute coordinates of the second.
            for (int j = 1; j < w; j = 2 * j + 1) {
                Cube left = domain & ~(balls[2][0] | balls[2][j]);
                if (b == 2)
                    visit(0, left, domain);
                else
                    for (int k = 1; k < w; k++)
                        if (k != j)
                            visit(0, left & ~balls[2][k], domain);
            }
        }
        return best;
    }
};

// A profile encodes four counts in radix 16, low digit first.
unsigned char valid[N + 1][65536];
int score[N + 1][65536];
int weights[N + 1][32768];
constexpr int RANK = 5;

unsigned encode(int a, int b, int c, int d) { return a + 16 * b + 256 * c + 4096 * d; }
void profiles() {
    int singles[N + 1][16][16][16]{};
    auto insert = [&](int m, int a, int b) {
        auto z = SmallCube(m).solve(a, b);
        copy(z.begin(), z.end(), singles[N - m][a][b]);
    };
    insert(4, 0, 0);
    insert(5, 0, 0);
    insert(5, 0, 1);
    insert(6, 1, 0);
    insert(6, 0, 1);
    insert(6, 0, 2);
    insert(6, 0, 3);
    for (int q = N; q >= 0; q--) {
        for (int a = 0; a <= rows; a++)
            for (int b = 0; b <= rows - a; b++)
                for (int c = 0; c <= rows - a - b; c++)
                    for (int d = 0; d <= rows - a - b - c; d++) {
                        unsigned h = encode(a, b, c, d);
                        if (q == N) {
                            valid[q][h] = a <= 1 && a + b + c + d > 0;
                            continue;
                        }
                        if (d < singles[q][a][b][c])
                            continue;
                        for (int i = 0; i <= a && !valid[q][h]; i++)
                            for (int j = 0; j <= b && !valid[q][h]; j++)
                                for (int k = 0; k <= c && !valid[q][h]; k++)
                                    for (int l = 0; l <= d; l++) {
                                        if (valid[q + 1][encode(a - i, b - j + i, c - k + j,
                                                                d - l + k)] &&
                                            valid[q + 1][encode(i, j + a - i, k + b - j,
                                                                l + c - k)]) {
                                            valid[q][h] = 1;
                                            break;
                                        }
                                    }
                    }
    }
}
struct Profile {
    Mask a, b, c, d;
    unsigned h;
    static Profile make(Mask a, Mask b, Mask c, Mask d) {
        return {a, b, c, d, encode(popcount(a), popcount(b), popcount(c), popcount(d))};
    }
    Profile append(Mask different) const {
        return make(a & ~different, (b & ~different) | (a & different),
                    (c & ~different) | (b & different), (d & ~different) | (c & different));
    }
    bool permits(Mask x, const unsigned char *table) const {
        unsigned z =
            encode(popcount(a & x), popcount(b & x), popcount(c & x), popcount(d & x));
        return table[(h + 15 * z) & 65535] && table[(16 * h - 15 * z) & 65535];
    }
    int priority() const {
        return 18 * (h & 15) + 8 * ((h >> 4) & 15) + 3 * ((h >> 8) & 15) + (h >> 12);
    }
};

// Ordered cells of equal row prefixes, with arbitrary original labels.
struct Partition {
    int count = 1;
    Mask cell[rows] = {all};
    Mask pack(Mask x) const {
        int start = 0;
        Mask y = 0;
        for (int j = 0; j < count; j++) {
            y |= ((1u << popcount(cell[j] & x)) - 1) << start;
            start += popcount(cell[j]);
        }
        return y;
    }
    Partition split(Mask x) const {
        Partition z;
        z.count = 0;
        for (int j = 0; j < count; j++) {
            if (Mask a = cell[j] & x)
                z.cell[z.count++] = a;
            if (Mask b = cell[j] & ~x)
                z.cell[z.count++] = b;
        }
        return z;
    }
};
bool precedes(Mask a, Mask b) {
    return popcount(a) != popcount(b) ? popcount(a) < popcount(b) : a < b;
}
Mask column[N];
// Lexicographic first-pair criterion. In the first six groups only
// pairs meeting a minimum-weight column are eligible.
int key(Mask a, Mask b) {
    int x = popcount(a), y = popcount(b);
    int d = popcount(a ^ b);
    return 10000 * min(d, 15 - d) + 1000 * min(x, y) + 100 * max(x, y) + d;
}
int fixedkey;

// Check only positions up to and including the sixth. In the sixth
// position the score is invariant under reordering this whole prefix.
bool earlier(Mask remaining, int i, const Partition &p) {
    if (!remaining)
        return false;
    for (Mask t = remaining; t; t &= t - 1) {
        int j = countr_zero(t);
        Mask x = column[j];
        if (i == 0 && popcount(x) != popcount(column[0]))
            continue;
        if (i == 1) {
            Mask f = p.cell[0];
            if (key(f, x) != fixedkey)
                continue;
        }
        Mask y = p.pack(x);
        if (i >= 2 && precedes(y, column[i]))
            return true;
        if (y == column[i] && earlier(remaining ^ (1u << j), i + 1, p.split(x)))
            return true;
    }
    return false;
}

// After a choice of x, refine previously admissible column masks by
// redistributing their ones between the two new parts of each split cell.
struct Refinement {
    Mask l[rows], r[rows], next;
    int count = 0;
    Refinement(Mask sep, Mask x) {
        Mask split = (x ^ (x >> 1)) & ~sep & (all >> 1);
        next = sep | split;
        for (Mask t = split; t; t &= t - 1) {
            Mask cut = ((t & -t) << 1) - 1;
            Mask before = sep & cut, after = (sep | (1u << (rows - 1))) & ~cut;
            Mask low = before ? (bit_floor(before) << 1) - 1 : 0;
            Mask high = ((after & -after) << 1) - 1;
            l[count] = cut ^ low;
            r[count] = high ^ cut;
            count++;
        }
    }
    int expand(Mask y, Mask *out) const {
        out[0] = y;
        int size = 1;
        for (int j = 0; j < count; j++) {
            Mask left = l[j] & y, right = r[j] & ~y;
            int last = size;
            Mask delta = 0;
            while (left && right) {
                Mask a = bit_floor(left), b = right & -right;
                delta |= a | b;
                for (int i = 0; i < last; i++)
                    out[size++] = out[i] ^ delta;
                left ^= a;
                right ^= b;
            }
        }
        return size;
    }
};

using Counts = array<uint64_t, N + 1>;
Counts visits{};
struct Layer {
    Profile prefix[1 << N];
    Mask work[limit];
    vector<Mask> good;
};
Layer layers[N + 1];
int branch = 0, nparts = 1;
int group = 0;
long long serial = 0;
void descend(int q, Mask sep, int num) {
    visits[q]++;
    if (q == N) {
        cerr << "Unexcluded cover";
        for (Mask c : column)
            cerr << ' ' << c;
        cerr << '\n';
        exit(1);
    }
    if (q == 4) {
        if (serial++ % nparts != branch)
            return;
    }
    Layer &here = layers[q];
    Layer &child = layers[q + 1];
    auto &allowed = here.good;
    allowed.clear();
    int n = 1 << q;
    // The order of these profiles is immaterial. Move early rejections
    // towards the beginning of the array to accelerate later tests.
    for (int j = 0; j < num; j++) {
        Mask y = here.work[j];
        // A better pair would contradict the choice of the initial pair.
        if (q >= 2) {
            bool bad = false;
            for (int l = 0; l < q; l++)
                if ((group == 6 || popcount(column[l]) == group) &&
                    key(column[l], y) < fixedkey) {
                    bad = true;
                    break;
                }
            if (bad)
                continue;
        }
        int i = 0;
        int value = 0;
        for (; i < n; i++) {
            const auto &p = here.prefix[i];
            unsigned z = encode(popcount(p.a & y), popcount(p.b & y), popcount(p.c & y),
                                popcount(p.d & y));
            unsigned l = (p.h + 15 * z) & 65535, r = (16 * p.h - 15 * z) & 65535;
            if (valid[q + 1][l] && valid[q + 1][r]) {
                if (q >= RANK)
                    value += score[q + 1][l] + score[q + 1][r];
                continue;
            }

            if (i)
                swap(here.prefix[i], here.prefix[i / 2]);
            break;
        }
        if (i == n) {
            allowed.push_back(y);
            weights[q][y] = value;
        }
    }
    for (Mask x : allowed) {
        if (q == 0 && group < 6 && popcount(x) != group)
            continue;
        if (q == 1) {
            if (popcount(x) < popcount(column[0]))
                continue;
            fixedkey = key(column[0], x);
        }
        column[q] = x;
        if (q >= 2 && q <= RANK && earlier((1u << (q + 1)) - 1, 0, Partition{}))
            continue;
        if (q + 1 == N)
            descend(N, 0, 0);
        // Distinct positions may contain the same column. Keep y=x.
        Refinement refine(sep, x);
        int size = 0;
        for (Mask y : allowed)
            if (q < 2 || weights[q][y] < weights[q][x] ||
                (weights[q][y] == weights[q][x] && !precedes(y, x))) {
                size += refine.expand(y, child.work + size);
                assert(size <= limit);
            }
        // Form the next profiles only as long as some further column
        // survives. Each candidate is checked here against an initial
        // segment, and all candidates retained are tested again below.
        for (int i = 0; i < n; i++) {
            Profile a = here.prefix[i].append(x);
            Profile b = here.prefix[i].append(all ^ x);
            if (a.priority() > b.priority())
                swap(a, b);
            child.prefix[2 * i] = a;
            child.prefix[2 * i + 1] = b;
            if (q >= 5 && i < 4) {
                for (int k = 0; k < size;) {
                    Mask z = child.work[k];
                    if (a.permits(z, valid[q + 2]) && b.permits(z, valid[q + 2]))
                        k++;
                    else
                        child.work[k] = child.work[--size];
                }
                if (!size)
                    break;
            }
        }
        if (size)
            descend(q + 1, refine.next, size);
    }
}
void witness() {
    // Raval's 16-word construction, checked without assuming linearity.
    unsigned values[] = {0b00000000000, 0b00010001001, 0b00101010101, 0b00111011100,
                         0b01001101011, 0b01011100010, 0b01100111110, 0b01110110111,
                         0b10001001000, 0b10011000001, 0b10100011101, 0b10110010100,
                         0b11000100011, 0b11010101010, 0b11101110110, 0b11111111111};
    int radius = 0;
    for (unsigned x = 0; x < (1u << N); x++) {
        int d = N;
        for (unsigned y : values)
            d = min(d, popcount(x ^ y));
        radius = max(radius, d);
    }
    assert(radius == 3);
    cout << "16 centers, covering radius " << radius << endl;
}
int main(int argc, char **argv) {
    witness();
    profiles();
    // Number of 15-bit splits failing the necessary profile test.
    // These values only affect which surviving column is chosen first.
    for (int q = RANK; q < N; q++)
        for (int h = 0; h < 65536; h++)
            if (valid[q][h]) {
                int a = h & 15, b = h >> 4 & 15, c = h >> 8 & 15, d = h >> 12, misses = 0;
                for (int i = 0; i <= a; i++)
                    for (int j = 0; j <= b; j++)
                        for (int k = 0; k <= c; k++)
                            for (int l = 0; l <= d; l++) {
                                int z = encode(i, j, k, l);
                                if (!valid[q + 1][(h + 15 * z) & 65535] ||
                                    !valid[q + 1][(16 * h - 15 * z) & 65535]) {
                                    auto comb = [](int x, int y) {
                                        int s = 1;
                                        for (int u = 0; u < y; u++)
                                            s = s * (x - u) / (u + 1);
                                        return s;
                                    };
                                    misses +=
                                        comb(a, i) * comb(b, j) * comb(c, k) * comb(d, l);
                                }
                            }
                score[q][h] = misses << (15 - a - b - c - d);
            }
    int lo = 0, hi = 6;
    if (argc >= 2)
        lo = hi = stoi(argv[1]);
    if (argc == 4) {
        branch = stoi(argv[2]);
        nparts = stoi(argv[3]);
        assert(0 <= branch && branch < nparts);
    }
    assert(0 <= lo && lo <= hi && hi <= 6 && (argc <= 2 || argc == 4));
    layers[0].prefix[0] = Profile::make(all, 0, 0, 0);
    for (group = lo; group <= hi; group++) {
        serial = 0;
        visits.fill(0);
        int size = 0;
        for (int t = group; t <= 7; t++)
            layers[0].work[size++] = (1u << t) - 1;
        descend(0, 0, size);
        cout << "Group " << group << " part " << branch << "/" << nparts;
        for (auto v : visits)
            cout << ' ' << v;
        cout << endl;
    }
    if (argc == 1)
        cout << "K_2(11,3) = 16" << endl;
}
