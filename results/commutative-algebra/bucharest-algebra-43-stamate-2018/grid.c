/* grid.c -- semigroups H = < A + {0,d} >, A = {a1<a2<a3}: random parameters.
 * Prints NG hits with type >= thr. Usage: ./grid amax N thr seed */
#include <stdio.h>
#include "nslib.h"
static unsigned long long rs=88172645463325252ULL;
static unsigned long long rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static NSR R;
int main(int argc,char**argv){
  int amax=atoi(argv[1]); long N=atol(argv[2]); int thr=atoi(argv[3]); rs^=(unsigned long long)atol(argv[4])*2654435761ULL;
  long hist[200]={0}, histAS[200]={0};
  for(long q=0;q<N;q++){
    ll a1=10+(ll)(rnd()%(amax-10)); ll a2=a1+1+(ll)(rnd()%a1); ll a3=a2+1+(ll)(rnd()%a1); ll d=1+(ll)(rnd()%a1);
    ll g[6]={a1,a2,a3,a1+d,a2+d,a3+d};
    if(analyse(g,6,&R)) continue;
    if(R.e!=6 || !R.NG) continue;
    hist[R.t]++; if(R.AS) histAS[R.t]++;
    if(R.t>=thr){ printf("HIT t=%d AS=%d m=%d F=%lld a=%lld %lld %lld d=%lld\n",R.t,R.AS,R.m,R.F,a1,a2,a3,d); fflush(stdout);} }
  printf("hist NG:"); for(int i=0;i<200;i++) if(hist[i]) printf(" %d:%ld",i,hist[i]); printf("\nhist AS:"); for(int i=0;i<200;i++) if(histAS[i]) printf(" %d:%ld",i,histAS[i]); printf("\n");
}
