// Representatives of subsets of the 32 vertices of Q5, modulo translations
// and coordinate permutations. Values are written in increasing numeric order.
#include <cstdint>
#include <cstdio>
#include <vector>
#include <algorithm>
#include <array>
#include <cassert>
using namespace std;
using U=uint32_t;
U lut[384][2][256], cut[10][4][256], canon[65536];
vector<int> maps[65536];
bool seen[65536];

inline U image(int j, U s) {
    return lut[j][0][s&255] | lut[j][1][s>>8];
}
template<class T>
void fill_maps(T &map, int bytes) {
    for(int b=0;b<bytes;b++) for(int x=1;x<256;x++)
        map[b][x]=map[b][x&-x] | map[b][x&(x-1)];
}
int main() {
    // All permutations of a 4-face induced by cube symmetries.
    array<int,4> p={1,2,4,8};
    int g=0;
    do{
        for(int t=0;t<16;t++) {
            for(int i=0;i<16;i++){
                int y=t;
                for(int d=0;d<4;d++) if(i&(1<<d)) y^=p[d];
                lut[g][i/8][1<<(i%8)]=1u<<y;
            }
            fill_maps(lut[g],2);
            ++g;
        }
    }while(next_permutation(p.begin(),p.end()));
    assert(g==384);
    for(U s=0;s<65536;s++) {
        canon[s]=s;
        for(int j=0;j<g;j++)canon[s]=min(canon[s],image(j,s));
        for(int j=0;j<g;j++)if(image(j,s)==canon[s])maps[s].push_back(j);
    }
    // Send any of the ten facets upstairs, keeping the other axes in order.
    for(int b=0;b<10;b++) {
        int d=b/2;
        for(int v=0;v<32;v++){
            int y=(v&((1<<d)-1)) | ((v>>(d+1))<<d);
            if(((v>>d)&1)==(b&1)) y|=16;
            cut[b][v/8][1<<(v%8)]=1u<<y;
        }
        fill_maps(cut[b],4);
    }
    int total=0;
    for(U hi=0;hi<65536;hi++) if(canon[hi]==hi){
        fill(seen,seen+65536,false);
        for(U lo=0;lo<65536;lo++) {
            if(seen[lo])continue;
            for(int j:maps[hi])seen[image(j,lo)]=true;
            U s=(hi<<16)|lo;
            bool ok=true;
            for(int b=0;b<9 && ok;b++){
                auto &m=cut[b];
                U f=m[0][s&255]|m[1][s>>8&255]|m[2][s>>16&255]|m[3][s>>24];
                if(canon[f>>16]<hi)ok=false;
                else if(canon[f>>16]==hi){
                    for(int j:maps[f>>16]) if(image(j,f&65535)<lo){ok=false;break;}
                }
            }
            if(ok){
                fwrite(&s,sizeof(s),1,stdout);
                ++total;
            }
        }
    }
    assert(total==1228158);
}
