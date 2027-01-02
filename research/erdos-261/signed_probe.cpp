#include <cstdio>
#include <cstdlib>
#include <cstdint>
using U=unsigned long long;
int main(int argc,char **argv){
 if(argc!=4)return 2;
 U k=strtoull(argv[1],nullptr,10),r=strtoull(argv[2],nullptr,10),limit=strtoull(argv[3],nullptr,10);
 if(!r||r>k+1||k<2||limit<k||limit>1ull<<60)return 2;
 bool split=false, pos=false, neg=false;
 while(k<limit){
  ++k;
  U y=r+r;
  if(y==k || y==k+2 || y==k+1 || k==limit || (k&(k-1))==0){
   if(y==k+1)split=true;
   if(y==k || y==k+2){
    if(y==k || split)pos=true;
    if(y==k+2 || split)neg=true;
   }
   std::printf("%llu %llu %d %d %d\n",k,y,int(split),int(pos),int(neg));
   std::fflush(stdout);
   if(pos&&neg)return 0;
  }
  r=y>k?y-k:y;
 }
 return 1;
}
