// check N K FILE: independent checker. FILE lists intervals "F G" (bitmasks, bit i-1 = vertex i of the N-cycle).
// Verifies: F subset G, G independent in C_N, |G| >= K; every independent set of C_N lies in exactly one interval,
// except that faces of size > K lying in no interval are counted as singleton intervals [H,H] (reported separately).
// A VALID verdict gives a partition of the face poset of Ind(C_N) with all tops >= K, hence sdepth(S/J_N) >= K (HVZ).
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){
  int n=atoi(argv[1]),k=atoi(argv[2]); FILE*f=fopen(argv[3],"r"); if(!f){puts("no file");return 2;}
  if(n<3||n>31){puts("N out of range");return 2;}
  unsigned full=(1u<<n)-1;
  unsigned char *cnt=calloc((size_t)1<<n,1); if(!cnt){puts("no memory");return 2;}
  unsigned F,G; long ni=0,bad=0;
  while(fscanf(f,"%u %u",&F,&G)==2){ ni++;
    unsigned r=((G<<1)|(G>>(n-1)))&full;
    if((F&~G)||(G&~full)||(G&r)||__builtin_popcount(G)<k){bad++;continue;}
    unsigned T=G&~F,s=T; while(1){ unsigned H=F|s; if(cnt[H]<255)cnt[H]++; if(!s)break; s=(s-1)&T; } }
  long faces=0,miss=0,dup=0,nonface=0,single=0;
  for(unsigned x=0;;x++){ unsigned r=((x<<1)|(x>>(n-1)))&full;
    if(!(x&r)){ faces++;
      if(cnt[x]==0){ if(__builtin_popcount(x)>k) single++; else miss++; }
      else if(cnt[x]>1) dup++; }
    else if(cnt[x]) nonface++;
    if(x==full) break; }
  int ok=!bad&&!miss&&!dup&&!nonface;
  printf("N=%d K=%d intervals=%ld bad=%ld faces=%ld missing=%ld duplicated=%ld nonface=%ld singletons_added=%ld => %s\n",
    n,k,ni,bad,faces,miss,dup,nonface,single, ok?"VALID partition, sdepth >= K":"INVALID");
  return ok?0:1;
}
