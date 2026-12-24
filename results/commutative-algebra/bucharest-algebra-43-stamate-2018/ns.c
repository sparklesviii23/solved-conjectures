/* ns.c -- exact numerical semigroup toolkit.
 * Input (stdin): one semigroup per line, generators separated by spaces
 * (gcd must be 1). Output per line:
 *   gens(minimal) | m F g e t | NG AS | PF list
 * Apery set w.r.t. the smallest generator m by Dijkstra on Z/m.
 * x in H  iff  x >= Ap[x mod m].
 * PF(H) = { w - m : w in Ap maximal for <=_H }.
 * NG (nearly Gorenstein): for every minimal generator n there is f in PF
 *    with n + f - f' in H for all f' in PF   (criterion proved in answer.md).
 * AS (almost symmetric): every gap x with F-x a gap lies in PF (definition).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef long long ll;
static ll *Ap; static int m;
static int inH(ll x){ if(x<0) return 0; return x >= Ap[x % m]; }

static ll gcdl(ll a, ll b){ while(b){ ll t=a%b; a=b; b=t;} return a<0?-a:a; }

int main(int argc, char **argv){
  char line[1<<16];
  int verbose = (argc>1 && strcmp(argv[1],"-q")!=0);
  while(fgets(line,sizeof line,stdin)){
    ll g[256]; int n=0; char *p=line, *q;
    while(1){ ll v=strtoll(p,&q,10); if(q==p) break; if(v>0 && n<256) g[n++]=v; p=q; }
    if(n==0) continue;
    /* sort */
    for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(g[j]<g[i]){ll t=g[i];g[i]=g[j];g[j]=t;}
    ll d=0; for(int i=0;i<n;i++) d=gcdl(d,g[i]);
    if(d!=1){ printf("ERR gcd %lld\n",d); continue; }
    m=(int)g[0];
    Ap=malloc(sizeof(ll)*m); char *done=calloc(m,1);
    for(int i=0;i<m;i++) Ap[i]=-1; Ap[0]=0;
    /* Dijkstra, O(m^2) simple version is fine for m <= 1e4; use O(m*n) with bucket? simple */
    for(int it=0;it<m;it++){
      int u=-1; for(int i=0;i<m;i++) if(!done[i] && Ap[i]>=0 && (u<0 || Ap[i]<Ap[u])) u=i;
      if(u<0) break; done[u]=1;
      for(int k=1;k<n;k++){ ll w=Ap[u]+g[k]; int r=(int)(w%m); if(Ap[r]<0 || w<Ap[r]) Ap[r]=w; }
    }
    /* minimal generators */
    ll mg[256]; int e=0;
    for(int i=0;i<n;i++){
      ll x=g[i]; int red=0;
      if(i>0 && g[i]==g[i-1]) continue;
      for(int j=0;j<n && !red;j++){ if(g[j]>=x) break; if(inH(x-g[j]) && x-g[j]>0) red=1; }
      if(!red) mg[e++]=x;
    }
    ll F=-1, gen=0;
    for(int i=0;i<m;i++){ if(Ap[i]-m>F) F=Ap[i]-m; gen += (Ap[i]-i)/m; }
    /* PF */
    ll *pf=malloc(sizeof(ll)*m); int t=0;
    for(int i=1;i<m;i++){
      ll w=Ap[i]; int maxl=1;
      for(int k=1;k<e && maxl;k++){ ll z=w+mg[k]; if(Ap[z%m]==z) maxl=0; }
      if(maxl) pf[t++]=w-m;
    }
    for(int i=0;i<t;i++) for(int j=i+1;j<t;j++) if(pf[j]<pf[i]){ll tt=pf[i];pf[i]=pf[j];pf[j]=tt;}
    if(m==1){ t=0; }
    /* NG */
    int NG=1;
    for(int k=0;k<e && NG;k++){
      int ok=0;
      for(int a=0;a<t && !ok;a++){
        int all=1;
        for(int b=0;b<t && all;b++) if(!inH(mg[k]+pf[a]-pf[b])) all=0;
        if(all) ok=1;
      }
      if(!ok) NG=0;
    }
    if(m==1) NG=1;
    /* AS */
    int AS=1;
    for(ll x=1;x<=F && AS;x++){
      if(!inH(x) && !inH(F-x)){
        int in=0; for(int a=0;a<t;a++) if(pf[a]==x) in=1;
        if(!in) AS=0;
      }
    }
    for(int i=0;i<e;i++) printf("%lld%s",mg[i],i+1<e?" ":"");
    printf(" | %d %lld %lld %d %d | NG=%d AS=%d",m,F,gen,e,t,NG,AS);
    if(verbose){ printf(" | PF"); for(int i=0;i<t;i++) printf(" %lld",pf[i]); }
    printf("\n"); fflush(stdout);
    free(Ap); free(done); free(pf);
  }
  return 0;
}
