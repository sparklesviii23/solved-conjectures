// Sidon subsets of the first n squares, n <= 77. C++17 with GCC or Clang.
// No input data files, external bounds or random choices.
// Usage: ./parity n k [diag]  (defaults: 77 36)
// diag counts outer choices that admit a compatible inner subset when
// ignoring inner Sidon constraints. It does not affect the decision.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

using Mask = std::uint64_t;
using Graph = std::array<Mask, 39>;
static Mask bit(int i) { return Mask(1) << i; }
static int top(Mask m) { return 63 - __builtin_clzll(m); } // m != 0
static int size(Mask m) { return __builtin_popcountll(m); }

static void forbid(Graph& g, int i, int j) {
    g[i] |= bit(j);
    g[j] |= bit(i);
}

// Upper bound on an independent set through a greedy clique partition.
// One selected element at most per clique. A true return is inconclusive.
static bool possible(Mask pool, int need, const Graph& g) {
    if (size(pool) < need) return false;
    while (pool) {
        int x = top(pool);
        if (--need == 0) return true;
        pool ^= bit(x);
        Mask common = pool & g[x];
        while (common) {
            int y = top(common);
            pool ^= bit(y);
            common &= g[y];
        }
    }
    return false;
}

struct Side {
    int first, n;
    int square[39], best = 0;
    struct Arc {int i, j; Mask trigger;};
    struct Pair {int i,j;};
    std::vector<Arc> arcs[39];
    std::vector<Pair> by_diff[77*77];

    // Every collision between same-side sums forbids a triple or quadruple
    // of indices. When selecting its third smallest index in descending
    // search order, forbid the remaining pair if all larger ones were chosen.
    Side(int limit, int f) : first(f), n((limit + 2 - f) / 2) {
        std::vector<std::vector<Mask>> by_sum(2*limit*limit+1);
        for (int i = 0; i < n; ++i) {
            int a = value(i);
            square[i] = a*a;
            for (int j = 0; j <= i; ++j) {
                if (i != j) by_diff[square[i]-square[j]].push_back({i,j});
                auto& earlier = by_sum[square[i] + square[j]];
                Mask pair = bit(i) | bit(j);
                // Pairs include repeated summands. Distinct equal-sum
                // pairs cannot share a summand, so their union has
                // either three or four indices.
                for (Mask prev : earlier) {
                    Mask edge = pair | prev;
                    int u = __builtin_ctzll(edge); edge ^= bit(u);
                    int v = __builtin_ctzll(edge); edge ^= bit(v);
                    int x = __builtin_ctzll(edge); edge ^= bit(x);
                    arcs[x].push_back({u,v,edge});
                }
                earlier.push_back(pair);
            }
        }
    }
    int value(int i) const { return first + 2*i; }
    Mask all() const { return bit(n)-1; }

    // Visit every admissible subset of the required size. Returning true
    // from the callback stops the search only after finding a witness.
    template<class Callback>
    bool search(Mask chosen, Mask pool, int need, const Graph& g,
                Callback& visit, bool sidon = true) const {
        if (need == 0) return visit(chosen);
        if (!possible(pool, need, g)) return false;
        while (pool) {
            int x = top(pool);
            if (size(pool) < need) break;
            pool ^= bit(x);
            Mask rest = pool & ~g[x];
            if (size(rest) < need-1) continue;
            Graph next = g;
            if (sidon) {
                for (auto e : arcs[x]) {
                    if ((chosen & e.trigger) == e.trigger) forbid(next, e.i, e.j);
                }
            }
            if (search(chosen | bit(x), rest, need-1, next, visit, sidon)) return true;
        }
        return false;
    }

    // Compute exact prefix maxima by induction. Adding one element can
    // raise the optimum by at most 1, so a single decision suffices.
    void prefix_maxima() {
        auto accept = [](Mask){ return true; };
        std::printf("Prefix maxima for %s indices:", first==1?"odd":"even");
        for (int k = 1; k <= n; ++k) {
            if (search(0, bit(k)-1, best+1, Graph{}, accept)) ++best;
            std::printf(" %d",best);
        }
        std::puts("");
    }

    // A mixed collision o1^2 + e2^2 = o2^2 + e1^2 is exactly a
    // repeated positive difference across the two sides.
    Graph conflicts(const Side& outer, Mask chosen) const {
        Graph g{};
        while (chosen) {
            int i = top(chosen);
            chosen ^= bit(i);
            for (Mask tail = chosen; tail; tail &= tail-1) {
                int j = __builtin_ctzll(tail);
                for (auto p : by_diff[outer.square[i] - outer.square[j]]) {
                    forbid(g, p.i, p.j);
                }
            }
        }
        return g;
    }
};

static bool decide(const Side& odd, const Side& even, int goal, bool diagnostic) {
    // A sum of two even squares, one of each parity, or two odd
    // squares is respectively 0, 1 or 2 modulo 4. Hence these
    // categories of unordered pairs can be checked separately.
    for (int a = std::max(0,goal-even.best); a <= std::min(goal,odd.best); ++a) {
        int b = goal - a;
        auto& outer = a>=b ? odd : even;
        auto& inner = a>=b ? even : odd;
        int want = std::min(a,b);
        long long count=0, possible_by_graph=0;
        auto test_outer = [&](Mask fixed) {
            ++count;
            Graph g = inner.conflicts(outer,fixed);
            auto accept = [](Mask){ return true; };
            if (diagnostic && inner.search(0,inner.all(),want,g,accept,false)) ++possible_by_graph;
            auto witness = [&](Mask more) {
                std::vector<int> values;
                for (int i=0;i<outer.n;i++) if (fixed & bit(i)) values.push_back(outer.value(i));
                for (int i=0;i<inner.n;i++) if (more & bit(i)) values.push_back(inner.value(i));
                std::sort(values.begin(),values.end());
                // Direct verification of any reported lower bound.
                std::array<bool,2*77*77+1> seen{};
                if (int(values.size()) != goal) std::abort();
                for (int x : values) for (int y : values) if (x <= y) {
                    if (seen[x*x+y*y]) std::abort();
                    seen[x*x+y*y] = true;
                }
                std::printf("Witness of size %d:", goal);
                for (int x : values) std::printf(" %d",x);
                std::puts("");
                return true;
            };
            return inner.search(0, inner.all(), want, g, witness);
        };
        bool found = outer.search(0, outer.all(), std::max(a,b), Graph{}, test_outer);
        std::printf("odd=%d even=%d outer=%s visited=%lld",a,b,a>=b?"odd":"even",count);
        if (diagnostic) std::printf(" cross-only=%lld",possible_by_graph);
        std::printf(" %s\n",found?"YES":"NO");
        std::fflush(stdout);
        if (found) return true;
    }
    return false;
}

int main(int argc, char** argv) {
    int n = argc>1 ? std::atoi(argv[1]) : 77;
    int k = argc>2 ? std::atoi(argv[2]) : 36;
    if (n<1 || n>77 || k<1 || k>n) return 2;
    Side odd(n,1), even(n,2);
    odd.prefix_maxima();
    even.prefix_maxima();
    bool yes = decide(odd,even,k,argc>3);
    std::printf("n=%d k=%d %s\n",n,k,yes?"YES":"NO");
}
