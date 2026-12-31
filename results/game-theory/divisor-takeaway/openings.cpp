// Top-down verification of four winning first moves in OEIS A393927.
// Build with c++ -std=c++17 -O3 openings.cpp -o openings
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <unordered_map>

using Mask = std::uint64_t;
using Values = __uint128_t;

static Mask bit(int i) { return Mask(1) << i; }
static int take(Mask& s) {
    int i = __builtin_ctzll(s);
    s &= s - 1;
    return i;
}

class Game {
    const int n, half;
    // Lower number x occupies bit x-2. Upper composites are numbered consecutively.
    std::array<Mask,130> below{};
    std::array<int,64> highLabel{};
    std::array<Mask,64> neighbors{};
    std::array<Mask,64> above{};
    std::unordered_map<Mask, int> memo;

    Mask component(Mask s) const {
        Mask todo = s & -s;
        Mask unseen = s ^ todo;
        while (todo && unseen) {
            Mask fresh = neighbors[take(todo)] & unseen;
            unseen ^= fresh;
            todo |= fresh;
        }
        return s ^ unseen;
    }

    // H(s) = SG(s plus its adjacent upper vertices) xor their parity.
    int value(Mask s) {
        if (!s) return 0;
        if (!(s & (s - 1))) {
            // A singleton has at least one upper multiple. Its ordinary
            // options are the two parities of the remaining isolated vertices.
            return 2 ^ __builtin_parityll(above[__builtin_ctzll(s)]);
        }
        auto it = memo.find(s);
        if (it != memo.end()) return it->second;
        Mask part = component(s);
        if (part != s) return value(part) ^ value(s ^ part);

        Mask high = 0, low = s;
        Values options = 0;
        while (low) {
            int i = take(low);
            high |= above[i];
            options |= Values(1) << value(s & ~below[i + 2]);
        }
        int p = __builtin_parityll(high);
        while (high) {
            int j = highLabel[take(high)];
            options |= Values(1) << (value(s & ~below[j]) ^ 1);
        }
        // Undo the common parity shift before taking mex.
        int g = 0;
        while (g < 128 && (options & (Values(1) << (g ^ p)))) ++g;
        if (g == 128) std::abort();
        memo.emplace(s, g ^ p);
        return g ^ p;
    }

public:
    explicit Game(int k) : n(k), half(k / 2) {
        if (n < 126 || n > 129) std::abort();
        for (int i = 2; i <= half; ++i) {
            for (int j = i; j <= n; j += i) below[j] |= bit(i - 2);
            for (int j = 2; j <= half; ++j)
                if (std::lcm(i,j) <= n) neighbors[i-2] |= bit(j-2);
        }
        int m = 0;
        for (int x = half + 1; x <= n; ++x) {
            Mask d = below[x];
            if (!d) continue;  // Upper primes contribute only to the initial parity.
            if (m >= 64) std::abort();
            highLabel[m] = x;
            while (d) above[take(d)] |= bit(m);
            ++m;
        }
        if (m + half - 1 >= 128) std::abort();
    }

    int after(int x) {
        Mask all = bit(half - 1) - 1;
        int remaining = n - half - (x > half);
        return value(all & ~below[x]) ^ (remaining & 1);
    }
    std::size_t states() const { return memo.size(); }
};

int main() {
    const int first[] = {36, 96, 112, 112};
    for (int n = 126; n <= 129; ++n) {
        Game game(n);
        int x = first[n - 126];
        int g = game.after(x);
        std::printf("n=%d move=%d child_sg=%d connected_masks=%zu\n", n,x,g,game.states());
        if (g != 0) return 1;
    }
}
