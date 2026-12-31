// Exact bottom-up enumeration of divisor-game lower sets.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>
#ifdef NDEBUG
#error "Build with assertions enabled to retain the state and index checks."
#endif
using namespace std;
using U = uint64_t;
using I = uint32_t;
using W = __uint128_t;
inline U bit(int i) { return U(1) << i; }
inline int pc(U u) { return __builtin_popcountll(u); }
inline int low(U u) { return __builtin_ctzll(u); }
inline int par(U u) { return __builtin_parityll(u); }
int n, h, c, q;
U large, P2, P3, forced[50], nearby[50], up[50], X[180], Y[180], joined[1 << 16];
// mask is the surviving core, base its forced tail, span its potential tail.
// choice contains optional nonexchangeable tail members. off is the block
// origin, step2 and step3 are the strides for counts of prime tail members.
struct Core {
    U mask, base, span, choice;
    size_t off;
    I step2, step3;
};
vector<Core> cores;
struct Rank {
    U mask;
    I base;
};
Rank bases[1 << 21];
vector<unsigned char> vals;
I lookup[256][256];
// Compress bits at positions in m, from least to most significant.
inline I pack(U pos, U m) {
    I a = lookup[m & 255][pos & 255], shift = pc(m & 255);
    a |= lookup[(m >> 8) & 255][(pos >> 8) & 255] << shift;
    a |= lookup[(m >> 16) & 255][(pos >> 16) & 255] << pc(m & 65535);
    a |= lookup[(m >> 24) & 255][(pos >> 24) & 255] << pc(m & 16777215);
    if (m >> 32)
        a |= lookup[m >> 32][pos >> 32] << pc(m & 4294967295U);
    return a;
}
inline I index_of(U l) {
    Rank r = bases[l & (bit(q) - 1)];
    return r.base + pack(l >> q, r.mask);
}
inline I address(U t, const Core &r) {
    return pack(t, r.choice) + pc(t & P2 & r.span) * r.step2 + pc(t & P3 & r.span) * r.step3;
}
// Tail-only components are isolated vertices or disjoint pairs x, 3x/2.
// Each contributes 2 xor its upper degree parity before the pair correction.
inline int correction(U t) {
    return (par(t) << 1) ^ par(t & large) ^ par(joined[t & 65535] & t);
}
bool prime(int x) {
    for (int i = 2; i * i <= x; i++)
        if (!(x % i))
            return false;
    return true;
}
size_t total = 0;
void prepare() {
    for (I i = 0; i < 256; i++)
        for (I j = 0; j < 256; j++) {
            I r = 0, b = 1;
            for (I z = i; z; z &= z - 1, b <<= 1)
                if (j & (z & -z))
                    r += b;
            lookup[i][j] = r;
        }
    for (int i = 2; i <= n; ++i) {
        for (int j = 2; j <= h; j++)
            if (i % j == 0) {
                if (j <= c)
                    X[i] |= bit(j - 2);
                else
                    Y[i] |= bit(j - c - 1);
            }
        if (i <= c) {
            for (int j = 2; j <= c; j++)
                if (j % i == 0)
                    up[i - 2] |= bit(j - 2);
            for (int j = c + 1; j <= h; j++) {
                if (j % i == 0)
                    forced[i - 2] |= bit(j - c - 1);
                if (lcm(i, j) <= n)
                    nearby[i - 2] |= bit(j - c - 1);
            }
        }
        if (i > c && i <= h) {
            const U b = bit(i - c - 1);
            if (n / i == 2) {
                large |= b;
                if (prime(i))
                    P2 |= b;
            }
            if (n / i == 3 && prime(i))
                P3 |= b;
        }
    }
    for (int a = 0; a < 65536; a++)
        for (int x = c + 1; x <= n / 3; x++)
            if (!(x % 2) && (a & bit(x - c - 1)))
                joined[a] |= bit(3 * x / 2 - c - 1);
    // A core mask is an upward closed set in [2,c]. Fix its members up to
    // floor(c/2) first. Each remaining unforced member is independently optional.
    for (U l = 0; l < bit(q); l++) {
        U fix = 0;
        for (U t = l; t; t &= t - 1)
            fix |= up[low(t)];
        if ((fix & (bit(q) - 1)) != l)
            continue;
        U flex = (bit(c - 1) - bit(q)) & ~fix;
        bases[l] = {flex >> q, I(cores.size())};
        U base0 = 0, span0 = 0;
        for (U z = fix; z; z &= z - 1) {
            base0 |= forced[low(z)];
            span0 |= nearby[low(z)];
        }
        U v = 0;
        do {
            U mask = fix | v, base = base0, span = span0;
            for (U z = v; z; z &= z - 1) {
                base |= forced[low(z)];
                span |= nearby[low(z)];
            }
            // Close the set of possible neighbors under the only tail edges.
            // If y = 3x/2 has a core neighbor, then x has that neighbor too.
            span |= joined[span & 65535];
            U choice = span & ~(P2 | P3 | base);
            assert(pc(choice) < 32);
            assert((span & P2) == 0 || (span & P2) == P2);
            assert((span & P3) == 0 || (span & P3) == P3);
            assert(bit(pc(choice)) * (pc(span & P2) + 1) * (pc(span & P3) + 1) < bit(32));
            I s2 = 1u << pc(choice), s3 = s2 * (pc(span & P2) + 1);
            assert(index_of(mask) == cores.size());
            assert(!(base & (P2 | P3)) && !(base & ~span));
            cores.push_back({mask, base, span, choice, total, s2, s3});
            total += s3 * (pc(span & P3) + 1);
            v = (v - flex) & flex;
        } while (v);
    }
    vals.assign(total, 255);
}
struct Move {
    U remove;
    int upper;
    bool required;
    Core dest;
    int id;
};
// All options address preceding cells. Earlier blocks have a strictly
// smaller core, and within one block a move removes an optional member.
int opening[131];
void evaluate() {
    Move moves[180];
    for (I id = 1; id < cores.size(); ++id) {
        const Core &r = cores[id];
        int len = 0;
        for (int j = 2; j <= n; j++) {
            bool lower = j <= h;
            bool required = lower ? j <= c && bool(r.mask & bit(j - 2)) : bool(X[j] & r.mask);
            if (lower && j <= c && !required)
                continue;
            if (!required && !(Y[j] & r.span))
                continue;
            I k = index_of(r.mask & ~X[j]);
            assert(k <= id);
            moves[len++] = {Y[j], !lower, required, cores[k], j};
        }
        size_t cursor = r.off;
        U a3 = 0;
        for (int j3 = 0; j3 <= pc(r.span & P3); ++j3) {
            U a2 = 0;
            for (int j2 = 0; j2 <= pc(r.span & P2); ++j2) {
                U base = r.base | a2 | a3;
                U f = 0;
                do {
                    U t = base | f;
                    W opts = 0;
                    int p = 0;
                    for (int i = 0; i < len; i++) {
                        const Move &mv = moves[i];
                        if (!mv.required && !(t & mv.remove))
                            continue;
                        const Core &d = mv.dest;
                        U next = t & ~mv.remove, gone = next & ~d.span;
                        size_t addr = d.off + address(next, d);
                        assert(addr < cursor);
                        int v = vals[addr];
                        assert(v < 128);
                        // Uppers no longer attached to any lower number are isolated.
                        // The stored value h has upper parity removed, so a move in
                        // the upper half toggles the low bit once.
                        v ^= correction(gone) ^ mv.upper;
                        p ^= mv.upper;
                        if (id + 1 == cores.size() && cursor == total - 1)
                            opening[mv.id] = v ^ ((n - h) & 1);
                        opts |= W(1) << v;
                    }
                    int mex = 0;
                    while (mex < 128 && (opts & (W(1) << (mex ^ p))))
                        ++mex;
                    assert(mex < 128);
                    vals[cursor++] = mex ^ p;
                    f = (f - r.choice) & r.choice;
                } while (f);
                a2 |= (P2 & ~a2) & -(P2 & ~a2);
            }
            a3 |= (P3 & ~a3) & -(P3 & ~a3);
        }
        assert(cursor == (id + 1 == cores.size() ? total : cores[id + 1].off));
    }
}
int main(int argc, char **argv) {
    if (argc != 2)
        return 1;
    n = atoi(argv[1]);
    if (n < 8 || n > 130)
        return 2;
    h = n / 2;
    c = n / 4;
    q = c / 2 - 1;
    fill(opening, opening + 131, -1);
    prepare();
    vals[0] = 0;
    evaluate();
    int g = vals.back() ^ ((n - h) & 1);
    bool hit[128] = {};
    for (int i = 2; i <= n; ++i) {
        // An omitted opening is an isolated prime in the upper half.
        if (opening[i] < 0) {
            assert(i > h && prime(i));
            opening[i] = g ^ 1;
        }
        printf("%d %d %d\n", n, i, opening[i]);
        hit[opening[i]] = true;
    }
    for (int i = 0; i < g; ++i)
        assert(hit[i]);
    assert(!hit[g]);
    printf("n=%d G=%d cores=%zu entries=%zu\n", n, g, cores.size(), total);
}
