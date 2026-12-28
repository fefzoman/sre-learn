/* Fixed size and finite runtime. Compare container status with in-process errors. */
#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
int main(int argc, char **argv) {
    if (argc!=2) return 2;
    if (!strcmp(argv[1],"cpu")) {
        volatile unsigned long v=0;
        for (unsigned long i=0;i<150000000UL;i++) v+=i;
        printf("checksum=%lu\n",v);
        return 0;
    }
    if (strcmp(argv[1],"mem")) return 2;
    size_t bytes=32U*1024U*1024U;
    volatile unsigned char *p=malloc(bytes);
    if (!p) { perror("malloc"); return 2; }
    fputs("allocated\n",stderr);
    sleep(2);
    for (size_t i=0; i<bytes; i+=4096) p[i]=1;
    fputs("touched\n",stderr);
    sleep(5);
    free((void *)p);
    return 0;
}
