// Run as ./five-residual 3 and ./five-residual 4 with assertions enabled.
// See three-extra.md for the finite reduction and coverage proof.
#include <bits/stdc++.h>
#ifdef NDEBUG
#error Run the verifier with assertions enabled
#endif
using namespace std;
int a,b;
using V=array<int,3>;
struct Row{int x,y,z;int val[20];int mx;};
Row rows[300];
int n; vector<int> hots,others,players;
enum{ZZ,A,B,C,AA,AB,BB,AC,BC,AAA,AAB,ABB};
V bundles[]={{0,0,0},{1,0,0},{0,1,0},{0,0,1},{2,0,0},{1,1,0},{0,2,0},{1,0,1},{0,1,1},{3,0,0},{2,1,0},{1,2,0}};
using Triple=array<int,3>;
struct Shape {Triple g;int k;int rem[300];};
vector<Shape> shapes;

void init(){
 // Every relevant weak order has an integer representative in [1,54]^3.
 set<vector<int>> seen;
 for(int x=1;x<=54;x++)for(int y=1;y<=54;y++)for(int z=1;z<=54;z++){
   vector<int> val,key;
   for(auto w:bundles)if(w[1]<=b)val.push_back(w[0]*x+w[1]*y+w[2]*z);
   for(auto i:val)for(auto j:val)key.push_back((i>j)-(i<j));
   if(!seen.insert(key).second)continue;
   assert(n<300);
   rows[n++]={x,y,z,{},0};
 }
 cout<<"Representative rows "<<n<<endl;
 for(int i=0;i<n;++i){
  auto& r=rows[i];
  r.mx=max(r.x,r.y); 
  for(int j=0;j<12;++j){auto w=bundles[j];r.val[j]=w[0]*r.x+w[1]*r.y+w[2]*r.z;}
  if(r.z>r.mx)hots.push_back(i);else others.push_back(i);
 }
 auto score=[&](int i){auto &r=rows[i];int v=0;for(int j:{AA,AB,BB,AAA,AAB,ABB})if(bundles[j][1]<=b)v+=(1+(j<AAA)*7)*((r.val[j]>=r.z)+(r.val[j]>r.z));return v;};
 sort(hots.begin(),hots.end(),[&](int x,int y){return pair(-score(x),x)<pair(-score(y),y);});
 for(int p:{AA,AB,BB})for(int q:{AA,AB,BB,AAA,AAB,ABB})for(int u:{AC,BC,ZZ}){
  if(q<p||(q<AAA)==(u==ZZ))continue;
  if(bundles[p][0]+bundles[q][0]+bundles[u][0]!=a||bundles[p][1]+bundles[q][1]+bundles[u][1]!=b)continue;
  Shape t{};t.g={p,q,u};t.k=u==ZZ?2:3;
  for(int i=0;i<n;i++)for(int w:t.g)for(int j=0;j<3;j++)if(bundles[w][j])t.rem[i]=max(t.rem[i],rows[i].val[w]-rows[i].val[j+1]);
  shapes.push_back(t);
 }
}
using M=bitset<256>;
struct Extra{M weak,strict;};
Extra pref[15];M block[15];
int own[32],u[32];M allowed,least;
int mincount;
// Inspect all placements of the proposed new nonsingleton slots.
// mask records explicit agents used. req records those needing more than C.
// ind records bundles taken by anonymous agents.
bool can_improve(const Shape &s,int l,int mask,int req,bool strict,int ext,int *ind){
 if(l==s.k){
  if(req)return false;
  for(int i=0;i<players.size();i++)if(!(mask>>i&1)&&u[i]<rows[players[i]].z)strict=true;
  if(!strict){
   int best=0;
   for(int j=0;j<ext;j++)if((pref[ind[j]].strict&allowed).any()){best=j+1;break;}
   if(!best)return false;
   ind[best-1]+=15;
  }
  mincount=999;
  for(int j=0;j<ext;++j){
   int w=ind[j];M bad=allowed&(w>=15?pref[w-15].strict:pref[w].weak);
   if(bad.count()<mincount){mincount=bad.count();least=bad;}
  }
  return true;
 }
 if(__builtin_popcount(req)>s.k-l)return false;
 int g=s.g[l];
 for(int i=0;i<players.size();i++)if(!(mask>>i&1)){
  int v=rows[players[i]].val[g];if(v<u[i])continue;
  if(can_improve(s,l+1,mask|(1<<i),req&~(1<<i),strict||v>u[i],ext,ind))return true;
 }
 if((allowed&pref[g].weak).any()){
   ind[ext]=g;
   if(can_improve(s,l+1,mask,req,strict,ext+1,ind))return true;
 }
 return false;
}
M future_set,best;
bool found;
int score;
// For one candidate assignment, find a (possibly empty) set of
// exceptional anonymous rows outside which the assignment works.
bool ok(const Shape&s){
 int req=0;
 for(int i=0;i<players.size();++i){
  auto &r=rows[players[i]];
  u[i]=r.val[own[i]];
  if(u[i]<=r.mx||u[i]<s.rem[players[i]])return false;
  if(u[i]>r.z)req|=1<<i;
 }
 allowed=future_set;
 if(s.k==2)allowed&=~block[s.g[1]];
 if((future_set^allowed).count()>=score)return false;
 // Three agents strictly above C force all nonsingletons in any
 // weak improvement to be pairs. Then the counting lemma suffices.
 if(__builtin_popcount(req)<3){
  for(auto &t:shapes){
   int ids[3];
   while(can_improve(t,0,0,req,false,0,ids)){
    if(mincount==999)return false;
    assert(mincount>0);allowed&=~least;
    if((future_set^allowed).count()>=score)return false;
   }
  }
 }
 best=future_set^allowed;score=best.count();found=true;
 return best.none();
}
bool alloc(const Shape&s,int depth){
 if(depth==s.k)return ok(s);
 for(int i=0;i<players.size();++i)if(own[i]==C){
  own[i]=s.g[depth];bool yes=alloc(s,depth+1);
  own[i]=C;if(yes)return true;
 }
 return false;
}
void print(){
 for(int i:players){auto&r=rows[i];cout<<"("<<r.x<<","<<r.y<<","<<r.z<<") ";}
 cout<<"\n";
}
long long visits[20]{},bad[20]{},failed=0;
bool special(int j){auto&r=rows[j];return a==4&&r.y>=3*r.x;}
void run(M nxt,int maxd){
 int d=players.size();++visits[d];
 M branch=nxt;
 if(d>=3){
  future_set=nxt;
  found=false;score=999;
  for(auto &s:shapes)if(alloc(s,0))return;
  ++bad[d];
  if(!found){
   if(failed<10)print();
   failed++;return;
  }
  branch=best;
 }
 assert(d<maxd);
 // If no agent from branch occurs, the candidate works. Otherwise
 // expose the first occurring row in branch and leave repeats possible.
 for(int i=0;i<hots.size();i++)if(branch[i]){
  players.push_back(hots[i]);run(nxt,maxd);players.pop_back();
  nxt.reset(i);
 }
}
int main(int argc,char**argv){
 assert(argc==2);a=atoi(argv[1]);assert(a==3||a==4);b=5-a;init();fill(own,own+32,C);
 int limit=8;M all;assert(hots.size()<=256);
 for(int i=0;i<hots.size();i++){
  auto&r=rows[hots[i]];all.set(i);
  for(int g=0;g<12;g++){
   if(r.val[g]>=r.z)pref[g].weak.set(i);
   if(r.val[g]>r.z)pref[g].strict.set(i);
  }
  for(auto&t:shapes)if(t.k==2&&t.rem[hots[i]]>r.z)block[t.g[1]].set(i);
 }
 for(int i:others){
  players={i};
  if(!special(i))run(all,limit);
  else{
   M pool=all;for(int j=0;j<hots.size();j++)if(!special(hots[j])){
    players.push_back(hots[j]);run(pool,limit);players.pop_back();pool.reset(j);
   }
  }
 }
 run(all,limit);
 for(int i=0;i<=limit;i++)cout<<i<<" "<<visits[i]<<" "<<bad[i]<<endl;
 cout<<"failed "<<failed<<endl;assert(!failed);
}
