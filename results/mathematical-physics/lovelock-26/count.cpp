// Coefficient extraction over vertex-permutation cycles. Requires GMP.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <unordered_map>
#include <vector>
#include <gmpxx.h>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using Z = mpz_class;
using W = unsigned long;
static_assert(sizeof(W) >= 8);
W times(W a, W b) {
    W c;
    if (__builtin_mul_overflow(a, b, &c)) abort();
    return c;
}
W choose(int n, int k) {
    if (k < 0 || k > n) return 0;
    W r = 1;
    for (int j=1; j<=min(k,n-k); ++j) r = times(r,n+1-j)/j;
    return r;
}
W multi(int n, int k) { return !n ? (k==0) : choose(n+k-1,k); }
using State = basic_string<char16_t>;
int len(int x) { return x>>6; }
int deg(int x) { return x&63; }
int tag(int a, int d) { assert(d>=0 && d<64); return 64*a+d; }
struct Solver {
    string model;
    bool repeated, diagonal;
    int degree=-1;
    unordered_map<State,Z> memo;
    explicit Solver(string m): model(m), repeated(m=="parallel" || m=="both"),
        diagonal(m=="binary" || m=="both") {}
    W cross(int g, int t) const {
        return repeated ? multi(g,t) : choose(g,t);
    }
    // A group consists of distinct cycles with the same length and residual degree.
    void expand(const State &s, State &next, size_t i, int left, int a,
                int budget, int t, W weight, Z &out) {
        if (budget==0 || i==s.size()) {
            W c=(budget==0);
            if (c) {
                State child=next;
                if (left) child.append(left,s[i]);
                child.append(s,i+!!left,State::npos);
                out += count(child)*times(c,weight);
            }
            return;
        }
        int b=len(s[i])%64, d=deg(s[i]), g=gcd(a,b);
        if (!left) {
            size_t j=i;
            while (j<s.size() && s[j]==s[i]) ++j;
            left=int(j-i);
            i=j-1;
            t=min(budget/(b/g),d/(a/g));
            if (!repeated) t=min(t,g);
        }
        size_t k=next.size();
        W power=1;
        int cost=t*(b/g), rem=d-t*(a/g);
        W edge=cross(g,t);
        for (int m=0;m<=left && m*cost<=budget;++m) {
            if (m) {
                power=times(power,edge);
                if (rem || len(s[i])>64) next.push_back(tag(len(s[i]),rem));
            }
            if (t==0 && m<left) continue;
            W f=times(weight,times(choose(left,m),power));
            int r=budget-m*cost;
            if (m==left) expand(s,next,i+1,0,a,r,0,f,out);
            else expand(s,next,i,left-m,a,r,t-1,f,out);
        }
        next.resize(k);
    }
    Z count(State s) {
        // A length code a+64 marks a column cycle whose row cycle is pending.
        if (s.empty()) return 1;
        sort(s.begin(),s.end());
        auto it=memo.find(s);
        if (it!=memo.end()) return it->second;
        if (len(s.back())<64) return 0;
        int a=len(s.back())-64, r=deg(s.back());
        State rest=s;
        rest.pop_back();
        Z out=0;
        for (int j=0;j<=min(r,degree);++j) {
            W coeff=cross(a-!diagonal,j);
            if (!coeff) continue;
            State next;
            if (r>j) next.push_back(tag(a,r-j));
            expand(rest,next,0,0,a,degree-j,0,coeff,out);
        }
        memo.emplace(s,out);
        return out;
    }
};
void partitions(int rem, int hi, vector<int> &p, Z z, int same, int k, int legs, Solver &f, Z &sum, const Z &fac) {
    if (rem) {
        for (int i=min(rem,hi);i>=1;--i) {
            int m=(i==hi ? same+1 : 1);
            p.push_back(i);
            partitions(rem-i,i,p,z*(i*m),m,k,legs,f,sum,fac);
            p.pop_back();
        }
        return;
    }
    State s;
    for (int a:p) s.push_back(tag(a+64,k));

    Z fixed=f.count(s);
    assert(fac%z==0);
    sum+=fixed*(fac/z);
    if (p.empty()) cout<<'-';
    for (size_t j=0;j<p.size();++j) cout<<(j?",":"")<<p[j];
    cout<<" "<<fixed<<"\n";
}
int main(int argc,char **argv) {
    assert(argc>=2);
    Solver f(argv[1]);
    assert(f.model=="directed" || f.model=="binary" || f.model=="parallel" || f.model=="both");
    int n,k,legs;
    while (cin>>n>>k>>legs) {
        assert(0<=n && n<=50 && 0<=k && k<=20 && legs==0);
        if(k!=f.degree) { f.memo.clear(); f.degree=k; }
        Z fac=1, sum=0;
        for(int i=1;i<=n;++i) fac*=i;
        vector<int> p;
        cout<<"Case "<<n<<" "<<k<<" "<<legs<<"\n";
        partitions(n,n+1,p,1,0,k,legs,f,sum,fac);
        assert(sum%fac==0);
        cout<<"Total "<<sum/fac<<endl;
        if (argc>2) cerr<<n<<' '<<k<<' '<<legs<<" result "<<sum/fac<<" states "<<f.memo.size()<<"\n";
    }
    assert(cin.eof());
}
