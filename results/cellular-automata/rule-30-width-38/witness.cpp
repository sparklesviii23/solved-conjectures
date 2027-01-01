#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <algorithm>
#include <set>
using namespace std;
using U=uint64_t;
constexpr U mask=(1ULL<<38)-1;
unsigned char table[1024];
U step(U x){
  U extended=(x<<1)|(x>>37)|((x&1)<<39);
  U y=0;
  for(int j=0;j<5;j++)y|=U(table[(extended>>(8*j))&1023])<<(8*j);
  return y&mask;
}
U rotate(U x){return (x>>1)|((x&1)<<37);}
int main(){
  for(int x=0;x<1024;x++)
    for(int j=0;j<8;j++){
       unsigned b=(x>>j)&7;
       unsigned ruleindex=4*(b&1)+(b&2)+(b>>2);
       table[x]|=((30>>ruleindex)&1)<<j;
    }
  U q,m,L,x,ncycles=0,nstates=0,best=0;
  set<U> words,encountered;
  string token;
  while(cin>>token && token=="cycle"){
    cin>>q>>m>>L>>hex>>x>>dec;
    assert(x<=mask && words.insert(x).second && q>0 && L>0);
    U z=x;
    for(U i=1;i<=m;i++){z=rotate(z);assert((z==x)==(i==m));}
    U smallest=x;
    for(U i=1;i<=L;i++){
       z=step(z);
       assert((z==x)==(i==L));
       if(i<=q){
          U a=z;
          for(int k=1;k<38;k++){a=rotate(a);smallest=min(smallest,a);}
          smallest=min(smallest,z);
          bool eq=false;
          for(int k=0;k<38;k++){eq|=(a==x);a=rotate(a);}
          assert(eq==(i==q));
       }
    }
    assert(encountered.insert(smallest).second);
    assert(q<=L && L%q==0 && (m*q)%L==0);
    ncycles+=m*q/L;nstates+=m*q;best=max(L,best);
  }
  assert(ncycles==52 && nstates==45970484 && best==16180362 && words.size()==23);
  cout<<words.size()<<" quotient cycles, "<<ncycles<<" labelled cycles, "<<nstates<<" periodic words, maximum "<<best<<"\n";
}
