// Independent rectangular-rule calibration with no symmetry reduction.
// Generalize the certificate checker's grid for the seven small boards.
#include <iostream>
#include <cassert>
#include <string>
#include <unordered_map>
#include <vector>
#include <algorithm>
#include <array>
using namespace std;
using U=unsigned long long;
int W,H,N,G,D,F,K;
void setup(int w,int h,int k){
 W=w;H=h;N=W*H;G=N-W;D=(W-1)*(H-1);F=2*D;K=k;
 assert(N<=28&&K<=3&&D<=18);
}
struct Grid{
 int a[28][4];
 U mask=0;
 Grid(){
  for(int s=0;s<N;s++){
   a[s][0]=s>=W?s-W:-1;a[s][1]=s%W!=W-1?s+1:-1;
   a[s][2]=s<G?s+W:-1;a[s][3]=s%W?s-1:-1;
  }
 }
 bool add(int j){
  int i=j%D;
  if(mask&((1ULL<<i)|(1ULL<<(i+D))))return false;
  int p=i/(W-1)*W+i%(W-1),q=p+(j<D?1:W),d=j<D?2:1;
  if(a[p][d]<0||a[q][d]<0)return false;
  for(int s:{p,q}){a[a[s][d]][(d+2)%4]=-1;a[s][d]=-1;}
  mask|=1ULL<<j;return true;
 }
 unsigned reach(int goal)const{
  unsigned seen=0;int q[28],k=0;
  for(int s=goal;s<goal+W;s++){q[k++]=s;seen|=1u<<s;}
  for(int i=0;i<k;i++)for(int s:a[q[i]])if(s>=0&&!(seen>>s&1)){
    q[k++]=s;seen|=1u<<s;
  }
  return seen;
 }
 struct List{int v[6],n=0;};
 List moves(int p,int opp)const{
  List l{};
  for(int d=0;d<4;d++){
    int t=a[p][d];if(t<0)continue;
    if(t!=opp){l.v[l.n++]=t;continue;}
    if(a[t][d]>=0)l.v[l.n++]=a[t][d];
    else for(int j:{1,3}){
      int r=a[t][(d+j)%4];if(r>=0)l.v[l.n++]=r;
    }
  }
  return l;
 }
};
void fixtures(){
 setup(4,7,0);
 auto test=[](string name,Grid g,int p,int other,vector<int> expected){
   auto l=g.moves(p,other);sort(l.v,l.v+l.n);vector<int> got(l.v,l.v+l.n);
   assert(got==expected);
   cout<<name<<" expected";for(int t:expected)cout<<" "<<t;
   cout<<" observed";for(int t:got)cout<<" "<<t;cout<<endl;
 };
 auto binary=[](string name,int x,int y){
   cout<<name<<" expected "<<x<<" observed "<<y<<endl;assert(x==y);
 };
 Grid g;
 binary("start-column",2,W/2);
 test("straight",g,5,9,{1,4,6,13});
 test("boundary",g,5,1,{0,2,4,6,9});
 test("goal",g,22,13,{18,21,23,26});
 binary("goal-reached",1,26>=G);
 binary("first-wall",1,g.add(7));
 test("wall",g,5,9,{1,4,6,8,10});
 binary("overlap",0,g.add(6));
 binary("crossing",0,g.add(D+7));
 Grid b;assert(b.add(0)&&b.add(2));
 binary("south-route",0,(b.reach(G)>>2)&1);
 binary("north-route",0,(b.reach(0)>>26)&1);
}
using Byte=unsigned char;
struct Table {
 unsigned south,north;
 Byte A[784]{},B[784]{};
};
unordered_map<U,Table> memo;
const Table& solve(const Grid& g,int remaining){
 auto result=memo.try_emplace(g.mask);
 Table& t=result.first->second;
 if(!result.second)return t;
 t.north=g.reach(0);t.south=g.reach(G);
 vector<const Table*> children;
 if(remaining>0)for(int j=0;j<F;j++){
   Grid z=g;if(z.add(j))children.push_back(&solve(z,remaining-1));
 }
 Byte allowed=0,own=0,other=0;
 for(int s=0;s<=K;s++)if(remaining>=s&&remaining-s<=K){
    allowed|=1<<s;
    if(s)own|=1<<s;
    if(remaining>s)other|=1<<s;
 }
 struct Local{int a[6],b[6],na=0,nb=0,idx,walls;};
 Local v[784];int n=0;
 for(int x=0;x<G;x++)if(t.south>>x&1)
 for(int y=W;y<N;y++)if((t.north>>y&1)&&x!=y){
   int i=x*N+y;Local& e=v[n++];e.idx=i;
   unsigned win=0,bad=0;bool wall=false;
   for(auto z:children)if((z->south>>x&1)&&(z->north>>y&1)){
     wall=true;win|=(z->B[i]<<1)&own;bad|=(~z->A[i])&other;
   }
   auto p=g.moves(x,y),q=g.moves(y,x);
   for(int j=0;j<p.n;j++){
     int r=p.v[j]; if(r>=G)win=allowed;else e.a[e.na++]=r*N+y;
   }
   for(int j=0;j<q.n;j++){
     int r=q.v[j]; if(r<W)bad=allowed;else e.b[e.nb++]=x*N+r;
   }
   t.A[i]=win;
   e.walls=(q.n?allowed:wall?other:0)&~bad;
 }
 bool changed;
 do{
   changed=false;
   for(int i=0;i<n;i++){
     auto& e=v[i];auto& r=t.A[e.idx];int z=r;
     for(int j=0;j<e.na;j++)z|=t.B[e.a[j]];
     if(z!=r){changed=true;r=z;}
   }
   for(int i=0;i<n;i++){
     auto& e=v[i];auto& r=t.B[e.idx];int z=e.walls;
     for(int j=0;j<e.nb;j++)z&=t.A[e.b[j]];
     if(z!=r){changed=true;r=z;}
   }
 }while(changed);
 return t;
}
int main(int argc,char**argv){
 if(argc==1){fixtures();return 0;}
 assert(argc==4);
 setup(atoi(argv[1]),atoi(argv[2]),atoi(argv[3]));
 const auto& t=solve(Grid{},2*K);
 int i=(W/2)*N+G+W/2;
 // Exchanging players and reversing the rows tests the opposing win.
 bool a=t.A[i]>>K&1,b=t.B[i]>>K&1;
 assert(!a||!b);cout<<(a?"Player1":b?"Player2":"Draw")<<endl;
}
