/* hc2.c: constrained search. Keep alpha <= I; maximise 2*delta, secondary: number of quadruples at max (more = flatter).
   usage: hc2 seed I iters nmax start   start: k>0 triangular (k,k)-grid; 0 K4; -1 read one graph block from stdin
   moves: toggle edge between vertices at distance <=2, add vertex joined to random subset of a closed nbhd, delete vertex. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 64
static int n; static unsigned char A[MX][MX]; static int D[MX][MX];
static unsigned long long rs=88172645463325252ULL; static unsigned long long rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static int apsp(void){ for(int s=0;s<n;s++){int q[MX],h=0,t=0; for(int i=0;i<n;i++)D[s][i]=-1; D[s][s]=0;q[t++]=s;
  while(h<t){int u=q[h++]; for(int v=0;v<n;v++) if(A[u][v]&&D[s][v]<0){D[s][v]=D[s][u]+1;q[t++]=v;}} if(t<n) return 0;} return 1;}
static int alpha_le(int I){ int U[MX],X[MX];   /* returns 1 iff alpha <= I */
  for(int v=0;v<n;v++)for(int w=0;w<n;w++) if(A[v][w]){ int nu=0,nx=0;
    for(int u=0;u<n;u++) if(D[u][w]==D[u][v]+1) U[nu++]=u;
    for(int x=0;x<n;x++) if(D[v][x]==D[w][x]+1) X[nx++]=x;
    for(int a=0;a<nu;a++){int u=U[a],base=D[u][v]+1-I; for(int b=0;b<nx;b++){int x=X[b]; if(base+D[w][x]>D[u][x]) return 0;}}}
  return 1;}
static int alpha(void){ int best=0,U[MX],X[MX];
  for(int v=0;v<n;v++)for(int w=0;w<n;w++) if(A[v][w]){ int nu=0,nx=0;
    for(int u=0;u<n;u++) if(D[u][w]==D[u][v]+1) U[nu++]=u;
    for(int x=0;x<n;x++) if(D[v][x]==D[w][x]+1) X[nx++]=x;
    for(int a=0;a<nu;a++){int u=U[a],base=D[u][v]+1; for(int b=0;b<nx;b++){int x=X[b],df=base+D[w][x]-D[u][x]; if(df>best)best=df;}}}
  return best;}
static long cnt; static int hyp2(void){ int best=0; cnt=0;
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int e=c+1;e<n;e++){
    int s1=D[a][b]+D[c][e],s2=D[a][c]+D[b][e],s3=D[a][e]+D[b][c],t;
    if(s1<s2){t=s1;s1=s2;s2=t;} if(s2<s3){t=s2;s2=s3;s3=t;} if(s1<s2){t=s1;s1=s2;s2=t;}
    if(s1-s2>best){best=s1-s2;cnt=1;} else if(s1-s2==best) cnt++; }
  return best;}
static unsigned char B[MX][MX]; static int nb;
static void save(void){memcpy(B,A,sizeof A);nb=n;} static void restore(void){memcpy(A,B,sizeof A);n=nb;}
static void delv(int x){ for(int i=x;i<n-1;i++) for(int j=0;j<n;j++) A[i][j]=A[i+1][j]; for(int j=x;j<n-1;j++) for(int i=0;i<n;i++) A[i][j]=A[i][j+1]; n--; for(int i=0;i<n;i++){A[i][n]=A[n][i]=0;} }
static void dump(const char*tag){ int m=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) m+=A[i][j];
  printf("%s %d %d\n",tag,n,m); for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(A[i][j]) printf("%d %d\n",i,j); fflush(stdout);}
int main(int argc,char**argv){ rs+=atoll(argv[1])*0x9E3779B97F4A7C15ULL; int I=atoi(argv[2]); long it=atol(argv[3]); int nmax=atoi(argv[4]); int k=atoi(argv[5]);
  memset(A,0,sizeof A);
  if(k>0){ n=k*k; for(int r=0;r<k;r++)for(int c=0;c<k;c++){int v=r*k+c; if(c+1<k)A[v][v+1]=A[v+1][v]=1; if(r+1<k)A[v][v+k]=A[v+k][v]=1; if(r+1<k&&c+1<k)A[v][v+k+1]=A[v+k+1][v]=1;}}
  else if(k<0){ char nm[64]; int m; if(scanf("%63s %d %d",nm,&n,&m)!=3) return 1; for(int e=0;e<m;e++){int a,b; if(scanf("%d %d",&a,&b)!=2) return 1; A[a][b]=A[b][a]=1;} }
  else { n=4; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)A[i][j]=A[j][i]=1; }
  apsp(); if(!alpha_le(I)){fprintf(stderr,"start alpha %d > I\n",alpha());return 1;}
  int h=hyp2(); long c=cnt; int besth=h; fprintf(stderr,"start n=%d 2delta=%d\n",n,h);
  for(long t=0;t<it;t++){ save(); int mv=rnd()%10;
    if(mv<6){ int x=rnd()%n,y; int tries=0; do{y=rnd()%n; tries++;}while((y==x||D[x][y]>2)&&tries<50); if(y==x) continue; A[x][y]^=1;A[y][x]^=1; }
    else if(mv<8){ if(n>=nmax) continue; int z=rnd()%n; int any=0; for(int y=0;y<n;y++) if((y==z||A[z][y]) && (rnd()&1)){A[n][y]=A[y][n]=1;any=1;} if(!any){A[n][z]=A[z][n]=1;} n++; }
    else { if(n<=5) continue; delv(rnd()%n); }
    if(!apsp()||!alpha_le(I)){restore(); apsp(); continue;}
    int h2=hyp2(); long c2=cnt;
    if(h2>h || (h2==h && (c2>=c || rnd()%4==0)) || (h2==h-1 && rnd()%200==0)){ h=h2;c=c2;
      if(h>besth){besth=h; fprintf(stderr,"t=%ld n=%d 2delta=%d (I=%d)\n",t,n,h,I); if(h>I+1){char tg[64];sprintf(tg,"CE_I%d_seed%s_t%ld",I,argv[1],t);dump(tg);}}}
    else {restore(); apsp();} }
  fprintf(stderr,"done I=%d best2delta=%d final n=%d\n",I,besth,n); return 0;}
