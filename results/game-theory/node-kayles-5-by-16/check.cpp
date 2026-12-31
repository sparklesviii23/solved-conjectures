// Independent Node Kayles certificate checker. Compile with C++17 and
// unsigned __int128 support. Usage: ./check WIDTH P|N < certificate.bin
// Bit 16*r+c marks a playable cell. Padding at the end of a row is zero.
// A successful check of (S,t,yes) proves (Grundy(S) == t) == yes.

#include <algorithm>
#include <array>
#include <charconv>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <exception>
#include <memory>
#include <stdexcept>
#include <utility>
#include <vector>

namespace {
using Board = unsigned __int128;
using U64 = std::uint64_t;
using U32 = std::uint32_t;
using U16 = std::uint16_t;
constexpr Board left =
    Board(1) | (Board(1) << 16) | (Board(1) << 32) | (Board(1) << 48) | (Board(1) << 64);
constexpr Board right = left << 15;
std::array<Board, 80> closed;
std::array<U16, 65536> reversed;
U64 bytes = 0, equalities = 0, inequalities = 0;

[[noreturn]] void reject(const char *reason) { throw std::runtime_error(reason); }

// Return -1 only on clean EOF. No padding or ignored trailing bytes.
int read_byte() {
    static unsigned char buf[65536];
    static std::size_t next = 0, end = 0;
    if (next == end) {
        end = std::fread(buf, 1, sizeof buf, stdin);
        next = 0;
        if (std::ferror(stdin))
            reject("input read error");
        if (!end)
            return -1;
    }
    ++bytes;
    return buf[next++];
}
// Optional reversible byte filter for the stored proof. A prediction is
// used solely for coding. The proof checker validates the decoded byte.
// The most recent value is only a guess, even when the index collides.
bool decode = false;
std::FILE *encoded = nullptr;
unsigned char last_value[1 << 16];
unsigned get(unsigned prediction = 0) {
    int b = read_byte();
    if (b < 0)
        reject("unexpected end of certificate");
    if (encoded && std::putc(b ^ prediction, encoded) == EOF)
        reject("output error");
    return decode ? unsigned(b) ^ prediction : unsigned(b);
}

inline Board neighbours(Board s) {
    return (s << 16) | (s >> 16) | ((s & ~right) << 1) | ((s & ~left) >> 1);
}
// Precondition: s is nonempty.
inline unsigned first(Board s) {
    return U64(s) ? __builtin_ctzll(U64(s)) : 64 + __builtin_ctzll(U64(s >> 64));
}
inline Board component(Board s) {
    Board p = s & -s;
    while (p != s) {
        Board more = (neighbours(p) & s) | p;
        if (more == p)
            break;
        p = more;
    }
    return p;
}

inline Board flip_rows(Board s) {
    return (Board(U16(s)) << 64) | (Board(U16(s >> 16)) << 48) | (Board(U16(s >> 32)) << 32) |
           (Board(U16(s >> 48)) << 16) | (s >> 64);
}
inline Board flip_cols(Board s) {
    return Board(reversed[U16(s)]) | (Board(reversed[U16(s >> 16)]) << 16) |
           (Board(reversed[U16(s >> 32)]) << 32) | (Board(reversed[U16(s >> 48)]) << 48) |
           (Board(reversed[U16(s >> 64)]) << 64);
}
// Drop all empty leading rows and columns in each of the four orientations.
// Proof traversal always retains the original bit positions.
inline Board canonical(Board s) {
    U64 folded = U64(s) | U64(s >> 64);
    folded |= folded >> 32;
    const unsigned cols = U16(folded | (folded >> 16));
    const unsigned l = __builtin_ctz(cols), r = __builtin_ctz(unsigned(reversed[cols]));
    const Board h = flip_cols(s), v = flip_rows(s);
    const unsigned top = first(s) & ~15u, bottom = first(v) & ~15u;
    const Board a = s >> (top + l), b = h >> (top + r);
    const Board c = v >> (bottom + l), d = flip_rows(h) >> (bottom + r);
    return std::min(std::min(a, b), std::min(c, d));
}

// Store full keys, never fingerprints. In particular, proving one inequality
// does not suppress any other proof request for the same shape. A normalized
// shape always has a nonzero first row, so a==0 marks an unused slot.
struct Key {
    U32 a, b, c;
    bool operator==(const Key &k) const { return a == k.a && b == k.b && c == k.c; }
};
Key key_for(Board s, unsigned t, bool yes) {
    Board u = canonical(s);
    return {U32(u), U32(u >> 32), U32(u >> 64) | (t << 16) | (U32(yes) << 24)};
}
U64 mix(Key k) {
    U64 x = ((U64(k.b) << 32) | k.a) ^ (U64(k.c) * 0x9e3779b97f4a7c15ULL);
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

// Independent subtables keep temporary memory for resizing bounded.
class Memo {
    std::unique_ptr<Key[]> slots;
    std::size_t cap = 0, size = 0;
    void place(Key k, U64 h) {
        std::size_t i = h & (cap - 1);
        while (slots[i].a)
            i = (i + 1) & (cap - 1);
        slots[i] = k;
    }

  public:
    bool contains(Key k, U64 h) const {
        if (!cap)
            return false;
        std::size_t i = h & (cap - 1);
        while (slots[i].a) {
            if (slots[i] == k)
                return true;
            i = (i + 1) & (cap - 1);
        }
        return false;
    }
    void insert(Key k, U64 h) {
        if ((size + 1) * 4 > cap * 3) {
            const std::size_t old_cap = cap;
            auto old = std::move(slots);
            cap = old_cap ? 2 * old_cap : 8;
            slots = std::make_unique<Key[]>(cap);
            for (std::size_t i = 0; i < old_cap; ++i)
                if (old[i].a)
                    place(old[i], mix(old[i]));
        }
        place(k, h);
        ++size;
    }
};
std::array<Memo, 256> memo;

// Auxiliary information for the first-reply table only. The table never
// changes which claims are checked or which proof bytes are read. An
// absent zero also proves an exact value zero, even in an inequality proof.
// After opening at (2,2) and replying at (1,1), in one-based coordinates,
// the remaining connected component has 5*width-6 cells.
std::vector<Board> large_zeros;
unsigned large_limit = 74;
unsigned count_cells(Board s) {
    return __builtin_popcountll(U64(s)) + __builtin_popcountll(U64(s >> 64));
}

void check(Board, unsigned, bool);

void split(Board rest, Board first_part, unsigned t, bool yes) {
    // Each flood fill removes at least one of the 80 cells and starts
    // at the least remaining vertex ID, fixing the component order.
    Board parts[80];
    parts[0] = first_part;
    unsigned n = 1;
    while (rest) {
        Board p = component(rest);
        parts[n++] = p;
        rest ^= p;
    }
    unsigned likely = 0;
    for (unsigned i = 1; i < n; ++i)
        if (count_cells(parts[i]) > count_cells(parts[likely]))
            likely = i;
    const unsigned chosen = get(likely);
    if (chosen >= n)
        reject("component index out of range");
    for (unsigned j = 0; j < n; ++j)
        if (j != chosen) {
            unsigned slot = mix(key_for(parts[j], 0, false)) & 65535;
            const unsigned g = get(last_value[slot]);
            last_value[slot] = g;
            check(parts[j], g, true);
            t ^= g;
        }
    check(parts[chosen], t, yes);
}

void witness(Board s, unsigned move, unsigned t) {
    if (move >= 80 || !(s & (Board(1) << move)))
        reject("illegal move");
    check(s & ~closed[move], t, true);
}
void missing(Board s, unsigned t) {
    for (Board moves = s; moves; moves &= moves - 1)
        check(s & ~closed[first(moves)], t, false);
}

void check(Board s, unsigned t, bool yes) {
    if (!(s & (s - 1))) {
        if (((s ? 1u : 0u) == t) != yes)
            reject("false empty or singleton claim");
        return;
    }
    const Board part = component(s);
    if (part != s) {
        split(s ^ part, part, t, yes);
        return;
    }
    const Key k = key_for(s, t, yes);
    const U64 h = mix(k);
    Memo &table = memo[h >> 56];
    if (table.contains(k, h))
        return;

    // mex equals t iff t is absent and every smaller value occurs.
    if (yes) {
        missing(s, t);
        for (unsigned j = 0; j < t; ++j)
            witness(s, get(), j);
    } else {
        const unsigned b = get();
        if (b < 80)
            witness(s, b, t);
        else {
            if (b - 80 >= t)
                reject("absent value must be smaller than target");
            missing(s, b - 80);
            if (b == 80 && count_cells(s) >= large_limit)
                large_zeros.push_back(canonical(s));
        }
    }

    // Every recursive call strictly decreases the number of cells.
    // The same key cannot have been inserted while proving its children.
    table.insert(k, h);
    if (yes)
        ++equalities;
    else
        ++inequalities;
}
// Read a value only if a completed proof supplies it. With k moves
// available the mex is at most k. A split exact-value proof certifies
// each component exactly.
int recorded_value(Board s) {
    if (!(s & (s - 1)))
        return s ? 1 : 0;
    const unsigned limit = count_cells(s);
    for (unsigned g = 0; g <= limit; ++g) {
        const Key k = key_for(s, g, true);
        const U64 h = mix(k);
        if (memo[h >> 56].contains(k, h))
            return int(g);
    }
    if (limit >= large_limit) {
        for (Board z : large_zeros)
            if (canonical(s) == z)
                return 0;
    }
    return -1;
}
bool recorded_zero(Board s) {
    int value = 0;
    while (s) {
        Board p = component(s);
        const int g = recorded_value(p);
        if (g < 0)
            return false;
        value ^= g;
        s ^= p;
    }
    return value == 0;
}
void print_replies(Board board, unsigned width) {
    for (unsigned r = 0; r < 3; ++r)
        for (unsigned c = 0; c < (width + 1) / 2; ++c) {
            Board child = board & ~closed[16 * r + c];
            Board moves = child;
            while (moves && !recorded_zero(child & ~closed[first(moves)]))
                moves &= moves - 1;
            if (!moves)
                reject("no recorded zero reply for opening");
            const unsigned j = first(moves);
            std::printf("first=(%u,%u) reply=(%u,%u) value=0\n", r + 1, c + 1, j / 16 + 1,
                        j % 16 + 1);
        }
}
} // namespace

int main(int argc, char **argv) {
    try {
        constexpr const char *usage = "usage: ./check WIDTH P|N < certificate.bin";
        if (argc == 4 && std::strcmp(argv[3], "--decode") == 0)
            decode = true;
        else if (argc == 5 && std::strcmp(argv[3], "--encode") == 0) {
            encoded = std::fopen(argv[4], "wb");
            if (!encoded)
                reject("cannot create encoded output");
        } else if (argc != 3)
            reject(usage);
        unsigned width = 0;
        const char *end = argv[1] + std::strlen(argv[1]);
        auto result = std::from_chars(argv[1], end, width);
        if (result.ec != std::errc{} || result.ptr != end || width < 1 || width > 16)
            reject(usage);
        const bool yes = std::strcmp(argv[2], "P") == 0;
        if (!yes && std::strcmp(argv[2], "N") != 0)
            reject(usage);

        for (unsigned i = 1; i < reversed.size(); ++i)
            reversed[i] = U16((reversed[i >> 1] >> 1) | ((i & 1) << 15));
        for (unsigned i = 0; i < closed.size(); ++i) {
            const Board b = Board(1) << i;
            closed[i] = b | neighbours(b);
        }
        const Board board = left * ((Board(1) << width) - 1);
        if (width >= 4)
            large_limit = 5 * width - 6;
        check(board, 0, yes);
        if (read_byte() != -1)
            reject("trailing bytes");
        if (encoded && std::fclose(encoded))
            reject("encoded output error");
        if (width >= 4 && width % 4 == 0 && yes)
            print_replies(board, width);
        std::printf("verified 5x%u %s yes=%llu no=%llu bytes=%llu\n", width, argv[2],
                    (unsigned long long)equalities, (unsigned long long)inequalities,
                    (unsigned long long)bytes);
        return EXIT_SUCCESS;
    } catch (const std::exception &e) {
        std::fprintf(stderr, "rejected after %llu bytes: %s\n", (unsigned long long)bytes,
                     e.what());
        return EXIT_FAILURE;
    }
}
