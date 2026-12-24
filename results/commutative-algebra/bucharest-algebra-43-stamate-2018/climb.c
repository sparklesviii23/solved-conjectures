/* climb.c -- stochastic hill climbing for numerical semigroups with exactly E
 * minimal generators that are nearly Gorenstein (mode 1) or almost symmetric
 * (mode 2), maximising the type.  Heuristic search only: it proves nothing; every
 * reported semigroup is re-checked exactly by ns.c / nsg.py.
 * Usage: ./climb E mode mmin mmax iters restarts seed
 */
#include <stdio.h>
#include "nslib.h"
static unsigned long long rs=88172645463325252ULL;
static unsigned long long rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static NSR R;
static int E, mode;
static int eval(ll *g){
  if(analyse(g,E,&R)) return -1;
  if(R.e!=E) return -1;
  int ok = mode==1 ? R.NG : R.AS;
  return ok ? R.t : -1;
}
int main(int argc,char**argv){
  E=atoi(argv[1]); mode=atoi(argv[2]); int mmin=atoi(argv[3]), mmax=atoi(argv[4]);
  long iters=atol(argv[5]); int restarts=atoi(argv[6]); rs ^= (unsigned long long)atol(argv[7])*2654435761ULL;
  int globalbest=0;
  for(int r=0;r<restarts;r++){
    ll g[64]; int cur=-1;
    /* random NG/AS start */
    for(long tries=0; cur<0 && tries<2000000; tries++){
      int m=mmin+(int)(rnd()%(mmax-mmin+1)); g[0]=m;
      for(int i=1;i<E;i++) g[i]=m+1+(ll)(rnd()%(2*m));
      cur=eval(g); if(cur>=0) memcpy(g,R.mg,sizeof(ll)*E);
    }
    if(cur<0) continue;
    for(long it=0; it<iters; it++){
      ll h[64]; memcpy(h,g,sizeof(ll)*E);
      int i=(int)(rnd()%E); int kind=(int)(rnd()%3);
      if(kind==0) h[i]+= (ll)(rnd()%7)-3;
      else if(kind==1) h[i]= h[0]+1+(ll)(rnd()%(3*h[0]));
      else { /* shift all non-multiplicity generators by c*k  (shifted families) */
        ll c=(ll)(rnd()%5)-2; for(int j=0;j<E;j++) h[j]+=c; }
      int ok=1; for(int j=0;j<E;j++) if(h[j]<mmin/2 || h[j]> 6*(ll)mmax) ok=0;
      if(!ok) continue;
      int s=eval(h);
      if(s>=cur){ memcpy(g,R.mg,sizeof(ll)*E); cur=s;
        if(cur>globalbest){ globalbest=cur; eval(g);
          printf("BEST t=%d m=%d F=%lld gens:",cur,R.m,R.F); for(int j=0;j<E;j++) printf(" %lld",R.mg[j]); printf("\n"); fflush(stdout);} }
    }
  }
  printf("DONE E=%d mode=%d best=%d\n",E,mode,globalbest);
  return 0;
}
