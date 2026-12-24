/* offs.c -- shifted families H_s = < s + d : d in D >, D = {0<d1<..<d_{E-1}<=W}
 * random offset sets D, all shifts s in [smin, smax].  Records max type among
 * NG and among AS semigroups with exactly E minimal generators; prints every hit
 * with type >= thr.  Heuristic search; hits re-checked with ns.c.
 * Usage: ./offs E W nsets smin smax thr seed
 */
#include <stdio.h>
#include "nslib.h"
static unsigned long long rs=88172645463325252ULL;
static unsigned long long rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static NSR R;
int main(int argc,char**argv){
  int E=atoi(argv[1]), W=atoi(argv[2]); long ns=atol(argv[3]); int smin=atoi(argv[4]), smax=atoi(argv[5]), thr=atoi(argv[6]);
  rs^=(unsigned long long)atol(argv[7])*2654435761ULL;
  int bestNG=0,bestAS=0; long cntNG=0, tot=0; long hist[64]={0};
  for(long q=0;q<ns;q++){
    int d[64]; d[0]=0; int k=1;
    while(k<E){ int x=1+(int)(rnd()%W); int dup=0; for(int j=0;j<k;j++) if(d[j]==x) dup=1; if(!dup) d[k++]=x; }
    for(int s=smin;s<=smax;s++){
      ll g[64]; for(int j=0;j<E;j++) g[j]=s+d[j];
      if(analyse(g,E,&R)) continue; tot++;
      if(R.e!=E || !R.NG) continue;
      cntNG++; if(R.t<64) hist[R.t]++;
      if(R.t>bestNG) bestNG=R.t;
      if(R.AS && R.t>bestAS) bestAS=R.t;
      if(R.t>=thr){ printf("HIT t=%d AS=%d m=%d F=%lld gens:",R.t,R.AS,R.m,R.F); for(int j=0;j<E;j++) printf(" %lld",R.mg[j]); printf("\n"); fflush(stdout);}
    }
  }
  printf("DONE tot=%ld NG=%ld bestNG=%d bestAS=%d hist:",tot,cntNG,bestNG,bestAS);
  for(int i=0;i<64;i++) if(hist[i]) printf(" %d:%ld",i,hist[i]); printf("\n");
  return 0;
}
