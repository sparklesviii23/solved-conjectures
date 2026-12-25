// c++ -O3 -std=c++17 verify.cpp -o /tmp/bucharest416 && /tmp/bucharest416
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
#include <utility>
#include <map>
#include <queue>
using namespace std;
int T(int x) {return x*(x+1)/2;}
int halfdiam(int r) {
    int m=(r+1)/2,k=0;
    while(T(k+r%2)<2*T(m)+r%2) ++k;
    return k;
}
using Point=pair<int,int>;
map<Point,int> bfs(Point s, int depth) {
    map<Point,int> dis{{s,0}};
    queue<Point> q; q.push(s);
    while(!q.empty()) {
        auto [x,y]=q.front(); q.pop();
        int t=dis[{x,y}]; if (t==depth) continue;
        for(Point w: vector<Point>{{x+1,y},{x-1,y},{x,y+1},{x,y-1},
                                   {1+2*y-x,y},{x,1+2*x-y}})
            if(dis.emplace(w,t+1).second) q.push(w);
    }
    return dis;
}
int main() {
    for(int r=1;r<=8;++r) {
        vector<Point> sphere;
        for(auto [v,t]: bfs({0,0},r)) if(t==r) sphere.push_back(v);
        int mx=0;
        for(auto v:sphere) {
            auto dist=bfs(v,2*r);
            for(auto w:sphere) mx=max(mx,dist.at(w));
        }
        assert(mx==2*halfdiam(r));
        cout<<"BFS "<<r<<" "<<mx<<endl;
    }
    long long cases=0,expanded=0;
    vector<Point> intervals;
    for(int r=9;r<400;++r) for(int h=r%2;h<=r;h+=2) for(int l=r%2;l<=r;l+=2) {
        int H=halfdiam(r)+(h+l)/2, a=H-h,b=H-l;
        int target=T((r+h)/2)+T((r+l)/2)-T(l);
        for(int p=0;p<=1;p++) {
            // Try a small covering family first. Fall back to the full family if necessary.
            ++cases;
            bool ok=false;
            for(int trial=0;trial<2 && !ok;trial++) {
                if(trial) ++expanded;
                intervals.clear();
                for(int d=0;d<=b;++d) {
                    int limit=trial?a:(d<8?min(a,8):0);
                    for(int u=0;u<=limit;++u) {
                        if(h*l && (d+u)%2!=p) continue;
                        intervals.push_back({d*l+T(d-1)-u*H+T(u-1),
                                             d*H-T(d-1)-u*h-T(u-1)});
                    }
                }
                sort(intervals.begin(),intervals.end());
                int top=-1;
                for(auto [x,y]:intervals) {
                    if(x>top+1) break;
                    top=max(top,y);
                    if(top>=target) break;
                }
                ok=(top>=target);
            }
            if(!ok){cerr<<"failure "<<r<<" "<<h<<" "<<l<<" "<<p<<endl;return 1;}
        }
    }
    cout<<"intervals passed for 9..399, cases "<<cases<<", expanded "<<expanded<<endl;
}
