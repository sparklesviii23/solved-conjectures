// Exact fixed-point evaluation for rectangular Quoridor. C++17, Clang or GCC.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <cassert>
#include <algorithm>
#include <string>
#include <thread>
#include <atomic>
#include <chrono>
#include <utility>
#include <sys/mman.h>
#include <unistd.h>
#include <fcntl.h>
using namespace std;
using U=uint32_t;
using Mask=uint64_t;
using Byte=unsigned char;
using Row=Byte __attribute__((vector_size(32)));
#ifndef WIDTH
#define WIDTH 4
#define HEIGHT 7
#endif
constexpr int W=WIDTH,H=HEIGHT,N=W*H,R=N-W,D=(W-1)*(H-1),F=2*D;
static_assert(N<=28 && D<=18 && (W==2||W==4||W==8||W==3));
constexpr Mask ONE=1;
constexpr U top=(1u<<W)-1,goal=top<<R,full=(1u<<N)-1;
constexpr int delta[4]={-W,W,-1,1};
inline U bit(int i){return 1u<<i;}
inline int mirror(int i){return (i/W)*W+(W-1-i%W);}
inline int otherwall(int i){return i/(W-1)*(W-1)+(W-2-i%(W-1));}
Mask ban[F];
U flip[1<<D];
int stock,threads;
constexpr Row ones=~Row{};
inline Mask reflect(Mask w){return flip[w&((ONE<<D)-1)] | (Mask(flip[w>>D])<<D);}
template<int... k> Row rev(Row r,integer_sequence<int,k...>){
 return __builtin_shufflevector(r,r,(k<N?k/W*W+W-1-k%W:k)...);
}
inline Row rev(Row r){return rev(r,make_integer_sequence<int,32>{});}
inline Row expand(U mask){
 Row r{};
 for(int i=0;i<N;i++)r[i]=Byte(0-((mask>>i)&1));
 return r;
}
struct Record{
 Row A[R],B[R];
 U south,north;
};
struct Layout{
 U edge[N]={},dir[4]={},south,north; Row live,mask[4];
 struct Jump{int x,y;U options;};
 Jump one[4*N],two[4*N];int u=0,v=0;
 U flood(U z){
   for(;;){
     U p=z|((z&dir[0])>>W)|((z&dir[1])<<W)|((z&dir[2])>>1)|((z&dir[3])<<1);
     if(z==p)return z;
     z=p;
   }
 }
 explicit Layout(Mask w){
   U down=(1u<<R)-1,right=full;
   for(int j=W-1;j<N;j+=W)right^=bit(j);
   for(;w;w&=w-1){
     int i=__builtin_ctzll(w),a=i%D,j=a/(W-1)*W+a%(W-1);
     if(i<D)down&=~(3u<<j);
     else right&=~(bit(j)|bit(j+W));
   }
   dir[0]=down<<W;dir[1]=down;dir[2]=right<<1;dir[3]=right;
   south=flood(goal);north=flood(top);
   live=expand(north&~top);
   for(int d=0;d<4;d++){
     mask[d]=expand(dir[d]);
     for(U t=dir[d];t;t&=t-1){int i=__builtin_ctz(t);edge[i]|=bit(i+delta[d]);}
   }
   for(int x=0;x<R;x++)for(U s=edge[x]&~top;s;s&=s-1){
      int y=__builtin_ctz(s);
      // A regular move into the opposing pawn is suppressed separately.
      one[u++]={x,y,jumps(x,y)};
      two[v++]={x,y,jumps(y,x)};
   }
 }
 U jumps(int x,int y)const{
   int d= y-x;
   if(d==W||d==-W){
      if(dir[d==W?1:0]&bit(y))return bit(y+d);
      return edge[y] & ((bit(y)<<1)|(bit(y)>>1));
   }
   if(dir[d==1?3:2]&bit(y))return bit(y+d);
   return edge[y] & ((bit(y)<<W)|(bit(y)>>W));
 }
};
struct Index{
 vector<U> tab; const vector<Mask>* keys=nullptr; size_t m=0;
 inline size_t h(Mask x)const{
    x*=0x9e3779b97f4a7c15ULL;x^=x>>29;x*=0xbf58476d1ce4e5b9ULL;
    return (x^(x>>32))&m;
 }
 void init(const vector<Mask>& a){
   keys=&a;size_t t=8;while(3*t<5*a.size())t*=2;
   tab.assign(t,0);m=t-1;
   for(U i=0;i<a.size();i++){auto j=h(a[i]);while(tab[j])j=(j+1)&m;tab[j]=i+1;}
 }
 U get(Mask w)const{
   auto j=h(w);
   while(tab[j]&&(*keys)[tab[j]-1]!=w)j=(j+1)&m;
   assert(tab[j]);return tab[j]-1;
 }
};
vector<Mask> layer[16];
void enumerate(int first,Mask w,int n){
 if(w<=reflect(w))layer[n].push_back(w);
 if(n==2*stock)return;
 for(int k=first;k<F;k++)if(!(w&ban[k]))enumerate(k+1,w|(ONE<<k),n+1);
}
void setup(){
 for(int i=0;i<F;i++){
    ban[i]=(ONE<<i)|(ONE<<((i+D)%F));
    if(i<D){
        if(i%(W-1))ban[i]|=ONE<<(i-1);
        if(i%(W-1)<W-2)ban[i]|=ONE<<(i+1);
    }else{
        if(i>=D+W-1)ban[i]|=ONE<<(i-W+1);
        if(i+W-1<F)ban[i]|=ONE<<(i+W-1);
    }
 }
 for(U i=1;i<(1u<<D);i++)flip[i]=flip[i&(i-1)]|bit(otherwall(__builtin_ctz(i)));
 enumerate(0,0,0);
}
template<int k> inline Row fetch(Row r){
 Row out{};
 if constexpr(k<0)memcpy((Byte*)&out-k,&r,32+k);
 else memcpy(&out,(Byte*)&r+k,32-k);
 return out;
}
// Compute P1's winning attractor with fixed walls. Bits index the remaining
// P1 supply. aw is existential over P1 wall moves, bw universal over P2 walls.
struct Local{
 Row aw[R],bw[R],A[R],B[N];

 void start(const Layout& L,Mask w,int rem,const Index& idx,const Record* child){
   for(int x=0;x<R;x++){aw[x]=Row{};bw[x]=ones;B[x]=Row{};}
   for(int x=R;x<N;x++){B[x]=ones;B[x][x]=0;}
   if(rem){
    for(int i=0;i<F;i++)if(!(w&ban[i])){
      Mask g=w|(ONE<<i),h=reflect(g);bool flipped=g>h;
      const Record& t=child[idx.get(min(g,h))];

      if(flipped){
        for(int x=0;x<R;x++){
           int j=mirror(x);
           aw[x]|=rev(t.B[j]);bw[x]&=rev(t.A[j]);
        }
      }else{

        for(int x=0;x<R;x++){
           aw[x]|=t.B[x];bw[x]&=t.A[x];
        }
      }
    }
   }
   Row disabled{};if(rem<=7)disabled=ones*Byte(bit(rem));
   for(int x=0;x<R;x++){
     aw[x]+=aw[x];bw[x]|=disabled;

     if(x>=W)bw[x][x]=0;
   }
   // A nonterminal trapped pawn with no legal wall move is a draw.
   for(int i=0;i<L.v;i++){
      auto [x,y,t]=L.two[i];
      if(!(L.edge[y]&~bit(x))&&!t){
         bool wall=false;
         if(rem)for(int b=0;b<F;b++)if(!(w&ban[b])){
            Mask g=w|(ONE<<b),h=reflect(g);
            const auto& c=child[idx.get(min(g,h))];
            if((c.south&bit(g>h?mirror(x):x)) && (c.north&bit(g>h?mirror(y):y))){wall=true;break;}
         }
         bw[x][y] &= wall?Byte((1u<<rem)-1):Byte(0);
      }
   }
 }
 void first(const Layout& L){
    for(int x=0;x<R;x++){
        Row z=aw[x];
        for(U t=L.edge[x];t;t&=t-1)z|=B[__builtin_ctz(t)];
        A[x]=z;
    }
    for(int i=0;i<L.u;i++){
       auto [x,y,t]=L.one[i];
       Byte z=A[x][y];
       for(;t;t&=t-1)z|=B[__builtin_ctz(t)][y];
       A[x][y]=z;
    }
    // A P2 goal is a loss for P1. Occupied destinations are omitted.
    for(int x=0;x<R;x++){
       for(int y=0;y<W;y++)A[x][y]=0;
       A[x][x]=255;
    }
 }
 bool second(const Layout& L){
    Row diff{};
    Row old[R];
    for(int x=0;x<R;x++){
       Row a=A[x];old[x]=B[x];
       B[x]=bw[x]&L.live&(fetch<-W>(a)|~L.mask[0])&(fetch<W>(a)|~L.mask[1])
                          &(fetch<-1>(a)|~L.mask[2])&(fetch<1>(a)|~L.mask[3]);
    }
    for(int i=0;i<L.v;i++){
       auto [x,y,t]=L.two[i];Byte z=B[x][y];
       for(;t;t&=t-1)z&=A[x][__builtin_ctz(t)];
       B[x][y]=z;
    }
    for(int x=0;x<R;x++)diff|=old[x]^B[x];
    Row zero{};return memcmp(&diff,&zero,sizeof(Row))!=0;
 }
 int solve(Mask w,int rem,const Index& idx,const Record* child,Record& dst){
    Layout L(w);
    start(L,w,rem,idx,child);
    int iter=0;
    do{first(L);++iter;assert(iter<5000);}while(second(L));
    dst.north=L.north;dst.south=L.south;
    for(int x=0;x<R;x++){
       Row valid=(L.south&bit(x))?L.live:Row{};
       valid[x]=0;
       dst.A[x]=A[x]|~valid;dst.B[x]=B[x]&valid;
    }
    return iter;
 }
};
string directory;
Record* mapped(int k,bool write){
 if(k>2*stock||layer[k].empty())return nullptr;
 size_t bytes=layer[k].size()*sizeof(Record);
 auto path=directory+"/L"+to_string(k);
 int fd=open(path.c_str(),write?O_RDWR|O_CREAT|O_TRUNC:O_RDONLY,0600);
 assert(fd>=0);
 if(write){int ok=ftruncate(fd,bytes);assert(ok==0);}
 void* p=mmap(nullptr,bytes,write?PROT_READ|PROT_WRITE:PROT_READ,MAP_SHARED,fd,0);
 close(fd);assert(p!=MAP_FAILED);return (Record*)p;
}
void release(Record* a,int k){if(a)munmap(a,layer[k].size()*sizeof(Record));}
#ifndef LIBRARY_ONLY
int main(int argc,char **argv){
 assert(argc>=4);stock=atoi(argv[1]);threads=atoi(argv[2]);directory=argv[3];assert(stock>=0&&stock<=7);
 int start=argc>4?atoi(argv[4]):2*stock;
 setup();auto begin=chrono::steady_clock::now();
 Record* child=mapped(start+1,false);
 for(int k=start;k>=0;k--){
    Index idx;idx.init(layer[k+1]);Record* dst=mapped(k,true);
    int tmax=0; long long sum=0;
    atomic<U> ptr{0};
    vector<thread> jobs;
    for(int t=0;t<threads;t++)jobs.emplace_back([&]{
       int mx=0;long long count=0;Local loc;
       for(;;){
          U j=ptr.fetch_add(256);if(j>=layer[k].size())break;
          for(U i=j;i<min<U>(j+256,layer[k].size());i++){
            int z=loc.solve(layer[k][i],2*stock-k,idx,child,dst[i]);
            count+=z;mx=max(mx,z);
          }
       }
       __atomic_fetch_add(&sum,count,__ATOMIC_RELAXED);
       int old=__atomic_load_n(&tmax,__ATOMIC_RELAXED);
       while(mx>old&&!__atomic_compare_exchange_n(&tmax,&old,mx,false,__ATOMIC_RELAXED,__ATOMIC_RELAXED)){}
    });
    for(auto& t:jobs)t.join();
    release(child,k+1);child=dst;
    double elapsed=chrono::duration<double>(chrono::steady_clock::now()-begin).count();
    printf("k %d layouts %zu passes %lld max %d seconds %.2f\n",k,layer[k].size(),sum,tmax,elapsed);fflush(stdout);
 }
 auto& root=child[0];
 for(int i=0;i<W;i++)printf("start column %d win %d mask %u\n",i,!!(root.A[i][R+i]&bit(stock)),root.A[i][R+i]);
 release(child,0);
}
#endif
