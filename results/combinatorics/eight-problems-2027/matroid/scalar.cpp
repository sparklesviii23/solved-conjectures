#include <cassert>
#include <cstdio>
#include <cstdint>
#include <algorithm>
#include <array>
#include <numeric>
#include <cstdlib>
using namespace std;
#ifndef RR
#define RR 9
#endif
constexpr int R=RR,N=1<<R, W=N/64;
static_assert(R>=6 && R<=9);

// An ordinary support or subset of candidate column vectors.
struct Set {
 array<uint64_t,W> a{};
 void add(int x){a[x>>6]|=1ull<<(x&63);}
 void del(int x){a[x>>6]&=~(1ull<<(x&63));}
 bool has(int x) const{return (a[x>>6]>>(x&63))&1;}
 int first() const{for(int j=0;j<W;j++) if(a[j]) return j*64+__builtin_ctzll(a[j]);return -1;}
 int count() const{int n=0;for(auto u:a)n+=__builtin_popcountll(u);return n;}
 Set& operator |=(const Set& o){for(int j=0;j<W;j++)a[j]|=o.a[j];return *this;}
 Set operator &(const Set &o)const{Set t;for(int j=0;j<W;j++)t.a[j]=a[j]&o.a[j];return t;}
 Set operator -(const Set &o)const{Set t;for(int j=0;j<W;j++)t.a[j]=a[j]&~o.a[j];return t;}
};
Set mask[N],orbit[N],mandatory;
int col[N],e,f;
uint64_t nodes=0,basecases=0;
int bit(int u,int v){return __builtin_parity(u&v);}

// Binary echelon basis with XOR-linear tags.
struct Span {
 int v[R]{},label[R]{};
 bool add(int x,int tag=0){while(x){int i=__builtin_ctz(x); if(!v[i]){v[i]=x;label[i]=tag;return true;}x^=v[i];tag^=label[i];}return false;}
 int get(int x)const{int val=0;while(x){int i=__builtin_ctz(x);if(!v[i])return -1;x^=v[i];val^=label[i];}return val;}
};

// Extend every selected independent (R-1)-set B by one vector.
// If B contains direction i in its span, C denotes the subset summing to i.
// An extension from another marked direction plus span(B-C) is forbidden:
// two disjoint subsets would represent different marked directions.
bool forbid(Set &cand,Set selected,Span sp,int *seq,int m,int end){
 if(m==R-1){
   int i=sp.get(e),j=sp.get(f),k=sp.get(e^f);
   if(i>=0&&j>=0)return true;
   int t=max({i,j,k});
   int a=i>=0?f:e,b=k>=0?f:(e^f);
   assert(t>0&&sp.get(a)<0&&sp.get(b)<0&&a!=b);
   int V[1<<R]; V[0]=0;int len=1;
   for(int l=0;l<m;l++) if(!(t>>l&1)){for(int q=0;q<len;q++)V[q+len]=V[q]^seq[l];len*=2;}
   for(int q=0;q<len;q++){int u=a^V[q],v=b^V[q];if(selected.has(u)||selected.has(v))return false;cand.del(u);cand.del(v);}
   return true;
 }
 for(int j=R-2-m;j<end;j++){
   Span s=sp;if(!s.add(col[j],1<<m))continue;
   seq[m]=col[j];if(!forbid(cand,selected,s,seq,m+1,j))return false;
 }
 return true;
}

// For each selected lower set compute its three classes of possible insertions.
// An uncovered class must be hit. Keep a shortest requirement for branching.
bool lower(Set &best,int &least,Set cand,Set selected,Span sp,int m,int end){
 if(m==R-2){
   int a=0,b=0;
   for(int j=0;j<R;j++){int t=sp.get(1<<j);a|=(t&1)<<j;b|=(t>>1)<<j;}
   Set req[]={mask[a]-mask[b],mask[b]-mask[a],mask[a]&mask[b]};
   for(auto m:req)if(!(selected&m).count()){
     Set z=cand&m;if(z.count()<least){least=z.count();best=z;if(!least)return false;}
   }
   return true;
 }
 for(int j=R-3-m;j<end;j++){
   Span s=sp;if(s.add(col[j]))if(!lower(best,least,cand,selected,s,m+1,j))return false;
 }
 return true;
}

// Exact rational row elimination. Compile with -ftrapv as in scalar.md.
struct Vec { long long c[R]{}; };
Vec bas[R];
Vec line(int x,int y){ Vec v; for(int j=0;j<R;j++)v.c[j]=((x>>j)&1)-((y>>j)&1);return v; }
bool zero(Vec v,bool store=false){
 for(int i=0;i<R;i++)if(v.c[i]){
   long long u=v.c[i],a=bas[i].c[i];
   if(!a){if(store)bas[i]=v;return false;}
   long long g=0; for(int j=i;j<R;j++){v.c[j]=v.c[j]*a-bas[i].c[j]*u;g=gcd(g,v.c[j]);}
   if(g>1)for(int j=i;j<R;j++)v.c[j]/=g;
 }
 return true;
}

// Necessary equations for deletion transfers in this ordinary basis.
// The three class totals are positive and cannot all be equal in a violation.
bool rootspan(int n,int e,int f,int *col){
 for(auto&v:bas)v=Vec();
 int A=e&~f,B=f&~e,C=e&f;
 for(int j=R;j<n;j++){
   int a=A&col[j],b=B&col[j],c=C&col[j];
   if(a)zero(line(b,c),true);
   if(b)zero(line(a,c),true);
   if(c)zero(line(a,b),true);
 }
 return zero(line(A,0))||zero(line(B,0))||zero(line(C,0))||(zero(line(A,B))&&zero(line(A,C)));
}

// Pivot from the present ordinary basis, updating all binary coordinates.
// The old basis vector takes the place of the entering vector in the list.
bool nearby(int n,int e,int f,int*ol,int depth){
 if(rootspan(n,e,f,ol))return true;
 if(depth<1)return false;
 int L[N];
 for(int x=R;x<n;x++)for(int y=ol[x];y;y&=y-1){
  int i=y&-y;int d=ol[x]^i;
  for(int j=R;j<n;j++) L[j]=ol[j]^((ol[j]&i)?d:0);
  L[x]=ol[x];
  if(nearby(n,e^((e&i)?d:0),f^((f&i)?d:0),L,depth-1))return true;
 }
 return false;
}

// All candidates for completing this support are in cand. The test
// requesting t hits from m candidates branches over m-t+1 first hits.
void dfs(Set selected,Set cand,int n){
 nodes++;
 if(nearby(n,e,f,col,1))return;
 if(n+cand.count()<2*R-2)return;
 int seq[R]; Span sp;
 auto apply=[&](int j){seq[0]=col[j];Span s;s.add(col[j],1);return forbid(cand,selected,s,seq,1,j);};
 if(n==R){for(int j=0;j<n;j++)if(!apply(j))return;}
 else if(!apply(n-1))return;
 int least=N;Set best;
 auto test=[&](Set wanted,int need)->bool{
  if(need<=0)return true;
  Set avail=cand&wanted;
  int b=avail.count()-need+1;
  if(b<least){least=b;best=avail;}
  return least>0;
 };
 if(!test(mandatory,1-(selected&mandatory).count()))return;
 for(int h=1;h<N;h++) if(bit(h,e)||bit(h,f))if(!test(mask[h],3-(selected&mask[h]).count()))return;
 sp.add(e,1);sp.add(f,2);if(!lower(best,least,cand,selected,sp,0,n))return;
 if(least==N){
  if(n>=2*R-2){
    if(nearby(n,e,f,col,3))return;
    printf("possible e=%d f=%d:",e,f);for(int j=0;j<n;j++)printf(" %d",col[j]);puts("");fflush(stdout);exit(1);
  }
  best=cand;least=cand.count()-(2*R-2-n)+1;
 }
 while(least-->0){
   int x=best.first();assert(x>=0);best.del(x);cand.del(x);
   Set sel=selected;sel.add(x);col[n]=x;
   dfs(sel,cand-orbit[x],n+1);
 }
}

// Distinct classes A and B have chosen representatives in their first
// coordinates. The final row is the inactive singleton-direction witness.
int main(){
 for(int h=1;h<N;h++)for(int x=1;x<N;x++)if(bit(x,h))mask[h].add(x);
 for(int A=1;A<R;A++)for(int B=A;B<R;B++)for(int C=1;A+B+C<R;C++){
   if(A+B<3||A+C<3||B+C<3)continue;
   int a=(1<<A)-1,b=((1<<B)-1)<<A,c=((1<<C)-1)<<(A+B);
   e=a^c; f=b^c;
   Set selected,cand;
   for(int x=0;x<N;x++){orbit[x]=Set();for(int y:{0,e,f,e^f})orbit[x].add(x^y);if(x)cand.add(x);}
   mandatory=mask[1]&mask[1<<A]&mask[1<<(R-1)];
   cand=cand-(mask[1<<(R-1)]&mask[1|(1<<A)]);
   cand=cand-orbit[0];
   for(int j=0;j<R;j++){col[j]=1<<j;selected.add(col[j]);cand=cand-orbit[col[j]];}
   basecases++;dfs(selected,cand,R);

 }
 printf("R=%d roots=%llu nodes=%llu\n",R,(unsigned long long)basecases,(unsigned long long)nodes);
}
