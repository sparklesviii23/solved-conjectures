/* grid2.c -- H = < a1,a2,a3, a1+d,a2+d,a3+d > exhaustive over a1<=amax, a2,a3 in (a1, a1+span], fixed d.
 * Prints NG hits with type >= thr. Usage: ./grid2 d amin amax span thr */
#include <stdio.h>
#include "nslib.h"
static NSR R;
int main(int argc,char**argv){
  ll d=atoll(argv[1]); int amin=atoi(argv[2]), amax=atoi(argv[3]), span=atoi(argv[4]), thr=atoi(argv[5]);
  long hist[300]={0};
  for(ll a1=amin;a1<=amax;a1++) for(ll a2=a1+1;a2<=a1+span;a2++) for(ll a3=a2+1;a3<=a1+span;a3++){
    if(a2==a1+d || a3==a1+d || a3==a2+d) continue;
    ll g[6]={a1,a2,a3,a1+d,a2+d,a3+d};
    if(analyse(g,6,&R)) continue;
    if(R.e!=6 || !R.NG) continue;
    hist[R.t]++;
    if(R.t>=thr){ printf("HIT t=%d AS=%d m=%d F=%lld a=%lld %lld %lld d=%lld\n",R.t,R.AS,R.m,R.F,a1,a2,a3,d); fflush(stdout);} }
  printf("hist NG d=%lld:",d); for(int i=0;i<300;i++) if(hist[i]) printf(" %d:%ld",i,hist[i]); printf("\n");
}
