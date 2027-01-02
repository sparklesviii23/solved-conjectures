// Fast EFX-only search for five agents. Subsets of the five bundles are
// represented by bits 0..31 of a uint32_t.
struct Partition {array<int,5> bins; vector<int> rem;};
vector<Partition> menus;
void partitions(int r, int left, int first, Partition &p){
 if(!left){
  if(r)return;
  vector<int> v;
  for(int x:p.bins)for(int j=0;j<t;j++)if(bundle[x][j])v.push_back(x-unit[j]);
  p.rem.clear();
  for(int x:v){
   if(count(p.rem.begin(),p.rem.end(),x))continue;
   bool keep=true;
   for(int y:v)if(x!=y){
    bool ge=true;
    for(int k=0;k<t;k++)if(bundle[y][k]<bundle[x][k])ge=false;
    if(ge){keep=false;break;}
   }
   if(keep)p.rem.push_back(x);
  }
  menus.push_back(p);return;
 }
 for(int a:parts[r])if(a>=first&&len[r-a]>=left-1){
  p.bins[5-left]=a;partitions(r-a,left-1,a,p);
 }
}
uint32_t supersets[32],sizes[5];
struct Info {
 Cell domain;
 vector<int8_t> cache;
 vector<uint32_t> risk,mid;
 Info(Cell c):domain(move(c)),cache(B*B,9),risk(menus.size()),mid(menus.size()){}
 int sign(int x,int y){
  int8_t &v=cache[x*B+y]; if(v==9)v=domain.sign(sub(bundle[x],bundle[y]));
  return v;
 }
 void update(int p){
  if(risk[p])return;
  auto &M=menus[p];
  int allowed=31;
  for(int y:M.rem){
   int mask=0;
   for(int h=0;h<5;h++){
    int x=M.bins[h];int s=sign(x,y);
    if(s==1||s==0)mask|=1<<h;
    else if(s<0||dot(domain.center,sub(bundle[x],bundle[y]))<0)allowed&=~(1<<h);
   }
   risk[p]|=supersets[mask];
  }
  mid[p]=supersets[allowed];
 }
};
Info *rows[5];
// A bit S in risk indicates that a remainder might leave the agent
// with all acceptable bundles inside S. Count using a sorting network.
uint32_t fail(int p,bool center){
 uint32_t v[5];
 for(int i=0;i<5;i++){
  uint32_t x=center?rows[i]->mid[p]:rows[i]->risk[p];
  for(int j=0;j<i;j++){uint32_t b=x&v[j];v[j]|=x;x=b;}
  v[i]=x;
 }
 uint32_t bad=0;
 for(int j=0;j<5;j++)bad|=v[j]&sizes[j];
 return bad;
}
void solve(){
 ++visits;
 if(visits%100000==0)cerr<<visits<<" nodes "<<clock()/1e6<<" s\n";
 int best=100,who=-1;V cut{};
 for(int p=0;p<int(menus.size());p++){
  for(auto c:rows)c->update(p);
  auto bad=fail(p,false);
  if(!bad){++leaves;return;}
  if(best<=1||fail(p,true))continue;
  int score=__builtin_popcount(bad);
  if(score>=best)continue;
  int S=__builtin_ctz(bad);
  auto &M=menus[p];
  for(int i=0;i<5;i++){
   auto c=rows[i];
   if(!(c->risk[p]>>S&1)||(c->mid[p]>>S&1))continue;
   for(int y:M.rem){
    int h0=-1;bool uncertain=true;
    for(int h=0;h<5;h++)if(!(S>>h&1)){
     int x=M.bins[h],s=c->sign(x,y);
     if(!s||s==1){uncertain=false;break;}
     if(s==2&&dot(c->domain.center,sub(bundle[x],bundle[y]))>=0)h0=h;
    }
    if(uncertain){
     assert(h0>=0);
     cut=primitive(sub(bundle[M.bins[h0]],bundle[y]));
     best=score;who=i;break;
    }
   }
   if(best==score)break;
  }
 }
 assert(who>=0);
 Info *old=rows[who];int l=who,r=l+1;
 while(l&&rows[l-1]==old)--l;
 while(r<5&&rows[r]==old)++r;
 assert(old->domain.sign(cut)==2);
 Info pos(old->domain.child(cut,1)),neg(old->domain.child(cut,-1));
 for(int j=l;j<=r;j++){
  for(int k=l;k<r;k++)rows[k]=k<j?&pos:&neg;
  solve();
 }
 for(int k=l;k<r;k++)rows[k]=old;
}
void hall(const Cell& root){
 for(int i=0;i<32;i++){
  for(int j=0;j<32;j++)if((i&j)==i)supersets[i]|=1u<<j;
  if(i<31)sizes[__builtin_popcount(i)]|=1u<<i;
 }
 Partition p;partitions(stock,5,1,p);
 stable_sort(menus.begin(),menus.end(),[](auto&x,auto&y){return x.rem.size()<y.rem.size();});
 vector<Info> fav;
 for(int j=0;j<t;j++){
  Cell c;
  c.facets=root.facets;
  for(int i=0;i<t;i++)if(i!=j)c.facets.push_back(sub(axis(j),axis(i)));
  for(int h=0;h<(1<<t);h++)if(h>>j&1){
   V v{};for(int k=0;k<t;k++)v[k]=h>>k&1;
   c.rays.push_back(v);
  }
  c.init();fav.emplace_back(c);
 }
 auto cases=[&](auto &self,int i,int first)->void{
  if(i==5){solve();return;}
  for(int j=first;j<t;j++){rows[i]=&fav[j];self(self,i+1,j);}
 };
 cases(cases,0,0);
}
