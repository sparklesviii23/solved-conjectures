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
 int n,r;vector<int> rk,cl,index;vector<vector<int>> F;
 // columns are canonical GF(q)^r base-q encodings; uniform separately
 M(int q,int r0,Row cols):n(cols.size()),r(r0),rk(1<<n),cl(1<<n),index(1<<n),F(r+1){
  int N=1<<n;
  if(q==0){for(int m=0;m<N;m++)rk[m]=min(r,pop(m));}
  else if(q==2){vector<int> B(r);
   function<void(int,int,int)> recur=[&](int i,int mask,int h){
    if(i==n){rk[mask]=h;return;} int col=cols[i];recur(i+1, mask,h);
    for(int j=r-1;j>=0;j--)if((col>>j)&1){if(B[j])col^=B[j];else{B[j]=col;recur(i+1,mask+(1<<i),h+1);B[j]=0;return;}}
    recur(i+1,mask+(1<<i),h);};recur(0,0,0);
  }else if(q==3){vector<Row> B(r);vector<Row> col(n,Row(r));
   for(int i=0;i<n;i++){int x=cols[i];for(int j=0;j<r;j++){col[i][j]=x%3;x/=3;}}
   function<void(int,int,int)> recur=[&](int i,int mask,int h){
    if(i==n){rk[mask]=h;return;}recur(i+1,mask,h);
    Row v=col[i];for(int j=0;j<r;j++)if(v[j]){if(B[j].empty()){if(v[j]==2)for(int &x:v)x=x*2%3;B[j]=v;recur(i+1,mask+(1<<i),h+1);B[j].clear();return;}
    else{int k=3-v[j];for(int t=j;t<r;t++)v[t]=(v[t]+k*B[j][t])%3;}}
    recur(i+1,mask+(1<<i),h);};recur(0,0,0);
  }else throw runtime_error("field");
  assert(rk.back()==r);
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
int main(int argc,char **argv){if(argc<5){cerr<<"search q r n count [seed] [comma-cols] [exact]\n";return 1;}
 inv[1]=1;for(int i=2;i<P;i++)inv[i]=P-(long long)(P/i)*inv[P%i]%P;
 int q=atoi(argv[1]),r=atoi(argv[2]),n=atoi(argv[3]),count=atoi(argv[4]);unsigned seed=argc>=6?stoul(argv[5]):111;
 bool fixed=argc>=7&&argv[6][0]!='-'; bool exact=argc>=8&&string(argv[7])=="exact";
 if(n>=25||n<r||r<2)throw runtime_error("size");mt19937 gen(seed);
 for(int t=0;t<count;t++){Row cols(n);if(fixed){istringstream ss(argv[6]);string a;int j=0;while(getline(ss,a,','))cols.at(j++)=stoi(a);assert(j==n);}else if(q){int pow=1;for(int j=0;j<r;j++){cols[j]=pow;pow*=q;}for(int j=r;j<n;j++){int x;do{x=uniform_int_distribution<int>(1,pow-1)(gen);if(q==3){int v=x,y=0,m=1;while(v%3==0)v/=3;if(v%3==2){v=x;while(v){y+=((2*(v%3))%3)*m;v/=3;m*=3;}x=y;}}}while(find(cols.begin(),cols.begin()+j,x)!=cols.begin()+j);cols[j]=x;}}
 M m(q,r,cols);Row a,b;if(exact)tie(a,b)=compute<QSpace,vector<mpz_class>,true>(m);else tie(a,b)=compute<ModSpace,Row,false>(m);Row d(n+1);d.resize(r+1);
 bool down=false,dip=false;for(int j=0;j<=r;j++){d[j]=b[j]-a[j];if(j&&d[j]<d[j-1])down=true;if(j&&down&&d[j]>d[j-1])dip=true;}
 cout<<t<<" Q="<<q<<" rank="<<r<<" cols="<<fmt(cols)<<" classic="<<fmt(a)<<" enriched="<<fmt(b)<<" defect="<<fmt(d)<<" dip="<<dip<<" over="<<(exact?"Q":"32749")<<"\n"<<flush;
 }
}
