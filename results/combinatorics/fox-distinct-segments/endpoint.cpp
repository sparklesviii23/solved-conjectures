#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <cassert>
#include <initializer_list>
using namespace std;
// Search only paths with first length less than last length.  Either
// first direction is allowed. The target is present exactly once.
struct Search {
  int n;
  bool visited[17][17]={};
  unsigned block[17][17]={};
  uint64_t count[17]={};
  void extend(int x,int y,int dx,int dy,unsigned used,int start,int runs,unsigned endmask){
    int i=x,j=y;
    for(int k=1;;k++){
      i+=dx;j+=dy;
      if(i<0||j<0||i>n||j>n||visited[i][j])break;
      int first=runs ? start : k;
      if(i==n&&j==n){
        if(k>first && !(used&(1u<<k)))++count[runs+1];
        break;
      }
      visited[i][j]=true;
      if(runs){
        unsigned mask=block[i][j];
        endmask|=mask;
        if(endmask==3)continue;
      }
      if(!(used&(1u<<k))){
        unsigned bits=used|(1u<<k);
        if((2u<<n)-(2u<<first) > 0 && ((~bits)&((2u<<n)-(2u<<first)))){
          if(!runs){
            for(int t=0;t<n;t++){
              block[t][n]=(t>=n-first)?1:0;
              block[n][t]=(t>=n-first)?2:0;
            }
          }
          extend(i,j,dy,dx,bits,first,runs+1,endmask);
          extend(i,j,-dy,-dx,bits,first,runs+1,endmask);
        }
      }
    }
    while(true){
      i-=dx;j-=dy;
      if(i==x&&j==y)break;
      visited[i][j]=false;
    }
  }
  void run(){
    visited[0][0]=true;
    extend(0,0,1,0,0,0,0,0);
    extend(0,0,0,1,0,0,0,0);
    for(int i=1;i<=n;i++)printf("%d %llu\n",i,(unsigned long long)count[i]);
  }
};
int main(int argc,char** argv){
  Search search;
  search.n=argc>1?atoi(argv[1]):16;
  assert(1<=search.n&&search.n<=16);
  search.run();
}
