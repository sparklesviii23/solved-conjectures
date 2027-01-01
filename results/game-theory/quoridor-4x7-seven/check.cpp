// Standalone proof checker, intentionally independent of solve.cpp.
// Read little-endian records, rebuild grid edges by cutting wall segments,
// test routes by graph searches, and verify a strictly decreasing rank.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <array>
#include <algorithm>
#include <unordered_map>
#include <vector>
#include <stdexcept>
using namespace std;
using Word=uint64_t;
struct Action{int key,rank,move; int plies=0;};
void need(bool x,const char* why){if(!x)throw runtime_error(why);}
Word read(FILE* in,int bytes){
 Word v=0;
 for(int k=0;k<bytes;k++){
   int c=getc(in);need(c>=0,"unexpected EOF");v+=Word(c)<<(8*k);
 }
 return v;
}
int square(int i,int j){return 4*i+j;}
int reflectSquare(int p){return (p/4)*4+3-p%4;}
int reflectWall(int p){return (p/3)*3+2-p%3;}
Word reflectBoard(Word z){
 Word m=0;
 for(int i=0;i<36;i++)if(z&(Word(1)<<i))m|=Word(1)<<reflectWall(i);
 return m;
}
int countWalls(Word z){int n=0;while(z){n+=z%2;z/=2;}return n;}
int encode(int x,int y,int left,bool second){
 return (((x*32+y)*8+left)*2+int(second));
}
struct Graph{
 // up, right, down, left
 int a[28][4];
 Word walls=0;
 Graph(){
    for(int s=0;s<28;s++){
       a[s][0]=s>=4?s-4:-1;a[s][1]=s%4!=3?s+1:-1;
       a[s][2]=s<24?s+4:-1;a[s][3]=s%4?s-1:-1;
    }
 }
 bool add(int j){
    if(j<0||j>=36)return false;
    int pos=j%18;
    Word both=(Word(1)<<pos)|(Word(1)<<(pos+18));
    if(walls&both)return false;
    int x=square(pos/3,pos%3),y=x+(j<18?1:4),d=j<18?2:1;
    if(a[x][d]<0||a[y][d]<0)return false;
    for(int p:{x,y}){a[a[p][d]][(d+2)%4]=-1;a[p][d]=-1;}
    walls|=Word(1)<<j;return true;
 }
 uint32_t reachable(int start)const{
    int queue[28],k=0;
    uint32_t seen=0;
    for(int i=start;i<start+4;i++){queue[k++]=i; seen|=1u<<i;}
    for(int it=0;it<k;++it){
      for(int cell:a[queue[it]])if(cell>=0 && !(seen&(1u<<cell))){
         queue[k++]=cell; seen|=1u<<cell;
      }
    }
    return seen;
 }
 vector<int> moves(int from,int opp)const{
    vector<int> v;
    for(int d=0;d<4;d++){
       int z=a[from][d];if(z<0)continue;
       if(z!=opp){v.push_back(z);continue;}
       if(a[opp][d]>=0)v.push_back(a[opp][d]);
       else for(int k:{1,3}){
          int w=a[opp][(d+k)%4];if(w>=0)v.push_back(w);
       }
    }
    return v;
 }
};
struct Group{
 Word mask;
 vector<Action> entries;
 const Action& find(int key)const{
    auto t=lower_bound(entries.begin(),entries.end(),key,[](const Action& e,int k){return e.key<k;});
    need(t!=entries.end()&&t->key==key,"required successor missing");return *t;
 }
};
struct Wall{
 unsigned x=0,y=0;
 int id=-1;bool flip=false;
 bool legal(int u,int v)const{return (x&(1u<<u))&&(y&(1u<<v));}
};
int check(int argc,char**argv){
 need(argc==2,"pass a strategy path");
 FILE* in=fopen(argv[1],"rb");need(in,"open failed");
 vector<Group> all;
 unordered_map<Word,int> idx;
 unsigned long long states=0,checked=0,replies=0,finish=0;
 for(;;){
   int c=getc(in); if(c==EOF)break;ungetc(c,in);
   Word mask=read(in,8);int n=read(in,2);
   need(mask<(Word(1)<<36)&&mask<=reflectBoard(mask)&&n,"bad board");
   need(idx.emplace(mask,all.size()).second,"duplicate board");
   Group g{mask,{}};g.entries.reserve(n);
   for(int i=0;i<n;++i){
      int key=read(in,2),rank=read(in,1),move=read(in,1);
      g.entries.push_back({key,rank,move});
   }
   sort(g.entries.begin(),g.entries.end(),[](Action a,Action b){return a.key<b.key;});
   for(int i=1;i<n;++i)need(g.entries[i-1].key<g.entries[i].key,"duplicate position");
   states+=n;all.push_back(std::move(g));
 }
 need(feof(in)&&!ferror(in),"read failed");fclose(in);
 const Action& root=all.at(idx.at(0)).find(encode(2,26,7,false));
 printf("Initial cell 2 opponent 26, move %d, rank %d\n",root.move,root.rank);
 // Children precede their parents in this evaluation. A wall increases
 // the wall count and a pawn step decreases the within-board rank.
 vector<size_t> order;
 for(int k=14;k>=0;k--)for(size_t i=0;i<all.size();i++)
   if(countWalls(all[i].mask)==k)order.push_back(i);
 need(order.size()==all.size(),"wall count");
 for(size_t gi:order){
   auto& g=all[gi];
   Graph base;
   int remaining=14-countWalls(g.mask);
   need(remaining>=0,"wall count");
   for(int j=0;j<36;j++)if(g.mask&(Word(1)<<j))need(base.add(j),"wall collision");
   unsigned south=base.reachable(24),north=base.reachable(0);
   Wall option[36];
   if(remaining>0){
     for(int j=0;j<36;j++){
       Graph b=base;if(!b.add(j))continue;
       auto& t=option[j];t.x=b.reachable(24);t.y=b.reachable(0);
       Word h=reflectBoard(b.walls);
       t.flip=h<b.walls;
       auto it=idx.find(min(h,b.walls));
       if(it!=idx.end())t.id=it->second;
     }
   }
   vector<Action*> rows;
   for(auto& a:g.entries)rows.push_back(&a);
   sort(rows.begin(),rows.end(),[](const Action* a,const Action* b){return a->rank<b->rank;});
   for(auto ptr:rows){
      auto& action=*ptr;
      auto extend=[&](const Action& child){
         need(child.plies>0,"successor not evaluated");
         action.plies=max(action.plies,1+child.plies);
      };
      int x=action.key/512,y=(action.key/16)%32,s=action.key/2%8;
      bool second=action.key&1;
      int opponentStock=remaining-s;
      need(x<24&&y>=4&&y<28&&x!=y,"bad pawns");
      need((south&(1u<<x))&&(north&(1u<<y)),"no route");
      need(opponentStock>=0&&opponentStock<=7,"bad stock");
      need(action.rank>0,"bad rank");
      need(second? action.move==255:action.move<64,"bad action");
      bool moved=false;
      for(int d:base.moves(second?y:x,second?x:y)){
         if(!second&&d!=action.move)continue;
         moved=true;checked++;replies+=second;
         if(second)need(d>=4,"opponent reaches goal");
         if(!second&&d>=24){finish++;action.plies=max(action.plies,1);continue;}
         int to=encode(second?x:d,second?d:y,s,!second);
         const auto& next=g.find(to);
         need(next.rank<action.rank,"nondecreasing pawn rank");extend(next);
      }
      if(second?opponentStock>0:s>0){
         for(int j=0;j<36;j++){
           if(!second&&action.move!=28+j)continue;
           auto& t=option[j];if(!t.legal(x,y))continue;
           moved=true;checked++;replies+=second;
           int key=encode(t.flip?reflectSquare(x):x,t.flip?reflectSquare(y):y,s-!second,!second);
           need(t.id>=0,"missing board");
           const auto& dest=all[t.id];
           need(countWalls(dest.mask)==15-remaining,"wrong wall layer");
           extend(dest.find(key));
         }
      }
      need(moved,"no legal move or invalid strategy choice");
   }
 }
 printf("Boards %zu, nonterminal positions %llu, transitions %llu, P2 replies %llu, winning moves %llu\n",all.size(),states,checked,replies,finish);
 printf("Longest play from the initial position under the certified strategy: %d plies\n",root.plies);
 puts("PASS Player 1 wins. Every P2 reply closes inside the strictly ranked graph.");
 return 0;
}
int main(int argc,char**argv) {
 try { return check(argc,argv); }
 catch(const exception& e) { fprintf(stderr,"REJECT %s\n",e.what());return 1; }
}
