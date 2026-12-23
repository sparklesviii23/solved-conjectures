// Solitons: components of cells with v_p >= 2 in Gilbreath triangle of v_p(n), n=1..N.
// Hex adjacency in the shifted layout: (j,k)~(j,k±1),(j-1,k),(j-1,k+1),(j+1,k-1),(j+1,k).
// Seeds: first-row cells with v_p(n)>=2. Report components containing >=2 seeds
// (only components not touching the truncation boundary k+j-1==N are trusted... we report all, flag boundary).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
long N; uint8_t *T; int32_t *lab;
#define ID(j,k) ((long)(j-1)*N - (long)(j-1)*(j-2)/2 + (k-1))
int main(int argc,char**argv){
  long p=atol(argv[1]); N=atol(argv[2]);
  long tot=N*(N+1)/2; T=malloc(tot); lab=malloc(tot*4);
  for(long n=1;n<=N;n++){long m=n;int v=0;while(m%p==0){m/=p;v++;} T[ID(1,n)]=v;}
  for(long j=2;j<=N;j++) for(long k=1;k<=N-j+1;k++){int d=T[ID(j-1,k)]-T[ID(j-1,k+1)]; T[ID(j,k)]=d<0?-d:d;}
  for(long i=0;i<tot;i++) lab[i]=-1;
  long *st=malloc(tot*sizeof(long)*2); int comp=0; long bad=0;
  for(long n=1;n<=N;n++){ long id=ID(1,n); if(T[id]<2||lab[id]>=0) continue;
    long sp=0; st[sp++]=1; st[sp++]=n; lab[id]=comp; long seeds=0,size=0; int bnd=0; long seedlist[8]; int sl=0; long maxrow=0,minc=N;
    while(sp){ long k=st[--sp], j=st[--sp]; size++; if(j==1){ if(sl<8) seedlist[sl++]=k; seeds++;} if(k+j-1==N) bnd=1;
      if(j>maxrow)maxrow=j; if(k<minc)minc=k;
      long nb[6][2]={{j,k-1},{j,k+1},{j-1,k},{j-1,k+1},{j+1,k-1},{j+1,k}};
      for(int t=0;t<6;t++){long jj=nb[t][0],kk=nb[t][1]; if(jj<1||kk<1||kk>N-jj+1) continue; long q=ID(jj,kk);
        if(T[q]>=2&&lab[q]<0){lab[q]=comp; st[sp++]=jj; st[sp++]=kk;}}
    }
    if(seeds>=2){ bad++; if(bad<=5){printf("p=%ld comp with %ld seeds%s size=%ld rows<=%ld mincol=%ld seeds:",p,seeds,bnd?" (boundary)":"",size,maxrow,minc); for(int t=0;t<sl;t++) printf(" %ld",seedlist[t]); printf("\n");}}
    comp++;
  }
  printf("p=%ld N=%ld components=%d multi-seed=%ld\n",p,N,comp,bad);
}
