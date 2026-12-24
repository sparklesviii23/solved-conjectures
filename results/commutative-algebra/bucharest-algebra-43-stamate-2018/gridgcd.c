/* gridgcd.c -- H = < gB, gB + d >, B={b1<b2<b3} random, gcd(g,d)=1. Max NG type per g. */
#include <stdio.h>
#include "nslib.h"
static unsigned long long rs=88172645463325252ULL;
static unsigned long long rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static NSR R;
int main(int argc,char**argv){
  int gmax=atoi(argv[1]), bmax=atoi(argv[2]); long N=atol(argv[3]); int thr=atoi(argv[4]); rs^=(unsigned long long)atol(argv[5])*2654435761ULL;
  int best[64]={0};
  for(long it=0;it<N;it++){
    ll g=1+(ll)(rnd()%gmax); ll b1=3+(ll)(rnd()%(bmax-3)); ll b2=b1+1+(ll)(rnd()%b1); ll b3=b2+1+(ll)(rnd()%b1);
    ll d=1+(ll)(rnd()%(3*g*b1)); if(gcdll(g,d)!=1) continue;
    ll G[6]={g*b1,g*b2,g*b3,g*b1+d,g*b2+d,g*b3+d};
    if(analyse(G,6,&R)) continue; if(R.e!=6||!R.NG) continue;
    if(R.t>best[g]) best[g]=R.t;
    if(R.t>=thr){ printf("HIT t=%d AS=%d g=%lld B=%lld %lld %lld d=%lld m=%d F=%lld\n",R.t,R.AS,g,b1,b2,b3,d,R.m,R.F); fflush(stdout);} }
  for(int g=1;g<=gmax;g++) printf("g=%d best=%d\n",g,best[g]);
}
