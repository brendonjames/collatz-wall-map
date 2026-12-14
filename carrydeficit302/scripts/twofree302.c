/* Scan n <= N: is the low 39-trit window of 2^n free of the digit 2?  (3^39 < 2^63)
   Survivors are printed and re-checked exactly in Python.  */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv){
  uint64_t N = strtoull(argv[1],0,10), M = 1; for(int i=0;i<39;i++) M*=3;
  uint64_t x = 1, cnt=0;
  for(uint64_t n=0;n<=N;n++){
    uint64_t y=x; int ok=1;
    for(int i=0;i<39;i++){ if(y%3==2){ok=0;break;} y/=3; }
    if(ok){ printf("%llu\n",(unsigned long long)n); cnt++; }
    x <<= 1; if(x>=M) x-=M;
  }
  fprintf(stderr,"done N=%llu survivors=%llu\n",(unsigned long long)N,(unsigned long long)cnt);
}
