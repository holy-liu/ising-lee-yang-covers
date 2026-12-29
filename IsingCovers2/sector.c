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

typedef long long i64;
typedef unsigned long long u64;
enum {N = 4096, K = 531441};
static int perm[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
static int term[N], edges[16][64], counts[16], trit[N];
static int *hist;
typedef struct {int offset, val;} Entry;
static Entry *vec[N]; static int len[N];
static void init(void) {
    for(int p=0;p<N;p++){
        trit[p]=3*trit[p>>1]+(p&1);
        if(__builtin_parity(p&15)||__builtin_parity(p&240)||__builtin_parity(p>>8)){
            term[p]=-1; continue;
        }
        int t=(p^(p>>4)^(p>>8))&15;
        term[p]=t;
        require(counts[t]<64);
        edges[t][counts[t]++]=p;
    }
    for(int a=0;a<16;a++)require(counts[a]==(__builtin_parity(a)?0:64));
    hist=calloc(N*N,sizeof(int)); require(hist!=0);
}
static int root_sheet=-1;
static int root_col=0;
static void make_cover(const char *key){
    int per[12]={0};
    for(int j=0;j<6;j++){
        int a=key[1+j]-'0';
        require(a>=0 && a<6);
        per[5+j+(j/3)]=a;
    }
    // Solve the boundary equations over F_2. Track each elementary
    // column operation by a 36-bit mask of the original lifted edges.
    unsigned row[21]={0}; u64 pivot[21]={0},cycles[16]={0}; int n=0;
    for(int e=0;e<12;e++)for(int i=0;i<3;i++){
        unsigned b=(1u<<(3*(e/4)+i))|(1u<<(9+3*(e%4)+perm[per[e]][i]));
        u64 mask=1ULL<<(12*i+e);
        while(b){
            int j=__builtin_ctz(b);
            if(!row[j]){row[j]=b;pivot[j]=mask;break;}
            b^=row[j]; mask^=pivot[j];
        }
        if(!b){require(n<16);cycles[n++]=mask;}
    }
    require(n==16);
    static u64 nulls[65536];
    nulls[0]=0;
    for(int i=1;i<65536;i++)nulls[i]=nulls[i&(i-1)]^cycles[__builtin_ctz(i)];
    int accepted=0;
    for(int pat=0;pat<256;pat++){
        if(root_sheet>=0 && ((pat>>(2*root_col))&3)!=0 && ((pat>>(2*root_col))&3)!=root_sheet+1)continue;
        unsigned b=0;
        for(int i=0;i<4;i++){
            int a=(pat>>(2*i))&3;
            if(a)b|=1u<<(8+3*i+a);
        }
        if(__builtin_parity(b))continue;
        accepted++;
        u64 sol=0;
        while(b){int j=__builtin_ctz(b);require(row[j]); b^=row[j]; sol^=pivot[j];}
        for(int i=0;i<65536;i++){
            u64 x=sol^nulls[i];
            unsigned l=x, m=x>>12, r=x>>24;
            unsigned p=(l^m^r)&4095, h=((l&m)|(m&r)|(r&l))&4095;
            hist[p*N+h]++;
        }
    }
    require(accepted==(root_sheet<0?136:64));
    int total=0,sz=0;
    for(int p=0;p<N;p++)if(term[p]>=0){
        int s=0;
        for(int j=0;j<N;j++)if(hist[p*N+j])s++;
        len[p]=s;
        vec[p]=malloc(sizeof(Entry)*(s?s:1));
        require(vec[p]);
        for(int j=0,z=0;j<N;j++){
            int a=hist[p*N+j];
            if(a){vec[p][z++]=(Entry){trit[j],a}; total+=a;hist[p*N+j]=0;}
        }
        sz+=s;
    }
    require(total==accepted*65536);
    require(sz>0);
}
static void finish(void){
    for(int p=0;p<N;p++)if(term[p]>=0)free(vec[p]);
}
// For a fixed total parity d, compute the coefficients of the 12-variable
// multiquadratic left after factoring the square-free parity monomial.
static void block(int d,i64 *arr){
    for(int i=0;i<K;i++)arr[i]=0;
    for(int p=0;p<N;p++)if(term[p]>=0 && len[p]){
        int A=term[p],r=p^d;
        int coef[N]={0};
        // Multiply H_A by a pair of base polynomials.
        // The parity fixes the second edge subset once the first is given.
        for(int B=0;B<16;B+=1){
            if(!counts[B])continue;
            int s=0;
            if(A==15 && B==0)s=-1;
            else if(A==0){
                if(B==0)s=root_sheet<0?3:1;
                else if(B && B!=15 && (B&1))s=root_sheet<0?-12:-4;
            }
            else if(A!=15 && B==0)
                s=(root_sheet<0 || (A&(1<<root_col)))?3:1;
            if(!s)continue;
            for(int k=0;k<64;k++){
                int b=edges[B][k], g=b^r;
                int carry=(b&g)|(p&(b|g));
                coef[carry]+=s;
            }
        }
        for(int j=0;j<N;j++)if(coef[j]){
            i64 *off=arr+trit[j];
            i64 c=coef[j]; Entry *v=vec[p];
            for(int i=0;i<len[p];i++) off[v[i].offset]+=c*v[i].val;
        }
    }
}
static void transform(i64 *p){
    for(int s=1;s<K;s*=3) for(int q=0;q<K;q+=3*s)
        for(int j=q;j<q+s;j++) {
            p[j+2*s]+=p[j+s]+p[j];
            p[j+s]+=2*p[j];
        }
}
static i64 stats(i64 *p,int *out,i64 *mn){
    i64 cnt=0,neg=0;
    for(int i=0;i<K;i++){
        cnt+=(p[i]!=0);neg+=(p[i]<0);
        if(p[i]<*mn){*mn=p[i];*out=i;}
    }
    return (cnt<<32)+neg;
}

int main(int argc,char **argv){
    require(argc>=4);
    root_sheet=atoi(argv[1]);
    root_col=atoi(argv[2]);
    require(root_sheet>=-1 && root_sheet<3 && root_col>=0 && root_col<4);
    init();
    i64 *p=malloc(K*sizeof(i64));require(p);
    printf("Root column %d, sheet %d\n",root_col,root_sheet);
    printf("case raw_nonzero raw_negative raw_min transformed_positive transformed_negative transformed_min sum\n");
    int failed=0;
    for(int which=3;which<argc;which++){
        make_cover(argv[which]);
        i64 mn=0,m2=0;int at=0,at2=0;
        i64 raw=0,bc=0,t=0;
        for(int k=0;k<64;k++){
            int d=edges[15][k];
            block(d,p);
            i64 a=stats(p,&at,&mn);raw+=a;
            transform(p);
            i64 b=stats(p,&at2,&m2);bc+=b;
            for(int e=0;e<K;e++)t+=p[e];
        }
        printf("%s %lld %d %lld %lld %d %lld %lld\n",argv[which],raw>>32,(int)raw,mn,(bc>>32)-(int)bc,(int)bc,m2,t);
        fflush(0);
        if((int)bc||!t)failed++;
        finish();
    }
    printf("total %d failed %d\n",argc-3,failed);fflush(0);
    return failed!=0;
}
