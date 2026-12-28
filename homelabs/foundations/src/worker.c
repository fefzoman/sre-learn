/* A bounded, single-writer shutdown exercise. One synthetic unit takes five seconds.
   Rename on one filesystem demonstrates publication, not crash durability. */
#define _POSIX_C_SOURCE 200809L
#include <signal.h>
#include <stdio.h>
#include <unistd.h>
#include <errno.h>
#include <time.h>
static volatile sig_atomic_t stopping;
static void request_stop(int sig) { (void)sig; stopping = 1; }
int main(void) {
    struct sigaction sa = {0};
    sa.sa_handler = request_stop;
    sigemptyset(&sa.sa_mask);
    if (sigaction(SIGTERM,&sa,NULL) || sigaction(SIGINT,&sa,NULL)) return 2;
    unsigned n=0;
    while (!stopping) {
        fprintf(stderr,"start %u\n",++n);
        struct timespec t = {5,0};
        while (nanosleep(&t,&t)) if (errno != EINTR) return 2;
        FILE *f=fopen("result.tmp","w");
        if (!f) { perror("result.tmp"); return 2; }
        int ok=fprintf(f,"complete %u\n",n)>0;
        if (fclose(f) || !ok || rename("result.tmp","result.txt")) return 2;
        fprintf(stderr,"published %u\n",n);
    }
    fputs("stopped\n",stderr);
    return 0;
}
