#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){
  int n=atoi(argv[1]); int E=n*(n-1)/2, eu[64],ev[64],k=0;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){eu[k]=i;ev[k]=j;k++;}
  long total=0,good=0,ns=0; unsigned full=(1u<<n)-1;
  for(long mask=0;mask<(1L<<E);mask++){
    unsigned nb[16]={0};
    for(int e=0;e<E;e++) if(mask>>e&1){nb[eu[e]]|=1u<<ev[e]; nb[ev[e]]|=1u<<eu[e];}
    // BFS layers from each vertex
    int dist[16][16]; int ecc[16]; int conn=1;
    for(int s=0;s<n&&conn;s++){ unsigned seen=1u<<s, fr=1u<<s; int lev=0; dist[s][s]=0;
      while(fr){ unsigned nx=0; for(int v=0;v<n;v++) if(fr>>v&1) nx|=nb[v]; nx&=~seen; if(!nx)break; lev++; for(int v=0;v<n;v++) if(nx>>v&1) dist[s][v]=lev; seen|=nx; fr=nx; }
      if(seen!=full) conn=0; ecc[s]=lev; }
    if(!conn) continue; total++;
    int rad=99,diam=0; for(int i=0;i<n;i++){if(ecc[i]<rad)rad=ecc[i]; if(ecc[i]>diam)diam=ecc[i];}
    unsigned covered=0;
    for(int u=0;u<n;u++){ int cnt=0,last=-1; for(int x=0;x<n;x++) if(dist[u][x]>=rad){cnt++; last=x;} if(cnt==1) covered|=1u<<last; }
    int dm=(rad==diam); for(int u=0;u<n&&dm;u++){int c=0; for(int x=0;x<n;x++) if(dist[u][x]==diam)c++; if(c!=1)dm=0;} int uc=(covered==full); if(uc)good++; if(uc!=dm){ns++; printf("DISAGREE mask %ld\n",mask);}
  }
  printf("n=%d connected %ld unique-cert %ld disagreements %ld\n",n,total,good,ns);
}
