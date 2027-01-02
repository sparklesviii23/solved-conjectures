// Exact search on a given 3-type profile. A randomized driver samples profiles.
// Compile with g++ -std=c++20 -O3 frontier.cpp -o frontier
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
#include <set>
#include <tuple>
using namespace std;
using Row=array<int,3>;
using Profile=vector<Row>;
struct Goods{
 int a,b,c;
 int items() const{return a+b+c;}
 bool fits(Goods r)const{return a<=r.a&&b<=r.b&&c<=r.c;}
 int u(Row v)const{return a*v[0]+b*v[1]+c*v[2];}
 int least(Row v)const{return min({a?v[0]:1000000,b?v[1]:1000000,c?v[2]:1000000});}
};
struct Search{
 int n,m;
 vector<Goods> g;
 vector<vector<int>> parts;
 vector<vector<int>> val,rem;
 vector<int> assigned,lower,alternative;

 int fair=0;
 vector<vector<int>> success;
 vector<pair<vector<int>,vector<int>>> rejected;
 bool record=false;
 int limit;
 Search(int count,Goods supply):n(count){
  assert(n>=2&&n<=12&&supply.items()>=n&&supply.a>0&&supply.b>0&&supply.c>0&&supply.items()<=48);
  for(int i=0;i<=supply.a;i++)for(int j=0;j<=supply.b;j++)for(int k=0;k<=supply.c;k++)g.push_back({i,j,k});
  m=int(g.size())-1;parts.resize(m+1);
  for(int r=1;r<=m;r++){
   for(int a=1;a<=r;a++)if(g[a].fits(g[r]))parts[r].push_back(a);
   sort(parts[r].begin(),parts[r].end(),[&](int a,int b){return abs(n*g[a].items()-supply.items())<abs(n*g[b].items()-supply.items());});
  }
  val.assign(n,vector<int>(m+1));rem=val;
  assigned.resize(n);alternative.resize(n);lower.resize(n);
 }
 bool improve(int i,int r,bool strict){
  int threshold=val[i][assigned[i]];
  if(i==n-1){alternative[i]=r;return val[i][r]>=threshold+!strict;}
  for(int j=i;j<n;j++)if(val[j][r]<val[j][assigned[j]])return false;
  for(int a:parts[r]){
   if(val[i][a]<threshold||rem[i][a]>=threshold)continue;
   if(g[r-a].items()<n-i-1)continue;
   alternative[i]=a;
   if(improve(i+1,r-a,strict||val[i][a]>threshold))return true;
  }
  return false;
 }
 void visit(int i,int r){
  if(i==n){
   ++fair;
   if(!improve(0,m,false))success.push_back(assigned);
   else if(record)rejected.push_back({assigned,alternative});
   return;
  }
  int need=lower[i];
  for(int j=0;j<i;j++)need=max(need,rem[i][assigned[j]]);
  if(val[i][r]<need)return;
  for(int a:parts[r]){
   if(i==n-1&&a!=r)continue;
   if(g[r-a].items()<n-i-1||val[i][a]<need)continue;
   bool good=true;
   for(int j=0;j<i;j++)if(rem[j][a]>val[j][assigned[j]]){good=false;break;}
   if(!good)continue;
   for(int j=i+1;j<n;j++)if(val[j][r-a]<max(rem[j][a],lower[j])){good=false;break;}
   if(!good)continue;
   assigned[i]=a;visit(i+1,r-a);
   if(int(success.size())>=limit)return;
  }
 }
 int run(const Profile& v,int cap=1){
  limit=cap;fair=0;success.clear();rejected.clear();
  for(int i=0;i<n;i++){
   for(int t:v[i])assert(t>0&&t<100000);
   for(int a=1;a<=m;a++){
    val[i][a]=g[a].u(v[i]);rem[i][a]=val[i][a]-g[a].least(v[i]);
   }
   int h=*max_element(v[i].begin(),v[i].end());
   lower[i]=max(1,(val[i][m]-(n-1)*h+n-1)/n);
  }
  visit(0,m);
  return success.size();
 }
 // Direct check of feasibility and EFX. Pareto is checked during visit().
 void verify(const Profile& v){
  auto& x=success.at(0);int r=m;
  for(int i=0;i<n;i++){
   assert(g[x[i]].fits(g[r]));r-=x[i];
   for(int y:x){
    auto b=g[y];
    for(int k=0;k<3;k++){
     if(!(k==0?b.a:k==1?b.b:b.c))continue;
     assert(g[x[i]].u(v[i])>=b.u(v[i])-v[i][k]);
    }
   }
  }
  assert(!r);
 }
 void show(const vector<int>& a){
  for(int k:a)cout<<g[k].a<<','<<g[k].b<<','<<g[k].c<<' ';
 }
};
int main(int argc,char**argv){
 if(argc==1){
  int n;Goods s;
  if(!(cin>>n>>s.a>>s.b>>s.c))return 1;
  Search D(n,s); Profile v(n);
  for(auto &x:v)for(int &u:x)cin>>u;
  D.record=true; D.run(v,1000000000);
  cout<<D.fair<<" EFX, "<<D.success.size()<<" also PO\n";
  for(auto &a:D.success){D.show(a);cout<<"OK\n";}
  for(auto &[a,b]:D.rejected){D.show(a);cout<<"-> ";D.show(b);cout<<'\n';}
  return 0;
 }
 assert(argc==4);
 mt19937 gen(atoi(argv[1]));int trials=atoi(argv[2]),n=atoi(argv[3]);
 auto draw=[&](int k){return int(gen()%k);};
 int done=0;
 while(done<trials){
  int h=draw(n-1)+1;Goods s={h,1+draw(n+1),n+draw(n+2)};
  Search D(n,s);
  int kind=draw(5);Row base={1+draw(15),1+draw(9),1+draw(5)};
  for(int step=0;step<100&&done<trials;step++,done++){
   Profile v(n);
   for(int i=0;i<n;i++){
    Row &x=v[i];
    for(int j=0;j<3;j++){
     int b=base[j];
     switch(kind){
      case 0:x[j]=1+draw(16);break;
      case 1:x[j]=max(1,b+draw(3)-1);break;
      case 2:x[j]=max(1,(j?b:3*b)+draw(5)-2);break;
      case 3:x[j]=1+(draw(2)?b:draw(3));break;
      default:x[j]=draw(2)?b:1;break;
     }
    }
   }
   if(!D.run(v)){
    cout<<n<<" "<<s.a<<" "<<s.b<<" "<<s.c<<"\n";
    for(auto x:v)cout<<x[0]<<" "<<x[1]<<" "<<x[2]<<"\n";
    cout.flush();return 2;
   }
   D.verify(v);
  }
  if(done%10000==0)cerr<<done<<" cases "<<clock()/1e6<<" CPU s\n";
 }
 cout<<done<<" profiles, every one has a witness\n";
}
