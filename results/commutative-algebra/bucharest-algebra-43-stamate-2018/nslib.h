/* nslib.h -- core exact routines shared by the C search programs.
 * analyse(g,n,&R): Apery set (Dijkstra, binary heap), minimal generators,
 * F, genus, PF, type, NG (generator criterion), AS (definition). */
#ifndef NSLIB_H
#define NSLIB_H
#include <stdlib.h>
#include <string.h>
typedef long long ll;
#define MAXM 4096
typedef struct { int m; ll F, genus; int e, t, NG, AS; ll mg[64]; ll pf[MAXM]; ll Ap[MAXM]; } NSR;

static ll gcdll(ll a, ll b){ while(b){ ll t=a%b; a=b; b=t;} return a<0?-a:a; }
static int nsin(const NSR *R, ll x){ if(x<0) return 0; return x >= R->Ap[x % R->m]; }

/* returns 0 on success, -1 on gcd != 1 or m too big */
static int analyse(const ll *gin, int n, NSR *R){
  ll g[64]; if(n>64) return -1;
  for(int i=0;i<n;i++) g[i]=gin[i];
  for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(g[j]<g[i]){ll t=g[i];g[i]=g[j];g[j]=t;}
  ll d=0; for(int i=0;i<n;i++) d=gcdll(d,g[i]);
  if(d!=1) return -1;
  int m=(int)g[0]; if(m>MAXM) return -1; R->m=m;
  /* Dijkstra with binary heap */
  static ll hk[MAXM*64]; static int hv[MAXM*64]; int hs=0;
  static char done[MAXM];
  for(int i=0;i<m;i++){ R->Ap[i]=-1; done[i]=0; }
  R->Ap[0]=0; hk[0]=0; hv[0]=0; hs=1;
  while(hs){
    ll k=hk[0]; int u=hv[0];
    hs--; { ll kk=hk[hs]; int vv=hv[hs]; int i=0; while(1){ int c=2*i+1; if(c>=hs) break; if(c+1<hs && hk[c+1]<hk[c]) c++; if(hk[c]>=kk) break; hk[i]=hk[c]; hv[i]=hv[c]; i=c;} hk[i]=kk; hv[i]=vv; }
    if(done[u]) continue; done[u]=1; (void)k;
    for(int j=1;j<n;j++){ ll w=R->Ap[u]+g[j]; int r=(int)(w%m);
      if(R->Ap[r]<0 || w<R->Ap[r]){ R->Ap[r]=w; int i=hs++; while(i>0){ int p=(i-1)/2; if(hk[p]<=w) break; hk[i]=hk[p]; hv[i]=hv[p]; i=p;} hk[i]=w; hv[i]=r; } }
  }
  int e=0;
  for(int i=0;i<n;i++){
    ll x=g[i]; int red=0; if(i>0 && g[i]==g[i-1]) continue;
    for(int j=0;j<i && !red;j++) if(g[j]<x && nsin(R,x-g[j])) red=1;
    if(!red) R->mg[e++]=x;
  }
  R->e=e;
  ll F=-1, gen=0;
  for(int i=0;i<m;i++){ if(R->Ap[i]-m>F) F=R->Ap[i]-m; gen += (R->Ap[i]-i)/m; }
  R->F=F; R->genus=gen;
  int t=0;
  for(int i=1;i<m;i++){
    ll w=R->Ap[i]; int maxl=1;
    for(int k=1;k<e && maxl;k++){ ll z=w+R->mg[k]; if(R->Ap[z%m]==z) maxl=0; }
    if(maxl) R->pf[t++]=w-m;
  }
  /* sort pf */
  for(int i=1;i<t;i++){ ll v=R->pf[i]; int j=i-1; while(j>=0 && R->pf[j]>v){ R->pf[j+1]=R->pf[j]; j--; } R->pf[j+1]=v; }
  R->t=(m==1)?0:t;
  int NG=1;
  for(int k=0;k<e && NG;k++){
    int ok=0;
    for(int a=t-1;a>=0 && !ok;a--){
      int all=1;
      for(int b=0;b<t && all;b++) if(!nsin(R,R->mg[k]+R->pf[a]-R->pf[b])) all=0;
      if(all) ok=1;
    }
    if(!ok) NG=0;
  }
  R->NG=(m==1)?1:NG;
  /* AS via Nari: pf sorted f_1<..<f_t=F, AS iff f_i + f_{t-i} = F for 1<=i<=t-1 */
  int AS=1;
  for(int i=0;i<t-1 && AS;i++) if(R->pf[i]+R->pf[t-2-i]!=F) AS=0;
  R->AS=AS;
  return 0;
}
#endif
