// Re-use the catalogue scorer for shifts and three-prime changes.
#define main rank_main
#include "score.cpp"
#undef main
using namespace std;
int main(int argc, char** argv){
 init(argc>1 ? argv[1] : "../records/merits.txt");
 ifstream f("ranked.txt");
 ofstream output("refined.txt");
 for(int k=0;k<4;k++){
   auto orig=seed(array<int,4>{1,7,11,13}[k]);
   vector<Pattern> one,two;
   for(int j=0;j<300;j++){
     Candidate a;
     auto &v=a.val;
     f>>v.eff>>v.raw>>v.sel>>v.cut>>v.count;
     for(int &x:a.r)f>>x;
     if(!f)return 1;
     (j<180?one:two).push_back(a.r);
   }
   vector<Candidate> extended;
   for(int u=0;u<100;u++)for(int v=0;v<70;v++){
     Pattern r=two[u];
     int extra=0;
     for(int i=4;i<32;i++)if(one[v][i]!=orig[i]&&r[i]==orig[i]){
       extra++;r[i]=one[v][i];
     }
     if(extra)extended.push_back({r,score(r)});
   }
   prune(extended,150);
   auto test=[&](Pattern r){
     Candidate best{r,score(r)};
     for(int shift=-480;shift<=480;shift+=24)if(shift!=0){
       auto b=r;
       for(int j=0;j<(int)size(ps);j++)b[j]=(r[j]+shift+ps[j]*500)%ps[j];
       Candidate a{b,score(b)};
       if(a<best)best=a;
     }
     // Recover the actual shift with the joint residues of 137 and 131.
     for(int shift=-480;shift<=480;shift+=24)
       if((best.r[32]-r[32]-shift)%137==0 && (best.r[31]-r[31]-shift)%131==0)
         output<<H+shift<<' ';
     emit(output,best);
   };
   for(auto r:one)test(r);
   for(auto r:two)test(r);
   for(auto &v:extended)test(v.r);
   output.flush();
   cerr<<k<<" CPU "<<(double)clock()/CLOCKS_PER_SEC<<"s\n";
 }
}
