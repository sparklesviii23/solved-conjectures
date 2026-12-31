// Whole-plane periodic points of H(x,y) = (1-7x^2/5+y, 3x/10).
// Dyadic interval Newton with a cyclic tridiagonal solve. C++20.
// All proof decisions are integer comparisons. A floating square root
// only proposes an integer, which is checked and corrected exactly.
#include <cstdint>
#include <cstdlib>
#include <cstdio>
#include <cmath>
#include <algorithm>
#include <array>
#include <bit>
using namespace std;
using Z = int64_t;
using W = __int128;
using Set = uint64_t;
constexpr int S = 46, MAXP = 42;
constexpr Z Q = Z(1) << S, CAP = Z(1) << 60;
struct I { Z l,h; };
using Box = array<I,MAXP>;
int p;
long long visits, solves, rejected, pruned, strict, ties, singular;
[[noreturn]] void fail(const char *s) {
    fprintf(stderr, "ERROR %s after %lld nodes\n",s,visits);
    exit(2);
}
Z down(Z a,Z b) { return a>=0 ? a/b : -1-((-1-a)/b); }
Z up(Z a,Z b) { return -down(-a,b); }
W sq(Z x) { return W(x)*x; }
Z floor_root14(W v) {
    // Requires 0 < v < 64Q^2. The result is floor(sqrt(v/14)).
    if(v<=0 || v>=64*W(Q)*Q) fail("sqrt argument");
    double r=sqrt(double(v)/14.0);
    if(!(r>=0 && r<4*Q)) fail("sqrt proposal");
    Z z=Z(r);
    while(14*sq(z)>v) --z;
    while(14*sq(z+1)<=v) ++z;
    return z;
}
Z ceil_root14(W v) {
    if(v==0) return 0;
    Z z=floor_root14(v);
    return z+(14*sq(z)<v);
}
int next_i(int i){return i+1==p?0:i+1;}
int prev_i(int i){return i==0?p-1:i-1;}
Set deps[MAXP];
bool intersect(I &x, I b) {
    x.l=max(x.l,b.l);
    x.h=min(x.h,b.h);
    return x.l<=x.h;
}
Z length(I x) { return x.h-x.l; }
bool contract(Box &x,Set todo) {
    // For a modest width improvement, or an already narrow interval,
    // defer refinement to interval Newton or a subsequent subdivision.
    // Remaining enclosures are safe even if the iteration stops early.
    auto narrow=[&](int i, I bounds) {
        I a=x[i];
        if(!intersect(x[i],bounds)) return false;
        if((length(a)>Q/16777216 && length(a)-length(x[i])>length(a)/12) ||
            (a.l<0 && a.h>0 && (x[i].l>=0 || x[i].h<=0))) todo |= deps[i];
        return true;
    };
    while(todo){
        int i=countr_zero(todo); todo &= todo-1;
        int j=prev_i(i), k=next_i(i);
        I a=x[i];
        W sl=(a.l>0?sq(a.l):a.h<0?sq(a.h):0);
        W sh=sq(max(-a.l,a.h));
        Z low=Z((14*sl)>>S), high=Z((14*sh+Q-1)>>S);
        if(!narrow(k,{down(10*Q+3*x[j].l-high,10),up(10*Q+3*x[j].h-low,10)})) return false;
        if(!narrow(j,{down(10*x[k].l-10*Q+low,3),up(10*x[k].h-10*Q+high,3)})) return false;
        Z nl=10*Q-10*x[k].h+3*x[j].l, nh=10*Q-10*x[k].l+3*x[j].h;
        if(nh<0) return false;
        Z h=ceil_root14(W(nh)*Q);
        Z l=nl>0 && (a.l>=0 || a.h<=0)?floor_root14(W(nl)*Q):0;
        if(!narrow(i, {a.l>=0?l:-h,a.h<=0?-l:h})) return false;
    }
    return true;
}

// Interval arithmetic for linear solves. Overlarge intermediates or an
// interval pivot containing zero abandon this attempt and force subdivision.
struct Refine {};
I bound(W l,W h) {
    if(l < -CAP || h>CAP || h<l) throw Refine{};
    return {Z(l),Z(h)};
}
I val(Z n){return bound(W(n)*Q,W(n)*Q);}
I operator+(I a,I b){return bound(a.l+b.l,a.h+b.h);}
I operator-(I a,I b){return bound(a.l-b.h,a.h-b.l);}
I operator*(int n,I a){
    W l=W(n)*a.l,h=W(n)*a.h;
    return bound(min(l,h),max(l,h));
}
I quant(W l,W h,int shift){
    return bound(l>>shift,-((-h)>>shift));
}
I operator*(I a,I b){
    W ll=W(a.l)*b.l,lh=W(a.l)*b.h,hl=W(a.h)*b.l,hh=W(a.h)*b.h;
    return quant(min(min(ll,lh),min(hl,hh)),max(max(ll,lh),max(hl,hh)),S);
}
I reciprocal(I x) {
    if(x.l<=0 && x.h>=0) throw Refine{};
    if(x.h<0) return -1*reciprocal({-x.h,-x.l});
    W z=W(Q)*Q;
    return bound(z/x.h,(z+x.l-1)/x.l);
}
// Enclose y satisfying J(B)y = -F(m) for every choice of the diagonal
// in J(B), scaled by 2^scale to preserve fractional bits. Index zero
// in this solve is a local pivot choice, unrelated to the cycle's origin.
Box newton(const Box &x,Box &b,Z width,int rotation) {
    ++solves;
    int scale=clamp(int(countl_zero(uint64_t(width)))-21,0,36);
    int order[MAXP],origin=0;
    Z centre[MAXP];
    for(int i=0;i<p;i++){
        centre[i]=(x[i].l+x[i].h)>>1;
        Z halo=max(Z(16),length(x[i])/4);
        b[i]={x[i].l-halo,x[i].h+halo};
        if(abs(centre[i])<abs(centre[origin])) origin=i;
    }
    origin=(origin+rotation)%p;
    I d[MAXP],rhs[MAXP],t[MAXP],u[MAXP],v[MAXP];
    for(int i=0,k=origin;i<p;i++,k=next_i(k)){
        order[i]=k;
        d[i]=28*b[k];
        W z=W(10*Q-10*centre[next_i(k)]+3*centre[prev_i(k)])*Q-14*sq(centre[k]);
        rhs[i]=quant(z,z,S-scale);
    }
    // Eliminate y_{i-1}, retaining y_0. Row i then states
    // d_i y_i + t_i y_0 + 10 y_{i+1} = rhs_i.
    t[1]=val(-3);
    for(int i=1;i<p-1;i++){
        d[i]=reciprocal(d[i]);
        I h=3*d[i];
        t[i+1]=h*t[i];
        d[i+1]=d[i+1]+10*h;
        rhs[i+1]=rhs[i+1]+h*rhs[i];
    }
    t[p-1]=t[p-1]+val(10);
    d[p-1]=reciprocal(d[p-1]);
    // Backward pass obtains y_i = u_i - v_i y_0.
    u[p-1]=rhs[p-1]*d[p-1];
    v[p-1]=t[p-1]*d[p-1];
    for(int i=p-2;i>=1;i--){
        u[i]=(rhs[i]-10*u[i+1])*d[i];
        v[i]=(t[i]-10*v[i+1])*d[i];
    }
    I last=d[0]+3*v[p-1]-10*v[1];
    I y0=(rhs[0]+3*u[p-1]-10*u[1])*reciprocal(last);
    Box y{};
    for(int i=0;i<p;i++){
        I dy=i==0?y0:u[i]-v[i]*y0;
        int k=order[i];
        I step=quant(dy.l,dy.h,scale);
        y[k]={centre[k]+step.l,centre[k]+step.h};
    }
    return y;
}

void search(Box x, Box &cell, Set todo, int depth=0) {
    ++visits;
    if(depth>512) fail("excessive depth");
    if(!contract(x,todo)) return;
    for(int k=1;k<p;k++) if(x[0].h<x[k].l) {++pruned; return;}
    int split=-1;
    Z cut=0;
    // Test signs from the chosen origin, working forward only.
    for(int i=0;i<p;i++) if(x[i].l<0 && x[i].h>0) {split=i;break;}
    if(split<0) {
        for(int iter=0;;iter++) {
            Z w=0; split=0;
            for(int i=0;i<p;i++) if(length(x[i])>w){split=i;w=length(x[i]);}
            cut=(x[split].l+x[split].h)>>1;
            if(w>Q/128 || iter>=6) break;
            Box b,y;
            bool ok=false;
            for(int rot=0;rot<(w<=Q/1048576?p:1);rot++) {
                try { y=newton(x,b,w,rot); ok=true; break; }
                catch(const Refine&){ ++singular; }
            }
            if(!ok) break;
            bool interior=true,inside=true,dominates=true,dominated=false;
            Z w2=0;
            for(int i=0;i<p;i++) {
                if(!intersect(x[i],y[i])) return;
                w2=max(w2,length(x[i]));
                if(y[i].l<=cell[i].l || y[i].h>=cell[i].h) interior=false;
                if(y[i].l<b[i].l || y[i].h>b[i].h) inside=false;
                if(i && y[i].h>=y[0].l) dominates=false;
                if(i && y[i].l>y[0].h) dominated=true;
            }
            if(dominated) { ++rejected;return; }
            if(inside && interior && (dominates || w2<=4)){
                if(dominates) ++strict;
                else ++ties;
                return;
            }
            if(w2>w/2) {
                w=0;
                for(int i=0;i<p;i++) if(length(x[i])>w){split=i;w=length(x[i]);}
                cut=(x[split].l+x[split].h)>>1;
                break;
            }
        }
    }
    if(split<0 || cut<=x[split].l || cut>=x[split].h) fail("no strict split");
    I old=cell[split],a=x[split];
    cell[split].h=x[split].h=cut;
    search(x,cell,deps[split],depth+1);
    cell[split]={cut,old.h}; x[split]={cut,a.h};
    search(x,cell,deps[split],depth+1);
    cell[split]=old;
}
int main(int argc,char **argv){
    if(argc!=2) {fprintf(stderr,"usage: dyadic prime-period\n");return 2;}
    p=atoi(argv[1]);
    if(p<3 || p>MAXP) fail("period");
    for(int i=2;i<p;i++) if(p%i==0) fail("not prime");
    Box cell{};
    for(int i=0;i<p;i++){
        deps[i]=(Set(1)<<i)|(Set(1)<<prev_i(i))|(Set(1)<<next_i(i));
        cell[i]={-3*Q/2,3*Q/2};
    }
    search(cell,cell,(Set(1)<<p)-1);
    printf("period %d dyadic %d nodes %lld linear_steps %lld retries %lld pruned %lld rejected %lld strict %lld ties %lld\n",
           p,S,visits,solves,singular,pruned,rejected,strict,ties);
    if(ties!=2) fail("ties");
    return 0;
}
