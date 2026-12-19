#include <initializer_list>
#include <cstdio>
#include <cmath>
int main(){
for(int n:{40}){
 long long ans=0;
 for(int a=1;a<=n;a++)for(int b=a;b<=n;b++)for(int c=b;c<=n;c++)for(int d=c;d<=n;d++)for(int e=d;e<=n;e++){
 int x[]={a,b,c,d,e};int s=a+b+c+d+e, p=0;
 for(int mask=0;mask<32;mask++){
 int m=2*(s-n)-5;
 for(int j=0;j<5;j++)if(mask>>j&1)m-=4*x[j]-2;
 if(__builtin_parity(mask))p+=6*(m>0?m:0);
 else p-=6*(m>0?m:0)+(abs(m)==1?2:abs(m)==3?1:0);
 }
 if(p>0){
 int l=1,r=1;for(int j=1;j<5;j++){r=x[j]==x[j-1]?r+1:1;l*=r;}
 ans+=1000000000000LL*p/(6LL*l*(n+s)*a*b*c*d*e);
 }
 }
 printf("%d %lld\n",n,ans);fflush(stdout);
}}
