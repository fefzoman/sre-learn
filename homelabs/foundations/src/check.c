/* Reference after week 2. IDs are exact tokens: 101, 102 and 103.
   A final newline is optional. Reject signs, spaces, CR, NUL and excess bytes. */
#include <stdio.h>
#include <string.h>
static const char *const ids[] = {"101", "102", "103"};
static int verify(FILE *in) {
    unsigned char seen[3] = {0};
    char token[3];
    size_t used = 0;
    int ch, bad = 0;
    for (;;) {
        ch = fgetc(in);
        if (ch == EOF && ferror(in)) { perror("read"); return 2; }
        if (ch != '\n' && ch != EOF) {
            if (used < sizeof token) token[used++] = (char)ch;
            else used = sizeof token + 1; /* consume an overlong record once */
            continue;
        }
        if (ch == EOF && used == 0) break;
        size_t i = 0;
        while (i < 3 && (used != 3 || memcmp(ids[i], token, 3))) ++i;
        if (i == 3) { fputs("invalid record\n", stderr); bad = 1; }
        else if (seen[i]) { fprintf(stderr,"duplicate %s\n",ids[i]); bad = 1; }
        else seen[i] = 1;
        used = 0;
        if (ch == EOF) break;
    }
    for (size_t i=0; i<3; ++i)
        if (!seen[i]) { fprintf(stderr,"missing %s\n",ids[i]); bad = 1; }
    return bad;
}
int main(int argc, char **argv) {
    if (argc > 2) { fputs("usage: check [FILE]\n",stderr); return 2; }
    FILE *in = argc == 2 ? fopen(argv[1],"rb") : stdin;
    if (!in) { perror("open"); return 2; }
    int result = verify(in);
    if (in != stdin && fclose(in)) { perror("close"); return 2; }
    if (result == 0 && (puts("complete") == EOF || fflush(stdout))) return 2;
    return result;
}
