#include <bits/stdc++.h>
using namespace std;
using V=array<long long,4>;
int n,t,B,stock,unit[4],m;
bool po;
vector<V> bundle;
vector<vector<int>> parts;
vector<int> len;
long long visits=0,leaves=0;
long long dot(V x,V y){return inner_product(x.begin(),x.end(),y.begin(),0LL);}
V sub(V x,V y){for(int i=0;i<4;i++)x[i]-=y[i];return x;}
V primitive(V x){
 long long d=0;for(auto a:x)d=gcd(a,d);
 if(d)for(auto &a:x)a/=d;
 return x;
}
V axis(int i){V x{};x[i]=1;return x;}
struct Cell {
 vector<V> rays,facets;
 V center{};
 void init(){
  center={};
  for(auto x:rays)for(int j=0;j<t;j++)center[j]+=x[j];
 }
 // 1 positive throughout the relative interior, -1 negative, 0 tied, 2 mixed
 int sign(V d) const{
  int a=0;
  for(auto x:rays){
   auto v=dot(x,d);
   if(v>0)a|=1;
   if(v<0)a|=2;
  }
  return (int[]){0,1,-1,2}[a];
 }
 Cell child(V d,int s) const{
  Cell c;
  c.facets=facets;c.facets.push_back(d);
  set<V> r;
  for(auto x:rays){
   auto a=dot(x,d);
   if(!a||s*a>0)r.insert(x);
   if(a<=0)continue;
   for(auto y:rays){
    auto b=dot(y,d);if(b>=0)continue;
    int rank=0;V prev{};
    for(auto h:facets)if(!dot(h,x)&&!dot(h,y)){
     if(rank==0)prev=h,rank++;
     else if(h!=prev){rank++;break;}
    }
    if(rank<t-2)continue;
    V z{};for(int i=0;i<t;i++)z[i]=a*y[i]-b*x[i];
    r.insert(primitive(z));
   }
  }
  c.rays.assign(r.begin(),r.end());assert(!r.empty());
  c.init();return c;
 }
};
vector<const Cell*> C;
int X[32],Y[32];
struct Split{int who=-1;V d{};};
Split conflict;
bool robust;
bool weak(int i,int a,int b){
 V d=sub(bundle[a],bundle[b]);
 if(!robust)return dot(C[i]->center,d)>=0;
 int s=C[i]->sign(d);
 return s==0||s==1;
}
bool envy(int i,int a,int b){
 for(int j=0;j<t;j++)if(bundle[b][j]&&!weak(i,a,b-unit[j]))return true;
 return false;
}
bool dominates(int i,int r,bool better){
 if(i==n)return !r&&better;
 for(int y:parts[r]){
  if(i==n-1&&y!=r)continue;
  if(!y||len[r-y]<n-i-1)continue;
  V d=sub(bundle[y],bundle[X[i]]);
  long long s=robust?C[i]->sign(d):dot(C[i]->center,d);
  if(s<0)continue;
  Y[i]=y;
  if(dominates(i+1,r-y,better||s>0))return true;
 }
 return false;
}
bool find_alloc(int i,int r){
 if(i==n)return !r&&(!po||!dominates(0,stock,false));
 for(int a:parts[r]){
  if(i==n-1&&a!=r)continue;
  if(!a||len[r-a]<n-i-1)continue;
  if(i&&C[i]==C[i-1]&&a<X[i-1])continue;
  bool bad=false;
  for(int j=0;j<i&&!bad;j++)bad=envy(i,a,X[j])||envy(j,X[j],a);
  if(bad)continue;
  X[i]=a;
  if(find_alloc(i+1,r-a))return true;
 }
 return false;
}
Split choose(){
 robust=false;
 if(!find_alloc(0,stock)){
  cout<<"COUNTEREXAMPLE\n";
  for(auto c:C){for(auto x:c->center)cout<<x<<" ";cout<<endl;}
  exit(2);
 }
 robust=true;
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(j!=i)
  for(int k=0;k<t;k++)if(bundle[X[j]][k]){
   V d=sub(bundle[X[i]],bundle[X[j]-unit[k]]);
   if(C[i]->sign(d)==2)return {i,primitive(d)};
  }
 if(po&&dominates(0,stock,false)){
  for(int i=0;i<n;i++){
   V d=sub(bundle[Y[i]],bundle[X[i]]);
   if(C[i]->sign(d)==2)return {i,primitive(d)};
  }
  abort();
 }
 return {};
}
void prove(){
 ++visits;
 if(visits%100000==0)cerr<<visits<<" nodes "<<clock()/1e6<<" s\n";
 robust=true;
 if(find_alloc(0,stock)){++leaves;return;}
 auto [i,d]=choose();assert(i>=0);
 auto p=C[i];
 int l=i,r=i+1;
 while(l&&C[l-1]==p)--l;
 while(r<n&&C[r]==p)++r;
 Cell pos=p->child(d,1),neg=p->child(d,-1),tie;
 if(po)tie=p->child(d,0);
 for(int j=l;j<=r;j++)for(int k=po?j:r;k<=r;k++){
  for(int h=l;h<r;h++)C[h]=h<j?&pos:(po&&h<k)?&tie:&neg;
  prove();
 }
 for(int h=l;h<r;h++)C[h]=p;
}
#include "hall.inc"
int main(int argc,char**argv){
 n=atoi(argv[1]);po=atoi(argv[2]);t=argc-3;
 assert(n>=2&&n<32&&t>=3&&t<=4);
 B=1;m=0;Cell root;
 for(int j=0;j<t;j++){
  int s=atoi(argv[j+3]);assert(s>0&&s<=32);
  unit[j]=B;m+=s;B*=s+1;
  root.rays.push_back(axis(j));
 }
 assert(m>=n);stock=B-1;root.facets=root.rays;root.init();
 C.assign(n,&root);
 for(int i=0;i<B;i++){
  V x{};for(int j=0;j<t;j++)x[j]=i/unit[j]%(atoi(argv[j+3])+1);
  bundle.push_back(x);len.push_back(accumulate(x.begin(),x.end(),0));
 }
 parts.resize(B);
 for(int i=0;i<B;i++){
  for(int j=0;j<=i;j++)if(len[j]+len[i-j]==len[i]){
   bool ok=true;for(int k=0;k<t;k++)if(bundle[j][k]>bundle[i][k])ok=false;
   if(ok)parts[i].push_back(j);
  }
  stable_sort(parts[i].begin(),parts[i].end(),[](int a,int b){return abs(n*len[a]-m)<abs(n*len[b]-m);});
 }
 if(!po&&n==5)hall(root);else prove();
 for(int i=1;i<argc;i++)cout<<argv[i]<<" ";
 cout<<"OK nodes "<<visits<<" leaves "<<leaves<<endl;
}
