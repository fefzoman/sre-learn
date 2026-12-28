/* Week 1. Intentionally incomplete: this counts line endings, not identities. */
#include <stdio.h>
int main(void) {
    int ch;
    size_t n = 0;
    while ((ch = getchar()) != EOF) if (ch == '\n') ++n;
    if (ferror(stdin)) { perror("read"); return 2; }
    printf("lines=%zu\n", n);
    if (n != 3) { fputs("expected three lines\n", stderr); return 1; }
    return 0;
}
