/* anneal.c -- simulated annealing over generating sets with exactly E minimal
 * generators; score = type - lambda * (number of minimal generators failing the
 * NG criterion).  Heuristic search only; reported semigroups are re-checked by ns.c.
 * Usage: ./anneal E mmin mmax iters restarts seed lambda
 */
#include <stdio.h>
#include <math.h>
#include "nslib.h"
static unsigned long long rs=88172645463325252ULL;
static unsigned long long rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static double ur(void){ return (rnd()>>11)*(1.0/9007199254740992.0); }
static NSR R; static int E; static double lam;
static int nfail(void){
  int f=0; int t=R.t;
  for(int k=0;k<R.e;k++){ int ok=0;
    for(int a=t-1;a>=0&&!ok;a--){ int all=1; for(int b=0;b<t&&all;b++) if(!nsin(&R,R.mg[k]+R.pf[a]-R.pf[b])) all=0; if(all) ok=1; }
    if(!ok) f++; }
  return f;
}
static double score(ll *g, int *isng){
  *isng=0;
  if(analyse(g,E,&R)) return -1e9;
  if(R.e!=E) return -1e9;
  int f=nfail(); *isng=(f==0);
  return R.t - lam*f;
}
int main(int argc,char**argv){
  E=atoi(argv[1]); int mmin=atoi(argv[2]), mmax=atoi(argv[3]); long iters=atol(argv[4]);
  int restarts=atoi(argv[5]); rs^=(unsigned long long)atol(argv[6])*2654435761ULL; lam=atof(argv[7]);
  int best=0;
  for(int r=0;r<restarts;r++){
    ll g[64]; double cur=-1e9; int ng;
    while(cur<-1e8){ int m=mmin+(int)(rnd()%(mmax-mmin+1)); g[0]=m; for(int i=1;i<E;i++) g[i]=m+1+(ll)(rnd()%(2*m)); cur=score(g,&ng); }
    memcpy(g,R.mg,sizeof(ll)*E);
    for(long it=0;it<iters;it++){
      double T=2.0*(1.0-(double)it/iters)+0.05;
      ll h[64]; memcpy(h,g,sizeof(ll)*E);
      int i=(int)(rnd()%E); int kind=(int)(rnd()%3);
      if(kind==0) h[i]+=(ll)(rnd()%7)-3;
      else if(kind==1) h[i]=h[0]+1+(ll)(rnd()%(3*h[0]));
      else { ll c=(ll)(rnd()%5)-2; for(int j=0;j<E;j++) h[j]+=c; }
      int ok=1; for(int j=0;j<E;j++) if(h[j]<mmin || h[j]>8*(ll)mmax) ok=0;
      if(!ok) continue;
      double s=score(h,&ng); if(s<-1e8) continue;
      if(s>=cur || ur()<exp((s-cur)/T)){ cur=s; memcpy(g,R.mg,sizeof(ll)*E);
        if(ng && R.t>best){ best=R.t; printf("BEST t=%d m=%d F=%lld AS=%d gens:",R.t,R.m,R.F,R.AS); for(int j=0;j<E;j++) printf(" %lld",R.mg[j]); printf("\n"); fflush(stdout);} }
    }
  }
  printf("DONE best=%d\n",best); return 0;
}
