/* hyb.c: tight case n = d + q(d+1), k = d+q, outside the range of Theorem M.
   Layer 1 (Theorem L) as in gen.c. Sets of R that contain one of the P top points n-1, ..., n-P are
   covered with the recursive bracket family (Lemma P peeling + Bracket Lemma); this needs
   n-j >= N(d+1, q-2) for j = 1..P. The residual up-set U = R restricted to the first m = n-P points is
   partitioned by a min-conflict local search (as construct/gq.c) for levels d+2..k-2 and a maximum
   matching for level k-1. Output: binary (F,G) pairs on stdout, singletons at level k omitted.
   usage: hyb d q P seed maxsteps */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
#define ONE 1ULL
static int n,d,q,k,m; static u64 C[70][70];
static int pc(u64 x){return __builtin_popcountll(x);}
static u64 rk(u64 S){u64 r=0;int i=0;while(S){int p=__builtin_ctzll(S);S&=S-1;i++;r+=C[p][i];}return r;}
static u64 unrk(u64 r,int j){ u64 S=0; for(int i=j;i>=1;i--){ int p=i-1; while(C[p+1][i]<=r) p++; S|=ONE<<p; r-=C[p][i]; } return S; }
static u64 nextc(u64 x){u64 c=x&-x,r=x+c;return (((r^x)>>2)/c)|r;}
static u64 YF(u64 F){ long L=0;u64 res=0; for(int t=0;t<2*n;t++){int p=t%n;u64 b=ONE<<p;
  if(F&b)L+=q; else { if(L>0)L--; else if(t>=n) res|=b;} } return res;}
static u64 Uw(u64 X,int mm,int a){ long W=0,mn=0; u64 res=0;
  for(int t=0;t<2*mm;t++){int p=t%mm; W+= (X>>p&1)?a:-1; if(W<mn){ if(t>=mm) res|=ONE<<p; mn=W;} } return res; }
static long NN(int s,int l){ return (long)(l+1)*(s+l-1)+1; }
static u64 itop(u64 X,int mm,int s,int K){ u64 P=0;
  while(mm > NN(s,K-s)){ int t=mm-1; if(X>>t&1){ X&=~(ONE<<t); P|=ONE<<t; K--; if(s>0) s--; } mm--; }
  if(mm<NN(s,K-s)){fprintf(stderr,"itop: below range\n");exit(2);}
  int a=K-s, i=K-pc(X); u64 U=Uw(X,mm,a), T=0;
  for(int j=0;j<i;j++){ if(!U){fprintf(stderr,"U too small\n");exit(2);} int h=63-__builtin_clzll(U); T|=ONE<<h; U&=~(ONE<<h);}
  return X|P|T; }
static u64 rs=88172645463325252ULL; static u64 rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static unsigned char *L1[70],*cov[70]; static int *own[70];
#define GETB(b,r) ((b)[(r)>>3]>>((r)&7)&1)
#define SETB(b,r) ((b)[(r)>>3]|=1<<((r)&7))
int main(int argc,char**argv){
  d=atoi(argv[1]);q=atoi(argv[2]);int P=atoi(argv[3]); rs+=atoll(argv[4]); long maxsteps=atol(argv[5]);
  n=d+q*(d+1);k=d+q;m=n-P; int s=d+2;
  for(int i=0;i<70;i++){C[i][0]=1;for(int j=1;j<=i;j++)C[i][j]=C[i-1][j-1]+(j<=i-1?C[i-1][j]:0);}
  for(int j=1;j<=P;j++) if(n-j<NN(d+1,q-2)){fprintf(stderr,"too many peeled points\n");return 1;}
  for(int L=s;L<=k;L++){ L1[L]=calloc(C[n][L]/8+1,1); cov[L]=calloc(C[n][L]/8+1,1); }
  u64 buf[2]; long nout=0;
  { u64 last=((ONE<<d)-1)<<(n-d);
    for(u64 F=(ONE<<d)-1;;F=nextc(F)){ u64 Y=YF(F); buf[0]=F;buf[1]=F|Y; fwrite(buf,8,2,stdout); nout++;
      for(u64 J=Y;;J=(J-1)&Y){ int L=d+pc(J); if(L>=s){u64 r=rk(F|J); SETB(L1[L],r);} if(!J)break; }
      if(F==last) break; } }
  /* peeled part: sets of R containing a point >= m, greedy by levels with the recursive family */
  u64 hi=((n==64)?~0ULL:((ONE<<n)-1)) & ~((ONE<<m)-1); long npe=0;
  for(int L=s;L<=k-1;L++){ u64 lastL=((ONE<<L)-1)<<(n-L);
    for(u64 X=(ONE<<L)-1;;X=nextc(X)){ if(X&hi){ u64 r=rk(X);
        if(!GETB(L1[L],r) && !GETB(cov[L],r)){ int t=n-1; while(!(X>>t&1)) t--; u64 G=itop(X&~(ONE<<t),t,s-1,k-1)|(ONE<<t); buf[0]=X;buf[1]=G; fwrite(buf,8,2,stdout); nout++; npe++;
          u64 D=G&~X; for(u64 J=D;;J=(J-1)&D){ int LL=L+pc(J); u64 r2=rk(X|J); if(GETB(cov[LL],r2)){fprintf(stderr,"peeled overlap\n");return 4;} SETB(cov[LL],r2); if(!J)break; } } }
      if(X==lastL) break; } }
  fprintf(stderr,"n=%d d=%d q=%d k=%d peeled P=%d: %ld intervals; residual on %d points:",n,d,q,k,P,npe,m);
  /* residual: own[L][rank in C(m,L)] : -2 unavailable, -1 free, >=0 interval id. rank in [m] = rank in [n] (colex) */
  for(int L=s;L<=k;L++){ own[L]=malloc(sizeof(int)*C[m][L]); long c=0;
    for(u64 r=0;r<C[m][L];r++){ int in=!GETB(L1[L],r); own[L][r]= in? -1 : -2; c+=in; } fprintf(stderr," %ld",c); }
  fprintf(stderr,"\n");
  for(int L=s;L<=k;L++){ free(L1[L]); free(cov[L]); }
  for(int j=s;j<=k-2;j++){ int Ln=k-j; long cap=C[m][j]+16;
    u64 *IA=malloc(8*cap),*IX=malloc(8*cap); char *alive=calloc(cap,1); long ni=0;
    long QC=2*C[m][j]+16; int64_t *qu=malloc(8*QC); long qh=0,qt=0;
    for(u64 t=0;t<C[m][j];t++) if(own[j][t]==-1) qu[qt++]=t;
    for(long t=qt-1;t>0;t--){ long r=rnd()%(t+1); int64_t tmp=qu[t]; qu[t]=qu[r]; qu[r]=tmp; }
    long steps=0,evict=0;
    while(qh!=qt && steps<maxsteps){ int64_t t=qu[qh]; qh=(qh+1)%QC; steps++;
      if(own[j][t]!=-1) continue;
      u64 A=unrk(t,j); int out[64],mo=0; for(int i=0;i<m;i++) if(!(A>>i&1)) out[mo++]=i;
      int fr[64],nf=0; for(int i=0;i<mo;i++){ u64 S=A|ONE<<out[i]; if(own[j+1][rk(S)]==-1) fr[nf++]=out[i]; }
      u64 bestX=0; int bestc=1<<30,nbest=0; int confl[256],nconf;
      for(int a=0;a<64;a++){ int idx[64],mm; u64 X=0;
        if(nf>=Ln && a<48){ for(int i=0;i<nf;i++) idx[i]=fr[i]; mm=nf; } else { for(int i=0;i<mo;i++) idx[i]=out[i]; mm=mo; }
        for(int i=0;i<Ln;i++){ int r=i+rnd()%(mm-i); int tmp=idx[i]; idx[i]=idx[r]; idx[r]=tmp; X|=ONE<<idx[i]; }
        int c=0,perm=0; nconf=0; u64 u=X;
        while(1){ u64 S=A|u; if(u){ int o2=own[pc(S)][rk(S)];
            if(o2==-2 && pc(S)<k){perm=1;break;} if(o2==-2 && pc(S)==k){perm=1;break;}
            if(o2>=0){ int seen=0; for(int z=0;z<nconf;z++) if(confl[z]==o2) seen=1; if(!seen){ confl[nconf++]=o2; c++; } } }
          if(!u)break; u=(u-1)&X; }
        if(perm) continue;
        if(c<bestc){bestc=c;bestX=X;nbest=1;} else if(c==bestc){ nbest++; if(rnd()%nbest==0) bestX=X; }
        if(c==0) break; }
      if(bestc==(1<<30)){ qu[qt]=t; qt=(qt+1)%QC; continue; }
      u64 u=bestX; while(1){ u64 S=A|u; if(u){ int o2=own[pc(S)][rk(S)];
          if(o2>=0 && alive[o2]){ alive[o2]=0; evict++; u64 A2=IA[o2],X2=IX[o2],v=X2;
            while(1){ u64 S2=A2|v; own[pc(S2)][rk(S2)]=-1; if(!v)break; v=(v-1)&X2; }
            qu[qt]=rk(A2); qt=(qt+1)%QC; } }
        if(!u)break; u=(u-1)&bestX; }
      long id=ni++; IA[id]=A; IX[id]=bestX; alive[id]=1;
      u=bestX; while(1){ u64 S=A|u; own[pc(S)][rk(S)]=(int)id; if(!u)break; u=(u-1)&bestX; } }
    long cnt=0,fail=0;
    for(long i=0;i<ni;i++) if(alive[i]){ cnt++; buf[0]=IA[i];buf[1]=IA[i]|IX[i]; fwrite(buf,8,2,stdout); nout++;
      u64 v=IX[i]; while(1){ u64 S=IA[i]|v; own[pc(S)][rk(S)]=-2; if(!v)break; v=(v-1)&IX[i]; } }
    for(u64 t=0;t<C[m][j];t++) if(own[j][t]==-1) fail++;
    fprintf(stderr,"residual level %d: %ld intervals of length %d, steps %ld, evictions %ld, failures %ld\n",j,cnt,Ln,steps,evict,fail);
    free(IA);free(IX);free(alive);free(qu); if(fail) return 2; }
  /* level k-1: maximum matching into free k-sets of the residual */
  int j=k-1; long nb=C[m][j],nc=C[m][k];
  int *mB=malloc(4*nb),*mC=malloc(4*nc); for(long i=0;i<nb;i++)mB[i]=-1; for(long i=0;i<nc;i++)mC[i]=-1;
  long need=0,got=0;
  for(long t=0;t<nb;t++){ if(own[j][t]!=-1) continue; need++; u64 B=unrk(t,j);
    for(int i=0;i<m;i++) if(!(B>>i&1)){ long rc=rk(B|ONE<<i); if(own[k][rc]==-1 && mC[rc]<0){ mC[rc]=t; mB[t]=rc; got++; break; } } }
  fprintf(stderr,"residual level %d greedy matching: %ld of %ld\n",j,got,need);
  if(got<need){ int *vis=calloc(nc,4); int *parC=malloc(4*nc); int *qB=malloc(4*nb); int stamp=0;
    for(long t=0;t<nb;t++){ if(own[j][t]!=-1 || mB[t]>=0) continue; stamp++; long qh=0,qt=0; qB[qt++]=t; long endC=-1;
      while(qh<qt && endC<0){ long b=qB[qh++]; u64 B=unrk(b,j);
        for(int i=0;i<m && endC<0;i++) if(!(B>>i&1)){ long rc=rk(B|ONE<<i); if(own[k][rc]!=-1||vis[rc]==stamp) continue; vis[rc]=stamp; parC[rc]=b;
          if(mC[rc]<0) endC=rc; else qB[qt++]=mC[rc]; } }
      if(endC>=0){ long c=endC; while(1){ long b=parC[c]; long nx=mB[b]; mB[b]=c; mC[c]=b; if(b==t) break; c=nx; } got++; } }
    fprintf(stderr,"residual level %d final matching: %ld of %ld\n",j,got,need); }
  if(got<need) return 3;
  for(long t=0;t<nb;t++) if(own[j][t]==-1){ buf[0]=unrk(t,j); buf[1]=unrk(mB[t],k); fwrite(buf,8,2,stdout); nout++; }
  fflush(stdout); fprintf(stderr,"total intervals %ld\n",nout); return 0; }
