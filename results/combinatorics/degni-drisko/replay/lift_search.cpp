#include <bit>
#include <cstdint>
#include <iostream>
#include <cstdlib>
using U=uint64_t;
U inv(U x){x^=x>>1;x^=x>>2;x^=x>>4;x^=x>>8;x^=x>>16;x^=x>>32;return x;}
U gray(U r){return r^(r>>1);}
U mask(int n){return (1ull<<n)-1;}
bool can(U x,int n){U r=x,m=mask(n),v=inv(x);do{r=((r<<1)&m)|(r>>(n-1));if(inv(r)>v)return false;}while(r!=x);return true;}
int period(U x,int n){U r=x,m=mask(n);for(int d=1;;++d){r=((r<<1)&m)|(r>>(n-1));if(r==x)return d;}}
int main(int argc,char**argv){
  const int dmax=argc>1?atoi(argv[1]):18;
  const int nmax=argc>2?atoi(argv[2]):63;
  if(dmax<2 || nmax>63 || dmax>nmax/2) return 3;
  for(int d=2;d<=dmax;++d){
    U a=0,ar=0,rootpairs=0,lifts=0,nontrivial=0,skipped=0;
    for(U br=1ull<<d;br-->0;){
      U b=gray(br);
      if(!can(b,d)) continue;
      if(ar && !(std::popcount(a)&1) && period(a,d)==d){
         ++rootpairs;
         if(std::popcount(a^b)!=1){std::cout<<"ROOT FAILURE "<<d<<" "<<a<<" "<<b<<std::endl;return 1;}
         U pref=a;
         for(int k=2;k*d<=nmax;++k){
           const int n=k*d;
           U x=(pref<<d)|a, y=(pref<<d)|b;
           ++lifts;
           if(!can(x,n)||!can(y,n)){std::cout<<"LIFT LEMMA FAILURE "<<d<<" "<<k<<" "<<a<<" "<<b<<std::endl; return 3;}
           if(ar>br+1) ++nontrivial;
           for(U cr=ar-1;cr>br;--cr){
             U z=(pref<<d)|gray(cr);++skipped;
             if(can(z,n)){
               int h=std::popcount(x^z);
               std::cout<<"PERIODIC SUCCESSOR FAILURE "<<d<<" "<<k<<" "<<a<<" "<<b<<" "<<x<<" "<<z<<" "<<h<<std::endl;
               return h!=1?1:2;
             }
           }
           pref=x;
         }
      }
      a=b;ar=br;
    }
    std::cout<<d<<" "<<rootpairs<<" "<<lifts<<" "<<nontrivial<<" "<<skipped<<std::endl;
  }
}
