#include <algorithm>
#include <vector>
#include <cstdio>
#include <cstdint>
using namespace std;
typedef uint32_t U;
U lut[3840][4][256];
int main(){
 vector<int> p={1,2,4,8,16};
 int g=0;
 do{
   for(int t=0;t<32;t++){
    for(int s=0;s<32;++s){
     int x=t;for(int j=0;j<5;++j)if(s>>j&1)x^=p[j];lut[g][s/8][1<<(s%8)]=1u<<x;
    }
    for(int b=0;b<4;b++)for(int x=1;x<256;x++)lut[g][b][x]=lut[g][b][x&-x]|lut[g][b][x&(x-1)];
    g++;
   }
 }while(next_permutation(p.begin(),p.end()));
 vector<U> seen(1<<27); // all bit sets of 32 vertices
 long long count=0;
 for(uint64_t u=0;u<(1ull<<32);++u){
  if(seen[u>>5]>>(u&31)&1)continue;
  for(int j=0;j<3840;++j){
   U v=lut[j][0][u&255]|lut[j][1][u>>8&255]|lut[j][2][u>>16&255]|lut[j][3][u>>24];
   seen[v>>5]|=1u<<(v&31);
  }
  ++count;U v=u;fwrite(&v,4,1,stdout);
 }
 fprintf(stderr,"%lld\n",count);
}
