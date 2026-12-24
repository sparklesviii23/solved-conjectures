/* q4: tight case q = 4 (n = 5d+4, k = d+4). Layer 1 (Theorem L) + a computed partition of the remainder R:
   Step A: every A in R_{d+2} gets an interval [A, A u {x,y}] (greedy, pairs tried in a pseudo-random order);
   Step B: every remaining B in R_{d+3} gets [B, B u {z}] (maximum bipartite matching, augmenting paths);
   remaining (d+4)-sets of R are singletons. Writes the truncated partition (levels d..k, tops exactly k) as
   "F G" bitmask lines.  usage: q4 d seed out.txt */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
#define ONE 1ULL
static int n,d,q,k; static long long C[66][66];
static int pc(u64 x){return __builtin_popcountll(x);}
static long rk(u64 S){ long r=0; int i=0; for(int b=0;b<n;b++) if(S>>b&1){ r+=C[b][i+1]; i++; } return r; }
static u64 *lev[40]; static long sz[40];
static u64 Yof(u64 F){ long pend=0; u64 Y=0;
  for(int rnd=0;rnd<2;rnd++) for(int i=0;i<n;i++){ if(F>>i&1) pend+=q; else { if(pend>0) pend--; else if(rnd==1) Y|=ONE<<i; } }
  return Y; }
static u64 rs=88172645463325252ULL; static u64 rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
int main(int argc,char**argv){
  d=atoi(argv[1]); rs+=atoll(argv[2]); q=4; n=d+q*(d+1); k=d+q;
  for(int i=0;i<66;i++){C[i][0]=1; for(int j=1;j<=i;j++) C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  for(int j=d;j<=k;j++){ sz[j]=C[n][j]; lev[j]=malloc(sizeof(u64)*sz[j]); long t=0;
    u64 S=(ONE<<j)-1; while(t<sz[j]){ lev[j][t++]=S; u64 c=S&-S, r=S+c; S=(((r^S)>>2)/c)|r; } }
  /* state per set: 0 free (in R), 1 layer1, 2 used */
  char *st[40]; for(int j=d;j<=k;j++) st[j]=calloc(sz[j],1);
  FILE *o=strcmp(argv[3],"-")?fopen(argv[3],"w"):stdout; long nint=0;
  for(long t=0;t<sz[d];t++){ u64 F=lev[d][t], Y=Yof(F); if(pc(Y)!=q){fprintf(stderr,"bad Y\n");return 1;}
    u64 u=Y; while(1){ u64 S=F|u; long r=rk(S); int j=pc(S); if(st[j][r]){fprintf(stderr,"overlap\n");return 1;} st[j][r]=1; if(!u)break; u=(u-1)&Y; }
    fprintf(o,"%llu %llu\n",F,F|Y); nint++; }
  long R[40]; for(int j=d;j<=k;j++){ R[j]=0; for(long t=0;t<sz[j];t++) if(!st[j][t]) R[j]++; }
  fprintf(stderr,"n=%d d=%d k=%d |R| by level: ",n,d,k); for(int j=d;j<=k;j++) fprintf(stderr,"%ld ",R[j]); fprintf(stderr,"\n");
  /* Step A */
  long failA=0; static int pairs[2100][2]; int np=0;
  for(long t=0;t<sz[d+2];t++){ if(st[d+2][t]) continue; u64 A=lev[d+2][t];
    int out[64],m=0; for(int i=0;i<n;i++) if(!(A>>i&1)) out[m++]=i;
    np=0; for(int a=0;a<m;a++) for(int b=a+1;b<m;b++){pairs[np][0]=out[a];pairs[np][1]=out[b];np++;}
    for(int i=np-1;i>0;i--){ int j=rnd()%(i+1); int x0=pairs[i][0],x1=pairs[i][1]; pairs[i][0]=pairs[j][0];pairs[i][1]=pairs[j][1];pairs[j][0]=x0;pairs[j][1]=x1; }
    int done=0;
    for(int p=0;p<np && !done;p++){ u64 X=A|ONE<<pairs[p][0], Yy=A|ONE<<pairs[p][1], T=X|Yy;
      long rx=rk(X), ry=rk(Yy), rt=rk(T);
      if(st[d+3][rx]||st[d+3][ry]||st[d+4][rt]) continue;
      st[d+3][rx]=st[d+3][ry]=2; st[d+4][rt]=2; st[d+2][t]=2; fprintf(o,"%llu %llu\n",A,T); nint++; done=1; }
    if(!done) failA++; }
  fprintf(stderr,"step A: failures %ld\n",failA); if(failA) return 2;
  /* Step B: left = free (d+3)-sets, right = free (d+4)-sets; Kuhn augmenting paths with greedy start */
  long nb=sz[d+3], nc=sz[d+4];
  int *matchB=malloc(sizeof(int)*nb), *matchC=malloc(sizeof(int)*nc); for(long i=0;i<nb;i++)matchB[i]=-1; for(long i=0;i<nc;i++)matchC[i]=-1;
  long need=0, got=0;
  for(long t=0;t<nb;t++){ if(st[d+3][t]) continue; need++; u64 B=lev[d+3][t];
    for(int i=0;i<n;i++) if(!(B>>i&1)){ long rc=rk(B|ONE<<i); if(!st[d+4][rc] && matchC[rc]<0){ matchC[rc]=t; matchB[t]=rc; got++; break; } } }
  fprintf(stderr,"step B greedy: %ld of %ld\n",got,need);
  /* augment: BFS-free DFS with visited stamps */
  int *vis=calloc(nc,sizeof(int)); int stamp=0; long *stk=malloc(sizeof(long)*4*(nb+1));
  for(long t=0;t<nb;t++){ if(st[d+3][t] || matchB[t]>=0) continue; stamp++;
    /* iterative DFS: alternate B -> C (free or matched) */
    long *par=malloc(0); free(par);
    /* simple recursive-depth-limited search */
    int found=0; long path[64][2]; int depth=0; long cur=t;
    /* BFS over B vertices */
    long *qB=malloc(sizeof(long)*nb); long *fromC=NULL; long qh=0,qt=0; qB[qt++]=t;
    long *prevB=malloc(sizeof(long)*1); free(prevB);
    /* store parent of C via array */
    static long *parC=NULL; if(!parC) parC=malloc(sizeof(long)*nc);
    long endC=-1;
    while(qh<qt && endC<0){ long b=qB[qh++]; u64 B=lev[d+3][b];
      for(int i=0;i<n && endC<0;i++) if(!(B>>i&1)){ long rc=rk(B|ONE<<i); if(st[d+4][rc]||vis[rc]==stamp) continue; vis[rc]=stamp; parC[rc]=b;
        if(matchC[rc]<0) endC=rc; else qB[qt++]=matchC[rc]; } }
    if(endC>=0){ long c=endC; while(1){ long b=parC[c]; long nxt=matchB[b]; matchB[b]=c; matchC[c]=b; if(b==t) break; c=nxt; } got++; }
    free(qB); (void)found;(void)path;(void)depth;(void)cur;(void)fromC;(void)stk;
  }
  fprintf(stderr,"step B final: %ld of %ld\n",got,need); if(got<need) return 3;
  for(long t=0;t<nb;t++) if(!st[d+3][t]){ fprintf(o,"%llu %llu\n",lev[d+3][t],lev[d+4][matchB[t]]); st[d+4][matchB[t]]=2; nint++; }
  for(long t=0;t<nc;t++) if(!st[d+4][t]){ fprintf(o,"%llu %llu\n",lev[d+4][t],lev[d+4][t]); nint++; }
  fflush(o); if(o!=stdout) fclose(o); fprintf(stderr,"intervals %ld\n",nint); return 0; }
