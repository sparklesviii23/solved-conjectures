/* Exact sdepth test for T/I, I = monomial ideal of independent sets of G.
   Encoding A (Keller-Young normal form): sdepth(P) >= d iff the elements of P of size < d
   are partitioned by intervals [F,G], G in P, |G| = d (P is a down-set).
   Exact cover by DLX: primary items = H in P, |H| < d; secondary items = G in P, |G| = d.
   Usage: sdlx DOFF NODELIM PARTFILE TRIES (try 1 deterministic, then randomized restarts; UNSAT only claimed from a complete deterministic run) < graphs   (tests d = gamma + DOFF)
   Output per graph: n m edges | g gamma d result nodes                         */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static int n, N, full2, fulln, adj[16];
static int indep(int S){ for(int i=0;i<n;i++) if((S>>i&1)&&(adj[i]&S)) return 0; return 1; }
static int inI(int H){ int A=H&fulln, B=(H>>n)&fulln; return ((A|B)==fulln) && indep(fulln&~B); }
/* DLX */
static unsigned long long rs=88172645463325252ULL; static int RANDOM=0;
static unsigned rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (unsigned)(rs>>11); }

static int *L,*R,*U,*D,*C,*S,*ROW; static int nn, ncol;
static int *rowF,*rowG; static int nrows;
static ll nodes, nodelim; static int *sol; static int depth;
static void cover(int c){ L[R[c]]=L[c]; R[L[c]]=R[c];
  for(int i=D[c];i!=c;i=D[i]) for(int j=R[i];j!=i;j=R[j]){ U[D[j]]=U[j]; D[U[j]]=D[j]; S[C[j]]--; } }
static void uncover(int c){ for(int i=U[c];i!=c;i=U[i]) for(int j=L[i];j!=i;j=L[j]){ S[C[j]]++; U[D[j]]=j; D[U[j]]=j; }
  L[R[c]]=c; R[L[c]]=c; }
static int search(int k){
  if(R[0]==0){ depth=k; return 1; }
  if(++nodes>nodelim) return -1;
  int c=-1, best=1<<30, ties=0; for(int j=R[0];j!=0;j=R[j]){ if(S[j]<best){best=S[j];c=j;ties=1; if(best==0)break;} else if(S[j]==best && RANDOM){ ties++; if(rnd()%ties==0) c=j; } }
  if(best==0) return 0;
  cover(c);
  for(int r=D[c];r!=c;r=D[r]){ sol[k]=ROW[r];
    for(int j=R[r];j!=r;j=R[j]) cover(C[j]);
    int x=search(k+1);
    for(int j=L[r];j!=r;j=L[j]) uncover(C[j]);
    if(x!=0){ uncover(c); return x; } }
  uncover(c); return 0;
}
static ll binom(int a,int b){ if(b<0||a<b) return 0; ll r=1; for(int i=1;i<=b;i++) r=r*(a-b+i)/i; return r; }
int main(int argc,char**argv){
  int doff=atoi(argv[1]); nodelim=atoll(argv[2]); FILE*pf=fopen(argv[3],"w");
  int m; while(scanf("%d %d",&n,&m)==2){
    int eu[64],ev[64]; memset(adj,0,sizeof adj);
    for(int i=0;i<m;i++){ scanf("%d %d",&eu[i],&ev[i]); adj[eu[i]]|=1<<ev[i]; adj[ev[i]]|=1<<eu[i]; }
    N=2*n; full2=(1<<N)-1; fulln=(1<<n)-1;
    int g=0; for(int S0=0;S0<=fulln;S0++) g+=indep(S0);
    int gam=-1; for(int d=0;d<N;d++) if(binom(3*n-d-1,n)>=g) gam=d;
    int d=gam+doff;
    /* columns */
    int *col=malloc(sizeof(int)*(1<<N)); ncol=0;
    for(int H=0;H<=full2;H++){ col[H]=0; if(!inI(H) && __builtin_popcount(H)<=d) col[H]=++ncol; }
    /* count primary: those with size<d; order: primaries first in header list */
    ll maxn = 1+ncol; for(int G=0;G<=full2;G++) if(col[G]&&__builtin_popcount(G)==d){ ll t=1; for(int i=0;i<d;i++) t*=3; maxn+=t; }
    L=malloc(sizeof(int)*maxn);R=malloc(sizeof(int)*maxn);U=malloc(sizeof(int)*maxn);D=malloc(sizeof(int)*maxn);
    C=malloc(sizeof(int)*maxn);ROW=malloc(sizeof(int)*maxn);S=malloc(sizeof(int)*(ncol+1));
    L[0]=0;R[0]=0;
    for(int H=0;H<=full2;H++) if(col[H]){ int c=col[H]; U[c]=D[c]=c; C[c]=c; S[c]=0;
      if(__builtin_popcount(H)<d){ L[c]=L[0]; R[c]=0; R[L[0]]=c; L[0]=c; } else { L[c]=R[c]=c; } }
    nn=ncol+1; int cap=1<<20; rowF=malloc(sizeof(int)*cap); rowG=malloc(sizeof(int)*cap); nrows=0;
    for(int G=0;G<=full2;G++) if(col[G]&&__builtin_popcount(G)==d){
      for(int F=G;;F=(F-1)&G){ if(F!=G){ if(nrows>=cap){cap*=2;rowF=realloc(rowF,sizeof(int)*cap);rowG=realloc(rowG,sizeof(int)*cap);}
          int r=nrows++; rowF[r]=F; rowG[r]=G; int first=-1;
          int X=G&~F; for(int Y=X;;Y=(Y-1)&X){ int H=F|Y; int c=col[H]; int x=nn++;
              C[x]=c; ROW[x]=r; U[x]=U[c]; D[x]=c; D[U[c]]=x; U[c]=x; S[c]++;
              if(first<0){first=x;L[x]=R[x]=x;} else { L[x]=L[first]; R[x]=first; R[L[first]]=x; L[first]=x; }
              if(Y==0) break; } }
        if(F==0) break; } }
    sol=malloc(sizeof(int)*(ncol+2)); nodes=0;
    int res; if(d<0) res=0; else { int tries=atoi(argv[4]); ll tot=0; RANDOM=0; res=search(0); tot=nodes;
      for(int t=1;t<tries && res==-1;t++){ RANDOM=1; rs=0x9E3779B97F4A7C15ULL*(t+1)+m; nodes=0; /* restore structure: search leaves it intact */ res=search(0); tot+=nodes; if(res==0) res=-2; } nodes=tot; if(res==-2) res=-1; }
    printf("%d %d",n,m); for(int i=0;i<m;i++) printf(" %d-%d",eu[i]+1,ev[i]+1);
    printf(" | g=%d gamma=%d d=%d %s nodes=%lld\n",g,gam,d,res==1?"SAT":res==0?"UNSAT":"LIMIT",nodes); fflush(stdout);
    if(res==1){ fprintf(pf,"G %d %d",n,m); for(int i=0;i<m;i++) fprintf(pf," %d %d",eu[i],ev[i]); fprintf(pf," D %d K %d",d,depth);
      for(int i=0;i<depth;i++) fprintf(pf," %d:%d",rowF[sol[i]],rowG[sol[i]]); fprintf(pf,"\n"); }
    free(col);free(L);free(R);free(U);free(D);free(C);free(ROW);free(S);free(rowF);free(rowG);free(sol);
  }
  fclose(pf); return 0; }
