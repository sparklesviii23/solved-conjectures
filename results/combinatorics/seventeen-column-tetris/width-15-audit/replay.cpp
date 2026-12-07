#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>
using Point=std::pair<int,int>;
using Shape=std::vector<Point>;
using Word=std::vector<std::string>;
using Mask=uint64_t;
std::vector<Shape> shapes() {
    std::vector<Shape> ans;
    const Shape arms={{1,0},{-1,0},{0,1},{0,-1}};
    for(int skip=0;skip<4;++skip) {
        Shape s={{0,0}};
        for(int i=0;i<4;++i) if(i!=skip) s.push_back(arms[i]);
        auto [a,b]=*std::min_element(s.begin(),s.end());
        for(auto &[x,y]:s){x-=a;y-=b;}
        std::sort(s.begin(),s.end()); ans.push_back(s);
    }
    return ans;
}
bool replay(int h,int w,int budget) {
    auto ss=shapes();
    std::unordered_map<Mask,int> states{{0,0}}, next;
    for(int pos=0;pos<h*w;++pos){
        int x=pos/h,y=pos%h;
        std::vector<Mask> placements;
        for(auto &s:ss) {
            Mask a=0;
            for(auto [dx,dy]:s){
                if(x+dx>=w||y+dy<0||y+dy>=h){a=0;break;}
                a |= Mask(1)<<(dx*h+dy);
            }
            if(a) placements.push_back(a);
        }
        next.clear();
        auto insert=[&](Mask a,int holes){
            auto [it,added]=next.try_emplace(a,holes);
            if(!added && it->second>holes) it->second=holes;
        };
        for(auto [a,b]:states){
            if(a&1) insert(a>>1,b);
            else {
                if(b<budget) insert(a>>1,b+1);
                for(Mask p:placements) if(!(p&a)) insert((p|a)>>1,b);
            }
        }
        states.swap(next);
        if(y==h-1) std::cout << " " << states.size();
    }
    std::cout << "\n";
    for(auto [a,_]:states) assert(a==0);
    return states.count(0)!=0;
}
std::vector<Point> witness(int h,const Word &words,int expectedTiles,int expectedHoles) {
    const std::array<Shape,4> explicitShapes{{
        {{0,0},{1,0},{2,0},{1,1}}, {{0,0},{1,-1},{1,0},{2,0}},
        {{0,0},{0,1},{0,2},{1,1}}, {{0,0},{1,-1},{1,0},{1,1}}
    }};
    int w=words.size(), tiles=0;
    std::map<Point,bool> used;
    std::vector<Point> holes;
    auto visit=[&](int x,int y){
        assert(0<=x&&x<w&&0<=y&&y<h);
        assert(used.emplace(Point{x,y},true).second);
    };
    for(int x=0;x<w;++x){
        int y=0;
        for(char cmd:words[x]){
            while(y<h&&used.count({x,y})) ++y;
            assert(y<h&&cmd>='1'&&cmd<='5');
            if(cmd=='5'){visit(x,y);holes.emplace_back(x,y);}
            else{
                for(auto [a,b]:explicitShapes[cmd-'1']) visit(x+a,y+b);
                ++tiles;
            }
        }
        for(int r=0;r<h;++r) assert(used.count({x,r}));
    }
    assert(tiles==expectedTiles && int(holes.size())==expectedHoles);
    return holes;
}
int main(){
    Word a={"131313155","2222","444","55"};
    Word b={"3434343","12","34343","2121","343","121212","3","21215421","","1214342","","2143434","","1434343","2","434343","21","34343","1212","343","212121","3","12154212","","2143421","","1434342","","4343434",""};
    a.insert(a.end(),b.begin(),b.end());
    const std::vector<Point> six={{0,13},{0,14},{3,12},{3,13},{11,8},{26,6}};
    assert(a.size()==34&&witness(15,a,126,6)==six);
    Word c={"1343432","","2134321","","1213212","","2121521","4","1212","434","21","43432","1","434321","","1343212","","2132121","","1215212","4","2121","434","12","43434",""};
    const std::vector<Point> two={{6,7},{19,5}};
    assert(c.size()==26&&witness(13,c,84,2)==two);
    std::cout << "15x34 with a two-hole budget, frontier states by column:\n";
    assert(!replay(15,34,2));
    std::cout << "PASS: exact gaps 6 at 15x34, 2 at 13x26 (area mod 4).\n";
}
