#include <stdio.h>

#define dist(x, y) ((x) > (y) ? (x) - (y) : (y) - (x))
#define N 200001

int n;
long long a[N];

int main(int argc, char* argv[]) {
    FILE* fin = fopen(argv[1], "rt");
    FILE* fout = fopen(argv[2], "rt");
    int T;
    fscanf(fin, "%d", &T);
    while (T--) {
        fscanf(fin, "%d", &n);
        int mixed = 0;
        for (int i = 1; i <= n; ++i) {
            fscanf(fin, "%lld", a + i);
            if ((a[i] & 1) != (a[1] & 1)) mixed = 1;
        }
        int k;
        if (fscanf(fout, "%d", &k) != 1) {
            fprintf(stderr, "Error. Cannot read values.\n");
            return 1;
        }
        if (k < -1 || k > 40) {
            fprintf(stderr, "Wrong answer. k out of range.\n");
            return 1;
        }
        if (k == -1) {
            if (!mixed) {
                fprintf(stderr, "Wrong answer. Incorrectly output -1.\n");
                return 1;
            }
            continue;
        }
        for (int j = 0; j < k; ++j) {
            long long x;
            if (fscanf(fout, "%lld", &x) != 1) {
                fprintf(stderr, "Error. Cannot read values.\n");
                return 1;
            }
            if (x < 0 || x > 1000000000) {
                fprintf(stderr, "Wrong answer. x out of range.\n");
                return 1;
            }
            for (int i = 1; i <= n; ++i) {
                a[i] = dist(a[i], x);
            }
        }
        for (int i = 1; i <= n; ++i) {
            if (a[i]) {
                fprintf(stderr, "Wrong answer. Non-zero element found in final a.");
                return 1;
            }
        }
    }
    char c;
    if (scanf(" %c", &c) == 1) {
        fprintf(stderr, "Wrong answer. Extra output.");
        return 1;
    }
    return 0;
}