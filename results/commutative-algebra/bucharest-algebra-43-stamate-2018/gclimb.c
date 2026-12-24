/* gclimb.c -- hill climbing inside the family H = <a1,a2,a3,a1+d,a2+d,a3+d>
 * (exactly 6 minimal generators, NG required), maximising type. Heuristic.
 * Usage: ./gclimb a1 a2 a3 d iters step seed */
#include <stdio.h>
#include "nslib.h"
static unsigned long long rs=88172645463325252ULL;
static unsigned long long rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static NSR R;
static int ev(ll *p){ if(p[0]<3||p[1]<=p[0]||p[2]<=p[1]||p[3]<1) return -1;
  ll g[6]={p[0],p[1],p[2],p[0]+p[3],p[1]+p[3],p[2]+p[3]};
  if(analyse(g,6,&R)) return -1; if(R.e!=6||!R.NG) return -1; return R.t; }
int main(int argc,char**argv){
  ll p[4]; for(int i=0;i<4;i++) p[i]=atoll(argv[1+i]); long it=atol(argv[5]); int step=atoi(argv[6]); rs^=(unsigned long long)atol(argv[7])*2654435761ULL;
  int cur=ev(p), best=cur; printf("start t=%d\n",cur);
  for(long k=0;k<it;k++){ ll q[4]; memcpy(q,p,sizeof q);
    int nmv=1+(int)(rnd()%2);
    for(int z=0;z<nmv;z++){ int i=(int)(rnd()%4); q[i]+=(ll)(rnd()%(2*step+1))-step; }
    int s=ev(q); if(s>=cur){ memcpy(p,q,sizeof p); cur=s; if(cur>best){best=cur; printf("t=%d a=%lld %lld %lld d=%lld m=%d F=%lld AS=%d\n",cur,p[0],p[1],p[2],p[3],R.m,R.F,R.AS); fflush(stdout);} } }
  printf("final best=%d\n",best);
}
