/* Exact maximum-pair counter for the Watson-Crick model (A-U, C-G only),
   adjacent pairs allowed. Reads one word per line from stdin and prints
   "<max pairs> <number of maximum structures, saturated at 2^62>".
   Unambiguous decomposition: position i is unpaired, or i pairs with k. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define CAP (1ULL<<62)
static int comp(char a, char b){
  return (a=='A'&&b=='U')||(a=='U'&&b=='A')||(a=='G'&&b=='C')||(a=='C'&&b=='G');
}
static unsigned long long sat_add(unsigned long long a, unsigned long long b){
  unsigned long long s=a+b; return (s>CAP||s<a)?CAP:s;
}
static unsigned long long sat_mul(unsigned long long a, unsigned long long b){
  if(a==0||b==0) return 0;
  if(a>CAP/b) return CAP;
  unsigned long long p=a*b; return p>CAP?CAP:p;
}
int main(void){
  static char line[1<<16];
  while(fgets(line,sizeof line,stdin)){
    int n=(int)strcspn(line,"\r\n"); line[n]=0;
    /* best[i][j], cnt[i][j] on the half-open interval [i,j) */
    int *best=calloc((size_t)(n+1)*(n+1),sizeof(int));
    unsigned long long *cnt=calloc((size_t)(n+1)*(n+1),sizeof(unsigned long long));
    #define B(i,j) best[(size_t)(i)*(n+1)+(j)]
    #define C(i,j) cnt[(size_t)(i)*(n+1)+(j)]
    for(int i=0;i<=n;i++) C(i,i)=1;
    for(int len=1;len<=n;len++) for(int i=0;i+len<=n;i++){
      int j=i+len;
      int b=B(i+1,j); unsigned long long c=C(i+1,j);
      for(int k=i+1;k<j;k++) if(comp(line[i],line[k])){
        int v=1+B(i+1,k)+B(k+1,j);
        unsigned long long w=sat_mul(C(i+1,k),C(k+1,j));
        if(v>b){b=v;c=w;} else if(v==b) c=sat_add(c,w);
      }
      B(i,j)=b; C(i,j)=c;
    }
    printf("%d %llu\n",B(0,n),C(0,n));
    free(best); free(cnt);
  }
  return 0;
}
