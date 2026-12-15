#include <algorithm>
#include <array>
#include <cassert>
#include <climits>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>

using namespace std;
using A = array<int, 6>;
int n, L;
A k, cnt, m, v[5], h;
int maxh, sgn;
// A positive top increases the indicated upper argument. A
// negative top decreases a lower argument. A negative bot
// decreases an upper argument. sign is the remaining scalar.
struct Choice {
  int top, bot, sign;
};
int C(int x, int y) {
  if (y > x || y < 0)
    return 0;
  int a = 1;
  for (int z = 0; z < y; z++)
    a = a * (x - z) / (z + 1);
  return a;
}
struct Record {
  int n, L, g, z, p, f, c, s, a;
  bool operator<(const Record &r) const {
    return tie(n, L, g, z, p, f, c, s, a) <
           tie(r.n, r.L, r.g, r.z, r.p, r.f, r.c, r.s, r.a);
  }
};
map<Record, long long> out;
// The paper uses d, L for n, L here. Active indices start at 1.
// g gives full gaps, z gives zero exponents, p gives a positive
// suffix. Output flag f=0 requires exactly n holes. Flag f=1
// allows extra holes. A cap or slack digit b<=4 means equality
// to b, while b>=5 means a lower bound 10-b.
void generate() {
  // cap either hits or exceeds highest variation, nonempty.
  for (int equal = 0; equal < (1 << n); equal++) {
    int cKey = 0;
    A cap{}, src{};
    bool ok = true;
    for (int j = 1; j <= n; j++) {
      bool hit = (equal >> (j - 1)) & 1;
      cap[j] = m[j] + (!hit);
      if (!cap[j])
        ok = false;
      cKey = 10 * cKey + (hit ? m[j] : -(m[j] + 1) + 10);
    }
    if (!ok)
      continue;
    bool terminal = false;
    for (int t = 0; t < L; t++) {
      terminal |= !k[t];
      if (k[t] && v[t][k[t]] >= cap[k[t]])
        ok = false;
      for (int j = 1; j <= n && (!k[t] || j < k[t]); j++)
        if (v[t][j] < cap[j])
          src[t] = j;
    }
    if (!ok)
      continue;
    for (int z = 0; z < (1 << n); z++) {
      // z set means zero baseline
      for (int g = 0; g < (1 << n); g++)
        for (int p = 0; p < 2; p++)
          for (int tight = 0; tight <= 1; tight++) {
            const int b = maxh + 1 - tight;
            Choice term[4][2] = {};
            bool good = true, used_tight = false;
            for (int t = 0; t < L && good; t++) {
              int j = src[(t + 1) % L], i = k[t];
              if (!i) {
                term[t][0] = {0, 0, (j == src[t])};
              } else {
                int lo = 0, hi = 0;
                for (int r = 1; r <= n; r++) {
                  bool full = (g >> (r - 1)) & 1;
                  bool pos = !((z >> (r - 1)) & 1) || v[t][r];
                  if (full && !lo && r <= i)
                    lo = -1;
                  if (!lo && (r == i || pos))
                    lo = r;
                  if (r > i && !hi) {
                    if (full)
                      hi = -1;
                    else if (pos)
                      hi = r;
                  }
                }
                if (!hi && p)
                  hi = -1;
                if (hi) {
                  if (hi > 0)
                    term[t][0] = {i, -hi, (j == hi) - (j == 0)};
                  if (lo > 0)
                    term[t][1] = {i, -lo, (j == 0) - (j == lo)};
                } else {
                  if (j == i)
                    term[t][0] = {0, 0, 1};
                  if (j == 0) {
                    if (h[t] == maxh)
                      used_tight = true;
                    if (h[t] == b)
                      term[t][1] = {0, 0, -1};
                    else
                      term[t][1] = {-i, 0, 1};
                  }
                }
              }
              for (auto &r : term[t])
                if (r.sign) {
                  for (int q = 1; q <= n; q++) {
                    int x = v[t][q] + int(r.top == q) - int(-r.bot == q);
                    int y = v[(t + 1) % L][q] - int(-r.top == q);
                    if (x < y || (y < 0 && (z >> (q - 1) & 1))) {
                      r.sign = 0;
                      break;
                    }
                  }
                }
              if (!term[t][0].sign && !term[t][1].sign)
                good = false;
            }
            if (!good)
              continue;
            if (!used_tight && tight)
              continue;
            int sKey = used_tight ? (tight ? maxh : 9 - maxh) : 10 - maxh;
            // tight=0 and used_tight false gives s>=maxh, convention sKey=10-s.
            A aa{};
            int count = 1;
            for (int q = 1; q <= n; q++)
              if (!(z >> (q - 1) & 1))
                count *= cnt[q] + 1;
            assert(count <= 16);
            int values[16] = {};
            for (int e = 0; e < count; e++) {
              int cur = e;
              for (int q = 1; q <= n; q++)
                if (!(z >> (q - 1) & 1)) {
                  aa[q] = 1 + cur % (cnt[q] + 1);
                  cur /= cnt[q] + 1;
                }
              int val = sgn;
              for (int t = 0; t < L; t++) {
                int S = 0;
                for (auto &r : term[t])
                  if (r.sign) {
                    int f = r.sign;
                    for (int q = 1; q <= n; q++) {
                      int x =
                          aa[q] + v[t][q] + int(r.top == q) - int(-r.bot == q);
                      int y = aa[q] + v[(t + 1) % L][q] - int(-r.top == q);
                      f *= C(x, y);
                    }
                    S += f;
                  }
                val *= S;
              }
              values[e] = val;
            }
            int stride = 1;
            for (int q = 1; q <= n; q++)
              if (!(z >> (q - 1) & 1)) {
                for (int rep = 0; rep < cnt[q]; rep++)
                  for (int e = count - 1; e >= 0; e--) {
                    int a = e / stride % (cnt[q] + 1);
                    if (a > rep)
                      values[e] -= values[e - stride];
                  }
                stride *= cnt[q] + 1;
              }
            for (int e = 0; e < count; e++)
              if (values[e]) {
                int cur = e, pa = 0;
                for (int q = 1; q <= n; q++) {
                  pa *= 10;
                  if (!(z >> (q - 1) & 1)) {
                    pa += cur % (cnt[q] + 1);
                    cur /= cnt[q] + 1;
                  }
                }
                out[{n, L, g, z, p, (terminal ? 0 : 1), cKey, sKey, pa}] +=
                    values[e];
              }
          }
    }
  }
}
void vary(int q, int t, int rem) {
  if (q > n) {
    maxh = 0;
    sgn = 1;
    for (int u = 0; u < L; u++) {
      h[u] = 0;
      for (int j = 1; j <= n; j++)
        h[u] += v[u][j];
      maxh = max(maxh, h[u]);
      if (h[u] % 2)
        sgn = -sgn;
    }
    generate();
    return;
  }
  if (t == 0) {
    // Distribute total potential increments as reductions at arbitrary steps.
    v[0][q] = 0;
  }
  if (t == L - 1) {
    int minv = 0, maxv = 0;
    for (int u = 0; u < L; u++) {
      minv = min(minv, v[u][q]);
      maxv = max(maxv, v[u][q]);
    }
    for (int u = 0; u < L; u++)
      v[u][q] -= minv;
    m[q] = maxv - minv;
    vary(q + 1, 0, cnt[q + 1]);
    for (int u = 0; u < L; u++)
      v[u][q] += minv;
    return;
  }
  for (int z = 0; z <= rem; z++) {
    v[t + 1][q] = v[t][q] + int(k[t] == q) - z;
    vary(q, t + 1, rem - z);
  }
}
void choices(int t) {
  if (t == L) {
    for (int q = 1; q <= n; q++)
      if (!cnt[q])
        return;
    vary(1, 0, cnt[1]);
    return;
  }
  for (int j = 0; j <= n; j++) {
    k[t] = j;
    cnt[j]++;
    choices(t + 1);
    cnt[j]--;
  }
}
// Exact integer grid. Read a sparse generating numerator from
// stdin. Divide by the common denominator by prefix summation.
// The axes are b_1,...,b_r,u,trace (second then fourth).
using I = long long;
void add(I &a, I b) {
  if ((b > 0 && a > LLONG_MAX - b) || (b < 0 && a < LLONG_MIN - b))
    throw overflow_error("grid addition");
  a += b;
}
void grid() {
  static_assert(sizeof(I) == 8);
  int r, N, U;
  cin >> r >> N >> U;
  assert(cin && r >= 1 && r <= 3 && N >= 10 && N < 100 && U >= 20 && U < 150);
  int size = 2 * U;
  for (int q = 0; q < r; q++)
    size *= N;
  vector<I> table(size);
  int i;
  I val;
  while (cin >> i >> val) {
    assert(0 <= i && i < size);
    add(table[i], val);
  }
  assert(cin.eof());
  for (int p = 0; p < size; p++)
    if ((p / 2) % U)
      add(table[p], table[p - 2]);
  int stride = 2 * U;
  for (int q = 0; q < r; q++) {
    for (int rep = 0; rep <= 5; rep++) {
      for (int start = 0; start < size; start += stride * N)
        for (int a = start + stride; a < start + stride * N; a += 2 * U) {
          int shift = rep ? 2 : 0;
          for (int p = a + shift; p < a + 2 * U; p++)
            add(table[p], table[p - stride - shift]);
        }
    }
    stride *= N;
  }
  cout.write(reinterpret_cast<const char *>(table.data()), size * sizeof(I));
}
int main(int argc, char **argv) {
  if (argc == 2 && string(argv[1]) == "grid") {
    grid();
    return 0;
  }
  for (L = 2; L <= 4; L += 2)
    for (n = 1; n <= L; n++) {
      choices(0);

      for (auto &kv : out) {
        auto &r = kv.first;
        long long c = kv.second;
        if (!c)
          continue;

        cout << r.n << ' ' << r.L << ' ' << r.g << ' ' << r.z << ' ' << r.p
             << ' ' << r.f << ' ' << r.c << ' ' << r.s << ' ' << r.a << ' ' << c
             << '\n';
      }
      out.clear();
    }
}
