#define main verify_fresh_main
#include "four.cpp"
#undef main
int main(){int n;while(cin>>n){vector<pair<int,int>>e;for(int j=1;j<n;j++){int u,v;cin>>u>>v;e.emplace_back(u,v);}init(e);U i,o;cin>>i>>o;cout<<sg(N,i,o)<<"\n";}}
