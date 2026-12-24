/* gridg.c -- random H = < A + {0,d,..,(q-1)d} >, |A| = p, a1 in [10,amax].
 * Histogram of types of NG members with exactly p*q generators, by multiplicity band.
 * Usage: ./gridg p q amax N thr seed */
#include <stdio.h>
#include "nslib.h"
static unsigned long long rs=88172645463325252ULL;
static unsigned long long rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static NSR R;
int main(int argc,char**argv){
  int p=atoi(argv[1]), q=atoi(argv[2]), amax=atoi(argv[3]); long N=atol(argv[4]); int thr=atoi(argv[5]); rs^=(unsigned long long)atol(argv[6])*2654435761ULL;
  int E=p*q; int band[8]={0};
  for(long it=0;it<N;it++){
    ll a[16]; a[0]=10+(ll)(rnd()%(amax-10));
    for(int i=1;i<p;i++) a[i]=a[0]+1+(ll)(rnd()%(2*a[0]));
    ll d=1+(ll)(rnd()%a[0]);
    ll g[64]; int k=0; for(int i=0;i<p;i++) for(int j=0;j<q;j++) g[k++]=a[i]+j*d;
    if(analyse(g,E,&R)) continue; if(R.e!=E||!R.NG) continue;
    int b=0; while(b<7 && (R.m>>(b+4))) b++;
    if(R.t>band[b]) band[b]=R.t;
    if(R.t>=thr){ printf("HIT t=%d AS=%d m=%d F=%lld gens:",R.t,R.AS,R.m,R.F); for(int i=0;i<R.e;i++) printf(" %lld",R.mg[i]); printf("\n"); fflush(stdout);} }
  printf("max NG type by multiplicity band [16*2^b,32*2^b):"); for(int b=0;b<8;b++) printf(" %d",band[b]); printf("\n");
}
