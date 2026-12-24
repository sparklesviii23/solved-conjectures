/* fixBk.c -- H = < gB, gB + d >, B given (k elements), g in [g0,g1], d in [1,dmax] with gcd(g,d)=1.
 * Best NG type with exactly 2k minimal generators, per g. Usage: ./fixBk g0 g1 dmaxfactor b1 .. bk */
#include <stdio.h>
#include "nslib.h"
static NSR R;
int main(int argc,char**argv){
  int g0=atoi(argv[1]), g1=atoi(argv[2]); ll df=atoll(argv[3]); int k=argc-4; ll B[32]; for(int i=0;i<k;i++) B[i]=atoll(argv[4+i]);
  for(ll g=g0; g<=g1; g++){ int best=0; ll bd=0; int cnt=0; int bas=0;
    for(ll d=1; d<=df*B[k-1]; d++){ if(gcdll(g,d)!=1) continue;
      ll G[64]; for(int i=0;i<k;i++){ G[i]=g*B[i]; G[k+i]=g*B[i]+d; }
      if(analyse(G,2*k,&R)) continue; if(R.e!=2*k||!R.NG) continue; cnt++;
      if(R.t>best){best=R.t; bd=d; bas=R.AS;} }
    printf("g=%lld count=%d best=%d d=%lld AS=%d\n",g,cnt,best,bd,bas); fflush(stdout);} }
