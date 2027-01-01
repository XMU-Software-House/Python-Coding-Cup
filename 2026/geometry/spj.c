#include <stdio.h>
#include <math.h>

#define max(a, b) ((a) < (b) ? (b) : (a))
#define EPSILON 1e-7

int main(int argc, char* argv[]) {
    FILE* fout = fopen(argv[2], "rt");
    FILE* fans = fopen(argv[3], "rt");

    long double dout, dans;
    int ok = 0;

    if (fscanf(fout, "%Lf", &dout) == 1 && fscanf(fans, "%Lf", &dans) == 1)
    {
        long double fabs_diff = fabsl(dout - dans);
        if (fabs_diff / max(1.L, fabsl(dans)) < EPSILON)
        {
            fprintf(stderr, "OK.\n");
            ok = 1;
        }
        else
            fprintf(stderr, "Wrong answer. Error greater than allowed.\n");
    }
    else
    {
        fprintf(stderr, "Error. Cannot read values.\n");
    }

    return !ok;
}