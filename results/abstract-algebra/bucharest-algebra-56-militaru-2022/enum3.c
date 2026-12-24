// Enumerate 4-algebra structures on F_3^3 up to isomorphism (GL(3,3) orbits). Output one table per orbit.
// table: products e_i e_j (i<=j), 6 pairs, each a vector in F_3^3 encoded 0..26; index = sum c_p * 27^p.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define Q 3
static const int P[6][2]={{0,0},{0,1},{0,2},{1,1},{1,2},{2,2}};
static int pidx[3][3];
static int dec(int c,int*v){v[0]=c%3;v[1]=(c/3)%3;v[2]=c/9;return 0;}
static int enc(int*v){return ((v[0]%3+3)%3)+3*((v[1]%3+3)%3)+9*((v[2]%3+3)%3);}
static void mul(int*T,int*x,int*y,int*r){ r[0]=r[1]=r[2]=0;
  for(int i=0;i<3;i++)for(int j=0;j<3;j++){int c=x[i]*y[j]; if(!c)continue; int v[3]; dec(T[pidx[i][j]],v); for(int k=0;k<3;k++) r[k]+=c*v[k];}
  for(int k=0;k<3;k++) r[k]=((r[k]%3)+3)%3; }
int main(){
  for(int p=0;p<6;p++){pidx[P[p][0]][P[p][1]]=p;pidx[P[p][1]][P[p][0]]=p;}
  long NT=1; for(int p=0;p<6;p++) NT*=27;
  unsigned char*vis=calloc(NT/8+1,1);
  // GL(3,3)
  static int G[11232][9],Gi[11232][9]; int ng=0;
  for(int m=0;m<19683;m++){int a[9],t=m; for(int i=0;i<9;i++){a[i]=t%3;t/=3;}
    int d=a[0]*(a[4]*a[8]-a[5]*a[7])-a[1]*(a[3]*a[8]-a[5]*a[6])+a[2]*(a[3]*a[7]-a[4]*a[6]); if(((d%3)+3)%3==0) continue;
    memcpy(G[ng],a,sizeof a); ng++;}
  for(int g=0;g<ng;g++) for(int h=0;h<ng;h++){ int ok=1; for(int i=0;i<3&&ok;i++)for(int j=0;j<3&&ok;j++){int s=0;for(int k=0;k<3;k++)s+=G[g][3*i+k]*G[h][3*k+j]; if(s%3!=(i==j)) ok=0;} if(ok){memcpy(Gi[g],G[h],sizeof G[h]);break;} }
  long reps=0,surv=0;
  for(long idx=0;idx<NT;idx++){
    if(vis[idx>>3]&(1<<(idx&7))) continue;
    int T[6]; long t=idx; for(int p=0;p<6;p++){T[p]=t%27;t/=27;}
    int ok=1;
    for(int c=1;c<27&&ok;c++){int x[3];dec(c,x);int x2[3],x4[3];mul(T,x,x,x2);mul(T,x2,x2,x4); if(x4[0]||x4[1]||x4[2]) ok=0;}
    if(!ok) continue;
    surv++; reps++;
    // orbit: T^f(a,b) = f^{-1} T(f a, f b)
    for(int g=0;g<ng;g++){ int T2[6];
      for(int p=0;p<6;p++){ int a[3]={0},b[3]={0}; // f e_i = column i of G
        for(int k=0;k<3;k++){a[k]=G[g][3*k+P[p][0]]; b[k]=G[g][3*k+P[p][1]];}
        int r[3]; mul(T,a,b,r); int s[3]; for(int i=0;i<3;i++){s[i]=0;for(int k=0;k<3;k++) s[i]+=Gi[g][3*i+k]*r[k];} T2[p]=enc(s);}
      long id2=0; for(int p=5;p>=0;p--) id2=id2*27+T2[p];
      vis[id2>>3]|=1<<(id2&7);}
    printf("%d %d %d %d %d %d\n",T[0],T[1],T[2],T[3],T[4],T[5]);
  }
  fprintf(stderr,"orbits %ld\n",reps);
}
