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
    bool repeated, oriented;
    unordered_map<State,Z> memo;
    explicit Solver(string m): model(m), repeated(m=="legs"), oriented(m=="orient") {}
    W internal(int a, int r) const {
        // Number of invariant internal choices with degree r at each vertex.
        int pairs=(a-1)/2;
        int types=pairs+1; // ordinary distances, including loops
        if (a%2) return r%2 ? 0 : multi(types,r/2);
        // The antipodal orbit contributes one degree per copy.
        return multi(types+1,r/2);
    }
    W cross(int g, int t) const {
        if (repeated) return multi(g,t);
        return times(choose(g,t),oriented ? 1UL<<t : 1);
    }
    // A group consists of distinct cycles with the same length and residual degree.
    void expand(const State &s, State &next, size_t i, int left, int a,
                int budget, int t, W weight, Z &out) {
        if (budget==0 || i==s.size()) {
            W c=internal(a,budget);
            if (c) {
                State child=next;
                if (left) child.append(left,s[i]);
                child.append(s,i+!!left,State::npos);
                out += count(child)*times(c,weight);
            }
            return;
        }
        int b=len(s[i]), d=deg(s[i]), g=gcd(a,b);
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
                if (rem) next.push_back(tag(b,rem));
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
        if (s.empty()) return 1;
        sort(s.begin(),s.end());
        auto it=memo.find(s);
        if (it!=memo.end()) return it->second;
        int a=len(s.back()), r=deg(s.back());
        if (!repeated) {
            int total=0;
            for (int x:s) total+=len(x);
            int cap=total-1+(model=="half" || model=="dual");
            for (int x:s) if (deg(x)>cap) return 0;
        }
        State next;
        Z out=0;
        int root=s.back();
        s.pop_back();
        expand(s,next,0,0,a,r,0,1,out);
        s.push_back(root);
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
    if (k) for (int a:p) s.push_back(tag(a,k));
    for (int j=0;j<legs;++j) s.push_back(tag(1,1));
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
    assert(f.model=="legs");
    int n,k,legs;
    while (cin>>n>>k>>legs) {
        assert(0<=n && n<=50 && 0<=k && k<=32 && (legs==0 || (legs==2 && f.model=="legs")));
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
