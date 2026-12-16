// Replay: clang -O3 -o diamh diamh.c && ./diamh R
// Parabolic-taxicab distance (arXiv 2408.01864): steps L'(x,y)=(-x+2y+1,y), L''(x,y)=(x,2x-y+1), 4 unit moves.
// Exact diameter of the sphere dB(O,r) by BFS with an unbounded hash table (64-bit coordinates, overflow-checked).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef long long ll;
#define HB 24
#define HS (1u<<HB)
static ll hx[HS],hy[HS]; static int hd[HS]; static unsigned used[HS]; static unsigned nused;
static unsigned hsh(ll x,ll y){ uint64_t k=(uint64_t)x*0x9E3779B97F4A7C15ULL ^ ((uint64_t)y+0x632BE59BD9B4E019ULL)*0xC2B2AE3D27D4EB4FULL; k^=k>>29; return (unsigned)(k&(HS-1));}
static int get(ll x,ll y){unsigned h=hsh(x,y); while(hd[h]>=0){ if(hx[h]==x&&hy[h]==y) return hd[h]; h=(h+1)&(HS-1);} return -1;}
static int put(ll x,ll y,int d){unsigned h=hsh(x,y); while(hd[h]>=0){ if(hx[h]==x&&hy[h]==y) return 0; h=(h+1)&(HS-1);} hx[h]=x;hy[h]=y;hd[h]=d;used[nused++]=h; if(nused>HS/2){fprintf(stderr,"hash full\n");exit(1);} return 1;}
static void clear(void){ for(unsigned i=0;i<nused;i++) hd[used[i]]=-1; nused=0;}
static ll *qx,*qy; static int *qd;
static int big(ll v){ return v>(1LL<<60)||v<-(1LL<<60);}
// BFS from (sx,sy) to depth maxd; returns number of visited
static long bfs(ll sx,ll sy,int maxd){ long h=0,t=0; clear(); put(sx,sy,0); qx[t]=sx;qy[t]=sy;qd[t]=0;t++;
  while(h<t){ ll x=qx[h],y=qy[h]; int d=qd[h]; h++; if(d==maxd) continue;
    ll nx[6]={-x+2*y+1,x,x+1,x-1,x,x}, ny[6]={y,2*x-y+1,y,y,y+1,y-1};
    for(int k=0;k<6;k++){ if(big(nx[k])||big(ny[k])){fprintf(stderr,"overflow\n");exit(2);} if(put(nx[k],ny[k],d+1)){qx[t]=nx[k];qy[t]=ny[k];qd[t]=d+1;t++;}}}
  return t;}
int main(int argc,char**argv){ int R=atoi(argv[1]); int r0=argc>2?atoi(argv[2]):1;
  memset(hd,-1,sizeof hd); qx=malloc(sizeof(ll)*HS); qy=malloc(sizeof(ll)*HS); qd=malloc(sizeof(int)*HS);
  for(int r=r0;r<=R;r++){
    long t=bfs(0,0,r); long nb=0; ll *bx=malloc(sizeof(ll)*t),*by=malloc(sizeof(ll)*t);
    for(long i=0;i<t;i++) if(qd[i]==r){bx[nb]=qx[i];by[nb]=qy[i];nb++;}
    int diam=0; ll P[2]={0,0},Q[2]={0,0};
    for(long a=0;a<nb;a++){ bfs(bx[a],by[a],2*r);
      for(long b=0;b<nb;b++){ int dd=get(bx[b],by[b]); if(dd<0){fprintf(stderr,"unreached\n");exit(3);} if(dd>diam){diam=dd;P[0]=bx[a];P[1]=by[a];Q[0]=bx[b];Q[1]=by[b];}}}
    printf("r=%d |dB|=%ld diam=%d defect=%d pair (%lld,%lld)-(%lld,%lld)\n",r,nb,diam,2*r-diam,P[0],P[1],Q[0],Q[1]); fflush(stdout);
    free(bx);free(by);}
}
