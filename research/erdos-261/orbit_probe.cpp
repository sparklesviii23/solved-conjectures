#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cinttypes>
#include <algorithm>
int main(int argc, char **argv){
 using U=uint64_t;
 if(argc!=4) return 2;
 U k=strtoull(argv[1],nullptr,10), h=strtoull(argv[2],nullptr,10), L=strtoull(argv[3],nullptr,10);
 if (k<2||h>k||(h%2!=k%2)||L<k||L>UINT64_MAX/4) return 2;
 while(k<=L){
  if (h<=1 || (k&(k-1))==0 || k==L){
   std::printf("%" PRIu64 " %" PRIu64 "\n",k,h);std::fflush(stdout);
  }
  ++k;
  h=std::max(h+h,k)-std::min(h+h,k);
 }
}
