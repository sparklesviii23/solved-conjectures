/* ext.c: beam search by one-vertex extensions.
   usage: ext I W L seed < seeds   (seeds in ad.c format)
   From each graph in the beam, add one new vertex z whose neighbourhood N is a subset of a closed
   neighbourhood N[c] (all c, all subsets of size >= 1).  Keep extensions with alpha <= I and
   2delta >= alpha+1.  Print "CE" and the graph if 2delta >= alpha+2 (a counterexample to 2delta <= alpha+1).
   Next beam: up to W distinct extensions (hash of sorted degree / distance profile), preferring
   2delta = I+1, chosen at random among ties.  L levels. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define NM 64
typedef struct{int n; unsigned long long adj[NM]; } G;
static int I;
static unsigned long long rs=88172645463325252ULL;
static unsigned long long rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static int D[NM][NM];
static void apsp(const G*g){int n=g->n;for(int s=0;s<n;s++){int q[NM],h=0,t=0;for(int i=0;i<n;i++)D[s][i]=-1;D[s][s]=0;q[t++]=s;
 while(h<t){int u=q[h++];unsigned long long b=g->adj[u];while(b){int v=__builtin_ctzll(b);b&=b-1;if(D[s][v]<0){D[s][v]=D[s][u]+1;q[t++]=v;}}}}}
static int alpha_le(const G*g,int cap){int n=g->n,best=0;int U[NM],X[NM];
 for(int v=0;v<n;v++){unsigned long long b=g->adj[v];while(b){int w=__builtin_ctzll(b);b&=b-1;int nu=0,nx=0;
  for(int u=0;u<n;u++)if(D[u][w]==D[u][v]+1)U[nu++]=u; for(int x=0;x<n;x++)if(D[v][x]==D[w][x]+1)X[nx++]=x;
  for(int a=0;a<nu;a++){int u=U[a],base=D[u][v]+1;for(int c=0;c<nx;c++){int x=X[c];int df=base+D[w][x]-D[u][x];if(df>best){best=df;if(best>cap)return best;}}}}}
 return best;}
static int hyp2(const G*g){int n=g->n,best=0;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int e=c+1;e<n;e++){
 int s1=D[a][b]+D[c][e],s2=D[a][c]+D[b][e],s3=D[a][e]+D[b][c],t;if(s1<s2){t=s1;s1=s2;s2=t;}if(s2<s3){t=s2;s2=s3;s3=t;}if(s1<s2){t=s1;s1=s2;s2=t;}
 if(s1-s2>best)best=s1-s2;}return best;}
static unsigned long long ghash(const G*g){int n=g->n;unsigned long long key[NM];for(int i=0;i<n;i++){unsigned long long k=__builtin_popcountll(g->adj[i]);
 int cnt[16]={0};for(int j=0;j<n;j++){int d=D[i][j];if(d>15)d=15;cnt[d]++;}for(int d=0;d<16;d++)k=k*1000003ULL+cnt[d];key[i]=k;}
 for(int i=1;i<n;i++){unsigned long long t=key[i];int j=i-1;while(j>=0&&key[j]>t){key[j+1]=key[j];j--;}key[j+1]=t;}
 unsigned long long h=1469598103934665603ULL;for(int i=0;i<n;i++){h^=key[i];h*=1099511628211ULL;}return h;}
static void printg(const char*tag,const G*g){int m=0;for(int i=0;i<g->n;i++)m+=__builtin_popcountll(g->adj[i]);m/=2;
 printf("%s %d %d\n",tag,g->n,m);for(int i=0;i<g->n;i++)for(int j=i+1;j<g->n;j++)if(g->adj[i]>>j&1)printf("%d %d\n",i,j);fflush(stdout);}
#define MAXC 400000
static G *cand; static int *cscore; static unsigned long long *chash;
int main(int argc,char**argv){if(argc<5){fprintf(stderr,"usage\n");return 1;}
 I=atoi(argv[1]);int W=atoi(argv[2]),L=atoi(argv[3]);rs^=(unsigned long long)atoll(argv[4])*2654435761ULL;
 G*beam=malloc(sizeof(G)*(W>1000?W:1000));int nb=0;char name[256];int n,m;
 while(scanf("%255s %d %d",name,&n,&m)==3){G g;memset(&g,0,sizeof g);g.n=n;for(int e=0;e<m;e++){int a,b;if(scanf("%d %d",&a,&b)!=2)return 1;g.adj[a]|=1ULL<<b;g.adj[b]|=1ULL<<a;}
  if(nb<1000)beam[nb++]=g;}
 cand=malloc(sizeof(G)*MAXC);cscore=malloc(sizeof(int)*MAXC);chash=malloc(8*MAXC);long tested=0;
 for(int lev=0;lev<L;lev++){int nc=0;
  for(int bi=0;bi<nb;bi++){G*g=&beam[bi];if(g->n>=NM-1)continue;
   for(int c=0;c<g->n;c++){unsigned long long cl=g->adj[c]|(1ULL<<c);int idx[NM],k=0;unsigned long long b=cl;while(b){idx[k++]=__builtin_ctzll(b);b&=b-1;}
    if(k>12)k=12;
    for(unsigned long s=1;s<(1UL<<k);s++){unsigned long long N=0;for(int j=0;j<k;j++)if(s>>j&1)N|=1ULL<<idx[j];
     /* canonical: only generate N from its smallest-index centre c with N subset of N[c] */
     int c0=-1;for(int cc=0;cc<g->n;cc++){unsigned long long cc_cl=g->adj[cc]|(1ULL<<cc);if((N&~cc_cl)==0){c0=cc;break;}} if(c0!=c)continue;
     G h=*g;int z=h.n++;h.adj[z]=N;unsigned long long bb=N;while(bb){int y=__builtin_ctzll(bb);bb&=bb-1;h.adj[y]|=1ULL<<z;}
     apsp(&h);tested++;int al=alpha_le(&h,I);if(al>I)continue;int hd=hyp2(&h);
     if(hd>=al+2){printf("CE level=%d alpha=%d 2delta=%d\n",lev,al,hd);printg("CEgraph",&h);}
     if(hd>=al+1&&nc<MAXC){cand[nc]=h;cscore[nc]=hd;chash[nc]=ghash(&h);nc++;}}}}
  /* select next beam */
  int best=0;for(int j=0;j<nc;j++)if(cscore[j]>best)best=cscore[j];
  static unsigned long long bh[100000];int nn=0;for(int pass=0;pass<2&&nn<W;pass++){
   for(int t=0;t<nc*2&&nn<W;t++){int j=rnd()%(nc?nc:1);if(nc==0)break;if(pass==0&&cscore[j]<best)continue;
    int dup=0;for(int q=0;q<nn;q++)if(chash[j]==bh[q]){dup=1;break;}
    if(dup)continue; bh[nn]=chash[j]; beam[nn++]=cand[j];}}
  nb=nn; fprintf(stderr,"level %d: tested %ld, kept-candidates %d, best2delta %d, beam %d, n=%d\n",lev,tested,nc,best,nb,nb?beam[0].n:0);
  printf("level %d tested %ld cand %d best2delta %d beam %d\n",lev,tested,nc,best,nb);fflush(stdout);
  if(nb==0)break; }
 return 0;}
