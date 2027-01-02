// Verify the three graph inequalities in angles6.md by exact polarization.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>

using I = std::int64_t;
using Wide = __int128;
using Point = std::array<I,6>;
using Simplex = std::array<Point,6>;
// All simplex vertices are stored multiplied by M. Coefficients by N.
constexpr I M = 20LL << 16, N = 1000, B = 580, G = 434;
int edge[6][6];
int graphs = 0, calls = 0, leaves = 0, max_depth = 0;

I neighbors(int i, const Point& a) {
    I r = 0;
    for (int j=0; j<6; ++j) if (edge[i][j]) r += a[j];
    return r;
}

// Strict violation of the linear bound at all vertices.
bool line(int i, const Simplex& v) {
    for (auto& a : v)
        if (N*a[i] + (N-B)*neighbors(i,a) <= N*M) return false;
    return true;
}

// The symmetric polarization of the quadratic bound, times 2 N M^2.
I polarized(int i, const Point& a, const Point& b) {
    I s = B*M*(neighbors(i,a) + neighbors(i,b));
    for (int j=0; j<6; ++j) if (j!=i && !edge[i][j])
        for (int k=0; k<j; ++k) if (k!=i && !edge[i][k])
            s += (edge[j][k] ? B : G)*(a[j]*b[k]+a[k]*b[j]);
    return s;
}

bool quadratic(int i, const Simplex& v) {
    for (int j=5; j>=0; --j)
        for (int k=j; k>=0; --k)
            if (polarized(i,v[j],v[k]) >= 2*N*M*M) return false;
    return true;
}

// The symmetric polarization of the global bound, times 6 N M^3.
Wide polarized(const Point& a, const Point& b, const Point& c) {
    Wide s = 0;
    for (int i=0; i<6; ++i)
        for (int j=0; j<i; ++j) {
            if (edge[i][j]) {
                s += Wide(B)*M*(a[i]*b[j]+a[j]*b[i]+a[i]*c[j]+a[j]*c[i]
                               +b[i]*c[j]+b[j]*c[i]);
                continue;
            }
            for (int k=0; k<j; ++k) if (!edge[j][k] && !edge[i][k]) {
                s += Wide(G)*(Wide(a[i])*(b[j]*c[k]+b[k]*c[j])
                             +Wide(a[j])*(b[i]*c[k]+b[k]*c[i])
                             +Wide(a[k])*(b[j]*c[i]+b[i]*c[j]));
            }
        }
    return s;
}

bool cubic(const Simplex& v) {
    for (int i=5; i>=0; --i)
        for (int j=i; j>=0; --j)
            for (int k=j; k>=0; --k)
                if (polarized(v[i],v[j],v[k]) >= Wide(6)*N*M*M*M)
                    return false;
    return true;
}

void visit(const Simplex& v, int depth) {
    ++calls;
    max_depth = std::max(max_depth,depth);
    for (int i=0; i<6; ++i) if (line(i,v) || quadratic(i,v)) {
        ++leaves; return;
    }
    if (cubic(v)) { ++leaves; return; }
    I longest = 0;
    int x=-1,y=-1;
    for (int i=0; i<6; ++i) for (int j=0; j<i; ++j) {
        I norm = 0;
        for (int k=0; k<6; ++k) {
            I d = v[i][k]-v[j][k];
            norm += d*d;
        }
        if (norm>longest) { longest=norm; x=i; y=j; }
    }
    assert(x>=0 && depth<50);
    Simplex left=v, right=v;
    for (int k=0; k<6; ++k) {
        I sum = v[x][k]+v[y][k];
        assert(sum%2==0);
        left[x][k] = right[y][k] = sum/2;
    }
    visit(left,depth+1);
    visit(right,depth+1);
}

int main() {
    Simplex v{};
    for (int i=0; i<6; ++i) for (int j=0; j<=i; ++j)
        v[i][j] = 3*M/(i+1);
    for (int mask=0; mask<(1<<15); ++mask) {
        int n=0, p=0;
        for (int i=0; i<6; ++i) for (int j=0; j<i; ++j) {
            edge[i][j] = edge[j][i] = (mask>>p++)&1;
            n += edge[i][j];
        }
        if (n>=2) { visit(v,0); ++graphs; }
    }
    assert(graphs==32752 && 2*leaves==calls+graphs);
    std::cout << graphs << " angular graphs, " << leaves
              << " simplices, maximum depth " << max_depth << "\n";
}
