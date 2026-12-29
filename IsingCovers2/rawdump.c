/* Stream the nonzero ordinary coefficients of the all-odd sector.
   This diagnostic reuses the expansion in flow.c, but not the sign test. */
#define main flow_command
#include "flow.c"
#undef main
int main(int argc,char **argv) {
    require(argc>=4);
    int root=atoi(argv[1]),sheet=atoi(argv[2]);
    require(root>=0&&root<4&&sheet>=0&&sheet<3);
    start();
    for(int k=3;k<argc;k++){
        defect_counts(argv[k],root,sheet);
        polynomial(root);
        printf("%s\n",argv[k]);
        for(int i=0;i<N3;i++)if(raw[i])printf("%d %lld\n",i,raw[i]);
        printf("end\n");
        fflush(0);
    }
    return 0;
}
