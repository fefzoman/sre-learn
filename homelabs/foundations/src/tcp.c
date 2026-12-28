/* Connect only to your local exercise endpoint. Bound wall time with timeout 5.
   Exit codes for this probe: 0 TCP connected, 2 lookup failed, 3 connect failed. */
#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <sys/socket.h>
#include <netdb.h>
#include <unistd.h>
#include <time.h>
static double now(void) {
    struct timespec t;
    if (clock_gettime(CLOCK_MONOTONIC,&t)) return 0;
    return (double)t.tv_sec+(double)t.tv_nsec/1e9;
}
int main(int argc, char **argv) {
    if (argc!=3) { fputs("usage: tcp HOST PORT\n",stderr); return 2; }
    struct addrinfo hints={0},*list=NULL;
    hints.ai_socktype=SOCK_STREAM;
    hints.ai_family=AF_UNSPEC;
    hints.ai_flags=AI_NUMERICSERV;
    double start=now();
    int err=getaddrinfo(argv[1],argv[2],&hints,&list);
    if (err) { fprintf(stderr,"resolve: %s\n",gai_strerror(err)); return 2; }
    double resolved=now();
    fprintf(stderr,"lookup_ms=%.3f\n",(resolved-start)*1000);
    int result=3;
    for (struct addrinfo *p=list;p;p=p->ai_next) {
        char addr[128];
        if (getnameinfo(p->ai_addr,p->ai_addrlen,addr,sizeof addr,NULL,0,NI_NUMERICHOST)==0)
            fprintf(stderr,"candidate=%s\n",addr);
        int fd=socket(p->ai_family,p->ai_socktype,p->ai_protocol);
        if (fd==-1) { perror("socket"); continue; }
        if (!connect(fd,p->ai_addr,p->ai_addrlen)) {
            printf("connected elapsed_after_lookup_ms=%.3f\n",(now()-resolved)*1000);
            result=0;
        } else perror("connect");
        close(fd);
        if (result==0) break;
    }
    freeaddrinfo(list);
    return result;
}
