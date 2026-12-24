/* hc.c: local search for graphs with 2*delta > alpha + 1 (counterexample to delta <= (i+1)/2).
   usage: hc seed n iters mode [T]   mode 0: random start p=0.3; mode 1: start triangular (k,k)-grid, n=k*k
   score = 2delta - alpha - 1 (+ tiny drift terms); annealing temperature T (default 0.3). Prints best graphs. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MX 80
static int n; static unsigned char A[MX][MX]; static int D[MX][MX];
static unsigned long long rs=88172645463325252ULL; static unsigned long long rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static double ur(void){return (rnd()>>11)*(1.0/9007199254740992.0);}
static int apsp(void){ for(int s=0;s<n;s++){int q[MX],h=0,t=0; for(int i=0;i<n;i++)D[s][i]=-1; D[s][s]=0;q[t++]=s;
  while(h<t){int u=q[h++]; for(int v=0;v<n;v++) if(A[u][v]&&D[s][v]<0){D[s][v]=D[s][u]+1;q[t++]=v;}} if(t<n) return 0;} return 1;}
static int alpha(void){ int best=0,U[MX],X[MX];
  for(int v=0;v<n;v++)for(int w=0;w<n;w++) if(A[v][w]){ int nu=0,nx=0;
    for(int u=0;u<n;u++) if(D[u][w]==D[u][v]+1) U[nu++]=u;
    for(int x=0;x<n;x++) if(D[v][x]==D[w][x]+1) X[nx++]=x;
    for(int a=0;a<nu;a++){int u=U[a],base=D[u][v]+1; for(int b=0;b<nx;b++){int x=X[b],df=base+D[w][x]-D[u][x]; if(df>best)best=df;}}}
  return best;}
static int hyp2(void){ int best=0;
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){ int dab=D[a][b]; if(2*dab<=best) continue;
    for(int c=a+1;c<n;c++) if(c!=b) for(int e=c+1;e<n;e++) if(e!=b){ int s1=dab+D[c][e],s2=D[a][c]+D[b][e],s3=D[a][e]+D[b][c];
      int mx=s2>s3?s2:s3; if(s1-mx>best) best=s1-mx; }}
  return best;}
static void dump(const char*tag,int a,int h){ int m=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) m+=A[i][j];
  printf("%s %d %d\n",tag,n,m); for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(A[i][j]) printf("%d %d\n",i,j); fflush(stdout); (void)a;(void)h;}
int main(int argc,char**argv){ rs+=atoll(argv[1])*0x9E3779B97F4A7C15ULL; n=atoi(argv[2]); long it=atol(argv[3]); int mode=atoi(argv[4]); double T=argc>5?atof(argv[5]):0.3;
  memset(A,0,sizeof A);
  if(mode==1){ int k=(int)(sqrt(n)+0.5); n=k*k; for(int r=0;r<k;r++)for(int c=0;c<k;c++){int v=r*k+c; if(c+1<k)A[v][v+1]=A[v+1][v]=1; if(r+1<k)A[v][v+k]=A[v+k][v]=1; if(r+1<k&&c+1<k)A[v][v+k+1]=A[v+k+1][v]=1;}}
  else { do{ for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) A[i][j]=A[j][i]=(ur()<0.3);}while(!apsp()); }
  apsp(); int a=alpha(),h=hyp2(); double sc=h-a-1; int bestex=-99; long acc=0;
  for(long t=0;t<it;t++){ int i=rnd()%n,j=rnd()%n; if(i==j) continue; A[i][j]^=1;A[j][i]^=1;
    if(!apsp()){A[i][j]^=1;A[j][i]^=1; continue;}
    int a2=alpha(),h2=hyp2(); double s2=h2-a2-1 + 0.01*h2;  /* drift toward large delta */
    if(s2>=sc || ur()<exp((s2-sc)/T)){ sc=s2;a=a2;h=h2;acc++;
      if(h-a-1>bestex){ bestex=h-a-1; fprintf(stderr,"t=%ld alpha=%d 2delta=%d excess=%d\n",t,a,h,bestex);
        if(bestex>0){ char tg[64]; sprintf(tg,"CE_seed%s_t%ld",argv[1],t); dump(tg,a,h);} } }
    else {A[i][j]^=1;A[j][i]^=1;} }
  fprintf(stderr,"done best excess %d accepted %ld final alpha=%d 2delta=%d\n",bestex,acc,a,h); return 0;}
