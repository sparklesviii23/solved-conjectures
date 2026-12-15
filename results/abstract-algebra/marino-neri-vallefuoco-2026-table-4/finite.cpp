// Finite cases of the four covering-radius questions. Compile as C++17.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

using V = array<int, 6>;
int q, addt[18][18], mult[18][18], neg[18], invv[18];
int a(int x, int y) { return addt[x][y]; }
int m(int x, int y) { return mult[x][y]; }
int sub(int x, int y) { return a(x, neg[y]); }
int power(int x, int n) {
    int v = 1;
    while (n--)
        v *= x;
    return v;
}
void field(int base) {
    q = base;
    for (int x = 0; x < q; x++)
        for (int y = 0; y < q; y++) {
            addt[x][y] = q == 4 ? x ^ y : (x + y) % q;
            // GF(4) uses z^2=z+1.
            int u = (x & 1) * (y & 1), v = (x >> 1) * (y >> 1);
            int w = (x & 1) * (y >> 1) + (y & 1) * (x >> 1);
            mult[x][y] = q == 4 ? (u ^ v) + 2 * ((v + w) & 1) : x * y % q;
            if (!a(x, y))
                neg[x] = y;
            if (m(x, y) == 1)
                invv[x] = y;
        }
    for (int x = 1; x < q; x++)
        assert(m(x, invv[x]) == 1 && a(x, neg[x]) == 0);
}
V unpack(int n) {
    V x{};
    for (int &t : x) {
        t = n % q;
        n /= q;
    }
    return x;
}
int pack(V x) {
    int n = 0;
    for (int i = 5; i >= 0; i--)
        n = q * n + x[i];
    return n;
}
V unit(int i) {
    V x{};
    x[i] = 1;
    return x;
}
V plusv(V x, int c, const V &y) {
    for (int i = 0; i < 6; i++)
        x[i] = a(x[i], m(c, y[i]));
    return x;
}
V minusv(V x, V y) { return plusv(x, neg[1], y); }
int dot(V x, V y) {
    int s = 0;
    for (int i = 0; i < 6; i++)
        s = a(s, m(x[i], y[i]));
    return s;
}
int matrixRank(vector<V> rows) {
    int h = 0;
    for (int j = 0; j < 6; j++) {
        int i = h;
        while (i < (int)rows.size() && !rows[i][j])
            i++;
        if (i == (int)rows.size())
            continue;
        swap(rows[i], rows[h]);
        for (int l = h + 1; l < (int)rows.size(); l++)
            if (rows[l][j])
                rows[l] = plusv(rows[l], neg[m(rows[l][j], invv[rows[h][j]])], rows[h]);
        h++;
    }
    return h;
}
vector<V> points(int n) {
    vector<V> ans;
    for (int i = 1; i < power(q, n); i++) {
        V x = unpack(i);
        if (*find_if(x.begin(), x.end(), [](int j) { return j != 0; }) == 1)
            ans.push_back(x);
    }
    return ans;
}
using Plane = array<V, 2>;
vector<Plane> planes(int lo, int n) {
    vector<Plane> ans;
    for (int i = lo; i < n; i++)
        for (int j = i + 1; j < n; j++) {
            int count = power(q, (n - 2 - i) + (n - 1 - j));
            for (int t = 0; t < count; t++) {
                int u = t;
                V x = unit(i), y = unit(j);
                for (int k = i + 1; k < n; k++)
                    if (k != j) {
                        x[k] = u % q;
                        u /= q;
                    }
                for (int k = j + 1; k < n; k++) {
                    y[k] = u % q;
                    u /= q;
                }
                ans.push_back({x, y});
            }
        }
    return ans;
}

// A monic polynomial is stored without the leading term.
V F;
bool irreducible(V f, int n) {
    for (int d = 1; d <= n / 2; d++)
        for (int i = 0; i < power(q, d); i++) {
            V g = unpack(i);
            int rem[7] = {};
            copy_n(f.begin(), n, rem);
            rem[n] = 1;
            for (int j = n; j >= d; j--)
                for (int l = 0; l < d; l++)
                    rem[j - d + l] = sub(rem[j - d + l], m(rem[j], g[l]));
            if (all_of(rem, rem + d, [](int x) { return x == 0; }))
                return false;
        }
    return true;
}
void choosePoly(int n) {
    for (int i = 1; i < power(q, n); i++)
        if (irreducible(F = unpack(i), n))
            return;
    assert(false);
}
V ztimes(V x, int n = 6) {
    int t = x[n - 1];
    for (int j = n - 1; j >= 0; j--)
        x[j] = sub(j ? x[j - 1] : 0, m(F[j], t));
    return x;
}
V prod(V x, V y, int n = 6) {
    V s{};
    for (int i = 0; i < n; i++) {
        s = plusv(s, y[i], x);
        x = ztimes(x, n);
    }
    return s;
}
V expv(V x, int e, int n = 6) {
    V s = unit(0);
    for (; e; e >>= 1, x = prod(x, x, n))
        if (e & 1)
            s = prod(s, x, n);
    return s;
}

// Three prescribed dimensions. Scale V to contain 1 and use a basis
// 1,x,y. Test value pairs f(x),f(y) against all planes in V.
void rectangular() {
    choosePoly(6);
    auto pairs = planes(0, 3);
    int nv = 0;
    for (auto basis : planes(1, 6)) {
        V x = basis[0], y = basis[1];
        bool done = false;
        for (auto w : points(5)) {
            V z = ztimes(w); // W=<1,z>.
            struct Test {
                V l, r;
                vector<V> rows;
                int dim;
            };
            vector<Test> tests;
            for (auto [c, d] : pairs) {
                auto coord = [&](V u) {
                    return plusv(plusv(plusv({}, u[0], unit(0)), u[1], x), u[2], y);
                };
                V v = coord(c), u = coord(d);
                vector<V> rows = {v, u, prod(v, z), prod(u, z)};
                tests.push_back({plusv(plusv({}, c[1], u), neg[d[1]], v),
                                 plusv(plusv({}, c[2], u), neg[d[2]], v), rows,
                                 matrixRank(rows)});
            }
            // Try deterministic witnesses. Failure to find one stops the check.
            unsigned seed = 1234567;
            auto next = [&]() {
                seed = 1664525u * seed + 1013904223u;
                return unpack((seed >> 8) % power(q, 6));
            };
            for (int j = 0; j < 96 && !done; j++) {
                V b = next(), c = next();
                bool good = true;
                for (auto &t : tests) {
                    auto M = t.rows;
                    M.push_back(plusv(prod(b, t.l), 1, prod(c, t.r)));
                    if (matrixRank(M) == t.dim) {
                        good = false;
                        break;
                    }
                }
                done = good;
            }
            if (done)
                break;
        }
        assert(done);
        nv++;
    }
    cout << "rectangular q=" << q << " normalized V=" << nv << endl;
}

// In the ratio-three case take J=GF(q^3), W=ker(trace), V=J+k beta.
// Before radical normalization beta is arbitrary outside J.
void cubic() {
    choosePoly(3);
    int n = power(q, 3);
    vector<int> tr(n);
    vector<V> vals(n);
    for (int i = 0; i < n; i++) {
        V x = vals[i] = unpack(i);
        V t = plusv(plusv(x, 1, expv(x, q, 3)), 1, expv(x, q * q, 3));
        assert(pack(t) < q);
        tr[i] = t[0];
    }
    vector<V> iv(n);
    for (int i = 1; i < n; i++)
        iv[i] = expv(vals[i], n - 2, 3);
    V M = a(1, 1) ? V{} : unit(0), L{};
    auto pol = [&](V u) { return prod(u, plusv(u, 1, M), 3); };
    for (int i = 1; i < n; i++) {
        bool hit = false;
        for (auto u : vals)
            if (pol(u) == vals[i])
                hit = true;
        if (!hit) {
            L = vals[i];
            break;
        }
    }
    assert(L != V{});
    vector<V> traces(n);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < 3; j++)
            traces[i][j] = tr[pack(prod(vals[i], unit(j), 3))];
    struct Case {
        int x, u;
        V factor;
    };
    vector<Case> tests;
    for (auto x : points(3)) {
        int pivot = find(x.begin(), x.end(), 1) - x.begin();
        for (auto u : vals)
            if (!u[pivot])
                tests.push_back({pack(x), pack(u),
                                 traces[pack(prod(minusv(pol(u), L), iv[pack(x)], 3))]});
    }
    auto maps = points(6);
    int checked = 0;
    for (auto p : maps) {
        V b = {p[0], p[1], p[2]}, c = {p[3], p[4], p[5]};
        if (matrixRank({b, c, minusv(prod(unit(1), c, 3), prod(unit(2), b, 3))}) < 3)
            continue;
        checked++;
        vector<V> g(n);
        vector<int> diag(n);
        for (int i = 0; i < n; i++) {
            g[i] = plusv(plusv({}, vals[i][1], b), vals[i][2], c);
            diag[i] = dot(traces[pack(plusv(vals[i], 1, M))], g[i]);
        }
        // Every l and P_0 must give a simultaneous solution. The
        // formulas here do not assume that tr(g(u)) vanishes.
        vector<unsigned> masks(n);
        for (auto [i, j, fac] : tests) {
            int ell = sub(dot(traces[i], g[j]), dot(traces[j], g[i]));
            int rhs = sub(diag[j], dot(fac, g[i]));
            for (int h = 0; h < n; h++)
                if (dot(vals[h], vals[i]) == neg[ell]) {
                    int P = a(dot(vals[h], vals[j]), rhs);
                    masks[h] |= 1u << P;
                }
        }
        for (unsigned mask : masks)
            assert(mask == (1u << q) - 1);
    }
    assert(checked);
    cout << "degree three q=" << q << " projective maps=" << checked << endl;
}
// Degree-six case: B has three rows, each with three entries.
// Each row determines the top three coefficients of f(z^(i+1)).
using Matrix = array<V, 3>;
vector<Plane> allPlanes;
long long tested = 0;
void exclude(Matrix B, int theta) {
    V f[4] = {};
    for (int i = 0; i < 3; i++) {
        V h = ztimes(f[i]), row = B[i];
        f[i + 1][5] = a(h[5], row[0]);
        f[i + 1][4] = a(h[4], a(row[1], m(F[5], row[0])));
        f[i + 1][3] = a(h[3], a(row[2], a(m(F[5], row[1]), m(F[4], row[0]))));
    }
    f[3][2] = theta;
    for (int i = 0; i < 3; i++) {
        auto g = minusv(f[i + 1], ztimes(f[i]));
        for (int j = 0; j < 3; j++) {
            assert(g[5] == B[i][j]);
            g = ztimes(g);
        }
    }
    auto image = [&](V x) {
        V out{};
        for (int i = 1; i < 4; i++)
            out = plusv(out, x[i], f[i]);
        return out;
    };
    tested++;
    for (auto plane : allPlanes) {
        V x = plane[0], y = plane[1];
        V h = minusv(prod(y, image(x)), prod(x, image(y)));
        if (h[5])
            continue;
        vector<V> span = {x, y, ztimes(x), ztimes(y)};
        int r = matrixRank(span);
        span.push_back(h);
        if (matrixRank(span) == r)
            return;
    }
    cerr << "Unexpected avoidance map q=" << q << " polynomial=" << pack(F)
         << " theta=" << theta << endl;
    assert(false);
}
bool necessary(Matrix B, const vector<V> &dirs) {
    // For every u, restriction B|uP_1 must be singular.
    for (V u : dirs) {
        V v = {0, u[0], u[1]};
        V p = plusv(plusv({}, u[0], B[0]), u[1], B[1]);
        V t = plusv(plusv({}, u[0], B[1]), u[1], B[2]);
        if (m(dot(p, u), dot(t, v)) != m(dot(p, v), dot(t, u)))
            return false;
    }
    return true;
}
void tinySextic() {
    vector<Matrix> candidates;
    auto dirs = points(2);
    for (auto first : points(3))
        for (int j = 1; j < power(q, 3); j++)
            for (int k = 1; k < power(q, 3); k++) {
                Matrix B = {first, unpack(j), unpack(k)};
                if (matrixRank({B[0], B[1], B[2]}) == 3 && necessary(B, dirs))
                    candidates.push_back(B);
            }
    int polys = 0;
    for (int i = 1; i < power(q, 6); i++) {
        F = unpack(i);
        if (!irreducible(F, 6))
            continue;
        polys++;
        for (auto B : candidates)
            for (int t = 0; t < q; t++)
                exclude(B, t);
    }
    assert(polys == (power(q, 6) - power(q, 3) - q * q + q) / 6);
    cout << "degree six q=" << q << " sextics=" << polys
         << " projective B=" << candidates.size() << " maps tested=" << tested << endl;
}
int normForm(int u, int v) {
    // Norm(u+v*z) = (-v)^6 F(-u/v), with the evident value at v=0.
    int p = 1, h = 1;
    for (int i = 5; i >= 0; i--) {
        p = m(p, neg[v]);
        h = a(m(h, u), m(F[i], p));
    }
    return h;
}
void nonscalar() {
    // In the basis (P(u),u) choose trace 1 by scalar normalization of P.
    // Its matrix is then [[1,1],[b,0]].
    auto dirs = points(2);
    int count = 0;
    for (int b = 1; b < q; b++) {
        int delta3 = neg[m(m(b, b), b)];
        Matrix B = {V{m(b, b), 0, neg[b]}, V{neg[b], 0, 0}, V{sub(1, b), 1, 1}};
        assert(matrixRank({B[0], B[1], B[2]}) == 3 && necessary(B, dirs));
        for (int i = 0; i < power(q, 5); i++) {
            F = unpack(i * q + invv[delta3]);
            bool ok = true;
            for (V d : dirs) {
                int x = d[0], y = d[1], u = a(x, y), v = m(b, x);
                if (m(x, v) != m(y, u) && normForm(u, v) != m(delta3, normForm(x, y))) {
                    ok = false;
                    break;
                }
            }
            if (!ok || !irreducible(F, 6))
                continue;
            count++;
            for (int t = 0; t < q; t++)
                exclude(B, t);
        }
    }
    cout << "degree six q=" << q << " nonscalar normalized cases after norm test=" << count
         << " maps tested=" << tested << endl;
}
void scalar() {
    int two = a(1, 1);
    Matrix B = {V{0, 0, two}, V{0, neg[1], 0}, V{two, 0, 0}};
    vector<bool> square(q, false);
    for (int i = 0; i < q; i++)
        square[m(i, i)] = true;
    int ns = find(square.begin(), square.end(), false) - square.begin();
    int total = 0;
    // These are primes >=5. Translation clears F5 and scaling gives
    // F4 equal to 0,1 or a fixed nonsquare.
    for (int c : {0, 1, ns})
        for (int low = 1; low < power(q, 4); low++) {
            F = unpack(low);
            F[4] = c;
            if (!F[0])
                continue;
            total++;
            int H[18], D[18];
            for (int r = 0; r < q; r++) {
                H[r] = neg[(F[3] + 2 * r * F[4] + 10 * r * r * r) % q];
                D[r] = m(8 % q, normForm(r, 1));
            }
            for (int t = 0; t < q; t++) {
                bool ok = true;
                for (int r = 0; r < q; r++) {
                    int h = a(t, H[r]);
                    if (square[a(m(h, h), D[r])]) {
                        ok = false;
                        break;
                    }
                }
                if (ok && irreducible(F, 6))
                    exclude(B, t);
            }
        }
    cout << "degree six q=" << q << " scalar polynomials before filters=" << total
         << " maps tested after filters=" << tested << endl;
}
int main() {
    for (int p : {2, 3, 4, 5, 7, 11, 13, 17}) {
        field(p);
        if (q <= 3)
            rectangular();
        if (q <= 5)
            cubic();
        if (q <= 7)
            allPlanes = planes(0, 4);
        // For the larger primes only the scalar case needs checking.
        tested = 0;
        if (q <= 3)
            tinySextic();
        if (q >= 4 && q <= 7)
            nonscalar();
        tested = 0;
        if (q >= 5) {
            if (q > 7)
                allPlanes = planes(0, 4);
            scalar();
        }
    }
}
