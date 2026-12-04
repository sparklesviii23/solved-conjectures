// Specialized constructor: iterated truncations of uniform direct sums. Gaussian engine adapted from matroid02/search.cpp.
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstring>
#include <functional>
#include <iostream>
#include <numeric>
#include <random>
#include <sstream>
#include <stdexcept>
#include <tuple>
#include <vector>
#include <gmpxx.h>
using namespace std;
using Row=vector<int>;
const int P=32749;
static int inv[P];
int pop(int x){return __builtin_popcount((unsigned)x);}
struct M{
 int n=0,r;vector<int> rk,cl,index;vector<vector<int>> F;
 M(vector<pair<int,int>> blocks,int j):r(-j) {
   for(auto [z,c]: blocks){n+=z;r+=c;} if(n>18||r<2)throw runtime_error("constraint");
   int N=1<<n;rk.resize(N);cl.resize(N);index.resize(N);F.resize(r+1);
   for(int m=0;m<N;m++){int t=0,k=0;for(auto [z,c]:blocks){t+=min(c,pop((m>>k)&((1<<z)-1)));k+=z;} rk[m]=min(t,r);}
   for(int m=0;m<N;m++){int f=m;for(int a=0;a<n;a++)if(rk[m|1<<a]==rk[m])f|=1<<a;cl[m]=f;if(m==f){index[m]=F[rk[m]].size();F[rk[m]].push_back(m);}}
   assert((int)F[1].size()==n);
 }
};
struct ModSpace{
 int w;vector<Row>b;Row active;
 ModSpace(int w):w(w),b(w){}
 bool insert(Row &v){for(int i=0;i<w;i++)if(v[i]){if(b[i].empty()){
  int a=inv[v[i]];for(int j=i;j<w;j++)v[j]=v[j]*a%P;b[i]=move(v);active.push_back(i);return true;}
  int a=P-v[i];for(int j=i;j<w;j++)v[j]=(v[j]+a*b[i][j])%P;}
 return false;}
};
struct QSpace{
 using V=vector<mpz_class>;int w;vector<V>b;Row active;
 QSpace(int w):w(w),b(w){}
 static void prim(V &v,int start){mpz_class d=0;for(int j=start;j<(int)v.size()&&d!=1;j++)mpz_gcd(d.get_mpz_t(),d.get_mpz_t(),v[j].get_mpz_t());if(d>1)for(int j=start;j<(int)v.size();j++) mpz_divexact(v[j].get_mpz_t(),v[j].get_mpz_t(),d.get_mpz_t());}
 bool insert(V &v){for(int i=0;i<w;i++)if(v[i]!=0){if(b[i].empty()){prim(v,i);b[i]=move(v);active.push_back(i);return true;}
 mpz_class a=v[i],d=b[i][i];if(d!=1)for(int j=i;j<w;j++)v[j]*=d;for(int j=i;j<w;j++)mpz_submul(v[j].get_mpz_t(),a.get_mpz_t(),b[i][j].get_mpz_t());prim(v,i+1);}
 return false;}
};
template<class S,class V,bool rational> pair<Row,Row> compute(M&m){
 vector<S> h;Row h0,hb;
 for(int k=0;k<=m.r;k++){int i=m.r-k,w=m.F[i].size();S klass(w);
 // D-free columns are indicator vectors of full-rank joins with any rank-k flat.
 for(int y:m.F[k]){V v(w);for(int j=0;j<w;j++)v[j]=m.rk[y|m.F[i][j]]==m.r;klass.insert(v);if((int)klass.active.size()==w)break;}
 h0.push_back(klass.active.size());S enrich=move(klass);
 if(k>0&&(int)enrich.active.size()<w){
  S &prev=h.back();vector<Row> joins(w,Row(m.n,-1));Row size(w);long long denom=1;
  for(int j=0;j<w;j++){int x=m.F[i][j];size[j]=m.n-pop(x);denom=lcm(denom,(long long)size[j]);for(int a=0;a<m.n;a++)if(!(x>>a&1))joins[j][a]=m.index[m.cl[x|1<<a]];}
  // Enrich with prev basis for each generator; insert overwrites v by normalized or reduced copy.
  for(int idx:prev.active){const V&v=prev.b[idx];for(int a=-1;a<m.n;a++){
    V z(w);for(int j=0;j<w;j++)if(a<0){for(int y:joins[j])if(y>=0)z[j]+=v[y];
      if constexpr(rational) z[j]*=(long)(denom/size[j]);else z[j]=int(1LL*z[j]*inv[size[j]]%P);
    }else if(joins[j][a]>=0)z[j]=v[joins[j][a]];enrich.insert(z);if((int)enrich.active.size()==w)break;
   }if((int)enrich.active.size()==w)break;
  }
 }
 hb.push_back(enrich.active.size());h.push_back(move(enrich));
 }
 return {h0,hb};
}
string fmt(Row x){string s="";for(int a:x){if(!s.empty())s+=",";s+=to_string(a);}return s;}
int main(int argc,char**argv){
 inv[1]=1;for(int i=2;i<P;i++)inv[i]=P-(long long)(P/i)*inv[P%i]%P;
 int j=atoi(argv[1]); bool exact=(string(argv[2])=="Q"); vector<pair<int,int>>bs;
 for(int k=3;k+1<argc;k+=2)bs.emplace_back(atoi(argv[k]),atoi(argv[k+1]));
 M m(bs,j);Row a,b;if(exact)tie(a,b)=compute<QSpace,vector<mpz_class>,true>(m);else tie(a,b)=compute<ModSpace,Row,false>(m);Row d(m.r+1);
 for(int k=0;k<=m.r;k++)d[k]=b[k]-a[k];
 cout<<"T^"<<j<<"(";for(auto [n,r]:bs)cout<<r<<"/"<<n<<",";cout<<") H0="<<fmt(a)<<" Hb="<<fmt(b)<<" d="<<fmt(d)<<" "<<(exact?"overQ":"mod32749")<<"\n";
}
