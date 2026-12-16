// Left edge of Gilbreath (iterated |difference|) triangle of v_p(n), n=1..N.
// Usage: edge p N  -> prints max left-edge value and rows (1-indexed) where value>=2
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  long p=atol(argv[1]), N=atol(argv[2]);
  uint8_t *a=malloc(N+1);
  for(long n=1;n<=N;n++){long m=n;int v=0;while(m%p==0){m/=p;v++;} a[n-1]=v;}
  int mx=0; long cnt2=0;
  for(long j=1;j<=N;j++){ // row j has N-j+1 entries a[0..N-j]
    int e=a[0]; if(e>mx)mx=e; if(e>=2){cnt2++; if(cnt2<=10) printf("p=%ld row %ld value %d\n",p,j,e);}
    long L=N-j; // new row length
    for(long k=0;k<L;k++){int d=(int)a[k]-(int)a[k+1]; a[k]=(uint8_t)(d<0?-d:d);}
  }
  printf("p=%ld N=%ld maxedge=%d count>=2: %ld\n",p,N,mx,cnt2);
  return 0;
}
