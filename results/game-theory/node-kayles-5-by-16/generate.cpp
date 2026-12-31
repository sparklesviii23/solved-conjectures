#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <unordered_set>
#ifdef __aarch64__
#include <arm_neon.h>
#endif
using B = __uint128_t;
using U = uint64_t;
using namespace std;
const B edge = B(0x0001000100010001ULL) | B(1) << 64;
const B board = (B(1) << 80) - 1;
inline B adjacent(B x) {
    return (((x & ~(edge << 15)) << 1) | ((x & ~edge) >> 1) | x << 16 | x >> 16);
}
inline int first(B x) {
    return U(x) ? __builtin_ctzll(U(x)) : 64 + __builtin_ctzll(U(x >> 64));
}
inline int sizeb(B x) {
    return __builtin_popcountll(U(x)) + __builtin_popcountll(U(x >> 64));
}
inline B flip(B b) {
#ifdef __aarch64__
    uint8x16_t x;
    __builtin_memcpy(&x, &b, 16);
    x = vrev16q_u8(vrbitq_u8(x));
    __builtin_memcpy(&b, &x, 16);
    return b;
#else
    b = ((b & (edge * 0x5555)) << 1) | ((b >> 1) & (edge * 0x5555));
    b = ((b & (edge * 0x3333)) << 2) | ((b >> 2) & (edge * 0x3333));
    b = ((b & (edge * 0x0f0f)) << 4) | ((b >> 4) & (edge * 0x0f0f));
    return ((b & (edge * 0xff)) << 8) | ((b >> 8) & (edge * 0xff));
#endif
}
inline B reflect(B b) {
    B t = ((B(__builtin_bswap64(U(b))) << 64) | __builtin_bswap64(U(b >> 64))) >> 48;
    return ((t & (edge * 0xff)) << 8) | ((t >> 8) & (edge * 0xff));
}
inline B trim(B b) {
    U m = U(b) | U(b >> 64);
    m |= m >> 32;
    m |= m >> 16;
    return b >> ((first(b) & ~15) + __builtin_ctz((uint16_t)m));
}
inline B canon(B b) {
    B t = reflect(b);
    return min(min(trim(b), trim(flip(b))), min(trim(t), trim(flip(t))));
}
inline B flood(B s) {
    B u = s & -s;
    while (true) {
        B v = (adjacent(u) & s) | u;
        if (v == u)
            return u;
        u = v;
    }
}
U nstates = 0, probes = 0, steps = 0, slots;
B *table, movefor[80];
const U mul = 0xc6a4a7935bd1e995ULL;
inline U hashkey(B b) {
    U x = U(b) ^ U(b >> 64) * 0xa0761d6478bd642fULL;
    x ^= x >> 29;
    x *= mul;
    x ^= x >> 32;
    return x;
}
U nfull = 0, repeat = 0;
// For a connected set, want=-1 requests the exact value. For want>=0,
// a negative answer means that equality with want is excluded.
// All other returns are exact. XOR of a negative marker with a nimber
// is still negative on the targets supported here.
int solve(B b, int want);
inline int parts(B b, int want) {
    int g = 0;
    B large = 0;
    while (b) {
        B u = flood(b);
        b ^= u;
        if (!b && !large) {
            large = u;
            break;
        }
        if (sizeb(u) > sizeb(large))
            swap(u, large);
        if (u)
            g ^= (u & (u - 1)) ? solve(u, -1) : 1;
    }
    if (!large)
        return g;
    return g ^ ((large & (large - 1)) ? solve(large, want < 0 ? -1 : (g ^ want)) : 1);
}
inline int anybit(B b, int k) {
    B x = (edge << k) & b;
    if (!x) {
        U m = U(b) | U(b >> 64);
        m |= m >> 32;
        m |= m >> 16;
        unsigned q = (uint16_t)m;
        int r = q >> k ? __builtin_ctz(q >> k) : 100;
        int l = (q & ((1u << k) - 1)) ? k - (31 - __builtin_clz(q & ((1u << k) - 1))) : 100;
        k += (r < l ? r : -l);
        x = b & (edge << k);
    }
    if (x & (B(1) << (k + 32)))
        return k + 32;
    return first(x);
}
int solve(B b, int want) {
    // Every memo slot stores an entire 80-bit shape. Bits 80..119
    // record witnessed option values, bits 120..127 an exact mex plus one.
    B key = canon(b);
    U i = hashkey(key) & (slots - 1);
    ++probes;
    while (table[i] && (table[i] & board) != key)
        i = (i + 1) & (slots - 1);
    if (!table[i]) {
        table[i] = key;
        ++nstates;
        if (nstates > slots * 8 / 10) {
            fprintf(stderr, "Exceeded cache capacity at %llu\n", (unsigned long long)nstates);
            exit(1);
        }
    } else {
        unsigned v = table[i] >> 120;
        if (v)
            return v - 1;
        if (want >= 0 && want < 40 && (table[i] >> (80 + want) & 1))
            return -1;
        repeat++;
    }
    int mid;
    {
        U m = U(b) | U(b >> 64);
        m |= m >> 32;
        m |= m >> 16;
        unsigned q = (uint16_t)m;
        mid = (31 - __builtin_clz(q) + __builtin_ctz(q)) >> 1;
    }
    if (want >= 40)
        want = -1;
    U lo = 0, hi = 0;
    for (B s = b; s;) {
        ++steps;
        int j = anybit(s, mid);
        s ^= B(1) << j;
        B y = b & ~movefor[j];
        int g = parts(y, want);
        if (want >= 0 && g == want) {
            table[i] |= B(1) << (80 + want);
            return -1;
        }
        if (g >= 0) {
            if (g < 64)
                lo |= U(1) << g;
            else
                hi |= U(1) << (g - 64);
        }
    }
    int v = (~lo) ? __builtin_ctzll(~lo) : 64 + __builtin_ctzll(~hi);
    // No move achieved want. Certify the smallest missing lower value,
    // checking lower targets only when earlier probes did not settle them.
    if (want >= 0 && v < want) {
        U mask = table[i] >> 80;
        while (v < want) {
            if (!(mask >> v & 1)) {
                bool hit = false;
                for (B s = b; s;) {
                    ++steps;
                    int j = anybit(s, mid);
                    s ^= B(1) << j;
                    int g = parts(b & ~movefor[j], v);
                    if (g == v) {
                        hit = true;
                        break;
                    }
                }
                if (!hit)
                    break;
            }
            ++v;
        }
    }
    nfull++;
    table[i] = key | (B(v + 1) << 120);
    return v;
}

// Certificate generation only needs exact values for the components of a
// witnessing option. For the other options at most one component is unresolved.
static void require(bool x) {
    if (!x) {
        fprintf(stderr, "Certificate construction failed\n");
        exit(2);
    }
}
static int exact(B c) {
    if (!(c & (c - 1)))
        return 1;
    B key = canon(c);
    U i = hashkey(key) & (slots - 1);
    while (table[i] && (table[i] & board) != key)
        i = (i + 1) & (slots - 1);
    return int(table[i] >> 120) - 1;
}
static int known(B b) {
    int g = 0;
    while (b) {
        B u = flood(b);
        b ^= u;
        int v = exact(u);
        if (v < 0)
            return -1;
        g ^= v;
    }
    return g;
}
struct KeyHash {
    size_t operator()(B b) const { return hashkey(b); }
};
static unordered_set<B, KeyHash> done;
static U bytes = 0;
static void emit(int k) {
    require(k >= 0 && k < 256 && putchar(k) != EOF);
    ++bytes;
}
static void prove(B b, int k, bool yes);
static void witness(B b, int k) {
    U m = U(b) | U(b >> 64);
    m |= m >> 32;
    m |= m >> 16;
    unsigned q = (uint16_t)m;
    int mid = (31 - __builtin_clz(q) + __builtin_ctz(q)) >> 1;
    for (B s = b; s;) {
        int j = anybit(s, mid);
        s ^= B(1) << j;
        B y = b & ~movefor[j];
        if (known(y) == k) {
            emit(j);
            prove(y, k, true);
            return;
        }
    }
    require(false);
}
static void absent(B b, int k) {
    for (B s = b; s; s &= s - 1)
        prove(b & ~movefor[first(s)], k, false);
}
static void prove(B b, int k, bool yes) {
    if (!(b & (b - 1))) {
        require(((b ? 1 : 0) == k) == yes);
        return;
    }
    B u = flood(b);
    if (u != b) {
        int count = 0, last = 0;
        B p[80];
        int v[80];
        for (B s = b; s;) {
            B t = flood(s);
            s ^= t;
            p[count] = t;
            v[count] = exact(t);
            if (v[count] < 0 || (v[last] >= 0 && sizeb(t) > sizeb(p[last])))
                last = count;
            ++count;
        }
        emit(last);
        for (int i = 0; i < count; ++i)
            if (i != last) {
                require(v[i] >= 0);
                emit(v[i]);
                prove(p[i], v[i], true);
                k ^= v[i];
            }
        prove(p[last], k, yes);
        return;
    }
    B key = canon(b) | (B(k) << 80) | (B(yes) << 88);
    if (!done.insert(key).second)
        return;
    if (yes) {
        absent(b, k);
        for (int j = 0; j < k; j++)
            witness(b, j);
    } else {
        int v = exact(b);
        if (v >= 0 && v < k) {
            emit(80 + v);
            absent(b, v);
        } else
            witness(b, k);
    }
}
int main(int argc, char **argv) {
    if (argc != 3) {
        fprintf(stderr, "Usage: generate WIDTH LOG2_CAPACITY > proof.bin\n");
        return 2;
    }
    int n = atoi(argv[1]), lg = atoi(argv[2]);
    if (n < 1 || n > 16 || lg < 4 || lg > 30)
        return 2;
    slots = U(1) << lg;
    table = (B *)calloc(slots, sizeof(B));
    require(table != nullptr);
    for (int i = 0; i < 80; i++)
        movefor[i] = (B(1) << i) | adjacent(B(1) << i);
    B s = edge * ((1u << n) - 1);
    bool second = true;
    for (int col = (n - 1) / 2; col >= 0 && second; --col)
        for (int row = 2; row >= 0; --row) {
            B child = s & ~movefor[16 * row + col];
            int x = parts(child, 0);
            fprintf(stderr, "first=(%d,%d) child=%c shapes=%llu\n", row + 1, col + 1,
                    x == 0 ? 'P' : 'N', (unsigned long long)nstates);
            if (x == 0) {
                second = false;
                break;
            }
        }
    fprintf(stderr, "5x%d outcome=%c shapes=%llu steps=%llu\n", n, second ? 'P' : 'N',
            (unsigned long long)nstates, (unsigned long long)steps);
    prove(s, 0, second);
    require(!fflush(stdout));
    fprintf(stderr, "claims=%zu bytes=%llu\n", done.size(), (unsigned long long)bytes);
    free(table);
}
