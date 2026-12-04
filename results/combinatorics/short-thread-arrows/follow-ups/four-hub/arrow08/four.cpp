#include <bits/stdc++.h>
using namespace std; using U=uint32_t;using L=uint64_t;
struct Key{U X,I,O;bool operator==(const Key&k)const{return X==k.X&&I==k.I&&O==k.O;}};
struct H{size_t operator()(const Key& k) const {L x=(L)k.X*0x9e3779b97f4a7c15ull+(L)k.I*0xa0761d6478bd642full+(L)k.O*0xe7037ed1a0b428dbull;return x^(x>>31);}};
struct State{U X,I,O;};
struct MaskInfo {U leaf,inside,deg2,chain;int ne, nc,branch;};
U N,A[31],S[31][31];int n;
inline int bit(U s){return __builtin_ctz(s);} inline int pc(U s){return __builtin_popcount(s);} inline U B(int i){return 1u<<i;}
#define FORE(i,mask) for(U iter##i=(mask);iter##i;iter##i&=iter##i-1)if(int i=bit(iter##i);true)
U grow(int u,int v,U X){U s=B(u),b=s;while(b){int t=bit(b);b&=b-1;U p=A[t]&X&~B(v)&~s;b|=p;s|=p;}return s;}
unordered_map<U,MaskInfo> infos;
unordered_map<Key,uint16_t,H> memo;
MaskInfo get(U X){auto it=infos.find(X);if(it!=infos.end())return it->second;MaskInfo m{};m.ne=pc(X)-1;
FORE(u,X){int d=pc(X&A[u]);if(d==1)m.leaf|=B(u);else if(d>=2){m.inside|=B(u);if(d==2)m.deg2|=B(u);else m.branch++;}}
FORE(u,m.deg2){U z=A[u]&m.deg2&~(B(u)-1);if(z){m.nc+=pc(z);m.chain|=B(u)|z;}} infos.emplace(X,m);return m;}
int sg(U,U,U);
bool eq(U,U,U,int);
template<class F> void moves(U X,U I,U O,const MaskInfo&m,F visit){
 // Try terminal moves before internal cuts; XOR query generally has a tiny side.
 for(int pass=0;pass<2;pass++){FORE(u,X){FORE(v,A[u]&X&~(B(u)-1)){U a=B(u),bb=B(v);if((bool)((a|bb)&m.leaf)!=(pass==0))continue;
 U Y=S[u][v]&X,Z=X^Y;
 for(int d=0;d<(I==O?1:2);d++){U i=d?a:bb,o=d?bb:a;if((m.leaf&i&~O)||(m.leaf&o&~I))continue;U ii=I|i,oo=O|o;
 if(visit(Y,Z,ii,oo))return;}}}}
}
bool eq(U X,U I,U O,int k){if(k>=64)return false;if(!(X&(X-1)))return k==0;I&=X;O&=X;if(O<I)swap(I,O);auto m=get(X);
 // Fully free nodes split. Lemma 10.6: a forced external edge of the opposite type also makes an internal partial status free.
 U f=I&O&m.inside;
 if(!f){FORE(u,m.inside&(I^O)){if(A[u]&m.leaf&((I&B(u))?O&~I:I&~O)){I|=B(u);O|=B(u);f=B(u);break;}}}
 if(f){int u=bit(f);int mx=-1;U largest=0;FORE(v,A[u]&X){U y=(S[v][u]&X)|B(u);int sz=pc(y);if(sz>mx){mx=sz;largest=y;}}
 int val=k;FORE(v,A[u]&X){U y=(S[v][u]&X)|B(u);if(y!=largest)val^=sg(y,I,O);}
 return eq(largest,I,O,val);}
 if(!m.branch && !((I|O)&m.inside)){int a=bit(m.leaf),b=bit(m.leaf&~B(a));bool f1=(I&O)&B(a),f2=(I&O)&B(b);int g=(f1&&f2)?(m.ne&1):((f1||f2)?m.ne:((m.ne&1)^((bool)(I&B(a))==(bool)(I&B(b)))));return g==k;}
 U blocked=m.leaf&~(I&O);
 if(!m.nc && (!blocked || (pc(blocked)==1&&!(A[bit(blocked)]&(m.leaf|m.deg2)))))return (m.ne&1)==k;
 if(!blocked&&m.nc>=1&&m.nc<=2){FORE(u,m.chain&(I^O)){if(pc(A[u]&m.deg2)==m.nc)return (m.ne&1)==k;}}
 if(O<I)swap(I,O);
 Key key{X,I,O};auto it=memo.find(key);int lb=0;
 if(it!=memo.end()){if(it->second&256)return (it->second&255)==k;lb=it->second;}
 if(k<lb)return false;
 for(int j=lb;j<=k;j++){
 bool found=false; moves(X,I,O,m,[&](U y,U z,U ii,U oo){if(pc(y)>pc(z))swap(y,z);int h=sg(y,ii,oo);return found=eq(z,ii,oo,j^h);});
 if(!found){memo[key]=256|j;return j==k;} }
 memo[key]=k+1;return false;
}
int sg(U x,U i,U o){for(int j=0;j<=60;j++)if(eq(x,i,o,j))return j;abort();}
void init(const vector<pair<int,int>>&E){n=E.size()+1;assert(n<=31);N=(1u<<n)-1;memset(A,0,sizeof A);memo.clear();infos.clear();for(auto[u,v]:E){A[u]|=B(v);A[v]|=B(u);}for(auto[u,v]:E){S[u][v]=grow(u,v,N);S[v][u]=grow(v,u,N);}}
int main(int argc,char**argv){string fam,mask,con;while(cin>>fam>>mask>>con){vector<pair<int,int>> E;int nxt=mask.size();for(int j=1;j<mask.size();j++){int p=fam=="S"?0:j-1;if(con[j-1]=='2'){E.emplace_back(p,nxt);p=nxt++;}E.emplace_back(p,j);}
 for(int j=0;j<mask.size();j++)for(int l=1;l<=3;l++)if((mask[j]-'0')>>(l-1)&1){int p=j;for(int a=0;a<l;a++){E.emplace_back(p,nxt);p=nxt++;}}
 init(E);U leaves=get(N).leaf;bool ok=eq(N,leaves,leaves,(n-1)&1);
 cout<<fam<<" "<<mask<<" "<<con<<" "<<n<<" "<<ok<<" "<<(ok?((n-1)&1):sg(N,leaves,leaves))<<" "<<memo.size()<<"\n"<<flush;}return 0;}
