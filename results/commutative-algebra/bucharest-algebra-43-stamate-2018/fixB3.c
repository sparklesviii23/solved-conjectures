/* fixB3.c -- H = < gB + {0,d,..,(L-1)d} >, |B|=3, best NG type with 3L generators per g. */
#include <stdio.h>
#include "nslib.h"
static NSR R;
int main(int argc,char**argv){
  ll B[3]={atoll(argv[1]),atoll(argv[2]),atoll(argv[3])}; int g0=atoi(argv[4]), g1=atoi(argv[5]); ll df=atoll(argv[6]); int L=atoi(argv[7]);
  for(ll g=g0; g<=g1; g++){ int best=0; ll bd=0; int cnt=0, bas=0;
    for(ll d=1; d<=df*B[2]; d++){ if(gcdll(g,d)!=1) continue;
      ll G[64]; int n=0; for(int i=0;i<3;i++) for(int j=0;j<L;j++) G[n++]=g*B[i]+j*d;
      if(analyse(G,n,&R)) continue; if(R.e!=n||!R.NG) continue; cnt++;
      if(R.t>best){best=R.t; bd=d; bas=R.AS;} }
    printf("g=%lld count=%d best=%d d=%lld AS=%d\n",g,cnt,best,bd,bas); fflush(stdout);} }
