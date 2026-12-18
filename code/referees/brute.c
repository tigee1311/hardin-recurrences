/* Independent brute force: reads lines "n k Smask nadj di1 dj1 di2 dj2 ..." and prints count of n x k 0/1 arrays,
   upper-left 0, every cell's number of equal in-bounds neighbours lies in S (bitmask). */
#include <stdio.h>
#include <stdlib.h>
int main(void){
  int n,k,smask,na;
  while(scanf("%d %d %d %d",&n,&k,&smask,&na)==4){
    int di[8],dj[8];
    for(int t=0;t<na;t++) scanf("%d %d",&di[t],&dj[t]);
    int N=n*k; long long cnt=0; int g[64];
    for(long long m=0;m<(1LL<<(N-1));m++){
      /* cell 0 (upper left) is 0; cells 1..N-1 take bits of m */
      g[0]=0; for(int c=1;c<N;c++) g[c]=(m>>(c-1))&1;
      int ok=1;
      for(int i=0;i<n&&ok;i++) for(int j=0;j<k&&ok;j++){
        int e=0;
        for(int t=0;t<na;t++){int ii=i+di[t],jj=j+dj[t]; if(ii<0||ii>=n||jj<0||jj>=k) continue; if(g[ii*k+jj]==g[i*k+j]) e++;}
        if(!((smask>>e)&1)) ok=0;
      }
      cnt+=ok;
    }
    printf("%lld\n",cnt); fflush(stdout);
  }
  return 0;
}
