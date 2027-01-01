#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <cmath>
#include <cassert>
#include <ctime>
#include <numeric>
using namespace std;
using U=unsigned long long;
#ifndef WIDTH
#define WIDTH 32
#endif
constexpr int n=WIDTH;
constexpr U M=(1ULL<<n)-1;
constexpr U r1(U x){return (x>>1)|((x&1)<<(n-1));}
constexpr U l1(U x){return ((x<<1)&M)|(x>>(n-1));}
constexpr U state(U x){
  U a=l1(x), b=l1(a), c=r1(x), d=r1(c);
  return (a|b|x|c|d)&~(a^b^x^c^d);
}
U canon(U x){
  if(x==0||x==M) return x;
  U first=(x>>1 | (x<<(n-1)))&~x&M; // position i has bit 0 preceded by 1 when read downward
  U next=first&~l1(x);
  U third=next&~l1(l1(x));
  U c=third?third:(next?next:first);
  U best=M;
  do{
    int r=__builtin_ctzll(c)+1;
    U y=((x>>r)|(x<<(n-r)))&M;
    best=min(best,y);
    c&=c-1;
  }while(c);
  return best;
}
struct Range {
  int split;
  U mask,off,scale;
  vector<uint32_t> high,low;
  int ranks(vector<uint32_t>& v,int len,int z){
    int k=0;
    for(int x=0;x<(1<<len);x++){
       int a=(~x)&((1<<len)-1),b=a;
       for(int i=1;i<=z;i++)b&=a>>i;
       v.push_back(b?UINT32_MAX:k++);
    }
    return k;
  }
  U init(int z,U base){
     int len=n-z-2;
     split=len/2;mask=(1<<split)-1;
     off=base;
     scale=ranks(low,split,z);
     return off+scale*ranks(high,len-split,z);
  }
  U id(U x)const{
    const uint32_t h=high.at(x>>split),l=low.at(x&mask);
    assert(h!=UINT32_MAX && l!=UINT32_MAX);
    return off+h*scale+l;
  }
} mapz[4];
U last;
U id(U x){
 if(x==0)return last+1;
 if(x<(1ULL<<(n-4))) return x>>1;
 if(x==M)return last;
 int z=__builtin_clzll(x)-(64-n);
 assert(z>=1&&z<=3);
 return mapz[z].id((x^(1ULL<<(n-z-1)))>>1);
}
vector<U> marks,path;
U seeds=0,visited=0,cycles=0,periodic=0,maximum=0,witness=0,deepest=0;
void explore(U x){
 assert(canon(x)==x);
 ++seeds;
 if((seeds&((1ULL<<28)-1))==0)fprintf(stderr,"%.2f%% (seed %llu visited %llu) %.1f s\n",100.*seeds*n/(1ULL<<n),seeds,visited,double(clock())/CLOCKS_PER_SEC);
 path.clear();
 for(;;){
   U j=id(x),bit=1ULL<<(j&63);
   U &v=marks[j>>6];
   if(v&bit){
     auto p=find(path.rbegin(),path.rend(),j);
     if(p!=path.rend()){
        U q=p-path.rbegin()+1;
        U rot=1;
        for(U y=l1(x);y!=x;y=l1(y))++rot;
        U len=0;
        for(U y=x;;){
           ++len;
           y=state(y);
           if(y==x)break;
           assert(len<q*rot);
        }
        assert(len%q==0 && (rot*q)%len==0);
        periodic+=rot*q;cycles+=rot*q/len;
        if(len>maximum){
           maximum=len;witness=x;
           fprintf(stderr,"new best %llu (q=%llu, x=%llx)\n",len,q,x);
        }
        printf("cycle %llu %llu %llu %llx\n",q,rot,len,x);
        fflush(stdout);
     }
     return;
   }
   v|=bit;path.push_back(j);++visited;deepest=max<U>(deepest,path.size());
   x=canon(state(x));
 }
}
void words(int t,int p,U x){
 if(t==n){if(n%p==0) explore(x);return;}
 U bit=t?((x>>(p-1))&1):0;
 words(t+1,p,x*2+bit);
 if(!bit)words(t+1,t+1,x*2+1);
}
int main(){
 static_assert(n>=6 && n<=38);
 last=1ULL<<(n-5);
 for(int z=3;z>=1;--z)last=mapz[z].init(z,last);
 marks.assign(((last+1)>>6)+1,0);
 fprintf(stderr,"mark bytes %zu\n",marks.size()*8);
 words(0,1,0);
 U count=0;
 for(int k=0;k<n;k++)count+=1ULL<<gcd(k,n);
 fprintf(stderr,"seeds %llu actual %llu visited %llu\n",seeds,count/n,visited);
 assert(count%n==0 && seeds==count/n && seeds==visited);
 printf("width %d classes %llu deepest %llu labelled_cycles %llu periodic_words %llu maximum %llu witness %llx\n",n,seeds,deepest,cycles,periodic,maximum,witness);
}
