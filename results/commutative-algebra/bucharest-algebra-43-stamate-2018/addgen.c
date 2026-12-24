/* addgen.c -- given a base generating set L (args), enumerate H = <L, y> and
 * H = <L, y, z> for gaps y < z of the intermediate semigroups, and report the
 * maximal type among nearly Gorenstein (and almost symmetric) results, by
 * embedding dimension.  Usage: ./addgen depth g1 g2 ... gk   (depth 1 or 2)
 */
#include <stdio.h>
#include "nslib.h"
static NSR R, R1;
int main(int argc,char**argv){
  int depth=atoi(argv[1]); int k=argc-2; ll L[64]; for(int i=0;i<k;i++) L[i]=atoll(argv[2+i]);
  analyse(L,k,&R1); NSR base=R1; ll F0=base.F;
  int bestNG[64]={0}, bestAS[64]={0}; ll exNG[64][3];
  printf("base: m=%d F=%lld e=%d t=%d NG=%d\n",base.m,base.F,base.e,base.t,base.NG);
  for(ll y=base.m+1;y<=F0;y++){
    if(nsin(&base,y)) continue;
    ll g[64]; memcpy(g,L,sizeof(ll)*k); g[k]=y;
    if(analyse(g,k+1,&R)) continue;
    NSR one=R;
    if(R.NG){ if(R.t>bestNG[R.e]){bestNG[R.e]=R.t; exNG[R.e][0]=y; exNG[R.e][1]=0;} if(R.AS && R.t>bestAS[R.e]) bestAS[R.e]=R.t; }
    if(depth<2) continue;
    for(ll z=y+1; z<=one.F; z++){
      if(nsin(&one,z)) continue;
      g[k+1]=z;
      if(analyse(g,k+2,&R)) continue;
      if(R.NG){ if(R.t>bestNG[R.e]){bestNG[R.e]=R.t; exNG[R.e][0]=y; exNG[R.e][1]=z;} if(R.AS && R.t>bestAS[R.e]) bestAS[R.e]=R.t; }
    }
  }
  for(int e=0;e<64;e++) if(bestNG[e]) printf("e=%d bestNG=%d (y=%lld z=%lld) bestAS=%d\n",e,bestNG[e],exNG[e][0],exNG[e][1],bestAS[e]);
  return 0;
}
