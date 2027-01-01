#include <stdio.h>

int main() {
    int a, b;
    scanf("%d%d", &a, &b);
    double le = 0, ri = b;
    for (int i = 0; i < 100; ++i) {
        double mid = (le + ri) / 2;
        (2*mid*mid*mid + a*mid*mid - a*b*b < 0 ? le : ri) = mid;
    }
    printf("%.8f\n", ri * 2);
    return 0;
}