/* gq: tight case n = d + q(d+1), k = d + q, any q >= 2. Layer 1 (Theorem L), then the remainder R level by level:
   for j = d+2 .. k-2 every still-uncovered j-set A gets an interval [A, A u X], |X| = k - j, all of whose sets are
   uncovered: min-conflict local search (64 sampled X per step, mostly among points x with A u x uncovered;
   evict the conflicting same-level intervals);
   level k-1: uncovered (k-1)-sets matched to uncovered k-sets (maximum bipartite matching);
   uncovered k-sets: singletons. Output: truncated partition "F G" (decimal bitmasks), to stdout or file.
   usage: gq d q seed maxsteps out|-      exit 0 on success, 2/3 on failure (reported on stderr) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
#define ONE 1ULL
static int n,d,q,k; static long long C[66][66];
static int pc(u64 x){return __builtin_popcountll(x);}
static long rk(u64 S){ long r=0; int i=0; for(int b=0;b<n;b++) if(S>>b&1){ r+=C[b][i+1]; i++; } return r; }
static u64 *lev[66]; static long sz[66]; static unsigned char *st[66];
static u64 Yof(u64 F){ long pend=0; u64 Y=0;
  for(int rnd=0;rnd<2;rnd++) for(int i=0;i<n;i++){ if(F>>i&1) pend+=q; else { if(pend>0) pend--; else if(rnd==1) Y|=ONE<<i; } }
  return Y; }
static u64 rs=88172645463325252ULL; static u64 rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static int isfree(u64 S){ return !st[pc(S)][rk(S)]; }
static int allfree(u64 A,u64 X){ u64 t=X; while(1){ if(!isfree(A|t)) return 0; if(!t) break; t=(t-1)&X; } return 1; }
static void mark(u64 A,u64 X){ u64 t=X; while(1){ u64 S=A|t; st[pc(S)][rk(S)]=2; if(!t) break; t=(t-1)&X; } }
int main(int argc,char**argv){
  d=atoi(argv[1]); q=atoi(argv[2]); rs+=atoll(argv[3]); long tries=atol(argv[4]); n=d+q*(d+1); k=d+q;
  for(int i=0;i<66;i++){C[i][0]=1; for(int j=1;j<=i;j++) C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  for(int j=d;j<=k;j++){ sz[j]=C[n][j]; lev[j]=malloc(sizeof(u64)*sz[j]); st[j]=calloc(sz[j],1); long t=0;
    u64 S=(ONE<<j)-1; while(t<sz[j]){ lev[j][t++]=S; u64 c=S&-S, r=S+c; S=(((r^S)>>2)/c)|r; } }
  FILE *o=strcmp(argv[5],"-")?fopen(argv[5],"w"):stdout; long nint=0;
  for(long t=0;t<sz[d];t++){ u64 F=lev[d][t], Y=Yof(F); if(pc(Y)!=q){fprintf(stderr,"bad Y\n");return 1;}
    u64 u=Y; while(1){ u64 S=F|u; if(st[pc(S)][rk(S)]){fprintf(stderr,"overlap\n");return 1;} st[pc(S)][rk(S)]=1; if(!u)break; u=(u-1)&Y; }
    fprintf(o,"%llu %llu\n",F,F|Y); nint++; }
  fprintf(stderr,"n=%d d=%d q=%d k=%d remainder by level:",n,d,q,k);
  for(int j=d;j<=k;j++){ long c=0; for(long t=0;t<sz[j];t++) if(!st[j][t]) c++; fprintf(stderr," %ld",c);} fprintf(stderr,"\n");
  /* levels d+2..k-2: min-conflict local search per level (owner[j][rank] = interval id, -1 free, -2 permanent) */
  int *own[66]; for(int j=d;j<=k;j++){ own[j]=malloc(sizeof(int)*sz[j]); for(long t=0;t<sz[j];t++) own[j][t]= st[j][t]? -2 : -1; }
  long maxsteps=atol(argv[4]);
  for(int j=d+2;j<=k-2;j++){ int L=k-j;
    long cap=sz[j]; u64 *IA=malloc(sizeof(u64)*cap), *IX=malloc(sizeof(u64)*cap); char *alive=calloc(cap,1); long ni=0;
    long *qu=malloc(sizeof(long)*(4*cap+16)); long qh=0, qt=0;
    for(long t=0;t<sz[j];t++) if(own[j][t]==-1) qu[qt++]=t;
    for(long t=qt-1;t>0;t--){ long r=rnd()%(t+1); long tmp=qu[t]; qu[t]=qu[r]; qu[r]=tmp; }
    long steps=0, evict=0; long QC=4*cap+16;
    while(qh!=qt && steps<maxsteps){ long t=qu[qh]; qh=(qh+1)%QC; steps++;
      if(own[j][t]!=-1) continue;
      u64 A=lev[j][t]; int out[64],m=0; for(int i=0;i<n;i++) if(!(A>>i&1)) out[m++]=i;
      u64 bestX=0; int bestc=1<<30; int nbest=0; int confl[128]; int nconf;
      /* guided sampling: prefer points x with A u x still free (free elements listed first) */
      int fr[64], nf=0, bu[64], nbu=0; for(int i=0;i<m;i++){ u64 S=A|ONE<<out[i]; if(own[j+1][rk(S)]==-1) fr[nf++]=out[i]; else bu[nbu++]=out[i]; }
      for(int a=0;a<64;a++){ int idx[64]; int mm=0;
        u64 X=0;
        if(nf>=L && a<48){ for(int i=0;i<nf;i++) idx[i]=fr[i]; mm=nf; }
        else { for(int i=0;i<m;i++) idx[i]=out[i]; mm=m; }
        for(int i=0;i<L;i++){ int r=i+rnd()%(mm-i); int tmp=idx[i]; idx[i]=idx[r]; idx[r]=tmp; X|=ONE<<idx[i]; }
        int c=0, perm=0; nconf=0; u64 u=X; while(1){ u64 S=A|u; int o2=own[pc(S)][rk(S)];
          if(o2==-2){perm=1;break;} if(o2>=0){ int seen=0; for(int z=0;z<nconf;z++) if(confl[z]==o2) seen=1; if(!seen){ confl[nconf++]=o2; c++; } }
          if(!u)break; u=(u-1)&X; }
        if(perm) continue;
        if(c<bestc){bestc=c;bestX=X;nbest=1;} else if(c==bestc){ nbest++; if(rnd()%nbest==0) bestX=X; }
        if(c==0) break; }
      if(bestc==(1<<30)){ qu[qt]=t; qt=(qt+1)%QC; continue; }
      /* evict conflicts of bestX */
      u64 u=bestX; while(1){ u64 S=A|u; int jj=pc(S); long r=rk(S); int o2=own[jj][r];
        if(o2>=0 && alive[o2]){ alive[o2]=0; evict++; u64 A2=IA[o2], X2=IX[o2], v=X2;
          while(1){ u64 S2=A2|v; own[pc(S2)][rk(S2)]=-1; if(!v)break; v=(v-1)&X2; }
          qu[qt]=rk(A2); qt=(qt+1)%QC; }
        if(!u)break; u=(u-1)&bestX; }
      long id=ni++; if(ni>cap){ cap*=2; IA=realloc(IA,sizeof(u64)*cap); IX=realloc(IX,sizeof(u64)*cap); alive=realloc(alive,cap); }
      IA[id]=A; IX[id]=bestX; alive[id]=1;
      u=bestX; while(1){ u64 S=A|u; own[pc(S)][rk(S)]=id; if(!u)break; u=(u-1)&bestX; } }
    long cnt=0, fail=0; for(long i=0;i<ni;i++) if(alive[i]){ cnt++; fprintf(o,"%llu %llu\n",IA[i],IA[i]|IX[i]); nint++;
        u64 v=IX[i]; while(1){ u64 S=IA[i]|v; own[pc(S)][rk(S)]=-2; st[pc(S)][rk(S)]=2; if(!v)break; v=(v-1)&IX[i]; } }
    for(long t=0;t<sz[j];t++) if(own[j][t]==-1) fail++;
    fprintf(stderr,"level %d: %ld intervals of length %d, steps %ld, evictions %ld, failures %ld\n",j,cnt,L,steps,evict,fail);
    free(IA); free(IX); free(alive); free(qu); if(fail) return 2; }
  /* level k-1 matching */
  int j=k-1; long nb=sz[j], nc=sz[k];
  int *mB=malloc(sizeof(int)*nb), *mC=malloc(sizeof(int)*nc); for(long i=0;i<nb;i++)mB[i]=-1; for(long i=0;i<nc;i++)mC[i]=-1;
  long need=0, got=0;
  for(long t=0;t<nb;t++){ if(st[j][t]) continue; need++; u64 B=lev[j][t];
    for(int i=0;i<n;i++) if(!(B>>i&1)){ long rc=rk(B|ONE<<i); if(!st[k][rc] && mC[rc]<0){ mC[rc]=t; mB[t]=rc; got++; break; } } }
  fprintf(stderr,"level %d greedy matching: %ld of %ld\n",j,got,need);
  if(got<need){ int *vis=calloc(nc,sizeof(int)); int *parC=malloc(sizeof(int)*nc); int *qB=malloc(sizeof(int)*nb); int stamp=0;
    for(long t=0;t<nb;t++){ if(st[j][t] || mB[t]>=0) continue; stamp++; long qh=0,qt=0; qB[qt++]=t; long endC=-1;
      while(qh<qt && endC<0){ long b=qB[qh++]; u64 B=lev[j][b];
        for(int i=0;i<n && endC<0;i++) if(!(B>>i&1)){ long rc=rk(B|ONE<<i); if(st[k][rc]||vis[rc]==stamp) continue; vis[rc]=stamp; parC[rc]=b;
          if(mC[rc]<0) endC=rc; else qB[qt++]=mC[rc]; } }
      if(endC>=0){ long c=endC; while(1){ long b=parC[c]; long nx=mB[b]; mB[b]=c; mC[c]=b; if(b==t) break; c=nx; } got++; } }
    fprintf(stderr,"level %d final matching: %ld of %ld\n",j,got,need); }
  if(got<need) return 3;
  for(long t=0;t<nb;t++) if(!st[j][t]){ fprintf(o,"%llu %llu\n",lev[j][t],lev[k][mB[t]]); st[k][mB[t]]=2; nint++; }
  for(long t=0;t<nc;t++) if(!st[k][t]){ fprintf(o,"%llu %llu\n",lev[k][t],lev[k][t]); nint++; }
  fflush(o); if(o!=stdout) fclose(o); fprintf(stderr,"intervals %ld\n",nint); return 0; }
