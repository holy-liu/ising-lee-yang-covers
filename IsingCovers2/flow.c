#if defined(_WIN32) && !__has_include(<stdio.h>)
extern int printf(const char *, ...);
extern int fflush(void *);
extern int atoi(const char *);
extern void *calloc(__SIZE_TYPE__,__SIZE_TYPE__);
extern void *malloc(__SIZE_TYPE__);
extern void free(void *);
extern void exit(int);
extern int clock(void);
#define CLOCKS_PER_SEC 1000
#else
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#endif
#define require(x) do { if (!(x)){ printf("Check failed at line %d\n", __LINE__); exit(2);} } while(0)

/* A second certificate using edge defects, without row reduction on
   the edge incidence matrix of the lifted graph. The incoming labels
   here refer to the base-7 vertices in the order Q then P. */
typedef long long Z;
enum { E = 12, N = 1 << E, FULL = N-1, N3 = 531441 };
static const int permutations[6][4]={
  {0,1,2,3},{0,1,3,2},{0,2,1,3},{0,2,3,1},{0,3,1,2},{0,3,2,1}};
static int tri[N], subs[16][64], count[16];
static int f[16][N];
static long long raw[N3],tmp[N3],nodes;
static void start(void) {
    for(int b=0;b<N;b++) {
        int d[7]={0};
        for(int j=0;j<12;j++) {
            tri[b]=3*tri[b]+((b>>(11-j))&1);
            if((b>>j)&1){ d[j/4]^=1;d[3+j%4]^=1;}
        }
        if(d[0]||d[1]||d[2])continue;
        int mask=0;
        for(int j=0;j<4;j++)mask|=d[3+j]<<j;
        require(count[mask]<64);
        subs[mask][count[mask]++]=b;
    }
    for(int i=0;i<16;i++)require(count[i]==0||count[i]==64);
    require(tri[FULL]==(N3-1)/2);
}

/* A nonzero defect j labels the even subset omitting sheet j-1.
   XOR is symmetric difference, including 0 for the empty subset. */
static void defect_counts(const char *key, int root,int sheet) {
    const int chords[6]={5,6,7,9,10,11};
    for(int j=0;j<6;j++)require('0'<=key[j+1]&&key[j+1]<='5');
    for(int i=0;i<16;i++)for(int j=0;j<N;j++)f[i][j]=0;
    for(int w=0;w<4096;w++){
        int t[7]={0},u=0;
        for(int j=0;j<6;j++){
            int e=chords[j],v=(w>>(2*j))&3;
            t[e/4]^=v;
            t[3+e%4]^=permutations[key[j+1]-'0'][v];
            if(v)u|=1<<e;
        }
        // The six tree edges have identity transports.
        if(t[1])u|=1<<4;
        if(t[2])u|=1<<8;
        for(int r=0;r<256;r++){
            int mark=(r>>(2*root))&3;
            if(mark && mark!=sheet+1)continue;
            int mask=0,z=0,T=u;
            for(int j=0;j<4;j++){
                int v=(r>>(2*j))&3;
                if(v)mask|=1<<j;
                int l=t[3+j]^v;
                if(j==0)l^=t[1]^t[2];
                z^=l;
                if(l)T|=1<<j;
            }
            if(!z&&count[mask]) f[mask][T]++;
        }
    }
    int total=0;
    for(int m=0;m<16;m++){
        int n=0,expect=1024;
        for(int i=0;i<N;i++)n+=f[m][i];
        for(int j=0;j<4;j++)if(j!=root&&((m>>j)&1))expect*=3;
        require(n==(count[m]?expect:0));
        total+=n;
    }
    require(total==65536);
}
static void polynomial(int root) {
    for(int j=0;j<N3;j++)raw[j]=0;
    for(int m=0;m<16;m++)if(count[m]){
        int loc[N],wt[N],n=0;
        for(int T=0;T<=FULL;T++)if(f[m][T]){
            loc[n]=T;wt[n]=f[m][T];n++;
        }
        // b,c index two edge subsets in the base. At the all-odd sector
        // the overlay parity of the cover is the complement of b XOR c.
        for(int B=0;B<16;B++)if(count[B]){
            int factor;
            if(m==15 && B==0)factor=-1;
            else if(!m && !B)factor=1;
            else if(!m && B!=15)factor=-2;
            else if(m!=15 && m && !B)factor=((m>>root)&1)?3:1;
            else continue;
            int C=15^B^m;
            require(count[C]==64);
            for(int s=0;s<64;s++)for(int r=0;r<64;r++){
                int b=subs[B][s],c=subs[C][r];
                int overlay=FULL^b^c;
                Z *p=raw+tri[b&c];
                for(int a=0;a<n;a++)
                    p[tri[loc[a]^overlay]]+=(Z)factor*wt[a];
            }
        }
    }
}
static Z volume[13];
static int powers[13];
/* Recursively evaluate every permitted row functional on a tensor.
   Throw away a branch as soon as all remaining entries are nonnegative.
   The 64 bits identify subsets d with boundary the four marks. */
typedef unsigned long long Bits;
static Bits bit0[12],bit1[12];
static int all_orientations;
static void prepare(void){
    for(int i=0;i<12;i++){
        bit0[i]=bit1[i]=0;
        for(int j=0;j<64;j++){
            if((subs[15][j]>>i)&1)bit1[i]|=1ULL<<j;
            else bit0[i]|=1ULL<<j;
        }
    }
    volume[0]=1;powers[0]=1;
    for(int j=1;j<=12;j++){powers[j]=3*powers[j-1];volume[j]=volume[j-1]*5;}
}
static int check(const Z *p,int n,Bits allowed,Z *scratch) {
    if(!allowed)return 1;
    nodes++;
    int j=0;
    while(j<powers[n]&&p[j]>=0)j++;
    if(j==powers[n])return 1;
    if(n==0)return 0;
    const int s=powers[n-1];
    Bits left=all_orientations?allowed:(allowed&bit1[n-1]);
    Bits right=all_orientations?allowed:(allowed&bit0[n-1]);
    if(left && !check(p,n-1,left,scratch))return 0;
    if(right && !check(p+2*s,n-1,right,scratch))return 0;
    if(left){
        for(int i=0;i<s;i++)scratch[i]=2*p[i]+p[s+i];
        if(!check(scratch,n-1,left,scratch+s))return 0;
    }
    if(right){
        for(int i=0;i<s;i++)scratch[i]=2*p[2*s+i]+p[s+i];
        if(!check(scratch,n-1,right,scratch+s))return 0;
    }
    for(int i=0;i<s;i++)scratch[i]=p[i]+p[s+i]+p[2*s+i];
    return check(scratch,n-1,allowed,scratch+s);
}
int main(int argc,char **argv){
    require(argc>=5);
    int root=atoi(argv[1]),sheet=atoi(argv[2]);
    require(root>=0&&root<4&&sheet>=0&&sheet<3);
    all_orientations=atoi(argv[3]);
    start();prepare();
    int success=0;
    printf("class raw_positive raw_negative raw_min raw_sum calls ok\n");
    for(int k=4;k<argc;k++){
        defect_counts(argv[k],root,sheet);
        polynomial(root);
        int pos=0,neg=0;Z lowest=0,T=0;
        for(int i=0;i<N3;i++){
            Z x=raw[i];
            if(x<0)neg++;
            if(x>0)pos++;
            if(x<lowest)lowest=x;
            T+=x;
        }
        nodes=0;
        int ok=check(raw,12,~0ULL,tmp);
        printf("%s %d %d %lld %lld %lld %d\n",argv[k],pos,neg,lowest,T,nodes,ok);
        fflush(0);
        success+=ok;
    }
    printf("total %d failed %d\n",argc-4,argc-4-success);
    return success==argc-4?0:1;
}

