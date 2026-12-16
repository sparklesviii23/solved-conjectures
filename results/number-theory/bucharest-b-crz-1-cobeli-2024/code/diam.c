// Parabolic-taxicab distance (arXiv 2408.01864): steps L'(x,y)=(-x+2y+1,y), L''(x,y)=(x,2x-y+1), and 4 unit moves.
// Computes boundary dB(O,r) and its diameter max d(P,Q) by BFS from each boundary point (depth <= 2r).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define W 1601
#define OFF 800
static int dist[W*W]; static int qx[W*W], qy[W*W];
static int idx(int x,int y){ if(x<-OFF||x>OFF||y<-OFF||y>OFF) return -1; return (x+OFF)*W+(y+OFF);}
int bfs(int sx,int sy,int maxd,int *touched,int *nt){ // returns 1 if box overflow
  int h=0,t=0,ov=0; int s=idx(sx,sy); dist[s]=0; touched[(*nt)++]=s; qx[t]=sx;qy[t]=sy;t++;
  while(h<t){int x=qx[h],y=qy[h];h++; int d=dist[idx(x,y)]; if(d==maxd) continue;
    int nx[6]={-x+2*y+1,x,x+1,x-1,x,x}, ny[6]={y,2*x-y+1,y,y,y+1,y-1};
    for(int k=0;k<6;k++){int j=idx(nx[k],ny[k]); if(j<0){ov=1;continue;} if(dist[j]<0){dist[j]=d+1;touched[(*nt)++]=j;qx[t]=nx[k];qy[t]=ny[k];t++;}}}
  return ov;
}
int main(int argc,char**argv){int R=atoi(argv[1]);
  memset(dist,-1,sizeof dist); int *touched=malloc(sizeof(int)*W*W); int nt=0;
  bfs(0,0,R,touched,&nt);
  // collect boundaries per r
  for(int r=1;r<=R;r++){
    int bx[200000],by[200000]; int nb=0;
    for(int i=0;i<nt;i++){int j=touched[i]; if(dist[j]==r){bx[nb]=j/W-OFF;by[nb]=j%W-OFF;nb++;}}
    static int bd[W*W]; // distances snapshot not needed
    int diam=0,odd=0,ov=0; int bestP=-1,bestQ=-1;
    // need fresh dist array for each BFS: use separate array
    static int *d2=NULL; if(!d2){d2=malloc(sizeof(int)*W*W);}
    for(int a=0;a<nb;a++){
      // BFS from (bx[a],by[a]) using global dist: save/restore
      int nt2=0; int *t2=malloc(sizeof(int)*W*W/4);
      // reuse dist: copy origin distances aside
      for(int i=0;i<nt;i++) d2[touched[i]]=dist[touched[i]];
      for(int i=0;i<nt;i++) dist[touched[i]]=-1;
      ov|=bfs(bx[a],by[a],2*r,t2,&nt2);
      for(int b=0;b<nb;b++){int dd=dist[idx(bx[b],by[b])]; if(dd<0) dd=999; if(dd>diam){diam=dd;bestP=a;bestQ=b;} if(dd%2) odd=1;}
      for(int i=0;i<nt2;i++) dist[t2[i]]=-1;
      for(int i=0;i<nt;i++) dist[touched[i]]=d2[touched[i]];
      free(t2);
    }
    printf("r=%d |dB|=%d diam=%d oddchord=%d overflow=%d pair (%d,%d)-(%d,%d)\n",r,nb,diam,odd,ov,bx[bestP],by[bestP],bx[bestQ],by[bestQ]);
    fflush(stdout);
  }
}
